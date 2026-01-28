print('processo seletivo')
print()
#Esse código analisa as informações do usuário, para comprovar se este estaria apto para o suposto processo. 
#O usuário deve ser maior de 18 anos, falar 2 ou mais idiomas e saber 2 ou mais linguagens de programação.

idade=int(input('olá! digite suas idade: '))
linguagem=int(input('digite quantas linguagens de programação você conhece: '))
idiomas=int(input('digite quantas idiomas você conhece: '))
print()
if idade>=18 and linguagem>=2 and idiomas>=2:
  print('Seu resultado: Apto para processo! Parabéns🥳')
elif idade<18:
  print('Seu resultado: Naõ apto para processo!')
  print('Motivo: Idade menor que 18 anos')
elif linguagem<2:
  print('Seu resultado: Não apto para processo!')
  print('Motivo: Quantidade de linguagens conhecidas menor que o nescessario')
elif idiomas<2:
  print('Seu resultado: Não apto para processo!')
  print('Motivo: Quantidade de idiomas falados menor que o nescessario')
