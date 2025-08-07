import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo, MenuButtonWebApp
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
import config
import generators
import json

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Replace with your actual hosted URL
WEB_APP_URL = "https://yourusername.github.io/german-person-generator"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a welcome message with Web App button when the command /start is issued."""
    # Create Web App button
    web_app = WebAppInfo(url=WEB_APP_URL)
    keyboard = [
        [InlineKeyboardButton("🇩🇪 Open Generator App", web_app=web_app)],
        [InlineKeyboardButton("📱 Generate Here", callback_data="generate_here")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🇩🇪 *Welcome to the German Fake Person Generator Bot!*\n\n"
        "Choose how you want to generate fake German person details:\n\n"
        "🌐 *Web App*: Interactive interface with click-to-copy\n"
        "💬 *Chat*: Generate directly in this conversation\n\n"
        "You can also use:\n"
        "• /generate - Generate details in chat\n"
        "• /webapp - Open the web app\n"
        "• /help - Show help message",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

async def webapp_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send Web App button."""
    web_app = WebAppInfo(url=WEB_APP_URL)
    keyboard = [[InlineKeyboardButton("🇩🇪 Open Generator App", web_app=web_app)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🌐 *German Person Generator Web App*\n\n"
        "Click the button below to open the interactive generator:",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

async def generate_details(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Generate and send fake German person details."""
    try:
        # Generate all details
        name = generators.generate_german_name()
        password = generators.generate_strong_password(name)
        iban = generators.fetch_german_iban()
        address = generators.generate_german_address()
        
        # Format the response
        response = (
            f"🇩🇪 *Fake German Person Details*\n\n"
            f"👤 *Name:* `{name}`\n"
            f"🔑 *Password:* `{password}`\n"
            f"💳 *IBAN:* `{iban}`\n"
            f"📍 *Address:* `{address}`\n\n"
            f"💡 *Tip:* Use /webapp for an interactive experience!"
        )
        
        await update.message.reply_text(response, parse_mode="Markdown")
        
    except Exception as e:
        logger.error(f"Error generating details: {e}")
        await update.message.reply_text("⚠️ Error generating details. Please try again later.")

async def handle_web_app_data(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle data sent from the Web App."""
    try:
        # Parse the data sent from the web app
        data = json.loads(update.message.web_app_data.data)
        
        # Format and send the data back to the user
        response = (
            f"📋 *Generated from Web App*\n\n"
            f"👤 *Name:* `{data['name']}`\n"
            f"🔑 *Password:* `{data['password']}`\n"
            f"💳 *IBAN:* `{data['iban']}`\n"
            f"📍 *Address:* `{data['address']}`\n\n"
            f"🕐 *Generated:* {data['timestamp']}"
        )
        
        await update.message.reply_text(response, parse_mode="Markdown")
        
    except Exception as e:
        logger.error(f"Error handling web app data: {e}")
        await update.message.reply_text("⚠️ Error processing web app data.")

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button callbacks."""
    query = update.callback_query
    await query.answer()
    
    if query.data == "generate_here":
        # Generate details directly in chat
        try:
            name = generators.generate_german_name()
            password = generators.generate_strong_password(name)
            iban = generators.fetch_german_iban()
            address = generators.generate_german_address()
            
            response = (
                f"🇩🇪 *Fake German Person Details*\n\n"
                f"👤 *Name:* `{name}`\n"
                f"🔑 *Password:* `{password}`\n"
                f"💳 *IBAN:* `{iban}`\n"
                f"📍 *Address:* `{address}`"
            )
            
            await query.edit_message_text(response, parse_mode="Markdown")
            
        except Exception as e:
            logger.error(f"Error in button callback: {e}")
            await query.edit_message_text("⚠️ Error generating details.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a help message when the command /help is issued."""
    await update.message.reply_text(
        "🤖 *German Fake Person Generator Bot*\n\n"
        "*Commands:*\n"
        "/start - Welcome message with options\n"
        "/webapp - Open the interactive web app\n"
        "/generate - Generate details in chat\n"
        "/help - Show this help message\n\n"
        "*Features:*\n"
        "🌐 Interactive web app with click-to-copy\n"
        "💬 Direct chat generation\n"
        "🇩🇪 Authentic German names and addresses\n"
        "🔐 Strong password generation\n"
        "💳 Realistic German IBAN numbers\n\n"
        "*Note:* All data is completely fake and for testing purposes only.",
        parse_mode="Markdown"
    )

async def set_menu_button(application: Application) -> None:
    """Set the menu button to open the web app."""
    try:
        web_app = WebAppInfo(url=WEB_APP_URL)
        menu_button = MenuButtonWebApp(text="🇩🇪 Generator", web_app=web_app)
        await application.bot.set_chat_menu_button(menu_button=menu_button)
        logger.info("Menu button set successfully")
    except Exception as e:
        logger.error(f"Error setting menu button: {e}")

def main() -> None:
    """Start the bot."""
    # Create the Application
    application = Application.builder().token(config.TOKEN).build()

    # Add command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("webapp", webapp_command))
    application.add_handler(CommandHandler("generate", generate_details))
    application.add_handler(CommandHandler("help", help_command))
    
    # Add callback query handler for buttons
    from telegram.ext import CallbackQueryHandler
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Add handler for web app data
    application.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, handle_web_app_data))

    # Set menu button after bot starts
    application.job_queue.run_once(lambda context: set_menu_button(application), when=1)

    # Run the bot until Ctrl-C is pressed
    logger.info("Starting German Fake Person Generator Bot...")
    application.run_polling()

if __name__ == "__main__":
    main()
