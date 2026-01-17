# X-tra Telegram Userbot

A modular Telegram userbot based on Telethon with extensive plugin support.

## Quick Links

- **[Complete Usage Guide](USAGE.md)** - Comprehensive documentation for setup and usage
- **[Plugin Development Guide](https://how2techy.com/x-tra-userbot-plugin-guide-part1/)** - Learn to create custom plugins
- **[Telegram Support](https://t.me/XtraTgChat)** - Get help and support
- **[Updates Channel](https://t.me/XtraTgBot)** - Stay updated with latest changes

## Features

- 100+ built-in plugins for various functionalities
- Modular architecture - easy to add/remove plugins
- Admin management tools
- Media manipulation (carbon, memes, stickers)
- Utility commands (weather, currency, dictionary)
- Google Drive integration
- OCR and image processing
- AI chatbot (Lydia)
- Customizable and extendable

## Installation

### Quick Deploy (Recommended)

Deploy to Heroku in one click:

[![Deploy To Heroku](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy)

### Local Installation

For detailed local installation instructions, see the [Usage Guide](USAGE.md#installation).


## Configuration

### Required Variables

Only **2 variables** are mandatory to run the userbot:

| Variable | Description | Get From |
|----------|-------------|----------|
| `APP_ID` | Your Telegram API ID | [my.telegram.org](https://my.telegram.org) |
| `API_HASH` | Your Telegram API Hash | [my.telegram.org](https://my.telegram.org) |

### Configuration Methods

**For Heroku:**
- Set environment variables in the Heroku dashboard during deployment
- No need to modify config files

**For Local Installation:**
- Edit `userbot/uniborgConfig.py` at [Line 111](https://github.com/Total-Noob-69/X-tra-Telegram/blob/master/userbot/uniborgConfig.py#L111)
- Add your variables directly in the configuration file

### Optional Variables

For additional features and integrations, see the complete list of [optional configuration variables](USAGE.md#configuration) in the Usage Guide.

## Getting Started

Once deployed and configured:

1. **Test the bot**: Send `.alive` in any chat to verify the bot is running
2. **Check commands**: Use `.help` to see all available commands
3. **Explore plugins**: Use `.help <plugin_name>` for specific plugin commands
4. **Customize**: Add your own plugins in the `userbot/plugins/` directory

For detailed usage instructions, command references, and examples, see the [Complete Usage Guide](USAGE.md).

## Contributing

Contributions are welcome! If you want to improve X-tra Telegram:

1. Fork this repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Important Warnings

- **Use Responsibly**: This bot operates on your personal Telegram account
- **Terms of Service**: Follow [Telegram's ToS](https://telegram.org/tos) to avoid account restrictions
- **Security**: Never share your API credentials or session strings
- **Rate Limits**: Avoid excessive automation to prevent account bans

## Credits

- Original Creator: [SnapDragon](https://t.me/snapdragon)
- Fork Maintainer: ANUBIS
- Built with: [Telethon](https://github.com/LonamiWebs/Telethon)

## License

See [LICENSE](LICENSE) for details.

---

**Note**: FORK AT YOUR OWN RISK. For comprehensive documentation, visit the [Usage Guide](USAGE.md) or [How2Techy](https://how2techy.com/x-tra-userbot-plugin-guide-part1/).
