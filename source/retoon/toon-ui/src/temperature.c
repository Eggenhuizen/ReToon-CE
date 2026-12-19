// SPDX-License-Identifier: GPL-2.0-or-later
/* ReToon CE, 2026-12-19. Restricted storage adapter for retoon-temperature. */
#include <errno.h>
#include <fcntl.h>
#include <math.h>
#include <sys/file.h>
#include <sys/stat.h>
#include <unistd.h>
#include "dashboard.h"

#ifndef PROGRAM_CONF
#define PROGRAM_CONF CONFIG_DIR "/thermostat.json"
#define PROGRAM_LOCK "/run/toon/thermostat-write.lock"
#define PROGRAM_GRANT CONFIG_DIR "/temperature-manager.allowed"
#endif
#define field cJSON_GetObjectItemCaseSensitive
static const char *const stand_keys[] = { "comfort", "home", "sleep", "away" };
static cJSON *program_read(void)
{
	struct stat st;
	cJSON *doc;

	if (stat(PROGRAM_CONF, &st))
		return errno == ENOENT ? cJSON_CreateObject() : NULL;
	doc = dash_read_json(PROGRAM_CONF);
	if (cJSON_IsObject(doc))
		return doc;
	cJSON_Delete(doc);
	return NULL;
}

static bool program_put(cJSON *doc, const char *key, cJSON *value)
{
	if (cJSON_GetObjectItemCaseSensitive(doc, key))
		return cJSON_ReplaceItemInObjectCaseSensitive(doc, key, value);
	else
		return cJSON_AddItemToObject(doc, key, value);
}

/* The boiler can also replace the config file while a write is staged. */
static bool unchanged(const struct stat *before)
{
	struct stat now;
	if (stat(PROGRAM_CONF, &now)) return !before->st_ino && errno == ENOENT;
	return now.st_ino == before->st_ino && now.st_dev == before->st_dev &&
		now.st_mtim.tv_sec == before->st_mtim.tv_sec && now.st_mtim.tv_nsec == before->st_mtim.tv_nsec;
}

static bool program_write(cJSON *doc, const struct stat *before)
{
	char path[] = PROGRAM_CONF ".XXXXXX";
	char *json = cJSON_PrintUnformatted(doc);
	int fd = json ? mkstemp(path) : -1;
	bool remounted = false, ok = false;
	FILE *f;

	if (json && fd < 0 && errno == EROFS &&
	    system("mount -o remount,rw /mnt/data 2>/dev/null") == 0) {
		remounted = true;
		memcpy(path, PROGRAM_CONF ".XXXXXX", sizeof(path));
		fd = mkstemp(path);
	}
	f = fd < 0 ? NULL : fdopen(fd, "w");

	if (f) {
		ok = fputs(json, f) >= 0 && fflush(f) == 0 && fsync(fd) == 0;
		if (fclose(f))
			ok = false;
		if (ok)
			ok = unchanged(before) && rename(path, PROGRAM_CONF) == 0;
	} else if (fd >= 0) {
		close(fd);
	}
	if (fd >= 0 && !ok)
		unlink(path);
	if (remounted)
		(void)system("mount -o remount,ro /mnt/data 2>/dev/null");
	cJSON_free(json);
	return ok;
}

static bool valid_stand(const char *id)
{
	for (int i = 0; id && i < 4; i++)
		if (!strcmp(id, stand_keys[i]))
			return true;
	return false;
}

static bool valid_week(cJSON *week, bool enabled)
{
	int count = 0;
	if (!cJSON_IsArray(week) || cJSON_GetArraySize(week) != 7)
		return false;
	for (int d = 0; d < 7; d++) {
		cJSON *day = cJSON_GetArrayItem(week, d), *step;
		int last = -1;
		if (!cJSON_IsArray(day))
			return false;
		cJSON_ArrayForEach(step, day) {
			const char *t = cJSON_GetStringValue(cJSON_GetArrayItem(step, 0));
			if (++count > 84 || !cJSON_IsArray(step) || cJSON_GetArraySize(step) != 2 ||
			    !valid_stand(cJSON_GetStringValue(cJSON_GetArrayItem(step, 1))) ||
			    !t || strlen(t) != 5 || t[2] != ':' || strspn(t, "0123456789") != 2 ||
			    strspn(t + 3, "0123456789") != 2 || atoi(t) >= 24 || atoi(t + 3) >= 60)
				return false;
			int at = atoi(t) * 60 + atoi(t + 3);
			if (at <= last)
				return false;
			last = at;
		}
	}
	return count || !enabled;
}

/* Return only known fields. The revision is a private snapshot held by the
   host while the screen is open. Never pass the full configuration to JS. */
static cJSON *projection(cJSON *doc)
{
	const double defaults[] = {20,18,15,12};
	cJSON *out = cJSON_CreateObject(), *presets = cJSON_AddObjectToObject(out, "presets");
	cJSON *week = field(doc, "program");
	if (!presets) goto error;
	for (int i = 0; i < 4; i++) {
		cJSON *v = field(field(doc, "presets"), stand_keys[i]);
		if (!cJSON_AddNumberToObject(presets, stand_keys[i], cJSON_IsNumber(v) ? v->valuedouble : defaults[i]))
			goto error;
	}
	if (week) {
		if (!cJSON_IsArray(week) || cJSON_GetArraySize(week) != 7) goto error;
		week = cJSON_Duplicate(week, true);
	} else {
		week = cJSON_Parse("[[],[],[],[],[],[],[]]");
	}
	if (!week || !cJSON_AddItemToObject(out, "program", week)) {
		cJSON_Delete(week);
		goto error;
	}
	/* Accept existing unsorted days from the web editor. */
	int total = 0;
	for (int i = 0; i < 7; ++i) {
		cJSON *day = cJSON_GetArrayItem(week, i);
		if (!cJSON_IsArray(day) || (total += cJSON_GetArraySize(day)) > 84) goto error;
		for (int n = 1; n < cJSON_GetArraySize(day); n++) {
			cJSON *step = cJSON_GetArrayItem(day, n);
			const char *t = cJSON_GetStringValue(cJSON_GetArrayItem(step, 0));
			int pos = n;
			while (pos && t) {
				const char *prev = cJSON_GetStringValue(cJSON_GetArrayItem(cJSON_GetArrayItem(day,pos-1),0));
				if (!prev || strcmp(prev,t) <= 0) break;
				pos--;
			}
			if (pos != n) {
				cJSON_DetachItemViaPointer(day, step);
				cJSON_InsertItemInArray(day, pos, step);
			}
		}
	}
	if (!valid_week(week, false) ||
	    !cJSON_AddBoolToObject(out, "program_enabled", cJSON_IsTrue(field(doc, "program_enabled"))))
		goto error;
	return out;
error:
	cJSON_Delete(out);
	return NULL;
}

static cJSON *baseline;

void heating_forget(void)
{
	cJSON_Delete(baseline);
	baseline = NULL;
}

char *heating_read(void)
{
	heating_forget();
	if (access(PROGRAM_GRANT, F_OK)) return NULL;
	cJSON *doc = program_read();
	if (doc) baseline = projection(doc);
	cJSON_Delete(doc);
	return baseline ? cJSON_PrintUnformatted(baseline) : NULL;
}

const char *heating_write(const char *key, const char *json)
{
	const char *result = "error";
	cJSON *doc = NULL, *current = NULL, *next = NULL, *owner = NULL, *copy = NULL;
	int fd = open(PROGRAM_LOCK, O_RDWR | O_CREAT | O_CLOEXEC, 0600);
	if (fd < 0 || flock(fd, LOCK_EX | LOCK_NB)) goto done;
	if (!baseline || access(PROGRAM_GRANT, F_OK)) { result = "denied"; goto done; }
	if (!json || strlen(json) > 8192 || strstr(json, "\\u0000")) goto done;
	struct stat before = {0};
	if (stat(PROGRAM_CONF, &before) && errno != ENOENT) goto done;
	next = cJSON_ParseWithOpts(json, NULL, true);
	doc = program_read();
	if (!next || !doc || !(current = projection(doc))) goto done;
	if (!cJSON_Compare(baseline, current, true)) { result = "conflict"; goto done; }
	result = "invalid";
	if (valid_stand(key)) {
		if (!cJSON_IsNumber(next) || !isfinite(next->valuedouble) ||
		    next->valuedouble < 6 || next->valuedouble > 30) goto done;
		owner = field(doc, "presets");
		if (!owner) owner = cJSON_AddObjectToObject(doc, "presets");
		if (!cJSON_IsObject(owner)) goto done;
	} else if (!strcmp(key, "program")) {
		if (!valid_week(next, cJSON_IsTrue(field(current,"program_enabled")))) goto done;
		owner = doc;
	} else if (!strcmp(key, "program_enabled")) {
		if (!cJSON_IsBool(next) || !valid_week(field(current,"program"), cJSON_IsTrue(next))) goto done;
		owner = doc;
	} else goto done;
	result = "error";
	copy = cJSON_Duplicate(next, true);
	if (!copy) goto done;
	if (!program_put(owner, key, copy)) { cJSON_Delete(copy); goto done; }
	if (!program_write(doc, &before)) goto done;
	heating_forget();
	result = "ok";
done:
	if (fd >= 0) close(fd);
	cJSON_Delete(next);
	cJSON_Delete(current);
	cJSON_Delete(doc);
	return result;
}
