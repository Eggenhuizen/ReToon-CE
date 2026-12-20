# SPDX-License-Identifier: GPL-2.0-or-later
"""Keep the extra control row for devices that support it."""
from pathlib import Path
from test_support import function, run

source = (Path(__file__).parent / '../src/dash.c').read_text()
run('''
#include <assert.h>
#include <stdbool.h>
#include <string.h>
''' + function(source, 'known_feature') + '''
int main(void)
{
    const char *preset = "climate-preset-modes";
    assert(!known_feature(preset, "sensor.room"));
    assert(known_feature(preset, "climate.room"));
    assert(known_feature(preset, "fan.room"));
    assert(known_feature("light-brightness", "toon.display"));
    assert(!known_feature(NULL, "sensor.room"));
    assert(!known_feature("unknown", NULL));
}
''')
