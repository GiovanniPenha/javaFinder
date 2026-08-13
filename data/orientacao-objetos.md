# Orientação a Objetos em Java

## O que é Programação Orientada a Objetos?

Programação Orientada a Objetos (POO) é um paradigma de programação que organiza o código utilizando objetos. Esses objetos podem representar entidades ou conceitos e possuem dados e comportamentos.

Em Java, a POO é um conceito fundamental. Classes são utilizadas como modelos para criar objetos, enquanto os objetos representam instâncias dessas classes.

### Exemplo simples

Podemos imaginar uma classe `Pessoa` como um modelo que define quais informações e comportamentos uma pessoa terá.

```java
class Pessoa {
    String nome;
    int idade;

    void apresentar() {
        System.out.println("Olá, meu nome é " + nome);
    }
}
```

Nesse exemplo:

- `Pessoa` é uma classe.
- `nome` e `idade` são atributos.
- `apresentar()` é um método.

## Classes e objetos

Uma **classe** é um modelo utilizado para definir as características e os comportamentos que os objetos daquele tipo poderão possuir.

Um **objeto** é uma instância de uma classe. Ao criar um objeto, podemos utilizar os atributos e métodos definidos pela classe.

### Criando um objeto

Considerando a classe `Pessoa` apresentada anteriormente, podemos criar um objeto dessa classe utilizando `new`:

```java
Pessoa pessoa = new Pessoa();
```

Nesse exemplo:

- `Pessoa` é o tipo da variável.
- `pessoa` é o nome da variável que referencia o objeto.
- `new Pessoa()` cria uma nova instância da classe `Pessoa`.

Podemos acessar os atributos e métodos públicos do objeto:

```java
Pessoa pessoa = new Pessoa();

pessoa.nome = "Maria";
pessoa.idade = 25;

pessoa.apresentar();
```

Nesse caso, o objeto `pessoa` possui o nome `Maria` e a idade `25`. Quando o método `apresentar()` é chamado, ele utiliza o nome armazenado no objeto para exibir uma mensagem.

### Classe como modelo

Podemos pensar em uma classe como uma planta ou modelo, enquanto os objetos são construídos a partir desse modelo.

Por exemplo, uma única classe `Pessoa` pode ser utilizada para criar vários objetos:

```java
Pessoa pessoa1 = new Pessoa();
Pessoa pessoa2 = new Pessoa();

pessoa1.nome = "Maria";
pessoa2.nome = "João";
```

Os dois objetos pertencem à mesma classe, mas possuem seus próprios valores para os atributos.

## Atributos e métodos

Os **atributos** representam os dados ou características que um objeto possui. Os **métodos** representam ações ou comportamentos que o objeto pode executar.

No exemplo da classe `Pessoa`:

```java
class Pessoa {
    String nome;
    int idade;

    void apresentar() {
        System.out.println("Olá, meu nome é " + nome);
    }
}
```

`nome` e `idade` são atributos, pois armazenam informações sobre uma pessoa.

O método `apresentar()` representa um comportamento da classe, pois define uma ação que um objeto `Pessoa` pode realizar.

### Métodos com parâmetros

Um método pode receber informações por meio de parâmetros.

```java
class Pessoa {
    String nome;

    void apresentarPara(String outraPessoa) {
        System.out.println("Olá, " + outraPessoa + "! Meu nome é " + nome);
    }
}
```

O método `apresentarPara()` recebe o nome de outra pessoa e utiliza essa informação durante sua execução.

### Métodos com retorno

Um método também pode retornar um valor.

```java
class Pessoa {
    String nome;

    String obterNome() {
        return nome;
    }
}
```

Nesse exemplo, o método `obterNome()` retorna o valor armazenado no atributo `nome`.

Podemos utilizar o resultado do método em uma variável:

```java
Pessoa pessoa = new Pessoa();
pessoa.nome = "Maria";

String nome = pessoa.obterNome();
```

A variável `nome` receberá o valor retornado pelo método.

## Encapsulamento

Encapsulamento é um princípio da Programação Orientada a Objetos que busca proteger os dados internos de um objeto e controlar como eles podem ser acessados ou modificados.

Em Java, uma forma comum de aplicar encapsulamento é utilizar o modificador `private` nos atributos e fornecer métodos para controlar seu acesso.

Exemplo:

```java
class Pessoa {
    private String nome;
    private int idade;

    public String getNome() {
        return nome;
    }

    public void setNome(String nome) {
        this.nome = nome;
    }

    public int getIdade() {
        return idade;
    }

    public void setIdade(int idade) {
        this.idade = idade;
    }
}
```

Nesse exemplo:

- `private` impede que os atributos sejam acessados diretamente de fora da classe.
- Os métodos `getNome()` e `getIdade()` permitem consultar os valores.
- Os métodos `setNome()` e `setIdade()` permitem alterar os valores.
- `this` representa o objeto atual.

O encapsulamento permite controlar o acesso aos dados e ajuda a manter a organização e a segurança do código.

### Exemplo de utilização

```java
Pessoa pessoa = new Pessoa();

pessoa.setNome("Maria");
pessoa.setIdade(25);

System.out.println(pessoa.getNome());
System.out.println(pessoa.getIdade());
```

Nesse caso, os atributos `nome` e `idade` não são acessados diretamente. A interação com eles ocorre por meio dos métodos públicos da classe.

