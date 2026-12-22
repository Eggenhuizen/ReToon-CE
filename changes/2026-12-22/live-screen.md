# Enlarge the live Toon display in the Pages editor

The live screen can be too small to read or operate alongside the dashboard editor. Give it more room on wide displays and let users enlarge the same interactive canvas without leaving Pages.

## Acceptance checks

- Open Screen → Pages on a desktop, tablet and phone. Confirm that Enlarge keeps the original aspect ratio.
- Check coordinate mapping in both views, including after scrolling in landscape orientation.
- Close with Escape or Close. Focus returns to Enlarge and page edits remain in place.
- Avoid additional screen polling on other settings pages and hidden tabs.

## Verification on ReToon CE 1.112-rc36

The 31 build tests passed. Browser checks at six sizes from 320 to 1440 pixels verified the scaled tap coordinates, focus return, Escape, Close and pausing requests on another Screen tab. The browser used a simulated endpoint. On the physical Toon 2, the UI endpoint opened CE Settings and the dashboard was restored.

Implementation in 8cf73dd. Tracked in #31.
