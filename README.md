# 🎬 MediaHelper Telegram Bot

A powerful Telegram bot that allows users to download videos, extract audio (MP3), and identify music from social media links.

---

## 🚀 Features

### 🎥 1. Video Downloader

* Download videos from popular platforms (YouTube, TikTok, Instagram, etc.)
* Fast and easy to use
* Sends the video directly in Telegram

### 🎵 2. Audio Extractor (MP3)

* Extract audio from any video link
* Converts video to high-quality MP3 format
* Perfect for music lovers

### 🎶 3. Music Recognition

* Detects music used in videos
* Identifies song title and artist
* Provides a link to the full version (when available)

---

## 🔒 Subscription System

* Users must join a Telegram channel before using the bot
* The bot automatically checks subscription status
* Prevents unauthorized usage

---

## 📩 Admin Contact

* Built-in **"Contact Admin"** button
* Redirects users directly to the admin’s Telegram profile

---

## 🎨 User-Friendly Interface

* Clean and modern design
* Inline keyboard buttons for easy navigation
* Clear instructions for first-time users

---

## ⚙️ Technologies Used

* **Python**
* **python-telegram-bot**
* **yt-dlp** (video & audio downloading)
* **AudD API** (music recognition)
* **FFmpeg** (audio processing)

---

## 📁 Project Structure

```
media_bot/
│
├── main.py              # Main bot logic
├── downloader.py        # Video & audio downloader
├── recognizer.py        # Music recognition module
├── config.py            # Configuration (tokens, usernames)
├── requirements.txt     # Dependencies
└── downloads/           # Temporary storage for files
```

---

## 🛠 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/media_bot.git
cd media_bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the bot

Edit `config.py`:

```python
TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
ADMIN_USERNAME = "YourAdminUsername"
CHANNEL_USERNAME = "YourChannelUsername"
AUDD_API_TOKEN = "YOUR_AUDD_API_TOKEN"
```

---

## ▶️ Run the Bot

```bash
python main.py
```

---

## 🧠 How It Works

1. User starts the bot with `/start`
2. Bot asks user to join a channel
3. After verification, user sends a video link
4. Bot provides options:

   * Download Video
   * Extract MP3
   * Identify Music
5. Bot processes and sends the result

---

## 🗑 Temporary File Handling

* All downloaded files are stored in the `downloads/` folder
* Files are automatically deleted after being sent to the user
* Helps save server storage

---

## ⚠️ Disclaimer

This bot is intended for **educational and personal use only**.
Downloading content from certain platforms may violate their terms of service.

---

## 💡 Future Improvements

* User statistics dashboard
* Premium features (faster downloads, higher quality)
* Multi-language support
* Cloud storage integration

---

## 👨‍💻 Author

Developed by **Abduvohid**

---

## ⭐ Support

If you like this project:

* Give it a ⭐ on GitHub
* Share it with your friends

---

Enjoy using the bot! 🚀
