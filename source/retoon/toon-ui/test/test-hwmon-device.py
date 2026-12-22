# SPDX-License-Identifier: GPL-2.0-or-later
"""Check Toon 1 sensor identification against a temporary hwmon tree."""
from pathlib import Path
from test_support import function, run

source = (Path(__file__).resolve().parents[2] / 'toon-hub/src/toon-sensord.c').read_text()
run(r"""
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>
""" + function(source, 'read_long') +
    function(source, 'hwmon_temp').replace('/sys/class/hwmon/', '') + r"""
static void check(const char *target, const char *expected)
{
    char dev[64];
    long value = 0;
    if (target)
        assert(!symlink(target, "hwmon0/device"));
    assert(!hwmon_temp(&value, dev, sizeof(dev)));
    assert(value == 20500 && !strcmp(dev, expected));
    if (target)
        assert(!unlink("hwmon0/device"));
}

int main(void)
{
    char tmp[] = "/tmp/hwmon-test-XXXXXX", id[65], path[450];
    assert(mkdtemp(tmp) && !chdir(tmp) && !mkdir("hwmon0", 0700));
    FILE *f = fopen("hwmon0/name", "w");
    assert(f && fputs("adt7410\n", f) >= 0 && !fclose(f));
    f = fopen("hwmon0/temp1_input", "w");
    assert(f && fputs("20500\n", f) >= 0 && !fclose(f));

    check(NULL, "adt7410");
    check("0-0049", "0-0049");
    check("../../devices/0-0049", "0-0049");
    check("devices/", "adt7410");
    memset(id, 'x', sizeof(id));
    id[63] = 0;
    check(id, id);
    id[63] = 'x';
    id[64] = 0;
    check(id, "adt7410");
    memset(path, '/', sizeof(path));
    strcpy(path + 393, "0-0049");
    check(path, "0-0049");
    strcpy(path + 399, "0-0049");
    check(path, "adt7410");
    assert(!unlink("hwmon0/name") && !unlink("hwmon0/temp1_input"));
    assert(!rmdir("hwmon0") && !chdir("/") && !rmdir(tmp));
}
""")
