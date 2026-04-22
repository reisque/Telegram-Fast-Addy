# Telegram Wallet Userbot

A simple Telethon-based Telegram userbot that listens for `.eth`, `.btc`, and `.ltc` commands sent from your own account, deletes the trigger message, and posts the corresponding wallet address in the same chat.

## Features

- Supports `.eth`, `.btc`, and `.ltc`
- Deletes the trigger message before sending the wallet address
- Uses your Telegram account session via Telethon
- Minimal single-file setup

## Requirements

- Python 3.10+
- A Telegram API ID and API hash from your Telegram developer account

## Installation

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell**
```bash
.venv\Scripts\Activate.ps1
```

**Windows CMD**
```bash
.venv\Scripts\activate.bat
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Configuration

Open `telegram_wallet_userbot.py` and replace the placeholders:

- `YOUR_TELEGRAM_API_ID_HERE`
- `YOUR_TELEGRAM_API_HASH_HERE`
- `YOUR_SESSION_NAME_HERE`
- `YOUR_ETH_ADDRESS_HERE`
- `YOUR_BTC_ADDRESS_HERE`
- `YOUR_LTC_ADDRESS_HERE`

## Run

```bash
python telegram_wallet_userbot.py
```

On the first run, Telethon will prompt you for:

- your phone number
- the login code sent by Telegram
- your 2FA password, if enabled

## Usage

After the script is running, send one of these commands from your own Telegram account:

- `.eth`
- `.btc`
- `.ltc`

The script will:

1. detect the outgoing command
2. delete the original message
3. send the configured wallet address in the same chat

## Files to keep private

Never commit or publish these if they are generated locally:

- `*.session`
- `*.session-journal`
- real wallet addresses tied to your identity
- real Telegram API credentials

## Project structure

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── .gitignore
├── LICENSE
├── pyproject.toml
├── README.md
├── requirements.txt
└── telegram_wallet_userbot.py
```

## License

MIT
