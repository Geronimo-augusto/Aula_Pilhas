Strings = ["1 10", "1 15", "1 13", "3", "3", "2", "3","2","3"]


[10]
[10,15]
[10,15,13]
[15]
[15,15]
[10,15]
[15,15,15]
[10]
[15,15,15,10]


def ope(ops):
    pilha = []
    maiores = []
    for o in ops:
        seq = o.split(" ")

        if seq[0] == "1":
            num = int(seq[1])
            if pilha == []:
                max_novo = num
            else:
                max_antigo = pilha[-1]  
                max_novo = max([max_antigo, num])
            pilha.append(max_novo)

        elif seq[0] == "2":
            pilha.pop()
        elif seq[0] == "3": 
            maiores.append(pilha[-1])

    return pilha, maiores

# print( ope(Strings))



def arrancar(p1,p2,p3):
    p1.reverse()
    p2.reverse()
    p3.reverse()
    soma1 = sum(p1)
    soma2 = sum(p2)
    soma3 = sum(p3)

    tamanho_pilhas = (soma1*2)-(soma2+soma3)
    while tamanho_pilhas != 0:
        
        p1.pop()
        p2.pop()
        p3.pop()
        
        soma1 = sum(p1)
        soma2 = sum(p2)
        soma3 = sum(p3)


    print(tamanho_pilhas)
    print(soma1)
    print(soma2)
    print(soma3)
    return soma1

pilha1 = [3,2,1,1,1,]
pilha2 = [4,3,2]
pilha3 = [1,1,4,1]

assert arrancar(pilha1,pilha2,pilha3) == 5



