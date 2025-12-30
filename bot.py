from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)


from config import BOT_TOKEN, CITIES, ROOMS
from states import CITY, ROOMS as ROOMS_STATE, PRICE, SHOW
from services.aggregator import collect
from config import BOT_TOKEN, CITIES, ROOMS
from states import CITY, ROOMS as ROOMS_STATE, PRICE
from services.aggregator import collect


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🏠 Найдём квартиру.\n\nВыбери город:",
        reply_markup=ReplyKeyboardMarkup(
            [[c] for c in CITIES], resize_keyboard=True
        ),
    )
    return CITY


async def choose_city(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["city"] = update.message.text
    await update.message.reply_text(
        "🛏 Сколько комнат?",
        reply_markup=ReplyKeyboardMarkup(
            [[r] for r in ROOMS], resize_keyboard=True
        ),
    )
    return ROOMS_STATE


async def choose_rooms(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["rooms"] = update.message.text
    await update.message.reply_text("💰 Введи максимальный бюджет:")
    return PRICE

async def choose_price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["price"] = update.message.text

    listings = collect(context.user_data)

    if not listings:
        await update.message.reply_text("❌ Ничего не найдено")
        return ConversationHandler.END

    for l in listings:
        caption = (
            f"🏠 {l.title}\n"
            f"📍 {l.city}\n"
            f"🛏 {l.rooms} комн.\n"
            f"💰 {l.price}\n"
            f"🌐 {l.source}\n\n"
            f"🔗 {l.url}"
        )

        try:
            if l.image and l.image.startswith("http"):
                await update.message.reply_photo(photo=l.image, caption=caption)
            else:
                await update.message.reply_text(caption)

        except Exception as e:
            print("⚠️ Image error:", e)
            await update.message.reply_text(caption)

    await update.message.reply_text("✅ Это все варианты")
    return ConversationHandler.END

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    print("❌ ERROR:", context.error)


#     listings = collect(context.user_data)
#
#     for l in listings:
#         await update.message.reply_photo(
#             photo=l.image,
#             caption=(
#                 f"🏠 {l.title}\n"
#                 f"📍 {l.city}\n"
#                 f"🛏 {l.rooms} комн.\n"
#                 f"💰 {l.price}\n"
#                 f"🌐 {l.source}\n\n"
#                 f"🔗 {l.url}"
#             ),
#         )

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            CITY: [MessageHandler(filters.TEXT & ~filters.COMMAND, choose_city)],
            ROOMS_STATE: [MessageHandler(filters.TEXT & ~filters.COMMAND, choose_rooms)],
            PRICE: [MessageHandler(filters.TEXT & ~filters.COMMAND, choose_price)],
        },
        fallbacks=[],
    )

    async def safe_send_listing(update, context, l):
        caption = (
            f"🏠 {l.title}\n"
            f"📍 {l.city}\n"
            f"🛏 {l.rooms} комн.\n"
            f"💰 {l.price}\n"
            f"🌐 {l.source}\n\n"
            f"🔗 {l.url}"
        )

        try:
            if l.image and l.image.startswith("http"):
                await update.message.reply_photo(photo=l.image, caption=caption)
            else:
                await update.message.reply_text(caption)

        except Exception as e:
            print("⚠️ Image failed:", e)
            await update.message.reply_text(caption)

    app.add_handler(conv)

    print("🚀 Fazerly bot started")
    app.run_polling()


if __name__ == "__main__":
    main()