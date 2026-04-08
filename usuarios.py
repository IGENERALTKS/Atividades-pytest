cont =0

pessoas ={  'Marcos':4321, 
            'Pedro':1111}

meu_dic_1 = dict(nome ="Matias",senha = 1234, CPF = 81920747, email = "matias@gmail.com", telefone = 429887776445)
  
print(meu_dic_1.get("nome"))

def ver_cpf(c):
        if c == meu_dic_1.get("CPF"):
            cont =0 
            print (cont) # print da contagem
            return "cpf correto"
            
        else:
            cont +=1
            print(c) # print do nome recebido para saber se o ciclo está correto
            print (cont)

        if cont >= 3:
            cont =0
            print (cont)
            print("cpf incorreto")
            return "cpf incorreto"

def ver_pessoas(a):
    global cont
    for i in pessoas:
        #print(f"{i} e {pessoas[i]}") # print para saber em qual ciclo está
        if a == i:
            cont =0 
            print (cont) # print da contagem
            return "usuário correto"
            
        else:
            cont +=1
            print(a) # print do nome recebido para saber se o ciclo está correto
            print (cont)

        if cont >= 3:
            cont =0
            print (cont)
            print("usuário incorreto")
            return "usuário incorreto"
            
def ver_senhas(b):
    global cont
    for i in pessoas:
        print(f"{i} e {pessoas[i]}") # print para saber em qual ciclo está
        if b == pessoas[i]:
            cont =0 
            print (cont) # print da contagem
            return "senha correta"
            
        else:
            cont +=1
            print(b) # print da senha recebida para saber se o ciclo está correta
            print (cont)

        if cont >= 3:
            cont =0
            print (cont)
            print("senha incorreta")
            return "senha incorreta"
            