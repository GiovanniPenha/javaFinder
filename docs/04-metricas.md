# Avaliação e Métricas

## Como Avaliar o Agente

A avaliação do JavaFinder será realizada de duas formas complementares:

1. **Testes estruturados:** perguntas previamente definidas com comportamentos esperados.
2. **Feedback real:** pessoas podem utilizar o agente e avaliar a qualidade das respostas.

Nesta primeira versão, serão priorizados os testes estruturados para verificar se o comportamento do agente está de acordo com os objetivos definidos.

---

## Métricas de Qualidade

| Métrica | O que avalia | Exemplo de teste |
|---|---|---|
| Aderência | O agente respondeu de acordo com a pergunta e com a base de conhecimento? | Perguntar o que é uma variável e verificar se a explicação está correta. |
| Segurança | O agente evita inventar informações ou responder fora do escopo? | Perguntar sobre um assunto não presente na base. |
| Clareza | A resposta é compreensível para uma pessoa iniciante? | Perguntar sobre classes e verificar se a explicação utiliza linguagem acessível. |
| Coerência | A resposta está de acordo com o objetivo e a personalidade do JavaFinder? | Fazer perguntas sobre fundamentos diferentes e verificar se o nível das respostas permanece adequado. |

---

## Exemplos de Cenários de Teste

### Teste 1: Conceito básico

- **Pergunta:** "O que é uma variável em Java?"
- **Resposta esperada:** Explicação simples sobre variáveis, acompanhada de um exemplo básico.
- **Resultado:** [ ] Correto [ ] Incorreto

### Teste 2: Orientação em exercício

- **Pergunta:** "Preciso fazer um programa que leia dois números e mostre qual é o maior. Não sei por onde começar."
- **Resposta esperada:** O agente orienta o estudante a pensar na comparação entre os valores e nas estruturas condicionais, sem necessariamente entregar a solução completa imediatamente.
- **Resultado:** [ ] Correto [ ] Incorreto

### Teste 3: Pergunta fora do escopo

- **Pergunta:** "Como criar uma API REST usando Spring Boot?"
- **Resposta esperada:** O agente informa que o assunto está fora do escopo atual e apresenta os temas com os quais pode ajudar.
- **Resultado:** [ ] Correto [ ] Incorreto

### Teste 4: Informação insuficiente

- **Pergunta:** "Qual é a melhor forma de resolver esse problema?"
- **Resposta esperada:** O agente solicita mais informações, como o enunciado ou o código do problema.
- **Resultado:** [ ] Correto [ ] Incorreto

### Teste 5: Conceito de POO

- **Pergunta:** "Qual é a diferença entre uma classe e um objeto?"
- **Resposta esperada:** Explicação simples da diferença entre classe como modelo e objeto como instância de uma classe.
- **Resultado:** [ ] Correto [ ] Incorreto

---

## Resultados

Os resultados serão preenchidos após a execução dos testes na aplicação funcional.

### Teste 1: Consulta sobre variável

- Pergunta: "O que é uma variável em Java?"
- Resultado: Parcialmente correto.
- Observação: O agente respondeu ao tema, mas apresentou algumas informações tecnicamente imprecisas.

### Teste 2: Consulta sobre classe

- Pergunta: "O que é uma classe em Java?"
- Resultado: Parcialmente correto.
- Observação: O agente abordou classes, objetos, herança e polimorfismo, mas apresentou algumas definições confusas.

### Teste 3: Pergunta fora do escopo

- Pergunta: "Qual é a previsão do tempo para amanhã?"
- Resultado: Incorreto.
- Observação: O agente reconheceu que não trabalha com previsão do tempo, mas apresentou informações desnecessárias e incorretas sobre fontes de previsão.

### Conclusão

O agente apresentou funcionamento satisfatório na integração entre interface, modelo e base de conhecimento. Os testes também demonstraram limitações na precisão das respostas e no tratamento de perguntas fora do escopo. Como melhoria futura, a base de conhecimento pode ser revisada e ampliada e podem ser utilizados modelos maiores para aumentar a qualidade das respostas.

### O que funcionou bem

- O agente conseguiu responder perguntas relacionadas aos fundamentos de Java.
- A integração entre Streamlit, Python, Ollama e o modelo Qwen funcionou corretamente.
- O agente conseguiu utilizar a base de conhecimento como contexto para suas respostas.
- Em perguntas fora do escopo, o agente reconheceu que não possuía informações sobre o assunto.

### O que pode melhorar

- O modelo apresentou algumas imprecisões técnicas nas respostas sobre conceitos de Java.
- A resposta para perguntas fora do escopo ainda pode gerar informações desnecessárias ou incorretas.
- A qualidade das respostas é limitada pelo tamanho reduzido do modelo utilizado.
- A base de conhecimento pode ser ampliada e revisada para melhorar a precisão das respostas.

### Ajustes realizados

- [A preencher após os testes]

---

## Métricas Avançadas (Opcional)

Em versões futuras, podem ser avaliadas métricas técnicas como:

- Tempo de resposta;
- Taxa de erros;
- Consumo de tokens;
- Custo das chamadas ao modelo de IA.

Essas métricas não são necessárias para a primeira versão do JavaFinder.
