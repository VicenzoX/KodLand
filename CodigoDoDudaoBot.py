import discord
import discord.ext.commands as commands
import random

permition = discord.Intents.default()
permition.members = True
permition.message_content = True

coco = commands.Bot(intents=permition, command_prefix='!')

@coco.command()
async def Oi(ctx):
    await ctx.send('Oi seu moggado')

@coco.command()
async def Dudao(ctx):
    await ctx.send('Eu mesmo')

@coco.command()
async def joined(ctx, member: discord.Member):
  
  if member.joined_at is None:
        await ctx.send(f'{member} não tem aura.')
  else:
        await ctx.send(f'{member} entrou {discord.utils.format_dt(member.joined_at)}')
@coco.command()
async def NumeroMagico(ctx):
    numeroResenha = random.randint(1,100)
    if numeroResenha != 67:
        await ctx.send("Seu numero magico eh "+str(numeroResenha))
    else:
        await ctx.send("Seu numero magico eh... ehh... Six.. Six... SIIIXXX SEEEVENNN 676767676767676767676767676767676767676767676767")


coco.run("Shhhhh")
