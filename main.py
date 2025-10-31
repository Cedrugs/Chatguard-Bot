from dotenv import load_dotenv

import hikari
import lightbulb
import os
import httpx

load_dotenv()

intents = hikari.Intents.ALL

bot = hikari.GatewayBot(os.getenv("DISCORD_BOT_TOKEN"), intents=intents)
client = lightbulb.client_from_app(bot)

bot.subscribe(hikari.StartingEvent, client.start)


@bot.listen()
async def detect(event: hikari.MessageCreateEvent):
    if (event.is_bot):
        return

    async with httpx.AsyncClient() as client:
        response = await client.post(
            url="https://api.chatguard.cedrugs.app/v1/predict",
            json={
                "text": str(event.content),
                "treshold": 0.5
            }
        )

        data = response.json()

        print(data)
        if data["label"] == "toxic":
            await event.message.delete()
            await event.message.respond(
                "Please remember to respect other members. Further toxic behavior will result in a more serious punishment"
            )

bot.run()
