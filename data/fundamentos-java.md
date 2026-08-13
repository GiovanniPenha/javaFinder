# Fundamentos de Java

## O que é Java?

Java é uma linguagem de programação de propósito geral, orientada a objetos e projetada para permitir que aplicações sejam executadas em diferentes plataformas por meio da Java Virtual Machine (JVM).

Java é utilizada no desenvolvimento de diferentes tipos de aplicações, incluindo sistemas corporativos, aplicações web, aplicações desktop e aplicações para outros ambientes.

## Características importantes

- **Orientação a objetos:** permite organizar o código utilizando classes e objetos.
- **Portabilidade:** programas Java são compilados para bytecode, que pode ser executado pela JVM em diferentes sistemas.
- **Tipagem estática:** os tipos das variáveis são definidos e verificados durante a compilação.
- **Gerenciamento automático de memória:** a JVM possui um mecanismo de coleta de lixo (Garbage Collector) responsável por liberar memória que não está mais sendo utilizada.

## Estrutura básica de um programa Java

Um programa Java pode ser organizado em classes. Uma classe pode conter métodos e outros elementos que definem o comportamento e os dados utilizados pela aplicação.

Um exemplo simples:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Olá, mundo!");
    }
}
```

### Entendendo o exemplo

- `public class Main` define uma classe chamada `Main`.
- `public static void main(String[] args)` é o método principal, utilizado como ponto de entrada de uma aplicação Java.
- `System.out.println()` exibe uma mensagem no console.
- As chaves `{ }` delimitam blocos de código.
- O ponto e vírgula `;` é utilizado ao final de determinadas instruções.

O método `main` permite que a JVM saiba onde iniciar a execução de uma aplicação Java.

### Convenções básicas

Por convenção, nomes de classes normalmente utilizam **PascalCase**, como `MinhaClasse`, enquanto métodos e variáveis normalmente utilizam **camelCase**, como `calcularMedia`.

## Variáveis e tipos de dados

Uma variável é um espaço utilizado para armazenar um valor que pode ser utilizado durante a execução de um programa. Em Java, cada variável possui um tipo, que determina quais valores ela pode armazenar.

### Tipos primitivos básicos

Os tipos mais comuns para quem está começando são:

| Tipo | Descrição | Exemplo |
|---|---|---|
| `int` | Números inteiros | `int idade = 25;` |
| `double` | Números decimais | `double altura = 1.80;` |
| `boolean` | Verdadeiro ou falso | `boolean ativo = true;` |
| `char` | Um único caractere | `char inicial = 'G';` |

Também existem outros tipos primitivos, como `byte`, `short`, `long` e `float`.

### Declaração e atribuição

Uma variável pode ser declarada informando seu tipo e seu nome:

```java
int idade;
```

Depois, um valor pode ser atribuído:

```java
idade = 25;
```

Também é possível declarar e atribuir um valor em uma única instrução:

```java
int idade = 25;
```

O valor armazenado em uma variável pode ser alterado durante a execução:

```java
int idade = 25;
idade = 26;
```

Nesse caso, a variável `idade` passa a armazenar o valor `26`.

### String

`String` é uma classe utilizada para representar sequências de caracteres. Embora seja muito utilizada para armazenar textos, ela não é um tipo primitivo.

```java
String nome = "Java";
```

## Operadores

Operadores são símbolos utilizados para realizar operações com valores e variáveis.

### Operadores aritméticos

São utilizados para realizar operações matemáticas básicas.

| Operador | Operação | Exemplo |
|---|---|---|
| `+` | Adição | `10 + 5` resulta em `15` |
| `-` | Subtração | `10 - 5` resulta em `5` |
| `*` | Multiplicação | `10 * 5` resulta em `50` |
| `/` | Divisão | `10 / 5` resulta em `2` |
| `%` | Resto da divisão | `10 % 3` resulta em `1` |

Exemplo:

```java
int a = 10;
int b = 5;

int soma = a + b;
int diferenca = a - b;
int produto = a * b;
int divisao = a / b;
```

### Operadores relacionais

São utilizados para comparar valores. O resultado de uma comparação é um valor booleano (`true` ou `false`).

| Operador | Significado | Exemplo |
|---|---|---|
| `==` | Igual a | `idade == 18` |
| `!=` | Diferente de | `idade != 18` |
| `>` | Maior que | `idade > 18` |
| `<` | Menor que | `idade < 18` |
| `>=` | Maior ou igual a | `idade >= 18` |
| `<=` | Menor ou igual a | `idade <= 18` |

Exemplo:

```java
int idade = 20;

boolean maiorDeIdade = idade >= 18;
```

Nesse caso, `maiorDeIdade` receberá o valor `true`.

### Operadores lógicos

São utilizados para combinar ou inverter condições.

| Operador | Significado |
|---|---|
| `&&` | E — as duas condições precisam ser verdadeiras |
| `||` | OU — pelo menos uma condição precisa ser verdadeira |
| `!` | NÃO — inverte o valor lógico |

Exemplo:

```java
int idade = 20;
boolean possuiDocumento = true;

boolean podeEntrar = idade >= 18 && possuiDocumento;
```

Nesse exemplo, `podeEntrar` será `true` porque as duas condições são verdadeiras.

## Estruturas condicionais

Estruturas condicionais permitem que um programa execute diferentes trechos de código dependendo de uma condição.

### if e else

O `if` executa um bloco de código quando uma condição é verdadeira. O `else` pode ser utilizado para executar outro bloco quando a condição for falsa.

Exemplo:

```java
int idade = 20;

if (idade >= 18) {
    System.out.println("Maior de idade");
} else {
    System.out.println("Menor de idade");
}
```

Nesse exemplo, como `idade` é maior ou igual a `18`, a mensagem `Maior de idade` será exibida.

### else if

O `else if` permite verificar outras condições quando a condição anterior não foi atendida.

Exemplo:

```java
int nota = 7;

if (nota >= 9) {
    System.out.println("Excelente");
} else if (nota >= 6) {
    System.out.println("Aprovado");
} else {
    System.out.println("Reprovado");
}
```

As condições são verificadas de cima para baixo. Quando uma condição verdadeira é encontrada, seu bloco é executado e as demais condições são ignoradas.

### switch

O `switch` pode ser utilizado quando precisamos comparar uma variável com diferentes valores possíveis.

Exemplo:

```java
int opcao = 2;

switch (opcao) {
    case 1:
        System.out.println("Cadastrar");
        break;
    case 2:
        System.out.println("Consultar");
        break;
    case 3:
        System.out.println("Sair");
        break;
    default:
        System.out.println("Opção inválida");
}
```

O `break` encerra a execução daquele caso. O `default` é executado quando nenhum dos casos corresponde ao valor informado.

## Estruturas de repetição

Estruturas de repetição permitem executar um determinado bloco de código várias vezes enquanto uma condição for atendida ou para percorrer uma sequência de valores.

### for

O `for` é utilizado principalmente quando sabemos ou conseguimos definir uma quantidade de repetições.

Exemplo:

```java
for (int i = 0; i < 5; i++) {
    System.out.println(i);
}
```

Nesse exemplo, o código será executado cinco vezes, com `i` assumindo os valores de `0` a `4`.

A estrutura do `for` possui três partes principais:

- **Inicialização:** executada uma vez no início, como `int i = 0`.
- **Condição:** determina se a repetição deve continuar, como `i < 5`.
- **Atualização:** executada ao final de cada repetição, como `i++`.

### while

O `while` executa um bloco de código enquanto uma condição for verdadeira.

Exemplo:

```java
int contador = 0;

while (contador < 5) {
    System.out.println(contador);
    contador++;
}
```

Nesse caso, enquanto `contador < 5` for verdadeiro, o bloco será executado.

É importante garantir que a condição eventualmente se torne falsa. Caso contrário, o programa poderá entrar em um loop infinito.

### do-while

O `do-while` é semelhante ao `while`, mas possui uma diferença importante: o bloco de código é executado pelo menos uma vez antes que a condição seja verificada.

Exemplo:

```java
int numero = 0;

do {
    System.out.println(numero);
    numero++;
} while (numero < 5);
```

A condição é verificada depois da execução do bloco.

### break e continue

O `break` pode ser utilizado para interromper imediatamente um loop.

```java
for (int i = 0; i < 10; i++) {
    if (i == 5) {
        break;
    }

    System.out.println(i);
}
```

Nesse exemplo, o loop é interrompido quando `i` chega a `5`.

O `continue` pula a execução restante da repetição atual e passa para a próxima.

```java
for (int i = 0; i < 5; i++) {
    if (i == 2) {
        continue;
    }

    System.out.println(i);
}
```

Nesse caso, o valor `2` não será exibido.

## Métodos

Um método é um bloco de código que reúne instruções para realizar uma determinada tarefa. Métodos ajudam a organizar o programa e permitem reutilizar código.

### Declaração de um método

Um método pode possuir um modificador de acesso, um tipo de retorno, um nome e parâmetros.

Exemplo:

```java
public static void saudacao() {
    System.out.println("Olá!");
}
```

Nesse exemplo:

- `public` define o modificador de acesso.
- `static` indica que o método pertence à classe e pode ser chamado sem criar um objeto.
- `void` indica que o método não retorna um valor.
- `saudacao` é o nome do método.
- Os parênteses `()` indicam que esse método não recebe parâmetros.

### Chamando um método

Depois de definido, um método pode ser chamado pelo seu nome:

```java
saudacao();
```

### Parâmetros

Métodos podem receber valores chamados de parâmetros.

```java
public static void saudar(String nome) {
    System.out.println("Olá, " + nome);
}
```

O método pode ser chamado fornecendo um valor:

```java
saudar("Maria");
```

Nesse caso, `"Maria"` é o argumento passado para o parâmetro `nome`.

### Retorno de um método

Um método também pode retornar um valor. Para isso, é necessário informar o tipo de retorno em sua declaração.

```java
public static int somar(int a, int b) {
    return a + b;
}
```

O método `somar` recebe dois valores inteiros e retorna um resultado inteiro.

Ele pode ser utilizado desta forma:

```java
int resultado = somar(10, 5);
```

Nesse exemplo, a variável `resultado` receberá o valor `15`.

O comando `return` é utilizado para retornar um valor e encerrar a execução do método.

## Entrada e saída de dados

A saída de dados permite que o programa apresente informações ao usuário. Em Java, uma das formas mais simples de exibir informações no console é utilizar `System.out.println()`.

### Saída de dados

```java
System.out.println("Olá, mundo!");
```

Também é possível utilizar valores de variáveis:

```java
String nome = "Maria";
System.out.println("Olá, " + nome);
```

O operador `+` pode ser utilizado para concatenar textos e valores.

### Entrada de dados com Scanner

Para receber informações digitadas pelo usuário no console, uma opção comum é utilizar a classe `Scanner`, disponível no pacote `java.util`.

Exemplo:

```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Digite seu nome: ");
        String nome = scanner.nextLine();

        System.out.println("Olá, " + nome);

        scanner.close();
    }
}
```

Nesse exemplo:

- `import java.util.Scanner` importa a classe `Scanner`.
- `new Scanner(System.in)` cria um objeto capaz de ler dados do teclado.
- `nextLine()` lê uma linha de texto.
- `scanner.close()` encerra o objeto `Scanner` após seu uso.

O `Scanner` também possui métodos para outros tipos de dados, como:

```java
int idade = scanner.nextInt();
double altura = scanner.nextDouble();
```

É importante utilizar o método de leitura adequado ao tipo de dado esperado.