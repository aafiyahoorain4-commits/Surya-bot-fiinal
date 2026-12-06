import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
def run_dummy_server():
    port = int(os.environ.get("PORT", 10000))
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200); self.end_headers(); self.wfile.write(b"Surya Bot Live")
        def log_message(self, *a, **k): pass
    HTTPServer(("0.0.0.0", port), H).serve_forever()
threading.Thread(target=run_dummy_server, daemon=True).start()
import json, os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, BotCommand
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ.get("BOT_TOKEN")
OWNER_IDS = [8205861351, 8988111681]
OWNER_USERNAME = "@Physics_legend"
DATA_FILE = "bot_data.json"

ABOUT_SURYA_TEXT = """꧁༺ ☀️ 𝑺𝑼𝑹𝒀𝑨 𝑩𝑶𝑻 ☀️ ༻꧂
╭────── ⋆｡˚ ☾ ˚｡⋆ ──────╮
✨ 𝑵𝒐𝒕 𝒋𝒖𝒔𝒕 𝒂 𝒃𝒐𝒕,
𝒃𝒖𝒕 𝒂 𝒘𝒉𝒐𝒍𝒆 𝒗𝒊𝒃𝒆. 🖤
╰────── ⋆｡˚ ☀️ ˚｡⋆ ──────╯

𓆩♡𓆪 𝑨 𝒕𝒐𝒖𝒄𝒉 𝒐𝒇 𝒎𝒂𝒈𝒊𝒄, 𝒂 𝒉𝒊𝒏𝒕 𝒐𝒇 𝒎𝒚𝒔𝒕𝒆𝒓𝒚. ✧
🦢 𝑺𝒐𝒇𝒕 𝒈𝒍𝒐𝒘 • 𝑪𝒐𝒍𝒅 𝒂𝒖𝒓𝒂 • 𝑹𝒂𝒓𝒆 𝒆𝒏𝒆𝒓𝒈𝒚 ♛
୨ৎ 𝑪𝒖𝒓𝒂𝒕𝒆𝒅 𝒘𝒊𝒕𝒉 𝒔𝒕𝒚𝒍𝒆, 𝒎𝒂𝒅𝒆 𝒕𝒐 𝒔𝒕𝒂𝒏𝒅 𝒐𝒖𝒕. 💫

╭─── ⋆｡°✩°｡⋆ ───╮
🖤 𝑳𝒆𝒔𝒔 𝒏𝒐𝒊𝒔𝒆, 𝒎𝒐𝒓𝒆 𝒂𝒖𝒓𝒂.
✨ 𝑵𝒐 𝒄𝒐𝒑𝒚, 𝒐𝒏𝒍𝒚 𝒐𝒓𝒊𝒈𝒊𝒏𝒂𝒍𝒊𝒕𝒚.
👑 𝑨 𝒍𝒊𝒕𝒕𝒍𝒆 𝒍𝒖𝒙𝒖𝒓𝒚 𝒊𝒏 𝒚𝒐𝒖𝒓 𝒅𝒊𝒈𝒊𝒕𝒂𝒍 𝒘𝒐𝒓𝒍𝒅.
╰─── ⋆｡°✩°｡⋆ ───╯

☀️ 𝑺𝒖𝒓𝒚𝒂 — 𝑩𝒐𝒓𝒏 𝒕𝒐 𝒈𝒍𝒐𝒘, 𝒃𝒖𝒊𝒍𝒕 𝒕𝒐 𝒃𝒆 𝒅𝒊𝒇𝒇𝒆𝒓𝒆𝒏𝒕. ♕
⋆｡ﾟ☁︎｡⋆｡ ﾟ☾ ﾟ｡⋆

👑 Owner: @Physics_legend
✦ 𝑻𝒉𝒊𝒔 𝒃𝒐𝒕 𝒊𝒔 𝒎𝒂𝒅𝒆 𝒃𝒚 𝑨𝒂𝒇𝒊𝒚𝒂 (Shizuka_75)
👇 Click karke profile kholo 👇
"""

DEFAULT_LINKS = {
    "srg": "SRG MATERIALS PLUS~\nhttps://t.me/+h-k-PelICgE4ZmE1",
    "allenite": "ALLENITE MATERIALS PLUS~\nhttps://t.me/+6Sd2z4dIabYzZGJl",
    "neet_books": "NEET BOOKS HUB~\nhttps://t.me/+PwQO4UNCsPA2NDk1",
    "allenite_special": "Allenite special ~\nhttps://t.me/+Iny9VBtjh7cwMTBl",
    "kota": "KOTA ALL FACULTY NOTES FREE-\nhttps://t.me/+-n78iJnpFyY0MmQ1",
    "special_book": "SPECIAL BOOK PDF TEST~\nhttps://t.me/+dottC4w4kXk1YmJl",
    "test_series": "TEST SERIES PLUS+\nhttps://t.me/+rowXV-MpFHZhN2U1",
    "revision": "REVISION PLUS+\nhttps://t.me/+bRoTmE3hKWdiMTE9",
    "module": "MODULE PLUS+ ~\nhttps://t.me/+Dd_q432ENuowYTBl",
}

def load_data():
    if not os.path.exists(DATA_FILE):
        data = {"files": {}}
        for k,v in DEFAULT_LINKS.items():
            data["files"][k] = [{"file_id": v, "name": k.upper(), "type": "link"}]
        for cat in ["hcv", "11th", "12th", "meadesy", "neet", "song", "whatsapp_backup", "tg_backup", "request_backup"]:
            if cat not in data["files"]:
                data["files"][cat] = []
        data["files"]["whatsapp_backup"] = [{"file_id": "WHATSAPP BACK-UP~\nhttps://whatsapp.com/channel/0029VbDM0PQ4CrfYvRAneD05", "name": "WHATSAPP", "type": "link"}]
        data["files"]["tg_backup"] = [{"file_id": "TG BACK-UP ~\nhttps://t.me/Legends_Can_never_die", "name": "TG BACKUP", "type": "link"}]
        data["files"]["request_backup"] = [{"file_id": "REQUEST BACKUP ~\nhttps://t.me/PW_EARNER_BACKUP", "name": "REQUEST", "type": "link"}]
        return data
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("꧁༺ 📚 NEET BOOKS HUB 📚 ༻꧂", callback_data='neet_books')],
        [InlineKeyboardButton("🔥 SRG PLUS 🔥", callback_data='srg'), InlineKeyboardButton("💎 ALLENITE PLUS 💎", callback_data='allenite')],
        [InlineKeyboardButton("⭐ ALLENITE SPECIAL ⭐", callback_data='allenite_special')],
        [InlineKeyboardButton("🏫 KOTA FACULTY FREE 🏫", callback_data='kota')],
        [InlineKeyboardButton("📄 SPECIAL BOOK PDF", callback_data='special_book'), InlineKeyboardButton("📝 TEST SERIES 📝", callback_data='test_series')],
        [InlineKeyboardButton("🔄 REVISION PLUS", callback_data='revision'), InlineKeyboardButton("📦 MODULE PLUS 📦", callback_data='module')],
        [InlineKeyboardButton("💊 HCV • NEET • SONGS 💊", callback_data='extra_menu')],
        [InlineKeyboardButton("💾 BACKUP CHANNELS 💾", callback_data='backup_menu')],
        [InlineKeyboardButton("꧁༺ ☀️ ABOUT SURYA ☀️ ༻꧂", callback_data='about')]
    ]
    text = f"꧁༺ ☀️ 𝑺𝑼𝑹𝒀𝑨 𝑩𝑶𝑻 ☀️ ༻꧂\n👑 Owner: {OWNER_USERNAME}\n⚡ 2GB+ Supported | Original Vibe"
    if update.message:
        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))
    elif update.callback_query:
        await update.callback_query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = load_data()
    if query.data == 'backup_menu':
        kb = [[InlineKeyboardButton("💚 WHATSAPP BACKUP 💚", callback_data='whatsapp_backup')], [InlineKeyboardButton("💙 TG BACK-UP 💙", callback_data='tg_backup')], [InlineKeyboardButton("🧡 REQUEST BACKUP 🧡", callback_data='request_backup')], [InlineKeyboardButton("⬅️ BACK ⬅️", callback_data='back')]]
        await query.message.reply_text("💾 𝑩𝒂𝒄𝒌𝒖𝒑 𝑾𝒐𝒓𝒍𝒅 💾", reply_markup=InlineKeyboardMarkup(kb))
        return
    if query.data == 'extra_menu':
        kb = [[InlineKeyboardButton("💊 HCV", callback_data='hcv'), InlineKeyboardButton("🎯 NEET", callback_data='neet')], [InlineKeyboardButton("🎧 SONGS", callback_data='song'), InlineKeyboardButton("📚 11TH/12TH", callback_data='11th')], [InlineKeyboardButton("⬅️ BACK", callback_data='back')]]
        await query.message.reply_text("✨ Extra Materials ✨", reply_markup=InlineKeyboardMarkup(kb))
        return
    if query.data == 'back':
        await start(query, context)
        return
    if query.data == 'about':
        kb = [
            [InlineKeyboardButton("✦ Made by Aafiya (Shizuka_75) ✦", url="https://t.me/Shizuka_75")],
            [InlineKeyboardButton("👑 Owner @Physics_legend", url="https://t.me/Physics_legend")],
            [InlineKeyboardButton("⬅️ BACK ⬅️", callback_data='back')]
        ]
        await query.message.reply_text(ABOUT_SURYA_TEXT, reply_markup=InlineKeyboardMarkup(kb))
        return
    files = data["files"].get(query.data, [])
    if not files:
        await query.message.reply_text(f"🥺 {query.data.upper()} empty hai!")
        return
    for f in files[-30:]:
        if f.get('type') == 'link':
            await query.message.reply_text(f"☞ {f['file_id']}")
        else:
            try:
                await context.bot.send_document(chat_id=query.message.chat_id, document=f['file_id'], caption=f"☀️ {f['name']} | By Surya")
            except:
                pass

async def save_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in OWNER_IDS: return
    data = load_data()
    caption = update.message.caption or update.message.text or ""
    file_id=None; file_name="File"
    if "t.me" in caption or "https://" in caption:
        cat = "meadesy"
        if cat not in data["files"]: data["files"][cat]=[]
        data["files"][cat].append({"file_id": caption, "name": cat.upper(), "type": "link"})
        save_data(data)
        await update.message.reply_text(f"✅ Link Saved ☀️")
        return
    if update.message.document: file_id=update.message.document.file_id; file_name=update.message.document.file_name or "File"
    elif update.message.video: file_id=update.message.video.file_id
    elif update.message.photo: file_id=update.message.photo[-1].file_id
    elif update.message.audio: file_id=update.message.audio.file_id
    if file_id:
        if "meadesy" not in data["files"]: data["files"]["meadesy"]=[]
        data["files"]["meadesy"].append({"file_id": file_id, "name": file_name, "type": "file"})
        save_data(data)
        await update.message.reply_text(f"✅ Saved: {file_name} ☀️")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_click))
app.add_handler(MessageHandler(filters.ALL, save_all))
print("☀️ Surya Bot Running ☀️")
app.run_polling()
