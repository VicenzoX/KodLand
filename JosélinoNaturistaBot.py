import discord.ext.commands as commands
import random, os, discord


permition = discord.Intents.default()
permition.members = True
permition.message_content = True

questions = ["Qual lixo que se joga coisas perecíveis?", "Qual lixo que se joga coisas recicláveis?", "Qual lixo que se joga coisas orgânicas?", "Qual lixo que se joga coisas inorgânicas?", "Quais habitos NÂO são boms para o meio ambiente?", "Que habitos que reduzem a poluição é produção de lixo no planeta?"]
tips = ["Não jogue lixo na rua", "Não jogue lixo em rios e mares", "Não jogue lixo em florestas", "Não jogue lixo em praias", "Não jogue lixo em lagos", "Não jogue lixo em parques", "Não jogue lixo em praças", "Não jogue lixo em terrenos baldios", "Não jogue lixo em terrenos públicos", "Não jogue lixo em terrenos privados", "Evite ao maximo comprar produtos que venham com embalagens de plástico", "Não jogue oleo de cozinha na pia!"]

Commando = commands.Bot(intents=permition, command_prefix='*')

@Commando.command()
async def pergunta_naturista(ctx):
    await ctx.send(random.choice(questions))

@Commando.command()
async def dica_naturista(ctx):
    await ctx.send(random.choice(tips))


@Commando.command()
async def commandos(ctx):
    await ctx.send("Aqui algums commandos: \n*pergunta_naturista\n*dica_naturista\n*arvore")

@Commando.command()
async def arvore(ctx):
    image = open(f"BotNaturistaResenhudo/tree.png", "rb")
    imageSend = discord.File(image)
    image.close()
    await ctx.send("😭 Arvore auruda",file = imageSend)


Commando.run("token aqui")
