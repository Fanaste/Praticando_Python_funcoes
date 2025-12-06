'''
Exercício 1)
Julia é professora e precisa de um programa para ajudar seus alunos a calcularem suas idades com base no ano de nascimento. Sua tarefa é criar uma função que receba o ano de nascimento e o ano atual e retorne à idade correspondente.

resolução:

def idade_atual():
    ano_nascimento = int(input('Digite o ano de nascimento: ')) 
    ano_atual = int(input('Digite o ano atual: '))
    
    idade = ano_atual - ano_nascimento
    print(f'A idade é de {idade}.')
    
idade_atual()

resolução secundária e melhor:

def calcular_idade(ano_nascimento, ano_atual): 
    return ano_atual - ano_nascimento 
 
nascimento = int(input("Digite o ano de nascimento: ")) 
atual = int(input("Digite o ano atual: ")) 
idade = calcular_idade(nascimento, atual) 
print(f"A idade é {idade} anos.")


Exercício 2) Sara está participando de um concurso de escrita, e uma das regras exige que cada palavra de seu texto tenha um limite máximo de caracteres.

Ajude Sara criando uma função que receba uma palavra e exiba a quantidade de caracteres.

Resolução:

palavra = input('Digite uma palavra: ')
quantidade = len(palavra)

def quantidade_caracteres(quantidade):
    print(f'Essa palavra tem {quantidade} caracteres')

quantidade_caracteres(quantidade)



def contar_caracteres(palavra): 
    return len(palavra) 
 
texto = input("Digite uma palavra: ") 
print(f"Essa palavra tem {contar_caracteres(texto)} caracteres.")

Exercício 3)
Beatriz está desenvolvendo um sistema de atendimento para um site de serviços. Ela deseja criar um programa que exiba uma saudação personalizada dependendo da hora do dia que o usuário acessa a plataforma. O sistema deverá ter a seguinte regra:

Se for antes das 12h, exibir "Bom dia";

Entre 12h e 18h, exibir "Boa tarde";

Após 18h, exibir "Boa noite".

Resolução:

def saudacao(horario):
    
    if hora < 12:
        print("Bom dia")
    elif 12 <= hora < 18:
        return "Boa tarde"
    else:
        return "Boa noite"

hora = int(input('Digite sua hora de acesso (0-23h): '))
saudacao(hora)


Exercício 4)
Pedro está criando um sistema de cadastro de produtos para sua loja e percebeu que todos os números de telefone dos clientes estão armazenados como strings. No entanto, para facilitar buscas e validações, ele precisa que esses números sejam tratados como inteiros.

Dado o seguinte código com uma lista de números de telefone armazenados incorretamente como str, faça duas funções, uma que converte os tipos para inteiro e outra que verifica se a conversão foi feita corretamente e todos os números de telefone são inteiros:

Resolução:



def converter_telefones(lista):  

   return [int(telefone) for telefone in lista] 

def verifica_tipos(lista):  

   for num in lista:  

       if not isinstance(num, int):  

           return "Erro na conversão."  

   return "Todos os números foram convertidos corretamente!" 

telefones = ["11987654321", "21912345678", "31987654321", "11911223344"] 

telefones_convertidos = converter_telefones(telefones) 

print(verifica_tipos(telefones_convertidos)) 


Exercício 5)
Carlos trabalha em um comércio e precisa saber o valor total de vendas realizadas no dia. As vendas são informadas em uma única linha separadas por espaços.

Sua tarefa é criar um programa que receba essa linha, converta os valores para números e exiba o total.

Resolução:



valores_vendas = input('Digite os valores das vendas: ')

def conversao():
    lista_nova = valores_vendas.split(" ")
    lista_nova = list(map(int, lista_nova))
    return lista_nova
    
def soma():
    lista_convertida = conversao()
    total = sum(lista_convertida)
    return total
    
print(f'O total de vendas foi: {soma()}')


Exercício 6)

Lucas está desenvolvendo um sistema para gerar relatórios financeiros e precisa filtrar apenas os valores pares de uma lista de números informada pelo usuário.

Crie um programa que receba uma lista de números e exiba apenas os pares usando a função filter().

Resolução:


valores_digitados = input('Digite os números separados por espaço: ')

def conversao():
    lista_numero = valores_digitados.split(" ")
    lista_numero = list(map(int, lista_numero))
    return lista_numero

nova_lista = conversao()

def pares(x):
    if x % 2 == 0:
        return True
    else:
        return False

lista_nova = filter(pares, nova_lista)
print("Números pares:", *lista_nova)

'''

