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
static int ha_ready(void) { return 1; }
static struct entity *ent_find(const char *id) { return &sun; }
static enum { THEME_NIGHT, THEME_DAY, THEME_AUTO } theme_mode;
static int theme_day_from, theme_night_from;
static bool brightness_day, theme_day_now, theme_dim_night, is_dimmed;
static unsigned theme_palettes[2][1] = {{1},{2}}, ui_colors[1];
""" + function(source,'theme_apply') + function(source,'dash_theme_day') +
    function(source,'dash_brightness_day') + """
int main(void) {
    for (int mode=0;mode<=THEME_AUTO;mode++)
    for (int light=0;light<2;light++)
    for (int enabled=0;enabled<2;enabled++)
    for (int dim=0;dim<2;dim++) {
        theme_mode=mode;
        sun.state=light ? "above_horizon" : "below_horizon";
        theme_dim_night=enabled;
        is_dimmed=dim;
        bool day=mode==THEME_DAY || (mode==THEME_AUTO && light);
        bool palette=day && !(dim && enabled);
        theme_apply();
        assert(dash_brightness_day()==day);
        assert(dash_theme_day()==palette);
        assert(ui_colors[0]==theme_palettes[palette][0]);
        assert(!theme_apply());
    }
}
""")
