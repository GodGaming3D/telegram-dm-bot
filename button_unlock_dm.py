from telethon import TelegramClient, events, Button
import asyncio
import urllib.parse

# ✅ Replace these only if you want new tokens
api_id = 27303825
api_hash = "d4e132eaee6580fe29b44bfb2a33b3cf"
bot_token = "8043357586:AAHYtqTr0gRm8MPoT1stl7BxcJ176OOT3Hs"

client = TelegramClient("unlock_dm_session", api_id, api_hash).start(bot_token=bot_token)

user_shares = {}

@client.on(events.NewMessage(pattern="/start"))
async def start(event):
    user_id = event.sender_id
    user_shares[user_id] = 0

    secret_link = "https://t.me/Unlock_Link_V2_Bot"
    share_caption = "🔥 Join this PRIVATE Channel — you won't regret it 👀"
    encoded_url = f"https://t.me/share/url?url={urllib.parse.quote(secret_link)}&text={urllib.parse.quote(share_caption)}"

    message = (
        "👋 Hey there, I'm 𝘈 𝘕 𝘖 𝘕 𝘠 𝘔 𝘐 𝘖 𝘜 𝘚 🕶️\n\n"
        "You've stumbled upon something *exclusive* 🔥\n"
        "Before I hand you the **PRIVATE CHANNEL LINK**, prove you're one of us 😏\n\n"
        "📢 Share this bot **3 times** to unlock the secret:\n"
        f"`{secret_link}`\n\n"
        "Once you’re done, click **'I've Shared'** below 👇"
    )

    await event.respond(
        message,
        buttons=[
            [
                Button.url("📢 Share the Link", encoded_url),
                Button.inline("✅ I've Shared", data=b"shared"),
            ]
        ],
    )

@client.on(events.CallbackQuery(data=b"shared"))
async def shared(event):
    user_id = event.sender_id
    shares = user_shares.get(user_id, 0) + 1
    user_shares[user_id] = shares

    secret_link = "https://t.me/Unlock_Link_V2_Bot"
    share_caption = "🔥 Join this PRIVATE Channel — you won't regret it 👀"
    encoded_url = f"https://t.me/share/url?url={urllib.parse.quote(secret_link)}&text={urllib.parse.quote(share_caption)}"

    if shares < 3:
        progress = "🟩" * shares + "⬜" * (3 - shares)
        await event.respond(
            f"✅ Share recorded! ({shares}/3)\n\nProgress: `{progress}`\n"
            "Wait **10 seconds** before clicking again ⏳",
            buttons=[
                [
                    Button.url("📢 Share the Link", encoded_url),
                    Button.inline("✅ I've Shared", data=b"shared"),
                ]
            ],
        )
        await asyncio.sleep(10)

    elif shares == 3:
        await event.respond(
            "🎉 You did it! You've unlocked the **PRIVATE CHANNEL**!\n\n"
            "Click below 👇 — you’ll only have **30 seconds** to enter ⏳\n\n"
            "Click this link 🔗 https://t.me/+crIXv80YPQkxN2Nl\n"
            "To join our PRIVATE CHANNEL🔥 *it's Worth it Trust Me*",
            buttons=[[Button.url("🔓 Enter Now", "https://t.me/+crIXv80YPQkxN2Nl")]],
        )
        await asyncio.sleep(30)
        await event.delete()

    else:
        await event.answer("You already unlocked it, champ! 🥳")

print("🚀 Button Unlock DM Bot (FINAL FIX, 100% working) is running…")
client.run_until_disconnected()

