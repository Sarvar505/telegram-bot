import telebot
import requests

BOT_TOKEN = "8783296846:AAFlaZ4G-MTHEBxHkDJAt1S_lwsqJwBvXHI"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda message: True)
def handle(message):
    user_text = message.text

    try:
        response = requests.post(
            "https://api-inference.huggingface.co/models/facebook/blenderbot-400M-distill",
            json={"inputs": user_text},
            timeout=30
        )

        try:
            data = response.json()
        except:
            bot.reply_to(message, "AI server javob bermadi 😅")
            return

        if isinstance(data, dict) and "generated_text" in data:
            reply = data["generated_text"]
        elif isinstance(data, list) and len(data) > 0:
            reply = data[0].get("generated_text", "AI javob topmadi 😅")
        else:
            reply = "AI hozir band 😅"

    except Exception:
        reply = "Internet yoki API muammo 😔"

    bot.reply_to(message, reply)

bot.polling()