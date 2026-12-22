// SPDX-License-Identifier: GPL-2.0-or-later
/* ReToon CE: observe the boiler bus only. Never change demand or reset a fault. */
#include "ui.h"
#include <unistd.h>

#define PUSH_FILE CONFIG_DIR "/boiler-push.conf"
#define SENT_FILE "/run/toon/ce-boiler-sent"
enum incident { CLEAR, FAULT, LOST, UNKNOWN };
static struct watch {
	enum incident event;
	uint32_t since, last_try;
	unsigned generation;
	bool sent, tried;
} watch;
static char message[128];

static bool mobile_service(const char *s)
{
	return !strncmp(s, "mobile_app_", 11) && s[11] &&
		strspn(s, "abcdefghijklmnopqrstuvwxyz0123456789_") == strlen(s);
}

static enum incident classify(bool link, bool external, bool ot, bool present, int status)
{
	if (!link) return external ? CLEAR : LOST;
	if (!ot) return CLEAR;
	if (!present) return LOST;
	if (status < 0) return UNKNOWN;
	return (status & 1) ? FAULT : CLEAR;
}

/* Unknown telemetry is not a recovery. A dropped connection gets a grace period. */
static bool demand_push(struct watch *w, enum incident event, uint32_t now)
{
	if (event == UNKNOWN) return false;
	if (event != w->event) {
		*w = (struct watch){ .event=event, .since=now,
			.sent=event != CLEAR && w->sent, .generation=w->generation+1 };
	}
	if (event == CLEAR || w->sent) return false;
	if (event == LOST && now - w->since < 300000u) return false;
	return !w->tried || now - w->last_try >= 60000u;
}

static void delivered(cJSON *result, void *arg)
{
	if (!result || (uintptr_t)arg != watch.generation) return;
	watch.sent = true;
	/* Retain the acknowledgement across display restarts, not across reboots. */
	FILE *f = fopen(SENT_FILE, "w");
	if (f) { fprintf(f, "%d\n", watch.event); fclose(f); }
}

static void send_push(uint32_t now)
{
	char target[100] = "";
	if (!ha_ready()) return;
	if (file_value(PUSH_FILE, "service", target, sizeof(target)) || !mobile_service(target)) return;
	cJSON *o = cJSON_CreateObject();
	cJSON_AddStringToObject(o, "type", "call_service");
	cJSON_AddStringToObject(o, "domain", "notify");
	cJSON_AddStringToObject(o, "service", target);
	cJSON *data = cJSON_AddObjectToObject(o, "service_data");
	cJSON_AddStringToObject(data, "title", lang_nl ? "ReToon CE · Verwarming" : "ReToon CE · Heating");
	cJSON_AddStringToObject(data, "message", watch.event == LOST ?
		(lang_nl ? "Al 5 minuten geen ketelverbinding." : "Boiler connection lost for 5 minutes.") : message);
	cJSON_AddStringToObject(cJSON_AddObjectToObject(data, "data"), "tag", "retoonce-boiler");
	watch.tried = true;
	watch.last_try = now;
	ha_request(o, delivered, (void *)(uintptr_t)watch.generation);
}

const char *boiler_alert(void)
{
	return message;
}

void boiler_observe(bool link, bool ot, int status, int code)
{
	static bool loaded;

	char buf[32];
	bool external = !file_value(STATE "boiler", "external", buf, sizeof(buf)) && !strcmp(buf,"1");
	bool present = !file_value(STATE "boiler", "ot", buf, sizeof(buf)) && !strcmp(buf,"1");
	enum incident event = classify(link, external, ot, present, status);
	uint32_t now = now_ms();
	if (!loaded) {
		FILE *f = fopen(SENT_FILE, "r");
		if (f) { watch.sent = true; fclose(f); }
		loaded = true;
	}
	if (event == UNKNOWN) return;
	if (event == CLEAR && watch.sent) unlink(SENT_FILE);
	bool due = demand_push(&watch, event, now);
	if (event == CLEAR) {
		watch.sent = false;
		message[0] = 0;
		return;
	}
	if (event == FAULT) {
		snprintf(message, sizeof(message), "%s", lang_nl ? "Ketelstoring" : "Boiler fault");
		if (code >= 0) {
			size_t len = strlen(message);
			snprintf(message+len, sizeof(message)-len, " · code %d", code);
		}
	} else {
		/* Avoid a flash while the module connects at startup. */
		if (now - watch.since < 15000u) return;
		snprintf(message, sizeof(message), "%s", lang_nl ? "Geen ketelverbinding" : "Boiler disconnected");
	}
	if (due && !watch.sent) send_push(now);
}
