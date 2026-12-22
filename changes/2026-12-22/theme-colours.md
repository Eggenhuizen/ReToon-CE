# Theme colours in 1.112-rc37

[Issue #35](https://github.com/Eggenhuizen/ReToon-CE/issues/35) follows up on the independent colour settings in #32. The rc36 behaviour remains documented for that version.

## What changed

Screen → Theme now has one table with seven rows and a single Save button. The active navigation icon and selected Classic preset label use the exact accent for the current period. The older foreground overrides are ignored. Settings icons and the shared selection background retain independent automatic and manual choices.

## Checks to repeat

1. Open Theme at desktop and mobile widths. Check that the two columns fit and that the controls have visible keyboard focus.
2. Change the day accent to amber and the night accent to blue. Check that the corresponding icon and preset previews match the selected accent. Choose backgrounds that keep the text legible.
3. Set a custom selection background and leave the other period on Auto. Save, reopen and check the values.
4. Reset the colours. Check that both automatic rows return to Auto and the schedule and dashboard font remain unchanged.
5. On a Toon 2 check the selected preset and active page in each theme. Confirm that dimming and waking preserve the layout.
