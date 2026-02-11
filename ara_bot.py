import discord
from anthropic import Anthropic
import os

# Initialize clients
discord_client = discord.Client(intents=discord.Intents.default())
anthropic_client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

@discord_client.event
async def on_ready():
    print(f'{discord_client.user} is now online')

@discord_client.event
async def on_message(message):
    # Don't respond to ourselves
    if message.author == discord_client.user:
        return
    
    # Check if bot was mentioned or if it's a DM
    is_mentioned = discord_client.user in message.mentions
    is_dm = isinstance(message.channel, discord.DMChannel)
    
    if not (is_mentioned or is_dm):
        return
    
    # Get the message content (remove bot mention if present)
    content = message.content
    if is_mentioned:
        content = content.replace(f'<@{discord_client.user.id}>', '').strip()
    
    # Show typing indicator while processing
    async with message.channel.typing():
        try:
            # Call Claude API
            response = anthropic_client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                messages=[{
                    "role": "user",
                    "content": content
                }]
            )
            
            # Extract response text
            reply = response.content[0].text
            
            # Discord has 2000 char limit, split if needed
            if len(reply) <= 2000:
                await message.reply(reply)
            else:
                # Split into chunks
                chunks = [reply[i:i+2000] for i in range(0, len(reply), 2000)]
                for chunk in chunks:
                    await message.channel.send(chunk)
                    
        except Exception as e:
            await message.reply(f"Error: {str(e)}")

# Run the bot
discord_client.run(os.environ.get("DISCORD_BOT_TOKEN"))
