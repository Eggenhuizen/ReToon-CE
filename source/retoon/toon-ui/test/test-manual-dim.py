# SPDX-License-Identifier: GPL-2.0-or-later
"""Exercise the display poll with a simulated LVGL activity clock."""
from pathlib import Path
from test_support import function, run
src=(Path(__file__).parent/'../src/main.c').read_text()
head=r"""
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <assert.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <sys/stat.h>
#define UI_CONF "/no-test-file"
#define LV_MIN(a,b) ((a)<(b)?(a):(b))
#define LV_CLAMP(lo,v,hi) ((v)<(lo)?(lo):LV_MIN(v,hi))
static int light=78;
static bool day=true;
static bool dash_theme_day(void){return day;}
static bool dimmed, dim_requested, pass, grey;
static uint32_t now=5000, touch=5000;
static uint32_t now_ms(void){return now;}
static uint32_t lv_display_get_inactive_time(void *p){return now-touch;}
static void lv_display_trigger_activity(void *p){touch=now;}
static void backlight_set(int v){light=v;}
static int backlight_get(void){return light;}
static int file_value(const char *file,const char *key,char *buf,size_t n){
  if (!strcmp(key,"brightness")) { strcpy(buf,"78"); return 0; }
  if (!strcmp(key,"night_brightness")) { strcpy(buf,"50"); return 0; }
  if (!strcmp(key,"dim_grey") || !strcmp(key,"dim_touch")) { strcpy(buf,"1"); return 0; }
  return -1;
}
static void set_grey(bool v){grey=v;}
static void dash_dim(bool v){dimmed=v;}
static void dash_touch_pass(bool v){pass=v;}
static void dash_show(int i){}
static int dash_current(void){return 0;}
static bool temperature_editing(void){return false;}
static const char *ent_str(void *e,const char *k){return NULL;}
static void *ent_get(const char *id){return NULL;}
"""
test=r"""
int main(void){
  dim_poll();
  assert(light==78 && !dimmed);
  dim_now(); dim_poll();
  assert(dimmed && light==10 && grey && pass);
  for(int i=0;i<1000;i++) {now+=8;dim_poll();assert(dimmed && light==10);}
  touch=++now;dim_poll();
  assert(!dimmed && light==78 && !grey);
  day=false;now+=300;dim_poll();assert(light==50 && !dimmed);
  dim_now();dim_poll();assert(light==10 && dimmed);
  day=true;now+=300;dim_poll();assert(light==10 && dimmed);
  touch=++now;dim_poll();assert(light==78 && !dimmed);
  now+=300;dim_poll();light=0;now+=300;dim_poll();assert(dimmed);
  day=false;now+=300;dim_poll();assert(light==0 && dimmed);
  touch=++now;dim_poll();assert(light==50 && !dimmed);
  light=5;touch=++now;dim_now();dim_poll();
  assert(dimmed && light==5);
  now+=260;dim_poll();light=55;now+=260;dim_poll();
  assert(!dimmed && light==55);
  puts("PASS manual dim, no timer, wake, low brightness and external raise");
}
"""
run(head+function(src,'dim_now')+function(src,'dim_poll')+test)
