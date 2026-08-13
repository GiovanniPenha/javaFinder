# Base de Conhecimento

## Dados Utilizados

A base de conhecimento do JavaFinder foi organizada em arquivos Markdown com conteúdos introdutórios sobre a linguagem Java.

| Arquivo | Formato | Utilização no Agente |
|---|---|---|
| `fundamentos-java.md` | Markdown | Explicar os principais fundamentos da linguagem Java. |
| `orientacao-objetos.md` | Markdown | Explicar conceitos introdutórios de Programação Orientada a Objetos. |

### `fundamentos-java.md`

Contém informações sobre:

- O que é Java;
- Características da linguagem;
- Estrutura básica de um programa;
- Variáveis e tipos de dados;
- `String`;
- Operadores;
- Estruturas condicionais;
- Estruturas de repetição;
- Métodos;
- Entrada e saída de dados.

### `orientacao-objetos.md`

Contém informações introdutórias sobre:

- Programação Orientada a Objetos;
- Classes;
- Objetos;
- Atributos;
- Métodos;
- Encapsulamento.

---

## Adaptações na Base de Conhecimento

A base original do projeto de referência é voltada para um agente financeiro. Para criar o JavaFinder, os dados financeiros foram substituídos por conteúdos relacionados ao aprendizado dos fundamentos de Java.

A seleção dos conteúdos foi feita considerando principalmente o nível de pessoas iniciantes, evitando conceitos avançados que não fazem parte do objetivo da primeira versão do agente.

Os conteúdos foram organizados de forma didática para facilitar a consulta e permitir que o agente forneça explicações simples e exemplos de código.

---

## Estratégia de Integração

### Como os dados são carregados?

Na primeira versão do projeto, os conteúdos são mantidos em arquivos Markdown dentro da pasta `data/`.

Os arquivos são:

```text
data/
├── fundamentos-java.md
└── orientacao-objetos.md
```

A aplicação será responsável por disponibilizar esses conteúdos ao agente como base de conhecimento para a geração das respostas.

### Como os dados são usados no prompt?

O agente deve utilizar a base de conhecimento como referência para responder às perguntas do usuário.

As instruções do agente determinam que ele deve priorizar as informações disponíveis na base e não inventar informações que não estejam presentes nela.

Quando a base não possuir informação suficiente para responder a uma pergunta, o agente deverá informar essa limitação.

---

## Exemplo de Contexto

Um exemplo de conteúdo que pode ser utilizado pelo agente:

```text
Tema: Variáveis e tipos de dados

Uma variável é um espaço utilizado para armazenar um valor que pode ser utilizado durante a execução de um programa.

Exemplo:

int idade = 25;

Nesse exemplo, a variável idade é do tipo int e armazena o valor 25.

Tipos primitivos básicos:

int     → números inteiros
double  → números decimais
boolean → verdadeiro ou falso
char    → um único caractere
```

A partir desse conteúdo, uma pergunta como:

> O que é uma variável em Java?

deve resultar em uma explicação baseada nas informações disponíveis na base de conhecimento.

---

## Fontes Utilizadas

A base de conhecimento foi construída utilizando fontes abertas e confiáveis, priorizando materiais oficiais relacionados à linguagem Java.

### Dev.java — Learn Java

Utilizada como fonte principal para conceitos introdutórios e fundamentos da linguagem Java.

### Dev.java — Java Language Basics

Utilizada como referência para variáveis, tipos de dados, operadores e estruturas de controle.

### Oracle Java Tutorials — Classes and Objects

Utilizada como referência para os conceitos introdutórios de classes, objetos, atributos e métodos.

A seleção dessas fontes busca manter a base de conhecimento confiável e adequada ao objetivo educacional do JavaFinder.
