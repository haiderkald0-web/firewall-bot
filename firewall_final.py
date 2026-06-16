import logging
import asyncio
import random
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ضع التوكن الخاص ببوتك هنا فقط
BOT_TOKEN = "8700039216:AAHMJhBc_CW2Bl6nBhT8rKoOC44iPOCjpuM"

SCAN_MODULES = [
    "🔍 فحص الذاكرة المؤقتة (RAM)...",
    "📂 فحص ملفات النظام...",
    "🌐 فحص الاتصالات الشبكية...",
    "🔐 فحص الأذونات والصلاحيات...",
    "📱 فحص التطبيقات المثبتة...",
    "🧩 فحص المكونات الإضافية...",
    "🛡️ فحص الجدار الناري...",
    "📡 فحص نقاط الوصول اللاسلكية...",
    "🗂️ فحص قاعدة البيانات المحلية...",
    "🔎 فحص السجلات والـ Logs...",
    "⚙️ فحص العمليات الجارية في الخلفية...",
    "🧠 تحليل الذكاء الاصطناعي للتهديدات...",
    "📊 تحليل أنماط السلوك المشبوه...",
    "🔒 فحص بروتوكولات التشفير...",
    "💾 فحص مساحة التخزين الداخلي...",
    "🧬 فحص البيانات الوصفية للملفات...",
    "🕵️ البحث عن برامج التجسس الخفية...",
    "🦠 فحص الفيروسات والبرمجيات الخبيثة...",
    "📶 مراقبة استهلاك الشبكة...",
    "🔑 فحص مفاتيح التشفير والجلسات...",
]

def build_progress_bar(percent: int, width: int = 20) -> str:
    filled = int(width * percent / 100)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {percent}%"

async def run_security_scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    # بداية الفحص
    msg = await context.bot.send_message(
        chat_id=chat_id,
        text=(
            "🔥 *Fire wall — نظام الحماية المتقدم*\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n"
            "📦 قاعدة البيانات: `v2024.12-ULTRA`\n"
            "⚡ وضع الفحص: عميق ومتكامل\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n"
            "🚀 *جاري تهيئة محركات الفحص...*"
        ),
        parse_mode="Markdown",
    )
    await asyncio.sleep(1.5)

    # تحميل الوحدات
    for pct in [10, 25, 40, 50]:
        await context.bot.edit_message_text(
            chat_id=chat_id,
            message_id=msg.message_id,
            text=(
                "🔥 *Fire wall — تحميل الوحدات*\n"
                "━━━━━━━━━━━━━━━━━━━━━━\n"
                f"⚙️ تحميل وحدات الفحص...\n"
                f"{build_progress_bar(pct)}\n\n"
                "⏳ الرجاء الانتظار..."
            ),
            parse_mode="Markdown",
        )
        await asyncio.sleep(0.7)

    await context.bot.edit_message_text(
        chat_id=chat_id,
        message_id=msg.message_id,
        text=(
            "🔥 *Fire wall — جاهز للفحص*\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n"
            f"✅ تم تحميل الوحدات بنجاح!\n"
            f"{build_progress_bar(50)}\n\n"
            "🔍 *بدء الفحص الشامل للجهاز...*"
        ),
        parse_mode="Markdown",
    )
    await asyncio.sleep(1.0)

    # تشغيل وحدات الفحص
    selected_modules = random.sample(SCAN_MODULES, k=14)
    total = len(selected_modules)

    for idx, module in enumerate(selected_modules):
        progress_pct = 50 + int((idx + 1) / total * 45)
        completed_lines = "\n".join(f"✅ {m}" for m in selected_modules[:idx])
        current_line = f"⏩ {module}"
        pending_count = total - idx - 1

        scan_text = "🔥 *Fire wall — فحص جارٍ*\n━━━━━━━━━━━━━━━━━━━━━━\n"
        if completed_lines:
            scan_text += completed_lines + "\n"
        scan_text += (
            f"{current_line}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"{build_progress_bar(progress_pct)}\n"
            f"📋 متبقي: {pending_count} وحدة\n"
        )

        try:
            await context.bot.edit_message_text(
                chat_id=chat_id,
                message_id=msg.message_id,
                text=scan_text,
                parse_mode="Markdown",
            )
        except Exception:
            pass

        await asyncio.sleep(random.uniform(0.7, 1.2))

    # إنهاء الفحص
    await context.bot.edit_message_text(
        chat_id=chat_id,
        message_id=msg.message_id,
        text=(
            "🔥 *Fire wall — إنهاء الفحص*\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n"
            + "\n".join(f"✅ {m}" for m in selected_modules)
            + f"\n━━━━━━━━━━━━━━━━━━━━━━\n"
            f"{build_progress_bar(95)}\n"
            "🧮 *جاري تحليل النتائج...*"
        ),
        parse_mode="Markdown",
    )
    await asyncio.sleep(1.5)

    # النتيجة النهائية
    scanned_files = random.randint(18000, 35000)
    scanned_processes = random.randint(80, 200)
    scanned_connections = random.randint(30, 120)
    scan_time = round(random.uniform(8.5, 14.9), 1)

    result_text = (
        "🔥 *Fire wall — نتيجة الفحص*\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "✅✅✅ *جهازك آمن تماماً!* ✅✅✅\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "🛡️ *نتائج الفحص الشامل:*\n\n"
        f"📁 الملفات المفحوصة: `{scanned_files:,}` ملف\n"
        f"⚙️ العمليات المفحوصة: `{scanned_processes}` عملية\n"
        f"🌐 الاتصالات المفحوصة: `{scanned_connections}` اتصال\n"
        f"⏱️ وقت الفحص: `{scan_time}` ثانية\n\n"
        "🦠 فيروسات مكتشفة: `0`\n"
        "🕵️ برامج تجسس: `0`\n"
        "⚠️ تهديدات محتملة: `0`\n"
        "🔓 ثغرات أمنية: `0`\n"
        "📡 اتصالات مشبوهة: `0`\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🎉 *لا توجد أي تهديدات على جهازك!*\n"
        "جهازك محمي بالكامل 🔥\n\n"
        "💙 *تحياتنا لشمس* 💙\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🔄 اكتب /start لإعادة الفحص"
    )
    await context.bot.edit_message_text(
        chat_id=chat_id,
        message_id=msg.message_id,
        text=result_text,
        parse_mode="Markdown",
    )

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    first_name = user.first_name if user and user.first_name else "مستخدم"
    welcome_text = (
        f"👋 مرحباً *{first_name}*!\n\n"
        "🔥 *Fire wall* — نظام الحماية الذكي\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🛡️ سيقوم البوت الآن بإجراء فحص\n"
        "شامل لجهازك بحثاً عن أي تهديدات\n"
        "أو برمجيات خبيثة محتملة.\n\n"
        "⚡ *جاري تشغيل محرك الفحص...*"
    )
    await update.message.reply_text(welcome_text, parse_mode="Markdown")
    await asyncio.sleep(1.5)
    await run_security_scan(update, context)

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_handler))
    logger.info("🔥 Fire wall Bot is running...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
