from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from datetime import datetime
TOKEN="9168170629:AAHdGfGyR_x6O_bUAGK6zSllB8iO41qrZ0I"
ADMIN_ID=90638881311
NOMOR_DANA="0877-3270-9211"
USERNAME_ADMIN="@FVCKURLOVE22"
VIDEO_URL="https://i.imgur.com/Yv7Jzlf.mp4"
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user=update.effective_user
    tanggal=datetime.now().strftime("%d %B %Y")
    text=f"User ID: {user.id}\nTanggal: {tanggal}\n\nHalo {user.first_name}\nSelamat datang di LIH STORE!\n\nPilih menu di bawah untuk mulai top up."
    keyboard=[[InlineKeyboardButton("Top Up ML", callback_data="top_ml"),InlineKeyboardButton("Top Up FF", callback_data="top_ff")],[InlineKeyboardButton("Top Up Roblox", callback_data="top_rb"),InlineKeyboardButton("Cara Beli", callback_data="beli")],[InlineKeyboardButton("Semua Harga", callback_data="harga")],[InlineKeyboardButton("Owner", callback_data="owner")]]
    markup=InlineKeyboardMarkup(keyboard)
    try:
        await update.message.reply_video(video=VIDEO_URL, caption=text, reply_markup=markup)
    except:
        await update.message.reply_text(text, reply_markup=markup)
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query=update.callback_query
    await query.answer()
    data=query.data
    if data=="top_ml":
        msg="TOP UP ML\n\n86 DM = Rp 22.000\n172 DM = Rp 43.000\n257 DM = Rp 63.000\n\nCara beli: /beli"
    elif data=="top_ff":
        msg="TOP UP FF\n\n100 DM = Rp 13.000\n210 DM = Rp 27.000\n355 DM = Rp 44.000\n\nCara beli: /beli"
    elif data=="top_rb":
        msg="TOP UP ROBLOX\n\n80 Robux = Rp 13.000\n400 Robux = Rp 60.000\n800 Robux = Rp 118.000\n\nCara beli: /beli"
    elif data=="harga":
        msg="SEMUA HARGA\n\nML: 86 DM = 22K | 172 DM = 43K\nFF: 100 DM = 13K | 210 DM = 27K\nRoblox: 80 Robux = 13K | 400 Robux = 60K"
    elif data=="owner":
        msg=f"Owner: {USERNAME_ADMIN}"
    elif data=="beli":
        msg=f"CARA BELI\n\n1. Transfer ke DANA:\n{NOMOR_DANA}\n\n2. Kirim format ke {USERNAME_ADMIN}:\nGame: ML / FF / Roblox\nID Game:\nNickname:\nNominal:\n\n3. Tunggu 5 menit!"
    else:
        msg="Menu belum ada"
    await query.message.reply_text(msg)
async def beli_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Transfer ke DANA {NOMOR_DANA}\nTerus kirim bukti ke {USERNAME_ADMIN}")
def main():
    app=Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("beli", beli_cmd))
    app.add_handler(CallbackQueryHandler(button))
    print("Bot jalan...")
    app.run_polling()
if __name__=="__main__":
    main()
