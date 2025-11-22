[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/DkWMy3yM)
[![Open in Codespaces](https://classroom.github.com/assets/launch-codespace-2972f46106e565e64193e422d61a12cf1da4916b45550586e14ef0a7c637dd04.svg)](https://classroom.github.com/open-in-codespaces?assignment_repo_id=21790305)
# Teste Construção de Algoritmos

## Questão 1

Dado um conjunto de inteiros `nums` e um inteiro `alvo`, retorne os índices dos dois números de forma que a soma deles seja o `alvo`. Você pode assumir que cada entrada terá exatamente uma solução e não pode usar o mesmo elemento duas vezes. Deverá ser construída uma função (chamada `f`) que receberá os dois argumentos `nums` e `alvo`.

### Exemplo 1

- Entrada: `nums = [2, 7, 11, 15]`, `alvo = 9`
- Saída: `(0, 1)`

### Exemplo 2

- Entrada: `nums = [3, 2, 4]`, `alvo = 6`
- Saída: `(1, 2)`

### Exemplo 3

- Entrada: `nums = [3, 3]`, `alvo = 6`
- Saída: `(0, 1)`

## Questão 2

Você tem um conjunto de inteiros `s`, que originalmente contém todos os números de 1 a n. Infelizmente, devido a um erro, um dos números em `s` foi duplicado para outro número do conjunto, o que resulta na repetição de um número e na ausência de outro número. Você recebe um lista de inteiros `nums` representando o estado dos dados desse conjunto após o erro. Encontre o número que ocorre duas vezes e o número que está faltando e retorne-os na forma de uma tupla. Deverá ser construída uma função (chamada `f`) que receberá um argumento `nums`.

### Exemplo 1

- Entrada: `nums = [1, 2, 2, 4]`
- Saída: `(2, 3)`

### Exemplo 2

- Entrada: `nums = [1, 1]`
- Saída: `(1, 2)`

## Questão 3

Construa uma função que faça uma busca em uma lista de tuplas em que tem na primeira posição um número inteiro e na segunda um nome. A função (chamada `f`) deverá retornar o nome após receber como argumentos uma lista e um número inteiro que deverá ser usado na busca pelo nome.

### Exemplo 1

- Entrada: `lista = [(18, 'Ana'), (10, 'Bruno'), (15, 'Carlos'), (3, 'Daniela')]` e `busca = 15`
- Saída: `Carlos`

### Exemplo 2

- Entrada: `lista = [(187, 'Isabela'), (13, 'João'), (199, 'Karen'), (201, 'Leonardo')]` e `busca = 199`
- Saída: `Karen`

## Questão 4

Construa uma função `f` que irá receber uma `lista` de números e retornará a soma de números pares encontrado.

### Exemplo 1

- Entrada: `lista = [2, 4, 7, 8, 10, 95]`
- Saída: `4`

## Questão 5

Escreva uma função que combine duas listas, alternando a seleção de elementos, por exemplo, [a,b,c], [1,2,3] transformando em [a,1,b,2,c,3]. Utilizar os argumento `x` e `y` como esntrada da função chamada `f`.

### Exemplo 1

- Entrada: `x = ["a", "b", "c"] e y = [1, 2, 3]`
- Saída: `["a", 1, "b", 2, "c", 3]`

## Questão 6

Escreva um programa (função `f`) que mostre todas as possibilidades de inserir +, - ou nada entre os números 1, 2, ..., 9 (nesta ordem) de forma que se o resultado for 100. Uma das combinações seriam: 1 + 2 + 3 - 4 + 5 + 6 + 78 + 9 = 100.

- Entrada: `x=100`
- Saída: `['1+2+3-4+5+6+78+9==100', '1+2+34-5+67-8+9==100', '1+23-4+5+6+78-9==100', '1+23-4+56+7+8+9==100', '12+3+4+5-6-7+89==100', '12+3-4+5+67+8+9==100', '12-3-4+5-6+7+89==100', '123+4-5+67-89==100', '123+45-67+8-9==100', '123-4-5-6-7+8-9==100', '123-45-67+89==100']`

## Questão 7

Criar uma função `f` que calcule uma regressão linear ao receber dois parâmetros `x` e `y`.

### Exemplo 1

- Entrada: `x = [-2, -2, -1, -1, 0, 0, 1, 1, 2, 2]` e `y = [0, 0, 2, 3, 4, 4, 5, 6, 8, 8]`
- Saída: `[4., 1.9]`

## Questão 8

Dado uma lista de inteiros `nums`, retorne uma lista output onde `output[i]` é o produto de todos os elementos de `nums`, exceto `nums[i]`.

### Exemplo 1

- Entrada: `nums = [1,2,4,6]`
- Saída: `[48, 24, 12, 8]`

### Exemplo 2

- Entrada: `nums = [-1, 0, 1, 2, 3]`
- Saída: `[0, -6, 0, 0, 0]`

## Questão 9

Você recebe uma lista de inteiros `prices`, onde `prices[i]` representa o preço do NeetCoin no i-ésimo dia. Você pode escolher um único dia para comprar um NeetCoin e um dia futuro diferente para vendê-lo. Retorne o lucro máximo que você pode obter. Você pode optar por não realizar nenhuma transação, caso em que o lucro será 0.

### Exemplo 1

- Entrada: `prices = [10,1,5,6,7,1]`
- Saída: `6`

Explicação: Preços de `compra[1]` e preços de `venda[4]`, lucro = 7 - 1 = 6.

### Exemplo 2

- Entrada: `prices = [10, 8, 7, 5, 2]`
- Saída: `0`

Explicação: Não é possível realizar transações lucrativas, portanto o lucro máximo é 0.

## Questão 10

Dado uma lista de inteiros `nums`, retorne `True` se algum valor aparecer mais de uma vez na lista; caso contrário, retorne `False`.

### Exemplo 1

- Entrada: `nums = [1, 2, 3, 3]`
- Saída: `True`

### Exemplo 2

- Entrada: `nums = [1, 2, 3, 4]`
- Saída: `False`