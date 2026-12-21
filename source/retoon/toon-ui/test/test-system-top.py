# SPDX-License-Identifier: GPL-2.0-or-later
"""Test the two on-demand rankings on synthetic data only."""
import json
from pathlib import Path
import subprocess
import tempfile

api = (Path(__file__).resolve().parents[1] / 'api.sh').read_text()
routes = api[api.index('"GET /system-top/memory"'):api.index('"GET /system-summary"')]
assert 'cmdline' not in routes
harness = api[api.index('reply()'):api.index('# esc and val')] + '''
du() { cat disk; }
case "$REQUEST_METHOD $PATH_INFO" in
''' + routes.replace('/proc/', './').replace('/run/toon/', './') + '*) exit 7;; esac\n'
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    for i in range(13):
        (root / str(i)).mkdir()
        (root / str(i) / 'status').write_text(f'Name:\t<app>"\nVmRSS:\t{i} kB\n')
    (root / 'disk').write_text('99\t/mnt/data\n88\t/mnt/data/toon-os\n8\t/mnt/data/toon-os/apps\n'
                               '4\t/mnt/data/file\n2\t/mnt/data/file/leaf\n')
    def run(kind, method='GET'):
        return subprocess.run(['sh', '-c', 'REQUEST_METHOD='+method+'; PATH_INFO=/system-top/'+kind+'\n'+harness],
                              cwd=tmp, capture_output=True, text=True)
    for kind in ['memory', 'storage']:
        response = run(kind)
        assert response.returncode == 0, response.stderr
        assert 'Cache-Control: no-store' in response.stdout
        rows = json.loads(response.stdout.split('\n\n')[1])
        if kind == 'storage':
            assert rows == [[8, 'toon-os/apps'], [4, 'file']], rows
        else:
            assert [v for v, _ in rows] == list(range(12, 2, -1))
            assert rows[0][1] == '_app__ (12)'
        assert run(kind, 'POST').returncode == 7
    assert run('storage/extra').returncode == 7
