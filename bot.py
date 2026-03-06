from telegram import Update, ChatPermissions
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8635579066:AAGVR9Xk6aHICkb94m9vfodtlJEViI6P9XE"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ادعوا لغيث يصير دكتور")

async def ban(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        user_id = update.message.reply_to_message.from_user.id
        await context.bot.ban_chat_member(update.effective_chat.id, user_id)
        await update.message.reply_text("تم الحظر")

async def unban(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        user_id = update.message.reply_to_message.from_user.id
        await context.bot.unban_chat_member(update.effective_chat.id, user_id)
        await update.message.reply_text("تم فك الحظر")

async def mute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        user_id = update.message.reply_to_message.from_user.id
        permissions = ChatPermissions(can_send_messages=False)
        await context.bot.restrict_chat_member(update.effective_chat.id, user_id, permissions=permissions)
        await update.message.reply_text("تم القمع")

async def unmute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        user_id = update.message.reply_to_message.from_user.id

        permissions = ChatPermissions(
            can_send_messages=True,
            can_send_audios=True,
            can_send_documents=True,
            can_send_photos=True,
            can_send_videos=True,
            can_send_video_notes=True,
            can_send_voice_notes=True,
            can_send_polls=True,
            can_send_other_messages=True,
            can_add_web_page_previews=True
        )

        await context.bot.restrict_chat_member(
            update.effective_chat.id,
            user_id,
            permissions=permissions
        )

        await update.message.reply_text("🔊 تم فك الكتم")

async def silence(update: Update, context: ContextTypes.DEFAULT_TYPE):
    permissions = ChatPermissions(can_send_messages=False)
    await context.bot.set_chat_permissions(update.effective_chat.id, permissions)
    await update.message.reply_text("تم قفل الكروب")

async def unsilence(update: Update, context: ContextTypes.DEFAULT_TYPE):
    permissions = ChatPermissions(can_send_messages=True)
    await context.bot.set_chat_permissions(update.effective_chat.id, permissions)
    await update.message.reply_text("تم فتح الكروب")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("ban", ban))
app.add_handler(CommandHandler("unban", unban))
app.add_handler(CommandHandler("mute", mute))
app.add_handler(CommandHandler("unmute", unmute))
app.add_handler(CommandHandler("silence", silence))
app.add_handler(CommandHandler("unsilence", unsilence))

app.run_polling()
