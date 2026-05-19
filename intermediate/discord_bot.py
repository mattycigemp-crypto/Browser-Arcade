import discord
import os

# To run this, you need to install discord.py: pip install discord.py
# And set your bot token as an environment variable or hardcode it below.

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        # Don't respond to ourselves
        if message.author == self.user:
            return

        if message.content == 'ping':
            await message.channel.send('pong')
            
        elif message.content.startswith('!joke'):
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs.",
                "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
                "There are 10 types of people in the world: those who understand binary, and those who don't."
            ]
            import random
            await message.channel.send(random.choice(jokes))
            
        elif message.content.startswith('!roll'):
            import random
            result = random.randint(1, 20)
            await message.channel.send(f'{message.author.name} rolled a d20 and got a **{result}**!')

if __name__ == "__main__":
    intents = discord.Intents.default()
    intents.message_content = True

    client = MyClient(intents=intents)
    
    # Replace 'YOUR_TOKEN_HERE' with your actual bot token
    TOKEN = os.getenv('DISCORD_TOKEN', 'YOUR_TOKEN_HERE')
    
    if TOKEN == 'YOUR_TOKEN_HERE':
        print("Please replace 'YOUR_TOKEN_HERE' with a valid Discord bot token to run this script.")
    else:
        client.run(TOKEN)
