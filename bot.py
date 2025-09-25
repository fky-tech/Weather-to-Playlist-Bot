from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

from config import TELEGRAM_TOKEN
from weather_api import get_weather
from mood_mapper import map_weather_to_mood
from spotify_api import search_playlist, get_tracks
import asyncio

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hey there! 🌍 Tell me your city, and I’ll find the perfect playlist for your weather.")

async def handle_city(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text

    await update.message.reply_text(f"Checking the skies over {city}... ☁️")
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    await asyncio.sleep(1.5)

    try:
        # Get weather and mood
        weather = get_weather(city)
        mood = map_weather_to_mood(weather["description"], weather["temperature"])

        # Search playlist and get tracks
        playlist = search_playlist(mood)
        tracks = get_tracks(playlist["id"])

        # Weather summary
        reply = (
            f"🌤 Weather in {weather['city']}:\n"
            f"- {weather['description'].capitalize()}\n"
            f"- Temperature: {weather['temperature']}°C\n"
            f"- Feels like: {weather['feels_like']}°C\n"
            f"- Humidity: {weather['humidity']}%"
        )

        # Mood and playlist
        mood_line = f"It’s a {weather['description']} day in {weather['city']}. Perfect for some {mood} vibes. 🎧"
        playlist_line = "Here’s a playlist to match your mood"

        playlist_button = InlineKeyboardMarkup([
            [InlineKeyboardButton("🎶 Open Playlist", url=playlist["url"])]
        ])

        # Send weather and playlist info first
        await update.message.reply_text(reply)
        await update.message.reply_text(mood_line)
        
        await update.message.reply_text(playlist_line)

        # Then send playlist cover image
        if playlist["image"]:
            await update.message.reply_photo(photo=playlist["image"], caption=f"{playlist['name']}", parse_mode="Markdown")

        # Send playlist button
        await update.message.reply_text("🎶 Tap below to open the playlist:", reply_markup=playlist_button)

        await update.message.reply_text("🎼 Here are the tracks:")

        # Then send rich track previews
        if tracks:
            for t in tracks:
                caption = f"🎵 *{t['name']}* by _{t['artist']}_"
                track_button = InlineKeyboardMarkup([
                    [InlineKeyboardButton("▶️ Play on Spotify", url=t["url"])]
                ])
                await update.message.reply_photo(photo=t["image"], caption=caption, reply_markup=track_button, parse_mode="Markdown")
        else:
            await update.message.reply_text("No tracks found in this playlist.")

    except Exception as e:
        await update.message.reply_text(f"⚠️ Couldn't fetch playlist for '{city}': {e}")

def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_city))
    app.run_polling()

if __name__ == "__main__":
    main()