# IA Simbólica aplicada ao Marketing

Este repositório foi criado como parte de uma dinâmica em grupo, onde fomos desafiadas a desenvolver uma **IA simbólica** para aplicação na área de marketing.

---

## O que é uma IA simbólica?

Uma inteligência artificial simbólica não se baseia em aprendizado com grandes volumes de dados (como o machine learning), mas sim em regras lógicas, símbolos e representações de conhecimento. É como se você estivesse "ensinando" a máquina a pensar com base em um conjunto de regras que você mesmo definiu.

---

## Como a IA simbólica pode ser aplicada no contexto de marketing?

- **Sistema de recomendação baseado em regras:**  
  Em vez de analisar o histórico de compras de milhões de usuários (machine learning), você pode criar um sistema que recomenda produtos com base em regras lógicas.  
  **Exemplo:**  
  `SE` o usuário comprou um tênis de corrida `ENTÃO` ofereça meias esportivas.  
  `SE` o usuário viu um produto X, `E` esse produto está em promoção, `ENTÃO` mostre um pop-up de oferta.

- **Chatbots e Automações de Resposta:**  
  O chatbot não "aprende" a falar, mas segue um fluxo de conversação predefinido.  
  **Exemplo:**  
  `SE` o usuário perguntar sobre o "status do pedido" `ENTÃO` solicite o número do pedido.  
  `SE` o número for válido, `ENTÃO` responda com o status de entrega.

- **Análise de Sentimento Simbólica:**  
  Em vez de treinar um modelo com textos (machine learning), você pode criar um sistema que identifica sentimentos com base em palavras-chave.  
  **Exemplo:**  
  `SE` a avaliação de um cliente contém a palavra "ruim" ou "lento", `ENTÃO` classifique como sentimento negativo.

---

## Exemplos práticos desenvolvidos

### Segmentação de clientes

Imaginando um cenário onde tenho uma lista de clientes e quero segmentá-la para campanhas de e-mail marketing. Criei um pequeno código que, para cada cliente, exibe uma mensagem específica.  
Neste código há uma lista de dicionários, onde cada um representa um cliente. Logo após, são aplicadas as seguintes condicionais:

- Se a idade do cliente for menor que 25 anos, o terminal irá exibir a mensagem relacionada à campanha para jovens.
- Se a idade for maior que 25 anos e a quantidade total de compras feitas no último mês for maior que 30, o terminal irá exibir a mensagem relacionada à campanha para clientes VIP.
- Se nenhuma das afirmações acima for verdadeira, o terminal irá exibir a mensagem relacionada à campanha de reativação.

### Automação de E-mail

Imaginando que o time de marketing quer enviar e-mails de acompanhamento para usuários que visitaram o site, mas não realizaram nenhuma compra. Criei um pequeno código que possibilita o envio de e-mails com mensagens diferentes, dependendo da página que o usuário visitou.  
Nesse código há uma lista de URLs de páginas visitadas. Logo após, são aplicadas as seguintes condicionais:

- Se a URL contiver "tenis", o terminal irá exibir a mensagem: "Não se esqueça do seu tênis!"
- Se a URL contiver "shorts", o terminal irá exibir a mensagem: "Os shorts mais estilosos estão aqui!"
- Se nenhuma das afirmações acima for verdadeira, o terminal irá exibir a mensagem: "Confira nossas novidades!"

### Análise de Feedback

Imaginando que uma empresa coletou feedbacks de clientes, criei um sistema de IA simbólica para classificar o sentimento de cada feedback como "Positivo", "Negativo" ou "Neutro".  
Nesse código há um dicionário contendo as avaliações dos clientes. Logo após, são aplicadas as seguintes condicionais:

- Se o feedback conter as palavras "ótimo" ou "excelente", o terminal irá retornar a classificação como positiva.
- Se o feedback conter as palavras "péssimo" ou "demorou", o terminal irá retornar a classificação como negativa.
- Se nenhuma das afirmações acima for verdadeira, o terminal irá retornar a classificação como neutra.

---

