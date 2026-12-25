/* SPDX-License-Identifier: GPL-2.0-or-later
 * ReToon CE, 2026-12-23. Share visible status polling with the boiler view.
 * Private CE Settings bridge, included by apps.c. The verified foreground
 * app may launch native screens, never read their credentials. */
#include <sys/statvfs.h>

static struct app *settings_app;
static bool from_settings;
static bool status_visible, status_paused;
static uint32_t status_sampled;
static int settings_session, saving_session, save_result;
static enum { CE_NONE, CE_WIFI, CE_PRESETS, CE_WEEK } launch;

bool settings_installed(void)
{
	return settings_app && !settings_app->failed && JS_IsFunction(settings_app->ctx, settings_app->screen_fn);
}

static bool settings_active(void)
{
	return settings_app && screen_app == settings_app && screen_win &&
	       !lv_obj_has_flag(screen_win, LV_OBJ_FLAG_HIDDEN);
}

/* Only a render that requests system data arms another refresh. */
static void settings_status_poll(void)
{
	if (!status_visible) return;
	if (!settings_active() || dash_is_dimmed()) {
		status_paused = true;
		return;
	}
	if (status_paused || now_ms() - status_sampled >= 30000)
		draw_screen();
}

void settings_open(void)
{
	if (settings_installed())
		screen_open(settings_app, NULL);
}

static void settings_launch(void)
{
	int target = launch;
	launch = CE_NONE;
	if (!target || !settings_active()) return;
	if (target == CE_WIFI) wifi_open(false);
	else if (manager && !manager->failed) {
		cJSON *cfg = cJSON_CreateObject();
		if (target == CE_WEEK) cJSON_AddStringToObject(cfg, "start", "week");
		screen_close(NULL);
		screen_open(manager, cfg);
		from_settings = screen_app == manager;
		cJSON_Delete(cfg);
	}
}

static void settings_saved(int status, char *out, void *user)
{
	(void)out;
	(void)user;
	/* A redraw may immediately start the second half of a combined save. */
	int completed = saving_session;
	saving_session = 0;
	if (completed == settings_session) {
		save_result = status == 0 ? 1 : status == 2 ? -2 : -1;
		if (screen_app == settings_app) draw_screen();
	}
}

static void device_fields(JSContext *ctx, JSValue obj, bool sound)
{
	const char *file = sound ? CONFIG_DIR "/sound.conf" : UI_CONF;
	const char *keys[] = {"volume","tap","brightness","night_brightness","dim_level","night_dim_level","theme_mode",
		"dim_after","theme_day_from","theme_night_from"};
	char revision[sizeof(keys) / sizeof(keys[0]) * 96 + 1] = "";

	for (int i = sound ? 0 : 2; i < (sound ? 2 : (int)(sizeof(keys)/sizeof(keys[0]))); i++) {
		char value[96] = "";
		file_value(file, keys[i], value, sizeof(value));
		JS_SetPropertyStr(ctx, obj, keys[i], JS_NewString(ctx, value));
		strcat(revision, value);
		strcat(revision, "|");
	}
	JS_SetPropertyStr(ctx, obj, "revision", JS_NewString(ctx, revision));
	if (!sound) return;
	JSValue files = JS_NewArray(ctx);
	DIR *d = opendir("/mnt/data/toon-os/sounds");
	struct dirent *entry;
	unsigned count = 0;
	while (d && count < 64 && (entry = readdir(d))) {
		const char *name = entry->d_name;
		size_t len = strspn(name, "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-");
		if (len && len < 80 && !strcmp(name + len, ".wav"))
			JS_SetPropertyUint32(ctx, files, count++, JS_NewStringLen(ctx, name, len));
	}
	if (d) closedir(d);
	JS_SetPropertyStr(ctx, obj, "sounds", files);
}

/* Both elements are in KiB. Round only when formatting the display. */
static void device_capacity(JSContext *ctx, JSValue obj, const char *key,
			    uint64_t used, uint64_t total)
{
	if (!total || used > total) return;
	JSValue pair = JS_NewArray(ctx);
	JS_SetPropertyUint32(ctx, pair, 0, JS_NewFloat64(ctx, used));
	JS_SetPropertyUint32(ctx, pair, 1, JS_NewFloat64(ctx, total));
	JS_SetPropertyStr(ctx, obj, key, pair);
}

static void device_status(JSContext *ctx, JSValue obj)
{
	char version[32] = "", line[128];
	FILE *f = fopen("/etc/retoon-version", "r");
	if (f) {
		if (fgets(version, sizeof(version), f)) version[strcspn(version, "\r\n")] = 0;
		fclose(f);
	}
	JS_SetPropertyStr(ctx, obj, "version", JS_NewString(ctx, ce_version));
	snprintf(line, sizeof(line), " (ReToon %s)", version);
	JS_SetPropertyStr(ctx, obj, "suffix", JS_NewString(ctx, line));
	f = fopen("/proc/loadavg", "r");
	if (f) {
		double a,b,c;
		if (fscanf(f,"%lf %lf %lf",&a,&b,&c)==3) {
			snprintf(line,sizeof(line),"%.2f   /   %.2f   /   %.2f",a,b,c);
			JS_SetPropertyStr(ctx,obj,"load",JS_NewString(ctx,line));
		}
		fclose(f);
	}
	f = fopen("/proc/meminfo", "r");
	if (f) {
		unsigned total=0, available=0;
		bool found=false;
		while (fgets(line,sizeof(line),f)) {
			if (sscanf(line,"MemTotal: %u",&total)==1) continue;
			if (sscanf(line,"MemAvailable: %u",&available)==1) found=true;
			if (total && found) break;
		}
		fclose(f);
		if (found && available <= total)
			device_capacity(ctx,obj,"memoryUsed",total-available,total);
	}
	struct statvfs fs;
	if (!statvfs("/mnt/data",&fs) && fs.f_bfree <= fs.f_blocks) {
		uint64_t bytes = fs.f_frsize;
		device_capacity(ctx,obj,"storageUsed",(fs.f_blocks-fs.f_bfree)*bytes/1024,
				fs.f_blocks*bytes/1024);
	}
}

static lv_color_t settings_tile_ink(void)
{
	if (C_SETTINGS_ICON != UI_AUTO_COLOR) return lv_color_hex(C_SETTINGS_ICON);
	lv_color_t button = lv_color_hex(C_CARD_HI);
	return dash_theme_day() ? lv_color_mix(lv_color_hex(C_MUTED), button, 108) : button;
}

static JSValue device_api(JSContext *ctx, JSValueConst self, int argc, JSValueConst *argv)
{
	(void)self;
	if (!settings_active() || app_of(ctx) != settings_app || argc > 10) return JS_NULL;
	if (!argc) {
		JSValue obj = JS_NewObject(ctx);
		char hex[8];
		snprintf(hex, sizeof(hex), "#%06x", (unsigned)lv_color_to_u32(settings_tile_ink()) & 0xffffff);
		JS_SetPropertyStr(ctx,obj,"tileInk",JS_NewString(ctx,hex));
		JS_SetPropertyStr(ctx,obj,"nl",JS_NewBool(ctx,lang_nl));
		JS_SetPropertyStr(ctx,obj,"session",JS_NewInt32(ctx,settings_session));
		JS_SetPropertyStr(ctx,obj,"result",JS_NewInt32(ctx,save_result));
		JS_SetPropertyStr(ctx,obj,"wifi",JS_NewBool(ctx,wifi_connected()));
		return obj;
	}
	JSValue result = JS_FALSE;
	const char *args[10] = {0};
	for (int i=0; i<argc; i++) {
		size_t n;
		if (!JS_IsString(argv[i])) goto done;
		args[i] = JS_ToCStringLen(ctx,&n,argv[i]);
		if (!args[i] || n>512 || strlen(args[i])!=n) goto done;
	}
	const char *op = args[0];
	bool sound = !strcmp(op,"sound"), screen = !strcmp(op,"screen");
	if (argc==1 && (sound || screen || !strcmp(op,"status") || !strcmp(op,"boiler"))) {
		result = JS_NewObject(ctx);
		if (sound || screen) device_fields(ctx,result,sound);
		else {
			status_visible = true;
			status_paused = dash_is_dimmed();
			if (!status_paused) {
				if (!strcmp(op,"status")) device_status(ctx,result);
				status_sampled = now_ms();
			}
		}
	} else if (argc==3 && !strcmp(op,"preview") && strlen(args[2]) <= 3 &&
	           *args[2] && strspn(args[2],"0123456789") == strlen(args[2])) {
		result = JS_NewBool(ctx,tapsound_preview(args[1],atoi(args[2])));
	} else if (argc==1) {
		if (!strcmp(op,"wifi")) launch = CE_WIFI;
		else if (manager && !manager->failed && !strcmp(op,"week")) launch = CE_WEEK;
		else if (manager && !manager->failed && !strcmp(op,"presets")) launch = CE_PRESETS;
		else goto done;
		result = JS_TRUE;
	} else if (!saving_session && ((sound && argc==4) || (screen && argc==10))) {
		char *cmd[13] = {"/bin/sh", SETTINGS_PACKAGE "/save"};
		for (int i=0; i<argc; i++) cmd[i+2]=(char *)args[i];
		if (!job_run(cmd, settings_saved, NULL)) {
			saving_session = settings_session;
			save_result = 0;
			result = JS_TRUE;
		}
	}
done:
	for (int i=0; i<argc; i++) if (args[i]) JS_FreeCString(ctx,args[i]);
	return result;
}
