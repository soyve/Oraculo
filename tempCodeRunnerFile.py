import random
titulo = "SORTE DO DIA" 
mensagem = ['Deploy feito. Que Deus faça o resto', 'Carregando sorte… 2%… 2%… ainda 2%…','if (sorte == false) { tentaDeNovo(); }','Erro 404: azar não encontrado.', 'Siga o coelho. Ele também não sabe onde vai.']
numero_sorte = random.randint(1, 100)
mensagem_sorteada = random.choice(mensagem)
nome = input("Digite seu nome: ")   
print (titulo)
print (mensagem_sorteada)
print (f"{nome}, seu número da sorte é: {numero_sorte}")