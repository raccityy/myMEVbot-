from telebot import types
from sessions import user_sessions

# Button layout and response
def show_main_menu(bot, call):
    chat_id = call.message.chat.id
    pubkey = user_sessions.get(chat_id, {}).get("pubkey") or "9xssWEmcjBSqtcmGk9pFooMoxx8PdMV8XLxJMkb8x22w"

    menu_text = f"""
Discover the smartest trading bot built exclusively for Solana traders.

Instantly trade any token right at launch.
Below is your Solana wallet address linked to your Telegram account.

Fund your wallet to start trading with ease.
Solana Wallet:
`{pubkey}` _(Tap to copy)_

Balance: 0.000000 SOL

Once done, tap "Refresh" and your balance will appear here.

To buy a token enter a ticker, token address, or a URL from pump.fun, Birdeye, DEX Screener or Meteora.

User funds are safe on Raydium Snipebot . For more info on your wallet tap the wallet button below.
"""

    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        types.InlineKeyboardButton("🚀 Start Sniper MEV buy", callback_data="StartMEVSniper")
    )
    keyboard.add(
        types.InlineKeyboardButton("📦 Wallet", callback_data="wallet"),
        types.InlineKeyboardButton("📊 Positions", callback_data="Positions")
    )
    keyboard.add(
        types.InlineKeyboardButton("📈 Snipes History", callback_data="MEVHistory"),
        types.InlineKeyboardButton("🏆 Leaderboard", callback_data="Leaderboard")
    )
    keyboard.add(
        types.InlineKeyboardButton("🔍 Sniper MEV Transactions Tracker", callback_data="MEVTransactionsTracker")
    )
    keyboard.add(
        types.InlineKeyboardButton("ℹ️ Info", callback_data="Info"),
        types.InlineKeyboardButton("👥 Referrals", callback_data="Referrals")
    )
    keyboard.add(
        types.InlineKeyboardButton("💬 Support", url="https://t.me/MorganAronn288"),
        types.InlineKeyboardButton("🔄 Refresh", callback_data="Refresh")
    )

    bot.send_message(call.message.chat.id, menu_text, parse_mode="Markdown", reply_markup=keyboard)

# Callback handler
def handle_main_menu_callback(bot, call):
    button_name = call.data
    bot.send_message(call.message.chat.id, f"This is *{button_name}* button", parse_mode="Markdown")
