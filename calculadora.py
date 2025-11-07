import tkinter
import math 

# Definindo botões
botoes_valores = [
    ["AC", "+/-", "%", "÷"], 
    ["sin", "cos", "tan", "√"],
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "π", "="] 
]

simbolos_direita = ["÷", "√", "×", "-", "+", "="] 
simbolos_topo_para_cor = ["AC", "+/-", "%", "sin", "cos", "tan", "π"]

cor_cinza_claro = "#D4D4D2"
cor_preto = "#1C1C1C"
cor_cinza_escuro = "#505050"
cor_laranja = "#FF9500"
cor_branca = "#FFFFFF"

# Configurando a janela Tkinter
janela = tkinter.Tk() 
janela.title("Calculadora Científica") 
janela.resizable(True, True) 

frame = tkinter.Frame(janela)

FONTE_VISOR_EXPRESSAO = ("Arial", 16) 
FONTE_VISOR_PRINCIPAL = ("Arial", 45) 

#  Exibir a expressão que for construída
visor_exp = tkinter.Label(frame, text="", font=FONTE_VISOR_EXPRESSAO, background=cor_preto, foreground=cor_branca, anchor="e") 
visor_exp.grid(row=0, column=0, columnspan=4, sticky="nsew")

# Exibir o número atual ou resultado
visor_main = tkinter.Label(frame, text="0", font=FONTE_VISOR_PRINCIPAL, background=cor_preto, foreground=cor_branca, anchor="e") 
visor_main.grid(row=1, column=0, columnspan=4, sticky="nsew")

# Calcula quantas linhas e colunas de botões existem
contador_linhas = len(botoes_valores) 
contador_colunas = len(botoes_valores[0]) 

# Faz as linhas e colunas crescerem proporcionalmente a janela
for i in range(contador_colunas):
    frame.grid_columnconfigure(i, weight=1) 
for i in range(contador_linhas + 2): 
    frame.grid_rowconfigure(i, weight=1) 

# Criação dos botões
for linha in range(contador_linhas):
    for coluna in range(contador_colunas):
        valor_botao = botoes_valores[linha][coluna]
        botao = tkinter.Button(frame, text=valor_botao, font=("Arial", 20), command=lambda valor_botao=valor_botao: botao_clicado(valor_botao))
        
        if valor_botao in simbolos_topo_para_cor:
            botao.config(foreground=cor_preto, background=cor_cinza_claro)
        elif valor_botao in simbolos_direita:
            botao.config(foreground=cor_branca, background=cor_laranja)
        else:
            botao.config(foreground=cor_branca, background=cor_cinza_escuro)
        
        botao.grid(row=linha+2, column=coluna, sticky="nsew", padx=1, pady=1) 

frame.pack(fill="both", expand=True) 

var_a = "0"
operador = None
expressao_atual = "" 
digitando_novo_numero = True 

def atualizar_visores():
    visor_exp.config(text=expressao_atual.replace('*', '×').replace('/', '÷'))

def limpar_tudo():
    global var_a, operador, expressao_atual, digitando_novo_numero
    var_a = "0"
    operador = None
    expressao_atual = ""
    digitando_novo_numero = True
    visor_main["text"] = "0"
    visor_exp.config(text="")

def limpar_estado_binario():
    global var_a, operador, digitando_novo_numero
    var_a = "0"
    operador = None
    digitando_novo_numero = True

def remover_zero_e_ponto(num_str):
    try:
        num = float(num_str)
        if abs(num - round(num)) < 1e-9:
            return str(int(round(num)))
        return num_str
    except ValueError:
        return num_str

def calcular_expressao():
    global var_a, operador
    
    if operador is not None and var_a != "0":
        try:
            num_a = float(var_a)
            num_b = float(visor_main["text"])
            resultado = 0
            
            if operador == "+": 
                resultado = num_a + num_b
            elif operador == "-": 
                resultado = num_a - num_b
            elif operador == "×": 
                resultado = num_a * num_b
            elif operador == "÷":
                if num_b == 0:
                     visor_main["text"] = "Erro: Div/0"
                     limpar_tudo()
                     return
                resultado = num_a / num_b
            
            visor_main["text"] = remover_zero_e_ponto(str(resultado))

            str_num_a = remover_zero_e_ponto(str(num_a))
            str_num_b = remover_zero_e_ponto(str(num_b))
            
            historico = f"{str_num_a} {operador} {str_num_b}"
            visor_exp.config(text=historico.replace('*', '×').replace('/', '÷') + " =")

        except Exception:
            visor_main["text"] = "Erro"
            limpar_tudo()
    else:
        visor_main["text"] = remover_zero_e_ponto(visor_main["text"])

    limpar_estado_binario()

def botao_clicado(valor):
    global var_a, operador, expressao_atual, digitando_novo_numero
    
    if valor in ["sin", "cos", "tan", "√"]:
        try:
            num_atual = float(visor_main["text"])
        except ValueError:
            return
        try:
            if valor == "√":
                if num_atual < 0: raise ValueError("Raiz de negativo")
                resultado = math.sqrt(num_atual)
            elif valor == "sin":
                resultado = math.sin(math.radians(num_atual))
            elif valor == "cos":
                resultado = math.cos(math.radians(num_atual))
            elif valor == "tan":
                if abs((num_atual - 90) % 180) < 1e-9:
                    visor_main["text"] = "Indefinido"
                    limpar_tudo()
                    return
                resultado = math.tan(math.radians(num_atual))

            visor_main["text"] = remover_zero_e_ponto(str(resultado))
            limpar_estado_binario() 
            expressao_atual = f"{valor}({num_atual})" 
            digitando_novo_numero = True 

        except Exception:
            visor_main["text"] = "Erro"
            limpar_tudo()
        
        atualizar_visores()
        return

    elif valor == "AC":
        limpar_tudo()
        return

    elif valor == "=":
        calcular_expressao()
        return

    elif valor == "+/-" or valor == "%":
        try:
            num = float(visor_main["text"])
            if valor == "+/-":
                 visor_main["text"] = remover_zero_e_ponto(str(num * -1))
            else:
                 visor_main["text"] = remover_zero_e_ponto(str(num / 100))
        except ValueError:
            pass
        digitando_novo_numero = True 
        return
    
    elif valor == "π":
        visor_main["text"] = remover_zero_e_ponto(str(math.pi))
        limpar_estado_binario()
        expressao_atual = "" 
        digitando_novo_numero = True 
        atualizar_visores()
        return

    elif valor in ["+", "-", "×", "÷"]:
        if operador is None:
            var_a = visor_main["text"]
            operador = valor
            expressao_atual = var_a + valor
        else:
            calcular_expressao() 
            var_a = visor_main["text"]
            operador = valor
            expressao_atual = var_a + valor 

        digitando_novo_numero = True
        atualizar_visores()
        return

    elif valor in "0123456789.":
        if digitando_novo_numero:
            if valor == ".":
                visor_main["text"] = "0."
            else:
                visor_main["text"] = valor
            digitando_novo_numero = False 
        else:
            if visor_main["text"] == "0" and valor != ".":
                 visor_main["text"] = valor
            elif valor == ".":
                if valor not in visor_main["text"]:
                    visor_main["text"] += valor
            else:
                visor_main["text"] += valor
        if visor_main["text"] == "Erro":
             visor_main["text"] = valor if valor != "." else "0."
             digitando_novo_numero = False
    
    atualizar_visores()

def ajustar_tamanho_fonte(event=None):
    largura_atual = frame.winfo_width()
    tamanho_fonte_principal = max(25, int(largura_atual / 18)) 
    tamanho_fonte_principal = min(55, tamanho_fonte_principal) 
    tamanho_fonte_exp = max(12, int(largura_atual / 35))
    tamanho_fonte_exp = min(18, tamanho_fonte_exp)
    visor_main.config(font=("Arial", tamanho_fonte_principal))
    visor_exp.config(font=("Arial", tamanho_fonte_exp))

janela.bind('<Configure>', ajustar_tamanho_fonte)

limpar_tudo() 
janela.mainloop()
