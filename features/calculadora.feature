# language: pt
Funcionalidade: Interface e Operações da Calculadora
  Como um usuário do sistema
  Quero realizar cálculos matemáticos e interagir com a interface
  Para obter resultados precisos de forma simples

  Cenário: Inserção e cálculo de expressão simples via interface
    Dado que a calculadora está aberta
    Quando eu clicar no botão "7"
    E clicar no botão "+"
    E clicar no botão "2"
    E clicar no botão "="
    Então o visor deve exibir "9.0"

  Cenário: Cálculo de porcentagem
    Dado que a calculadora está aberta
    Quando eu digitar a expressão "100+10%" no visor
    E clicar no botão "="
    Então o visor deve exibir "110.0"

  Cenário: Cálculo de raiz quadrada
    Dado que a calculadora está aberta
    Quando eu digitar a expressão "√9+1" no visor
    E clicar no botão "="
    Então o visor deve exibir "4.0"

  Cenário: Limpeza do visor através do botão C
    Dado que o visor possui a expressão "12345"
    Quando eu clicar no botão "C"
    Então o visor deve ficar totalmente limpo

  Cenário: Tratamento de erro para divisão por zero
    Dado que o visor possui a expressão "1/0"
    Quando eu clicar no botão "="
    Então o sistema deve exibir uma mensagem de erro contendo "Entrada inválida"