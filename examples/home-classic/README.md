# Home with a clock and Classic thermostat

This optional Toon 2 example uses the local thermostat. No Home Assistant or MQTT connection is required. The digital clock and date take seven columns on the left. The Classic thermostat takes five on the right, with temperature controls, the program switch and preset buttons. The full-width layout leaves no free top-right cell for the manual dim shortcut.

## Try it without replacing your pages

1. Back up your dashboard and note your navigation settings. In the web admin, open **Screen → Pages** and create a grid page. Use [dashboard.json](dashboard.json) as a layout reference.
2. Add a digital clock at column 1, row 1, seven columns wide and seven rows high. Add the built-in thermostat at column 8, row 1, five columns wide and seven rows high. Choose **Classic** and preset buttons. The JSON uses zero-based coordinates.
3. Preview the page before making it the first page. Existing pages retain their own icons. The thermostat controls change real heating settings.
4. Install **CE Settings** under **Apps → Available**. In **Screen → Other**, enable icons only and the settings or information icon. Under **Secondary navigation**, hide the clock, Home Assistant and MQTT indicators. These choices affect all pages. Without CE Settings the shortcut opens information and WiFi stays visible. Temperature Manager with permission is needed for schedule editing.

## Configuration files

[dashboard.json](dashboard.json) describes a complete single-page dashboard. Replacing an existing dashboard with it removes other pages. [ui.conf.example](ui.conf.example) lists only the navigation keys. Merge these keys into your existing settings or use the web admin. Never replace the complete ui.conf with this fragment.

To undo the example, restore the navigation settings and remove the added page after restoring your previous Home page. For a file replacement, restore your backup.
