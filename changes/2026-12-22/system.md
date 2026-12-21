# Group Connections under System and show resource rankings

Open **System → Connections** for Wi-Fi, MQTT and Home Assistant. Existing dashboard links and the return from Home Assistant login lead to this tab.

In **System → Overview**, select the info button beside Memory or Data storage. The memory list ranks up to ten processes by resident memory. Shared pages may count for multiple processes. The storage list ranks files and folders by allocated space on the data partition and expands the application folder by one level to avoid counting its total twice. Each list loads on demand.

## Verification

Check both lists with the keyboard and on a small screen. Close with Escape and check focus returns. Confirm the results are descending, no rankings load before opening, and existing shortcuts open the correct tab.

## History

See [issue #3](https://github.com/Eggenhuizen/ReToon-CE/issues/3) and [0dcecd7](https://github.com/Eggenhuizen/ReToon-CE/commit/0dcecd7).
