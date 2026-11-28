import os
import logging
from datetime import date
import jdatetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
TOKEN = os.getenv("BOT_TOKEN")
START_DATE = jdatetime.date(1405, 7, 22).togregorian()

MESSAGES = [
    "هر روز کنار تو، یک خاطره‌ی قشنگ تازه است. ❤️",
    "بعضی تاریخ‌ها فقط یک عدد نیستند؛ شروع یک حس قشنگ‌اند. 🌹",
    "امیدوارم روزهای قشنگ‌تری در انتظارمون باشه. ✨",
    "یک روز دیگر گذشت و یک خاطره‌ی دیگر به قصه‌مون اضافه شد. 💌",
    "قشنگی بعضی روزها به آدم‌هایی است که در آن‌ها حضور دارند. ❤️",
]

def days_together():
    return (date.today() - START_DATE).days

def home_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("❤️ چند روزه باهمیم؟", callback_data="days")],
        [InlineKeyboardButton("💌 پیام عاشقانه", callback_data="message")],
        [InlineKeyboardButton("🎂 سالگرد بعدی", callback_data="anniversary")],
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام به دنیای کوچولوی من و سارام! ❤️\n\n"
        "اینجا روزهای قشنگ رابطه‌مون رو می‌شماریم.\n"
        "تاریخ شروع: ۲۲ مهر ۱۴۰۵",
        reply_markup=home_keyboard()
    )

async def show_days(target):
    n = days_together()
    if n < 0:
        return f"❤️ شمارش معکوس شروع رابطه: {abs(n)} روز مانده تا ۲۲ مهر ۱۴۰۵."
    return f"❤️ من و سارام {n} روزه که قصه‌مون رو شروع کردیم!\nو این قصه هنوز ادامه داره... 🌹"

async def days_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(await show_days(update))

async def message_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    import random
    await update.message.reply_text(random.choice(MESSAGES))

async def anniversary_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    today = date.today()
    next_anniversary = date(today.year, START_DATE.month, START_DATE.day)
    if next_anniversary <= today:
        next_anniversary = date(today.year + 1, START_DATE.month, START_DATE.day)
    remaining = (next_anniversary - today).days
    jalali = jdatetime.date.fromgregorian(date=next_anniversary)
    await update.message.reply_text(
        f"🎂 تا سالگرد بعدی {remaining} روز مونده!\n"
        f"تاریخ سالگرد: {jalali.strftime('%Y/%m/%d')}"
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "days":
        text = await show_days(query)
    elif query.data == "message":
        import random
        text = random.choice(MESSAGES)
    elif query.data == "anniversary":
        today = date.today()
        next_anniversary = date(today.year, START_DATE.month, START_DATE.day)
        if next_anniversary <= today:
            next_anniversary = date(today.year + 1, START_DATE.month, START_DATE.day)
        remaining = (next_anniversary - today).days
        jalali = jdatetime.date.fromgregorian(date=next_anniversary)
        text = f"🎂 تا سالگرد بعدی {remaining} روز مونده!\nتاریخ: {jalali.strftime('%Y/%m/%d')}"
    else:
        text = "یک گزینه رو انتخاب کن ❤️"
    await query.edit_message_text(text, reply_markup=home_keyboard())

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است. فایل .env.example را ببینید.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("days", days_command))
    app.add_handler(CommandHandler("message", message_command))
    app.add_handler(CommandHandler("anniversary", anniversary_command))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
