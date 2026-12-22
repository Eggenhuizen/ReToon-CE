# SPDX-License-Identifier: GPL-2.0-or-later
"""Run the production observer against a fake clock, bus and HA."""
from pathlib import Path
from test_support import run

src = (Path(__file__).parent / "../src/boiler_alert.c").read_text()
run(r"""
#include <assert.h>
#include <unistd.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <cjson/cJSON.h>
#define CONFIG_DIR ""
#define STATE ""
#define fopen(a,b) NULL
#define unlink(a) ((void)0)
static bool lang_nl=true, online=true, ack=true;
static unsigned clock_ms, calls;
static const char *service="mobile_app_demo", *external="0", *present="1";
static uint32_t now_ms(void) { return clock_ms; }
static bool ha_ready(void) { return online; }
static int file_value(const char *file,const char *key,char *buf,size_t n) {
    snprintf(buf,n,"%s",!strcmp(key,"external")?external:!strcmp(key,"ot")?present:service);
    return 0;
}
static void ha_request(cJSON *o, void (*cb)(cJSON *,void *),void *arg) {
    assert(!strcmp(cJSON_GetObjectItem(o,"service")->valuestring,"mobile_app_demo"));
    assert(!strcmp(cJSON_GetObjectItem(o,"domain")->valuestring,"notify"));
    calls++;
    cb(ack?o:NULL,arg);
    cJSON_Delete(o);
}
""" + src.replace('#include "ui.h"', '') + r"""
int main(void) {
    assert(!mobile_service("mobile_app_") && !mobile_service("mobile_app_x;off"));
    external="1"; boiler_observe(false,false,-1,-1); external="0";
    assert(!*boiler_alert() && !calls);
    boiler_observe(true,true,8,-1);
    boiler_observe(true,true,1,42);
    assert(strstr(boiler_alert(),"42") && calls==1);
    boiler_observe(true,true,-1,-1);
    boiler_observe(false,false,-1,-1);
    boiler_observe(true,true,1,42);
    assert(calls==1);
    boiler_observe(true,true,0,-1);
    assert(!*boiler_alert());
    present="0"; boiler_observe(true,true,1,42);
    clock_ms=15000; boiler_observe(false,false,-1,-1);
    assert(strstr(boiler_alert(),"Geen"));
    clock_ms=299999; boiler_observe(false,false,-1,-1); assert(calls==1);
    clock_ms++; boiler_observe(false,false,-1,-1); assert(calls==2);
    clock_ms+=600000; boiler_observe(false,false,-1,-1); assert(calls==2);
    present="1"; boiler_observe(true,true,0,-1);
    online=false; boiler_observe(true,true,1,-1); assert(calls==2);
    online=true; ack=false; boiler_observe(true,true,1,-1); assert(calls==3);
    ack=true; clock_ms+=59999; boiler_observe(true,true,1,-1); assert(calls==3);
    clock_ms++; boiler_observe(true,true,1,-1); assert(calls==4);
    boiler_observe(true,false,-1,-1); service=""; boiler_observe(true,true,1,-1);
    assert(calls==4 && *boiler_alert());
}
""", ['-lcjson'])
