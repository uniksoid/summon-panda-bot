import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ─── CONFIG ───────────────────────────────────────────────────────────────────
BOT_TOKEN   = os.environ["BOT_TOKEN"]     # from @BotFather
COMMAND     = "panda"                     # trigger as /summon (no slash here)
TAG_USER    = "@PANDA21821"                  # user to tag in the reply
#GIF_PATH    = "exorcist.gif"              # local file path, OR use GIF_URL below
GIF_URL   = "https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExYmJ5YjE5eXZjaDNrZm42b21qOGs3b2F2YjF6NnJyc2Fybzk0eTlxdiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/IVhxxjsGQSfnZQWa3S/giphy.gif"  # uncomment to use URL instead of file
# ──────────────────────────────────────────────────────────────────────────────

logging.basicConfig(level=logging.INFO)

async def summon(update: Update, context: ContextTypes.DEFAULT_TYPE):
    caption = f"👁️ {TAG_USER}"

    # Send from local file:
    #with open(GIF_PATH, "rb") as gif:
    #    await update.message.reply_animation(animation=gif, caption=caption)

    # --- OR send from URL (comment out the block above and uncomment this):
    await update.message.reply_animation(animation=GIF_URL, caption=caption)
    await update.message.reply_text("Паш. Паша. Паш. Паш. Ну Пашаааа...!")
    await update.message.reply_text("Паша, Паш, Паша, ну пошли уже! ")
    await update.message.reply_text("Паша,АУУУУУУУУ!!")
    await update.message.reply_text("Ну ПАААА-ШАААА")


if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler(COMMAND, summon))
    print(f"Bot is running... trigger with /{COMMAND}")
    app.run_polling()
