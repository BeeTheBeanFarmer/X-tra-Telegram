# X-tra Telegram Usage Guide

## Table of Contents
1. [What is X-tra Telegram?](#what-is-x-tra-telegram)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [Configuration](#configuration)
5. [Getting Started](#getting-started)
6. [Basic Commands](#basic-commands)
7. [Available Plugins](#available-plugins)
8. [Creating Custom Plugins](#creating-custom-plugins)
9. [Troubleshooting](#troubleshooting)
10. [Support](#support)

---

## What is X-tra Telegram?

X-tra Telegram is a modular Telegram userbot based on Telethon. A userbot is an automated program that runs on your Telegram account, allowing you to automate tasks, add custom commands, and extend Telegram's functionality.

**Important:** This userbot runs on your personal Telegram account. Use responsibly and be aware of [Telegram's Terms of Service](https://telegram.org/tos).

---

## Prerequisites

Before installing X-tra Telegram, you need:

1. **Telegram API Credentials**
   - Visit [my.telegram.org](https://my.telegram.org)
   - Log in with your phone number
   - Go to "API Development Tools"
   - Create a new application
   - Note down your `APP_ID` and `API_HASH`

2. **String Session** (for Heroku/Cloud deployment)
   - Run `python3 telesetup.py` locally to generate your session string
   - This authenticates the bot with your Telegram account

3. **Python 3.7+** (for local installation)

---

## Installation

### Method 1: Heroku Deployment (Recommended for Beginners)

The easiest way to deploy X-tra Telegram is using Heroku:

1. Click the Deploy to Heroku button in the [README](README.md)
2. Create a Heroku account if you don't have one
3. Fill in the required environment variables:
   - `APP_ID` - Your Telegram API ID
   - `API_HASH` - Your Telegram API Hash
   - `STRING_SESSION` - Generate using `python3 telesetup.py`
4. Click "Deploy App"
5. Wait for deployment to complete

### Method 2: Local Installation

For advanced users who want to run the bot locally:

1. **Clone the repository**
   ```bash
   git clone https://github.com/Total-Noob-69/X-tra-Telegram.git
   cd X-tra-Telegram
   ```

2. **Install dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Configure environment variables**
   - Edit `userbot/uniborgConfig.py` at [Line 111](https://github.com/Total-Noob-69/X-tra-Telegram/blob/master/userbot/uniborgConfig.py#L111)
   - Add your variables directly in the config file

4. **Generate session**
   ```bash
   python3 telesetup.py
   ```

5. **Start the userbot**
   ```bash
   python3 -m userbot
   ```

---

## Configuration

### Mandatory Variables

Only two environment variables are **required** for the bot to function:

- `APP_ID` - Get from [my.telegram.org](https://my.telegram.org)
- `API_HASH` - Get from [my.telegram.org](https://my.telegram.org)

### Optional Variables

Enhance your userbot with these optional configurations:

| Variable | Description | Default |
|----------|-------------|---------|
| `STRING_SESSION` | Session string for cloud deployment | None |
| `TEMP_DOWNLOAD_DIRECTORY` | Download location | `./userbot/DOWNLOADS/` |
| `MAX_FLOOD_IN_P_M_s` | Max PM messages before auto-block | 3 |
| `OCR_SPACE_API_KEY` | For OCR functionality ([Get Key](https://ocr.space/ocrapi)) | None |
| `REM_BG_API_KEY` | For background removal ([Get Key](https://www.remove.bg/)) | None |
| `GITHUB_ACCESS_TOKEN` | For git commit plugin | None |
| `GIT_REPO_NAME` | Your repo (e.g., username/repo) | None |
| `LYDIA_API_KEY` | For Lydia AI chatbot ([Guide](https://telegra.ph/Lydia-09-05)) | None |
| `TG_BOT_TOKEN_BF_HER` | Bot token for inline buttons | None |
| `TG_BOT_USER_NAME_BF_HER` | Bot username for inline features | None |
| `DOWNLOAD_PFP_URL_CLOCK` | Profile pic URL for autopic module | None |
| `TZ` | Timezone ([Find yours](http://www.timezoneconverter.com/cgi-bin/findzone.tzc)) | `Asia/Kolkata` |

### Heroku-Specific Variables

Leave these as default when deploying to Heroku:

- `ENV` - Set to `ANYTHING` to enable Heroku mode
- `CHROME_BIN` - Path to Chrome binary
- `CHROME_DRIVER` - Path to ChromeDriver

---

## Getting Started

### First Steps After Installation

1. **Verify the bot is running**
   - Open any Telegram chat
   - Send `.alive` command
   - You should see a response confirming the bot is active

2. **Check response time**
   - Send `.ping`
   - See the bot's response time in milliseconds

3. **Explore available commands**
   - Send `.help` to see all available plugins
   - Send `.help plugin_name` to see commands for a specific plugin

### Understanding Commands

All userbot commands start with a dot (`.`) followed by the command name:

```
.commandname [arguments]
```

For example:
- `.alive` - Check if bot is running
- `.help` - Show all commands
- `.ping` - Check response time

---

## Basic Commands

Here are some essential commands to get you started:

### System Commands

- `.alive` - Check if the userbot is running
- `.ping` - Check bot response time
- `.help` - Display all available commands
- `.help <plugin>` - Show commands for a specific plugin

### Admin Commands

- `.promote <user>` - Promote a user to admin
- `.demote <user>` - Demote an admin
- `.ban <user>` - Ban a user from the group
- `.unban <user>` - Unban a user
- `.mute <user>` - Mute a user
- `.unmute <user>` - Unmute a user

### Utility Commands

- `.afk <reason>` - Set yourself as AFK (Away From Keyboard)
- `.carbon <text>` - Create a carbon code screenshot
- `.google <query>` - Search Google
- `.img <query>` - Search for images
- `.weather <location>` - Get weather information

### Fun Commands

- `.meme` - Generate a random meme
- `.spam <count> <text>` - Spam a message
- `.decide` - Make a random decision

For a complete list of commands, use `.help` or explore the [plugins directory](userbot/plugins/).

---

## Available Plugins

X-tra Telegram includes numerous plugins for various functionalities:

- **admin.py** - Admin management commands
- **afk.py** - Away From Keyboard functionality
- **android.py** - Android-related utilities
- **carbon.py** - Create code screenshots
- **currency.py** - Currency conversion
- **dictionary.py** - Word definitions
- **eval.py** - Execute Python code
- **filters.py** - Auto-reply filters
- **gDrive.py** - Google Drive integration
- **github.py** - GitHub utilities
- **google.py** - Google search
- **images.py** - Image search and manipulation
- **lydia.py** - AI chatbot
- **memes.py** - Meme generation
- **music.py** - Music download
- **ocr.py** - Optical Character Recognition
- **pmpermit.py** - PM permission system
- **spam.py** - Spam commands
- **weather.py** - Weather information

...and many more! Check the [userbot/plugins/](userbot/plugins/) directory for all available plugins.

---

## Creating Custom Plugins

### Plugin Structure

Creating custom plugins is easy. All plugins are automatically imported, so you don't need manual imports.

### Basic Plugin Template

```python
# No imports needed - command, bot, and Var are automatically available

@command(pattern="^.mycommand", outgoing=True)
async def my_custom_command(event):
    """Description of what this command does"""

    # Check if message is forwarded
    if event.fwd_from:
        return

    # Your command logic here
    await event.edit("**Hello from my custom command!**")
```

### Plugin Example: Simple Greeting

```python
@command(pattern="^.greet(?: |$)(.*)", outgoing=True)
async def greet_user(event):
    """Greet someone - Usage: .greet [name]"""
    if event.fwd_from:
        return

    name = event.pattern_match.group(1)
    if name:
        await event.edit(f"Hello, {name}! Welcome!")
    else:
        await event.edit("Hello! Please provide a name.")
```

### Adding Your Plugin

1. Create a new `.py` file in `userbot/plugins/`
2. Write your command using the template above
3. Restart the userbot
4. Your command is now available!

### Plugin Development Guide

For more details on plugin development, check:
- [Plugin README](userbot/plugins/README.md)
- [External Guide](https://how2techy.com/x-tra-userbot-plugin-guide-part1/)

---

## Troubleshooting

### Common Issues

**Bot Not Responding**
- Verify `APP_ID` and `API_HASH` are correct
- Check if the bot is running (check Heroku logs or local terminal)
- Ensure you're using the correct command prefix (`.`)

**ApiIdPublishedFloodError**
- You must use your own `APP_ID` and `API_HASH`
- Don't use publicly shared credentials

**Commands Not Working**
- Make sure commands start with a dot (`.`)
- Check if the plugin is loaded: `.help`
- Verify the command syntax: `.help plugin_name`

**Session Expired**
- Regenerate your session string with `python3 telesetup.py`
- Update the `STRING_SESSION` variable

### Getting Logs

**Heroku Deployment**
```bash
heroku logs --tail -a your-app-name
```

**Local Installation**
Check the terminal output where you started the bot.

---

## Support

### Official Resources

- **Telegram Support Group:** [XtraTgChat](https://t.me/XtraTgChat)
- **Updates Channel:** [XtraTgBot](https://t.me/XtraTgBot)
- **External Guide:** [How2Techy Guide](https://how2techy.com/x-tra-userbot-plugin-guide-part1/)

### Contributing

Contributions are welcome! If you've created a useful plugin or fixed a bug:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## Important Notes

- **Use Responsibly:** This userbot can automate actions on your Telegram account. Use it responsibly and follow Telegram's Terms of Service.
- **Security:** Never share your `APP_ID`, `API_HASH`, or `STRING_SESSION` with anyone.
- **Rate Limits:** Telegram has rate limits. Avoid spamming or excessive automation to prevent account restrictions.
- **Backup:** Keep a backup of your session file and important data.

---

## License

Check the [LICENSE](LICENSE) file for licensing information.

## Credits

- Original creator: [SnapDragon](https://t.me/snapdragon)
- Fork maintainer: ANUBIS
- Based on [Telethon](https://github.com/LonamiWebs/Telethon)

---

**Happy Botting!** 🤖
