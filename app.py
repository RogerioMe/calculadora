import tkinter as tk
from tkinter import messagebox
import math
import re

def evaluate_expression(expressao: str) -> float:
    """
    Processes and evaluates a mathematical expression string.
    Handles square roots and percentages before evaluation.
    """
    expressao = processar_raiz(expressao)
    expressao = processar_porcentagem(expressao)
    resultado = eval(expressao, {"math": math})
    return float(resultado)

def calcular():
    try:
        expressao = entrada.get()
        resultado = evaluate_expression(expressao)
        entrada.delete(0, tk.END)
        entrada.insert(tk.END, str(resultado))
    except Exception as e:
        messagebox.showerror("Erro", f"Entrada inválida\n{e}")

def processar_porcentagem(expr: str) -> str:
    # Aceita número, expressão entre parênteses ou math.sqrt(...)
    pattern = re.compile(r'([\d\.]+|\([^()]+\)|math\.sqrt\([^()]+\))([+\-*/])(\d+(?:\.\d+)?)%')

    while re.search(pattern, expr):
        expr = re.sub(
            pattern,
            lambda m: f"({m.group(1)}){m.group(2)}(({m.group(1)})*{m.group(3)}/100)",
            expr
        )
    return expr

def processar_raiz(expr: str) -> str:
    # √(x)
    expr = re.sub(r'√\(([^()]+)\)', r'math.sqrt(\1)', expr)
    # √número
    expr = re.sub(r'√(\d+(\.\d+)?)', r'math.sqrt(\1)', expr)
    return expr

def limpar():
    entrada.delete(0, tk.END)

def adicionar_caractere(caractere):
    entrada.insert(tk.END, caractere)

# Criar janela
janela = tk.Tk()
janela.title("Calculadora")
janela.resizable(False, False)

# Entrada
entrada = tk.Entry(janela, width=20, font=("Arial", 18))
entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Botões
botoes = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
    ("√", 5, 0), ("%", 5, 1), ("=", 5, 2, 2)
]

for texto, linha, coluna, *span in botoes:
    if texto == "=":
        comando = calcular
    elif texto == "C":
        comando = limpar
    else:
        comando = lambda t=texto: adicionar_caractere(t)

    largura = span[0] if span else 1
    botao = tk.Button(janela, text=texto, width=10, height=2, font=("Arial", 14), command=comando)
    botao.grid(row=linha, column=coluna, columnspan=largura)

# Espera até a janela ser montada para centralizar
janela.update_idletasks()

# Centralizar a janela
largura_janela = janela.winfo_width()
altura_janela = janela.winfo_height()
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
pos_x = (largura_tela // 2) - (largura_janela // 2)
pos_y = (altura_tela // 2) - (altura_janela // 2)
janela.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")

# Iniciar loop
janela.mainloop()
