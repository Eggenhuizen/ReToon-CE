# SPDX-License-Identifier: GPL-2.0-or-later
"""Check offline assets, settings compatibility and lazy clock fonts."""
import re
import subprocess
import tempfile
from pathlib import Path
from test_support import function, run

root = Path(__file__).resolve().parents[1]
html = (root / 'web/index.html').read_text()
options = html.split('<select name="dashboard_font"', 1)[1].split('</select>', 1)[0]
names = re.findall(r'<option value="([a-z0-9]+)">', options)
assert len(set(names)) == 10 and names[0] == 'inter'
for name in names[1:]:
    for weight in ('Regular', 'Heading'):
        path = root / 'fonts' / f'{name}-{weight}.ttf'
        assert path.read_bytes()[:4] == bytes([0, 1, 0, 0])
    assert 'OPEN FONT LICENSE' in (root / 'fonts' / f'{name}-LICENSE.txt').read_text().upper()

api = (root / 'api.sh').read_text()
handler = api.split('"POST /settings/ui")', 1)[1].split('\n\t;;', 1)[0]
# CE 2026-12-24: the replacement process must be able to take a fresh
# lock while the restart command runs, even before the CGI returns.
handler = handler.replace('/etc/init.d/S50toon-ui restart >/dev/null 2>&1 &',
                          'flock -n ./ce-settings.lock echo restart')
handler = handler.replace('/run/toon/', './')
assert '/etc/' not in handler
script = """
DIR=$PWD
rw() { :; }
ro() { :; }
atomic_save() { cp "$1" "$2"; }
body() { cat; }
val() { sed -n "s/^$2=//p" "$1"; }
fail() { exit 1; }
ok() { :; }
""" + api[api.index('save_conf()'):api.index('if [ "$REQUEST_METHOD" = POST ]')] + handler
with tempfile.TemporaryDirectory() as tmp:
    config = Path(tmp) / 'ui.conf'
    config.touch()

    def save(text):
        return subprocess.run(['sh', '-c', script], cwd=tmp, text=True,
                              input=text+'\n', capture_output=True)

    for name in names:
        result = save('dashboard_font='+name)
        assert result.returncode == 0 and result.stdout.count('restart') == (name != 'inter')
        assert save('brightness=80').stdout == ''
        assert 'dashboard_font='+name+'\n' in config.read_text()
        assert save('dashboard_font='+name).stdout == ''
    before = config.read_bytes()
    assert save('dashboard_font=../unknown').returncode != 0 and config.read_bytes() == before

src = (root / 'src/main.c').read_text()
head = r"""
#include <assert.h>
#include <stdbool.h>
#include <string.h>
#include <stdio.h>
#include <unistd.h>
#define S(x) (x)
#define FONT_DIR "."
#define UI_CONF ""
typedef struct { const void *fallback; char file[64]; } lv_font_t;
static lv_font_t fonts[32], *f_small, *f_body, *f_head, *f_mid;
static int count;
static char dashboard_regular[48], dashboard_medium[48];
static const char *selected = "nunito";
static int file_value(const char *p, const char *k, char *out, size_t n) {
    snprintf(out,n,"%s",selected);
    return 0;
}
static lv_font_t *font(const char *name,int size,int cache) {
    lv_font_t *f=&fonts[count++];
    strcpy(f->file,name);
    return f;
}
#define access(path, mode) (strstr(path,"nunito") ? 0 : -1)
"""
run(head + function(src, 'dashboard_fonts') + function(src, 'airco_name_font') + function(src, 'clock_date_font') + r"""
int main(void) {
    dashboard_fonts(true);
    assert(!strcmp(dashboard_regular,"Inter-Regular.ttf"));
    selected="roboto";
    dashboard_fonts(false);
    assert(!strcmp(f_body->file,"Inter-Regular.ttf"));
    selected="nunito";
    dashboard_fonts(false);
    assert(!strcmp(f_body->file,"nunito-Regular.ttf") && !strcmp(f_head->file,"nunito-Heading.ttf"));
    assert(count==12);
    assert(!strcmp(dashboard_regular,"nunito-Regular.ttf"));
    assert(!strcmp(dashboard_medium,"nunito-Heading.ttf"));
    assert(!strcmp(clock_date_font(false)->file,"nunito-Heading.ttf") && count==13);
    assert(!strcmp(clock_date_font(true)->file,"nunito-Regular.ttf") && count==14);
    assert(!strcmp(airco_name_font()->file,"nunito-Regular.ttf") && count==15);
    assert(clock_date_font(false)!=clock_date_font(true) && airco_name_font()!=f_head && count==15);
}
""")
apps=(root/'src/apps.c').read_text()
assert 'clock-studio' not in apps and 'font_of(fname)' in apps
assert 'font(dashboard_regular, size, 12)' in src
assert 'font(dashboard_regular, size, 24)' in src
