<div align="center">

# Telegram Group & Channel Scraper and Adder


![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Dummy%20Starter-orange)
![Output](https://img.shields.io/badge/Output-JSON-brightgreen)

[Product Page](https://bhansalisoft.com/product/telegram-group-and-channel-adder-software?ref=git_bass)

</div>

## Overview

This repository provides a basic Python project structure based on the
BhansaliSoft Telegram Scraper, Group & Channel Adder Software product description.

The product is described as a Windows desktop application with Telegram group
and channel discovery, available member-information extraction, Excel export,
multiple Telegram account configuration, and supported member-management
workflows.

The supplied product description does not include a public REST API, API
endpoint, request schema, authentication specification, or programmatic response
format. Therefore, `telegram_group_channel_tool.py` is intentionally a **dummy
starter**. It accepts sample parameters and writes a JSON summary only.

It does not connect to Telegram, authenticate accounts, scrape groups or
members, rotate accounts, add members, or send messages.

## Features

- Accept operation, group/channel reference, account label, limit, and delay parameters.
- Write a formatted UTF-8 JSON placeholder file.
- Create the output directory automatically.
- Support command-line execution.
- Use only the Python standard library.
- Provide a project scaffold for future authorized integration.

## Product capabilities described by BhansaliSoft

The product page describes these Windows desktop features:

- Telegram group scraping and group export to Excel.
- Telegram channel-related data extraction workflows.
- Available member-information extraction from accessible Telegram chat history.
- Member export to Excel.
- Multiple Telegram account configuration.
- Account rotation for supported workflows.
- Supported group and channel member-management functionality.
- Telegram API ID and API Hash based account authentication.

Availability and permitted operations depend on Telegram access, privacy settings,
account status, permissions, group/channel configuration, API behaviour, and
Telegram's current restrictions.

## Requirements

- Python 3.9 or later
- No third-party packages required for this dummy starter
- The commercial desktop product separately lists Windows, .NET, Microsoft Excel,
  a Telegram account, Telegram API ID/API Hash, and internet access as requirements

## Installation

Clone or download the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd bhansalisoft-telegram-group-channel-adder
```

Create a virtual environment (optional):

**Windows**
```bat
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install requirements:

```bash
pip install -r requirements.txt
```

No third-party dependency is currently needed.

## Usage

### Command-line usage

Run the placeholder with default settings:

```bash
python telegram_group_channel_tool.py
```

Set a group reference and operation:

```bash
python telegram_group_channel_tool.py \
  --operation groups \
  --chat "https://t.me/example_group" \
  --account-label "account_1" \
  --limit 100 \
  --delay 2 \
  --output "output/groups.json"
```

Create a placeholder for a member operation:

```bash
python telegram_group_channel_tool.py \
  --operation members \
  --chat "example_group" \
  --account-label "account_1" \
  --limit 50 \
  --output "output/members.json"
```

The parameters are recorded in JSON only. No Telegram operation is executed.

### Command-line parameters

| Parameter | Required | Default | Description |
|---|---:|---|---|
| `--operation` | No | `groups` | Placeholder operation: `groups`, `members`, `channels`, or `add-members` |
| `--chat` | No | Empty | Group/channel reference recorded in output |
| `--account-label` | No | Empty | Local label only; no account login |
| `--limit` | No | `0` | Numeric value recorded in output |
| `--delay` | No | `1.0` | Numeric value recorded in output |
| `--output-format` | No | `json` | Placeholder format label: `json` or `excel` |
| `--output` | No | `output/result.json` | JSON output path |

## Telegram API configuration

The product description says the desktop application accepts Telegram API ID,
API Hash, and an account phone number, then performs Telegram's verification
flow. It links to Telegram's official guide:

[Telegram – Obtaining an API ID and API Hash](https://core.telegram.org/api/obtaining_api_id)

This dummy Python project does not collect credentials, request login codes,
store Telegram sessions, or authenticate with Telegram. Never put API hashes,
login codes, session files, or account passwords into source control.

## JSON output

The script writes a placeholder JSON object similar to:

```json
{
  "success": false,
  "mode": "dummy",
  "message": "Placeholder only. No Telegram connection, scraping, account rotation, or member-management operation was performed.",
  "parameters": {
    "operation": "groups",
    "chat": "https://t.me/example_group",
    "account_label": "account_1",
    "limit": 100,
    "delay": 2.0,
    "output_format": "json"
  },
  "created_at": "UTC_TIMESTAMP",
  "total_records": 0,
  "data": []
}
```

`created_at` is populated at runtime. The `data` array is empty because no
Telegram data is retrieved by this placeholder.

## Return value

The command-line script saves the JSON object to the requested output path.
The result contains:

- `success`: `false` for this dummy implementation.
- `mode`: `dummy`.
- `message`: States that no Telegram operation was performed.
- `parameters`: Values supplied to the script.
- `created_at`: UTC timestamp.
- `total_records`: Always `0` in this starter.
- `data`: Empty array.

## How it works

1. Parse command-line parameters.
2. Validate that limit and delay are not negative.
3. Build a placeholder result object.
4. Create the output directory if needed.
5. Save the result as formatted JSON.

## Troubleshooting

**Python command not found**

Install Python 3.9 or later and add it to the system PATH.

**Negative limit or delay**

Use zero or a positive value for `--limit` and `--delay`.

**JSON file not found**

Check the `--output` path. The script creates its parent directory automatically.

## Developer integration note

The supplied product description documents a commercial desktop application,
not a public Python API. It does not specify API endpoints, authentication
headers, request parameters, or a machine-readable response schema.

Obtain official developer documentation and authorization from BhansaliSoft
before implementing a real integration. Do not assume the desktop application's
internal Telegram workflows are available through a public API.

## Responsible use

Use Telegram data and account-management functionality only where authorized.
Respect Telegram's privacy settings, API requirements, terms, and rate limits.
Do not use member extraction or member-management workflows for unsolicited
spam, harassment, or evasion of platform safeguards. Handle personal data
securely and in accordance with applicable privacy laws.

## Product

[BhansaliSoft – Telegram Group and Channel Adder Software](https://bhansalisoft.com/product/telegram-group-and-channel-adder-software?ref=git_bass)

## Support

For product licensing and support, refer to the product page and BhansaliSoft's
official support channels.

## License

This repository contains a dummy project scaffold. The commercial desktop
software and its distribution rights remain subject to the license supplied
by BhansaliSoft.
