# SPDX-License-Identifier: GPL-2.0-or-later
"""Night colours while dimmed must not change the scheduled backlight."""
from pathlib import Path
from test_support import function, run

source = (Path(__file__).parent / '../src/dash.c').read_text()
run("""
#include <stdbool.h>
#include <assert.h>
#include <time.h>
#include <string.h>
struct entity { const char *state; };
static struct entity sun;
static int clock_min, ha_calls;
static int ha_ready(void) { ha_calls++; return 1; }
static struct tm *clock_local(const time_t *now, struct tm *tm) {
    *tm=(struct tm){.tm_year=126,.tm_hour=clock_min/60,.tm_min=clock_min%60};
    return tm;
}
#define localtime_r clock_local
static struct entity *ent_find(const char *id) { return &sun; }
static enum { THEME_NIGHT, THEME_DAY, THEME_AUTO, THEME_TIME } theme_mode;
static int theme_day_from, theme_night_from;
static bool brightness_day, theme_day_now, theme_dim_night, is_dimmed;
static unsigned theme_palettes[2][1] = {{1},{2}}, ui_colors[1];
""" + function(source,'theme_apply') + function(source,'dash_theme_day') +
    function(source,'dash_brightness_day') + """
int main(void) {
    for (int reverse=0;reverse<2;reverse++)
    for (int i=0;i<6;i++) {
    clock_min=(int[]){0,419,420,1199,1200,1439}[i];
    theme_day_from=reverse?1200:420;
    theme_night_from=reverse?420:1200;
    bool scheduled=(clock_min>=420 && clock_min<1200)!=reverse;
    for (int mode=0;mode<=THEME_TIME;mode++)
    for (int light=0;light<3;light++)
    for (int enabled=0;enabled<2;enabled++)
    for (int dim=0;dim<2;dim++) {
        theme_mode=mode;
        ha_calls=0;
        sun.state=light==2 ? "unavailable" : light ? "above_horizon" : "below_horizon";
        theme_dim_night=enabled;
        is_dimmed=dim;
        bool day=mode==THEME_DAY || (mode==THEME_AUTO && (light==2 ? scheduled : light)) ||
                 (mode==THEME_TIME && scheduled);
        bool palette=day && !(dim && enabled);
        theme_apply();
        assert(dash_brightness_day()==day);
        assert(dash_theme_day()==palette);
        assert(ui_colors[0]==theme_palettes[palette][0]);
        assert(!theme_apply());
        if(mode!=THEME_AUTO) assert(!ha_calls);
    }
    }
}
""")
