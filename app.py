import telebot

# =====================================================================
# 🛠️ CONFIGURATION SECTION (EDIT THIS)
# =====================================================================
BOT_TOKEN = "8691012433:AAEFWWG6gkZmPYKAiuW4QduapMIkkYvepek"          # <--- PASTE_YOUR_BOT_TOKEN_HERE (Inside quotes)
# =====================================================================

bot = telebot.TeleBot(BOT_TOKEN)

# --- REUSABLE CREDENTIALS STRING ---
CREDENTIALS_TEXT = "\n\n👨‍💻 *Developed by:* [🦋⃟ᴠͥɪͣᴘͫ•𝐒𝐑𝟕 𝐌𝐨𝐝𝐬](https://t.me/sr7mods)"

# --- FUNCTION TO EXTRACT AND SEND INFO ---
def send_info(message, file_id=None, file_type="Text/Message"):
    uploader_id = message.from_user.id
    uploader_username = f"@{message.from_user.username}" if message.from_user.username else "No Username"
    
    # Building the Response Message
    response = "🔍 *SR7 Info Extractor Terminal*\n\n"
    response += f"👤 *Uploader Chat ID:* `{uploader_id}`\n"
    response += f"🏷️ *Uploader User:* {uploader_username}\n"
    response += f"📂 *Content Type:* `{file_type}`\n\n"
    
    if file_id:
        response += f"🆔 *Telegram File ID:*\n`{file_id}`\n\n"
        response += "💡 _Tip: Tap on File Id to copy._"
    else:
        response += f"📝 *Text Sent:* \n`{message.text}`"
        
    response += CREDENTIALS_TEXT
    
    bot.reply_to(message, response, parse_mode="Markdown", disable_web_page_preview=False)

# --- WELCOME COMMAND: /start ---
@bot.message_handler(commands=['start'])
def start_command(message):
    welcome_text = (
        "🤖 *Welcome to SR7 File ID & Info Bot*\n\n"
        "Mujhe koi bhi APK, Document, Photo, Video, ya Text bhejo. "
        "Main aapko turant uska *File ID* aur *Chat ID* nikal kar dunga.\n"
        f"{CREDENTIALS_TEXT}"
    )
    bot.send_message(message.chat.id, welcome_text, parse_mode="Markdown", disable_web_page_preview=False)

# --- HANDLER FOR DOCUMENTS & APKS ---
@bot.message_handler(content_types=['document'])
def handle_document(message):
    file_id = message.document.file_id
    send_info(message, file_id, "Document / APK")

# --- HANDLER FOR PHOTOS ---
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    # Photos contain an array of sizes, index [-1] is the highest resolution version
    file_id = message.photo[-1].file_id
    send_info(message, file_id, "Photo / Image")

# --- HANDLER FOR VIDEOS ---
@bot.message_handler(content_types=['video'])
def handle_video(message):
    file_id = message.video.file_id
    send_info(message, file_id, "Video File")

# --- HANDLER FOR AUDIO & VOICE NOTES ---
@bot.message_handler(content_types=['audio', 'voice'])
def handle_audio_voice(message):
    if message.audio:
        file_id = message.audio.file_id
        file_type = "Audio Music"
    else:
        file_id = message.voice.file_id
        file_type = "Voice Note"
    send_info(message, file_id, file_type)

# --- HANDLER FOR NORMAL TEXT MESSAGES ---
@bot.message_handler(content_types=['text'])
def handle_text(message):
    send_info(message, file_id=None, file_type="Plain Text")

# --- HANDLER FOR OTHER UNKNOWN MEDIA TYPES (Stickers, Gifs etc.) ---
@bot.message_handler(content_types=['sticker', 'video_note', 'animation'])
def handle_other_media(message):
    file_id = None
    file_type = "Unknown Media"
    
    if message.sticker:
        file_id = message.sticker.file_id
        file_type = "Sticker"
    elif message.video_note:
        file_id = message.video_note.file_id
        file_type = "Tele Bubble Video"
    elif message.animation:
        file_id = message.animation.file_id
        file_type = "GIF / Animation"
        
    send_info(message, file_id, file_type)

if __name__ == "__main__":
    print("SR7 File ID Extractor Bot Engine Started Successfully...")
    bot.infinity_polling()
