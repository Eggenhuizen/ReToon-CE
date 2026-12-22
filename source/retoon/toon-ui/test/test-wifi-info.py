# SPDX-License-Identifier: GPL-2.0-or-later
"""Verify the WiFi list footer layout and its Info action without a network."""
from pathlib import Path
from test_support import function, run

source = (Path(__file__).resolve().parents[1] / 'src/wifi.c').read_text()
for file, button in [('wifi.c','close_btn'),('main.c','b'),('apps.c','b')]:
    code = (Path(__file__).resolve().parents[1] / 'src' / file).read_text()
    assert f'lv_obj_set_size({button}, S(140), S(48));' in code
    assert f'lv_obj_align({button}, LV_ALIGN_TOP_RIGHT, -S(16), S(8));' in code
assert 'button(win, tr("Close"), on_close, NULL)' in source
listing = function(source, 'show_list')
footer = listing[listing.index('b = button(body, tr(scanning'):]
run('''
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <string.h>
typedef void lv_event_t;
static int opened;
static void info_open(void) { opened++; }
''' + function(source, 'on_info') + '''
#define tr(x) (x)
#define S(x) ((x)*width/1024)
#define LV_ALIGN_BOTTOM_LEFT 0
#define LV_ALIGN_BOTTOM_RIGHT 1
#define on_rescan NULL
#define on_close NULL
static int width, edge, count;
static void *button(void *body, const char *label, void (*cb)(lv_event_t *), void *data) {
    if (count++ == 1) { assert(!strcmp(label, "Info")); cb(NULL); }
    return NULL;
}
static int w;
static void lv_obj_set_size(void *b, int x, int y) { w=x; assert(y >= 40); }
static void lv_obj_align(void *b, int right, int x, int y) {
    int left = right ? width+x-w : x;
    assert(left > edge && left+w < width);
    edge=left+w;
}
static void draw(bool scanning) {
    void *body=NULL,*b;
''' + footer + '''
int main(void) {
    for(width=800; width<=1024; width+=224) {
        for(int i=0;i<2;i++) {
            edge=count=opened=0;
            draw(i);
            assert(count==2 && opened==1);
        }
    }
}
''')
