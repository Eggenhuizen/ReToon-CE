# SPDX-License-Identifier: GPL-2.0-or-later
"""Exercise the read-only CE web routes and hostname guard without device writes."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
html = (root / 'web/index.html').read_text()
api = (root / 'api.sh').read_text()
reply = api[api.index('reply()'):api.index('# esc and val')]
summary = api[api.index('"GET /system-summary")'):api.index('"GET /apps")')]
guard = api[api.index('"POST /settings/hostname")'):].split('rw ||', 1)[0]
assert 'readonly' in html.split('name="hostname"')[0].split('<input')[-1]
for page in ('overview', 'settings', 'security', 'maintenance'):
    assert html.count('id="sys-' + page + '"') == 1
    assert html.count('aria-controls="sys-' + page + '"') == 1

with tempfile.TemporaryDirectory() as test:
    p = Path(test)
    (p / 'loadavg').write_text('0.20 0.30 1.05 2/101 45\n')
    (p / 'meminfo').write_text('MemTotal: 500000 kB\nMemAvailable: 340000 kB\n')
    summary = summary.replace('/proc/', './').replace('/usr/share/toon/fonts', str(root / 'fonts'))
    harness = reply + """
df() { echo '/dev/test 1200000 75000 1100000 8% /mnt/data'; }
hostname() { echo current; }
body() { cat; }
val() { echo test; }
CONTENT_LENGTH=100
PATH_INFO=$1
case "$2 $1" in
""" + summary + guard + 'echo confirmed;; esac'

    def call(path, data=None):
        return subprocess.check_output(['sh', '-c', harness, 'test', path, 'POST' if data else 'GET'],
                                       cwd=test, input=data)

    headers, value = call('/system-summary').split(b'\r\n\r\n')
    assert b'no-store' in headers
    assert json.loads(value) == dict(load=[.2, .3, 1.05], memory=[340000, 500000], storage=[1100000, 1200000], storageUsed=75000)
    options = html.split('<select name="dashboard_font"', 1)[1].split('</select>', 1)[0]
    for name in re.findall(r'<option value="([a-z0-9]+)">', options):
        family = 'Inter' if name == 'inter' else name
        for weight, kind in [(400, 'Regular'), (600, 'SemiBold' if name == 'inter' else 'Heading')]:
            header, data = call(f'/font-preview/{name}/{weight}').split(b'\r\n\r\n', 1)
            assert b'font/ttf' in header and b'private' in header
            assert data == (root / 'fonts' / f'{family}-{kind}.ttf').read_bytes()
    for path in ('other/400', 'inter/500', 'nunito/400/extra'):
        assert b'404 Not Found' in call('/font-preview/' + path)
    for data in (b'hostname=demo', b'hostname=demo\nconfirm_hostname=other'):
        assert b'400 Bad Request' in call('/settings/hostname', data)
    assert b'200 OK' in call('/settings/hostname', b'hostname=current\nconfirm_hostname=current')
    assert call('/settings/hostname', b'hostname=demo\nconfirm_hostname=demo') == b'confirmed\n'
