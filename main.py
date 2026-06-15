from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

SAK = 50
cache = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🐔 Bot Broiler SaaS Aktif")

async def mulai(update: Update, context):
    k = context.args[0]
    doc = int(context.args[1])

    cache[k] = {"doc": doc, "mati": 0, "feed": 0}

    await update.message.reply_text(f"Siklus {k} dimulai")

async def pakan(update: Update, context):
    k = context.args[0]
    kode = context.args[1]
    sak = int(context.args[2])

    cache[k]["feed"] += sak * SAK

    await update.message.reply_text(f"Pakan {k} {kode}: {sak} sak")

async def catat(update: Update, context):
    k = context.args[0]
    mati = int(context.args[2])

    cache[k]["mati"] += mati

    await update.message.reply_text("OK")

async def laporan(update: Update, context):
    k = context.args[0]

    d = cache[k]["doc"]
    m = cache[k]["mati"]
    f = cache[k]["feed"]

    await update.message.reply_text(
        f"DOC:{d}\nMati:{m}\nPakan:{f} kg"
    )

app = ApplicationBuilder().token(os.getenv("BOT_TOKEN")).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("mulai", mulai))
app.add_handler(CommandHandler("pakan", pakan))
app.add_handler(CommandHandler("catat", catat))
app.add_handler(CommandHandler("laporan", laporan))

app.run_polling()
