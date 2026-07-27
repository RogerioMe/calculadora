# 🧮 Calculadora Desktop em Python (Estudo de Caso em QA)

Este repositório contém uma aplicação de calculadora desktop desenvolvida em **Python (Tkinter)**, acompanhada de um **Plano de Testes completo**. 

O objetivo principal deste projeto foi aplicar conceitos práticos de **Garantia de Qualidade (QA)**, cobrindo tanto **requisitos funcionais** de lógica matemática quanto **requisitos não funcionais** de usabilidade, layout e resiliência.

---

## 🎯 Critérios de Aceite Atendidos

1. **Precisão Matemática:** Execução correta de operações aritméticas básicas, raiz quadrada (`√`) e porcentagens compostas.
2. **Resiliência e Tratamento de Erros:** Exibição amigável de alertas gráficos (`messagebox`) em casos de operações inválidas (como divisão por zero ou erro de sintaxe), impedindo que o sistema trave (*crash*).
3. **Usabilidade e Layout:** A janela é aberta automaticamente centralizada na tela do usuário e possui bloqueio de redimensionamento para preservar a integridade visual da interface.

---

## 🧪 Estratégia de Testes

* **Testes Automatizados de Unidade (`unittest`):** Validação isolada do motor de processamento matemático, cobrindo casos normais e exceções de sintaxe.
* **Testes Funcionais:** Cobertura de interação por cliques na interface e atalhos via teclado físico (`Enter` e `Backspace`).
* **Testes Não Funcionais:** Avaliação da ergonomia da janela, sanitização de caracteres inválidos digitados no teclado e estabilidade da interface.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Interface Gráfica:** Tkinter
* **Expressões Regulares:** `re`
