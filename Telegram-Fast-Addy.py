#!/usr/bin/env python3
"""Telegram userbot that replies to trigger commands with wallet addresses.

On the first run, Telethon will ask for your phone number and login code
to create the local session file.
"""

from telethon import TelegramClient, events, errors

TG_API_ID: int = "YOUR_TELEGRAM_API_ID_HERE" # WITHOUT ""
TG_API_HASH: str = "YOUR_TELEGRAM_API_HASH_HERE"
SESSION_NAME: str = "YOUR_SESSION_NAME_HERE"

ETH_ADDRESS: str = "YOUR_ETH_ADDRESS_HERE"
BTC_ADDRESS: str = "YOUR_BTC_ADDRESS_HERE"
LTC_ADDRESS: str = "YOUR_LTC_ADDRESS_HERE"

ADDRESS_MAP: dict[str, str] = {
    "eth": ETH_ADDRESS,
    "btc": BTC_ADDRESS,
    "ltc": LTC_ADDRESS,
}

client: TelegramClient = TelegramClient(SESSION_NAME, TG_API_ID, TG_API_HASH)


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.(eth|btc|ltc)$"))
async def handle_command(event: events.NewMessage.Event) -> None:
    """Delete the trigger message and send the matching wallet address."""
    try:
        currency: str = event.pattern_match.group(1).lower()
        address: str | None = ADDRESS_MAP.get(currency)
        if not address:
            return

        try:
            await event.delete()
        except errors.RPCError as exc:
            print(f"[warning] Could not delete trigger message: {exc}")

        await client.send_message(event.chat_id, address)
        print(f"[info] Sent {currency.upper()} address to chat_id={event.chat_id}")

    except Exception as exc:
        print(f"[error] Failed to process command: {exc}")


def main() -> None:
    print("Starting Telegram userbot.")
    print("On the first run, you will need to authorize the session.")
    client.start()
    print(
        "Userbot is running. Send .eth, .btc, or .ltc from your own account "
        "to post the matching wallet address."
    )
    client.run_until_disconnected()


if __name__ == "__main__":
    main()