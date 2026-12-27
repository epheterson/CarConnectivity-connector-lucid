# CarConnectivity Connector for Lucid — config options

```json
{
    "carConnectivity": {
        "connectors": [
            {
                "type": "lucid",
                "disabled": false,
                "config": {
                    "log_level": "error",
                    "api_log_level": "error",
                    "interval": 60,
                    "refresh_token_file": "~/.config/lucid-token.json",
                    "hide_vins": [],
                    "commands": false
                }
            }
        ]
    }
}
```

| option | default | meaning |
|---|---|---|
| `refresh_token_file` | required | Path to a JSON file `{"refresh_token": "…"}`. Never the token itself. |
| `region` | `us` | Which of Lucid's servers the account is on: `us`, `eu` (Europe), `me` (Middle East) or `sa` (Saudi Arabia). The refresh token must be minted on the same one: `LucidAPI(region=Region.EU)`. |
| `interval` | 60 | Seconds between polls of a car that is awake and parked or charging. Minimum 60. One gRPC call per poll returns every vehicle. |
| `log_level` / `api_log_level` | error | Standard CarConnectivity log levels. |
| `hide_vins` | `[]` | VINs to ignore. |
| `driving_interval` | `interval` | Seconds between polls while a car is driving. Minimum 15, at most `interval`. |
| `sleep_interval` | `interval` | Seconds between polls while every car is asleep. At least `interval`, at most 900; the default changes nothing. A wake shows on the first read after it, so a drive that starts from sleep is noticed up to this late, its start and first stretch missed. 240 cuts a day's requests by more than half. |
| `commands` | `false` | `true` (the JSON boolean, nothing else) gives each vehicle commands: charging, charge limit, AC current limit, climatization, defrost, locks, trunk, frunk, windows, lights and horn, headlights, wake, Sentry and the alarm, seat and steering wheel heat, Max A/C, creature comfort, battery preconditioning. Off, the connector is read-only and exposes no command. See the README's Commands section. |
