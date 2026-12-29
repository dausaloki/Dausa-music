import asyncio
from pyrogram import filters
from pyrogram.errors import FloodWait
from NihalX import app
from NihalX.misc import SUDOERS
from NihalX.utils.database import get_served_chats, get_served_users

@app.on_message(filters.command(["broadcast", "gcast"]) & SUDOERS)
async def broadcast_message(client, message):
    if message.reply_to_message:
        x = message.reply_to_message.id
        y = message.chat.id
        query = None
    else:
        if len(message.command) < 2:
            return await message.reply_text(
                "<b>ᴜsᴀɢᴇ :</b>\n/broadcast [ᴍᴇssᴀɢᴇ] ᴏʀ [ʀᴇᴘʟʏ ᴛᴏ ᴀ ᴍᴇssᴀɢᴇ]\n\n<b>ᴏᴘᴛɪᴏɴs :</b>\n<code>-pin</code> : ᴘɪɴ ᴍᴇssᴀɢᴇ ɪɴ ɢʀᴏᴜᴘs\n<code>-user</code> : sᴇɴᴅ ᴛᴏ ᴘᴍ ᴜsᴇʀs ᴏɴʟʏ"
            )
        query = message.text.split(None, 1)[1]
        for flag in ["-pin", "-nobot", "-user"]:
            query = query.replace(flag, "")
        query = query.strip()
        if not query:
            return await message.reply_text("❌ <b>ᴘʟᴇᴀsᴇ ᴘʀᴏᴠɪᴅᴇ sᴏᴍᴇ ᴛᴇxᴛ ᴛᴏ ʙʀᴏᴀᴅᴄᴀsᴛ.</b>")

    pin = "-pin" in message.text
    nobot = "-nobot" in message.text
    user_only = "-user" in message.text

    mystic = await message.reply_text("📡 <b>sᴛᴀʀᴛᴇᴅ ʙʀᴏᴀᴅᴄᴀsᴛɪɴɢ...</b>")

    sent_chats = 0
    pinned_chats = 0
    if not nobot and not user_only:
        schats = await get_served_chats()
        for chat in schats:
            try:
                i = int(chat["chat_id"])
                m = (
                    await app.forward_messages(i, y, x)
                    if message.reply_to_message
                    else await app.send_message(i, text=query)
                )
                if pin:
                    try:
                        await m.pin(disable_notification=True)
                        pinned_chats += 1
                    except Exception:
                        pass
                sent_chats += 1
                await asyncio.sleep(0.2)
            except FloodWait as fw:
                await asyncio.sleep(int(fw.value))
            except Exception:
                pass

    sent_users = 0
    if not nobot:
        susers = await get_served_users()
        for user in susers:
            try:
                uid = int(user["user_id"])
                if message.reply_to_message:
                    await app.forward_messages(uid, y, x)
                else:
                    await app.send_message(uid, text=query)
                sent_users += 1
                await asyncio.sleep(0.2)
            except FloodWait as fw:
                await asyncio.sleep(int(fw.value))
            except Exception:
                pass

    await mystic.edit_text(
        f"✅ <b>ʙʀᴏᴀᴅᴄᴀsᴛ ᴄᴏᴍᴘʟᴇᴛᴇᴅ !</b>\n\n"
        f"<b>👥 ɢʀᴏᴜᴘs :</b> <code>{sent_chats}</code> (📌 ᴘɪɴɴᴇᴅ: <code>{pinned_chats}</code>)\n"
        f"<b>👤 ᴜsᴇʀs :</b> <code>{sent_users}</code>"
    )
