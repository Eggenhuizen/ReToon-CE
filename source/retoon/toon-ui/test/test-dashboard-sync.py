# SPDX-License-Identifier: GPL-2.0-or-later
"""Exercise the actual dashboard CGI with disposable storage and no mounts."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

if '--no-run' in sys.argv:
    sys.exit(0)

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root/'config').mkdir()
    default = b'{"views":[]}'
    (root/'default').write_bytes(default)
    script = (Path(__file__).resolve().parents[1]/'api.sh').read_text()
    script = script.replace('/mnt/data/toon-os', tmp).replace('/run/toon/', tmp+'/')
    script = script.replace('/usr/share/toon/default-dashboard.json', tmp+'/default')
    script = script.replace('/usr/share/toon/web/cgi-bin/api --check-json dashboard', 'test -s')
    start = 'case "$REQUEST_METHOD $PATH_INFO" in'
    script = script.replace(start, 'rw(){ :; }\nro(){ :; }\n'+start)

    def request(status, data=None, tag='', path='/dashboard', kind='application/x-toon'):
        env = dict(os.environ, REQUEST_METHOD='GET' if data is None else 'POST',
                   CONTENT_TYPE=kind, CONTENT_LENGTH=str(len(data or b'')), PATH_INFO=path,
                   HTTP_IF_MATCH=tag if data is not None else '',
                   HTTP_IF_NONE_MATCH=tag if data is None else '')
        raw = subprocess.run(['busybox','sh','-c',script], env=env, input=data or b'',
                             capture_output=True, check=True).stdout
        head, body = raw.split(b'\r\n\r\n',1)
        assert f'Status: {status} '.encode() in head and b'Cache-Control: no-store' in head, head
        if status in (200, 304):
            digest = '"' + hashlib.sha256(default if data == b'' else data or body or default).hexdigest() + '"'
            assert ('ETag: '+(tag if status == 304 else digest)).encode() in head
            if data is None and status == 200:
                return digest, body
            if status == 304:
                assert not body

    first, body = request(200)
    assert body == default
    request(304, tag=first)
    new = b'{"views":[{"title":"Room"}]}'
    request(403, new, first, kind='text/plain')
    request(200, new, first)
    current, body = request(200, tag=first)
    assert body == new
    request(304, tag=current)
    request(412, default, first)
    request(412, b'', first, '/dashboard/reset')
    assert request(200) == (current, new)
    request(200, b'', current, '/dashboard/reset')
    assert request(200) == (first, default)
    print('PASS dashboard conditional read, stale save, reset and content type')
