import json
import random
try:
    with open("historico.json", "r") as arquivo:
        historico = json.load(arquivo)
except FileNotFoundError:
    historico = []
titulo = "SORTE DO DIA" 
mensagem = ['Deploy feito. Que Deus faça o resto', 'Carregando sorte… 2%… 2%… ainda 2%…','if (sorte == false) { tentaDeNovo(); }','Erro 404: azar não encontrado.', 'Siga o coelho. Ele também não sabe onde vai.']
numero_sorte = random.randint(1, 100)
mensagem_sorteada = random.choice(mensagem)
nome = input("Olá, sou o Oraculo, digite seu nome: ")
presagio_ruim = "tera um dia assombrado que pena"
presagio_bom = "tera um dia brilhante"

print (titulo)
print (f"{nome}, {presagio_bom if numero_sorte > 30 else presagio_ruim} seu número da sorte é: {numero_sorte} \nConselho: {mensagem_sorteada}")
consulta = {
    "nome": nome,
    "numero": numero_sorte,
    "conselho": mensagem_sorteada
}

historico.append(consulta)

with open("historico.json", "w") as arquivo:
    json.dump(historico, arquivo, indent=4)