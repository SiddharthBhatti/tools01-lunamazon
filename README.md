# German Fake Person Generator Telegram Bot

This Telegram bot generates fake German person details including name, password, IBAN, and address.

## Setup Instructions

1. **Get a Telegram Bot Token**
   - Message @BotFather on Telegram
   - Create a new bot with `/newbot`
   - Copy the token provided

2. **Configure the Bot**
   - Open `config.py`
   - Replace `"YOUR_TELEGRAM_BOT_TOKEN"` with your actual bot token

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Bot**
   ```bash
   python bot.py
   ```

## Bot Commands

- `/start` - Welcome message and instructions
- `/generate` - Generate fake German person details
- `/help` - Show available commands

## Generated Details Include

- **Name**: Authentic German names from extensive male/female databases
- **Password**: Strong password using name + numbers + @ + uppercase letter
- **IBAN**: German IBAN from randomiban.com API with realistic fallback
- **Address**: Complete German address with street, city, business, postcode, and phone

## Enhanced Features

- **40+ Male Names**: Alexander, Andreas, Christian, Michael, etc.
- **40+ Female Names**: Andrea, Angela, Julia, Sabine, etc.
- **50+ Surnames**: Müller, Schmidt, Fischer, Weber, etc.
- **35+ Streets**: Hauptstraße, Bahnhofstraße, Mozartstraße, etc.
- **40+ Cities**: Berlin, Hamburg, München, Köln, etc.
- **25+ Businesses**: Bäckerei Schmidt, Café Müller, Restaurant Zur Post, etc.

## Files Structure

- `bot.py` - Main Telegram bot application
- `generators.py` - Enhanced data generation with authentic German databases
- `config.py` - Configuration and German data constants
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Usage Example

After starting the bot, send `/generate` to receive:

```
🇩🇪 Fake German Person Details

👤 Name: Markus Fischer
🔑 Password: Markus73@K
💳 IBAN: DE89 3704 0044 0532 0130 00
📍 Full Address: Hauptstraße 42, München, Bäckerei Schmidt, München, 80331, +49 089 1234567
```

## Address Format

The address includes all essential details:
- Street name and house number
- City name
- Business name (for authenticity)
- City (repeated for postal format)
- 5-digit German postcode
- German phone number with area code

## Notes

- The bot uses the Faker library with German locale for realistic names and addresses
- IBAN is fetched from randomiban.com API with fallback to Faker
- All data is completely fake and for testing purposes only
