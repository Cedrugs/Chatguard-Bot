# Chatguard Bot

[![Python Version](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/release/python-3120/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A simple Discord bot that uses an API to detect and delete toxic messages from your server.

## Features

- **Real-time Message Scanning:** Monitors messages in real-time.
- **Toxicity Detection:** Uses an external API to determine if a message is toxic.
- **Automatic Deletion:** Deletes messages that are flagged as toxic.
- **User Warning:** Sends a warning to the user who sent the toxic message.

## Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/Cedrugs/Chatguard-Bot.git
   cd Chatguard-Bot
   ```

2. **Create a virtual environment and activate it:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install the dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file and add your Discord bot token:**

   ```
   DISCORD_BOT_TOKEN=your_bot_token
   ```

## Usage

Run the bot with the following command:

```bash
python3 main.py
```

## Docker

You can also run the bot using Docker.

### Build the image

```bash
docker build -t chatguard-bot .
```

### Run with Docker Compose

```bash
docker-compose up -d
```
