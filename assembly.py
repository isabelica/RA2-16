# Integrantes do grupo (ordem alfabética):
# Isabella Barbosa de Brito - isabelica
#
# Nome do grupo no Canvas: RA2 16

from __future__ import annotations
from typing import Optional
from modelos import NoArvore

class GeradorCodigoARM:
    
    def __init__(self) -> None:
        self.label_count: int = 0         
        self.variaveis: set[str] = set()   
        self.resultados: list[str] = []    
        self.instrucoes: list[str] = []    
        self.num_resultados: int = 0       
    def novo_label(self, prefixo: str = "L") -> str:
        self.label_count += 1
        return f"{prefixo}_{self.label_count}"

    def emit(self, linha: str) -> None:
        self.instrucoes.append(linha)

    def emit_comentario(self, texto: str) -> None:
        self.instrucoes.append(f"    @ {texto}")

    def emit_instrucao(self, instr: str) -> None:
        self.instrucoes.append(f"    {instr}")


#Retorna apenas os filhos folha (terminais) de um no da arvore sintatica
def _filhos_terminais(no: NoArvore) -> list[NoArvore]:
    return [f for f in no.filhos if f.eh_terminal]

#Retorna o simbolo do primeiro filho terminal, ou None se nao houver filhos terminais
def _primeiro_terminal(no: NoArvore) -> Optional[str]:
    for f in no.filhos:
        if f.eh_terminal:
            return f.simbolo
    return None

#Coleta todos os simbolos terminais da sub-arvore em ordem 
def _coletar_folhas(no: NoArvore) -> list[str]:
    resultado: list[str] = []
    if no.eh_terminal:
        resultado.append(no.simbolo)
    for f in no.filhos:
        resultado.extend(_coletar_folhas(f))
    return resultado

def _eh_numero(s: str) -> bool:
    try:
        float(s)
        return True
    except ValueError:
        return False

def _eh_variavel(s: str) -> bool:
    return bool(s) and s[0].isupper() and s not in {"IF", "FOR", "RES"}

def _gerar_expressao(no: NoArvore, ctx: GeradorCodigoARM) -> None:
 
    if no is None:
        return

    # No eh o 'P' (raiz de uma expressao entre parenteses)
    if no.simbolo == "P":
        _gerar_p(no, ctx)
        return

    # Outros nos nao-terminais: desce recursivamente
    for filho in no.filhos:
        if not filho.eh_terminal:
            _gerar_expressao(filho, ctx)
        # terminais sao tratados no contexto do no pai

#Gera Assembly para um no 'P' 
#Coleta as folhas em ordem e interpreta como expressao RPN.
def _gerar_p(no: NoArvore, ctx: GeradorCodigoARM) -> None:   
    folhas = _coletar_folhas(no)
    folhas = [f for f in folhas if f not in {"(", ")"}]

    if not folhas:
        ctx.emit_instrucao("MOV r0, #0")
        return

    ultimo = folhas[-1]

    # =-=-=-=-=-=-=-=-=-= Comandos especiais =-=-=-=-=-=-=-=-=-=
    if ultimo == "IF":
        _gerar_if(no, ctx)
        return
    if ultimo == "FOR":
        _gerar_for(no, ctx)
        return
    if ultimo == "RES":
        _gerar_res(folhas, ctx)
        return
    if _eh_variavel(ultimo) and len(folhas) == 2:
        # (V MEM) — armazena valor em variavel
        _gerar_store_mem(folhas[0], folhas[1], ctx)
        return
    if len(folhas) == 1 and _eh_variavel(folhas[0]):
        # (MEM) — carrega valor da variavel
        _gerar_load_mem(folhas[0], ctx)
        return

    # =-=-=-=-=-=--=-=-- Expressoes aninhadas =-=-=-=-=-=-=-=-=-=
    _gerar_rpn_de_arvore(no, ctx)


def _gerar_rpn_de_arvore(no: NoArvore, ctx: GeradorCodigoARM) -> None:
    elementos = _extrair_elementos_corpo(no)

    if not elementos:
        ctx.emit_instrucao("MOV r0, #0")
        return

    ultimo_simbolo = elementos[-1][1]  

    if len(elementos) == 1:
        tipo, val = elementos[0]
        if tipo == "var":
            _gerar_load_mem(val, ctx)
        elif tipo == "num":
            ctx.emit_instrucao(f"MOV r0, #{_valor_inteiro(val)}")
        elif tipo == "no":
            _gerar_p(val, ctx)
        return

    # =-=-=-=-=-=-=-=-=-= (V MEM) store =-=-=-=-=-=-=-=-=-=
    if len(elementos) == 2 and elementos[1][0] == "var" and \
            ultimo_simbolo not in {"+","-","*","/","|","%","^",
                                   ">","<",">=","<=","==","!=","IF","FOR","RES"}:
        tipo0, val0 = elementos[0]
        _, nome_var = elementos[1]
        # calcula o valor a armazenar
        _emitir_operando(tipo0, val0, ctx)
        # armazena r0 na variavel
        ctx.variaveis.add(nome_var)
        ctx.emit_instrucao(f"LDR r2, =_var_{nome_var}")
        ctx.emit_instrucao(f"STR r0, [r2]")
        return

    # =-=-=-=-=-=-=-=-=-= (N RES) =-=-=-=-=-=-=-=-=-=
    if ultimo_simbolo == "RES":
        tipo0, val0 = elementos[0]
        _emitir_operando(tipo0, val0, ctx)
        ctx.emit_comentario(f"RES: busca resultado anterior, N em r0")
        ctx.emit_instrucao("LDR r1, =__res")
        ctx.emit_instrucao("LDR r0, [r1, r0, LSL #2]  @ r0 = __res[N]")
        return

    # -=-= Expressoes aritmeticas/relacionais com 2 operandos + operador -=-=
    operador = ultimo_simbolo
    operandos = elementos[:-1]

    if len(operandos) >= 2:
        tipo0, val0 = operandos[0]
        tipo1, val1 = operandos[1]

        # Calcula operando esquerdo em r0, salva na pilha
        _emitir_operando(tipo0, val0, ctx)
        ctx.emit_instrucao("PUSH {r0}")

        # Calcula operando em r0
        _emitir_operando(tipo1, val1, ctx)
        ctx.emit_instrucao("MOV r1, r0   @ operando direito em r1")

        # Recupera operando esquerdo
        ctx.emit_instrucao("POP {r0}    @ operando esquerdo em r0")

        _emitir_operacao(operador, ctx)
    elif len(operandos) == 1:
        # operacao unaria (ex: IF/FOR com 1 condicao)
        tipo0, val0 = operandos[0]
        _emitir_operando(tipo0, val0, ctx)


def _extrair_elementos_corpo(no_p: NoArvore) -> list[tuple[str, object]]:
    #Extrai os elementos de nivel direto dentro de um no P
    #Cada elemento e uma tupla (tipo, valor)
    
    elementos: list[tuple] = []

    def visitar(no: NoArvore, profundidade: int) -> None:
        if no.simbolo == "P" and profundidade > 0:
            elementos.append(("no", no))
            return
        if no.eh_terminal:
            s = no.simbolo
            if s in {"(", ")"}:
                return
            if _eh_numero(s):
                elementos.append(("num", s))
            elif s in {"+","-","*","/","|","%","^",">","<",">=","<=","==","!="}:
                elementos.append(("op", s))
            elif s in {"IF","FOR","RES"}:
                elementos.append(("kw", s))
            elif _eh_variavel(s):
                elementos.append(("var", s))
            else:
                elementos.append(("outro", s))
            return
        for filho in no.filhos:
            visitar(filho, profundidade + 1)

    for filho in no_p.filhos:
        visitar(filho, 1)

    return elementos


def _emitir_operando(tipo: str, val: object, ctx: GeradorCodigoARM) -> None:
    if tipo == "num":
        ctx.emit_instrucao(f"MOV r0, #{_valor_inteiro(val)}")
    elif tipo == "var":
        ctx.variaveis.add(val)
        ctx.emit_instrucao(f"LDR r1, =_var_{val}")
        ctx.emit_instrucao(f"LDR r0, [r1]")
    elif tipo == "no":
        _gerar_p(val, ctx) 
    else:
        ctx.emit_instrucao(f"MOV r0, #0   @ operando desconhecido: {val}")

#Converte string numerica para inteiro (trunca floats)
def _valor_inteiro(s: str) -> int:
    try:
        return int(float(s))
    except (ValueError, TypeError):
        return 0

#Emite a instrucao ARMv7 correspondente ao operador 'op'
def _emitir_operacao(op: str, ctx: GeradorCodigoARM) -> None:
    if op == "+":
        ctx.emit_instrucao("ADD r0, r0, r1")
    elif op == "-":
        ctx.emit_instrucao("SUB r0, r0, r1")
    elif op == "*":
        ctx.emit_instrucao("MUL r0, r0, r1")
    elif op == "/":
        # Divisao inteira por subtracao sucessiva
        # r0=dividendo, r1=divisor -> r0=quociente
        label_dloop = ctx.novo_label("DIV_LOOP")
        label_dend  = ctx.novo_label("DIV_END")
        ctx.emit_instrucao("MOV r2, #0            @ r2 = quociente = 0")
        ctx.emit(f"{label_dloop}:")
        ctx.emit_instrucao("CMP r0, r1")
        ctx.emit_instrucao(f"BLT {label_dend}      @ sai se dividendo < divisor")
        ctx.emit_instrucao("SUB r0, r0, r1        @ dividendo -= divisor")
        ctx.emit_instrucao("ADD r2, r2, #1        @ quociente++")
        ctx.emit_instrucao(f"B {label_dloop}")
        ctx.emit(f"{label_dend}:")
        ctx.emit_instrucao("MOV r0, r2            @ r0 = quociente")
    elif op == "|":
        # Divisao real (aproximada como inteira) por subtracao
        label_rloop = ctx.novo_label("RDIV_LOOP")
        label_rend  = ctx.novo_label("RDIV_END")
        ctx.emit_instrucao("MOV r2, #0            @ r2 = quociente = 0")
        ctx.emit(f"{label_rloop}:")
        ctx.emit_instrucao("CMP r0, r1")
        ctx.emit_instrucao(f"BLT {label_rend}      @ sai se dividendo < divisor")
        ctx.emit_instrucao("SUB r0, r0, r1        @ dividendo -= divisor")
        ctx.emit_instrucao("ADD r2, r2, #1        @ quociente++")
        ctx.emit_instrucao(f"B {label_rloop}")
        ctx.emit(f"{label_rend}:")
        ctx.emit_instrucao("MOV r0, r2            @ r0 = quociente (real aprox.)")
    elif op == "%":
        # Resto por subtracao sucessiva
        # r0=dividendo, r1=divisor -> r0=resto
        label_mloop = ctx.novo_label("MOD_LOOP")
        label_mend  = ctx.novo_label("MOD_END")
        ctx.emit(f"{label_mloop}:")
        ctx.emit_instrucao("CMP r0, r1")
        ctx.emit_instrucao(f"BLT {label_mend}")
        ctx.emit_instrucao("SUB r0, r0, r1")
        ctx.emit_instrucao(f"B {label_mloop}")
        ctx.emit(f"{label_mend}:")
    elif op == "^":
        # Potenciacao: r0 = r0 ^ r1  (loop de multiplicacao)
        label_loop  = ctx.novo_label("POW_LOOP")
        label_fim   = ctx.novo_label("POW_END")
        ctx.emit_instrucao("MOV r3, r1")
        ctx.emit_instrucao("MOV r2, r0")
        ctx.emit_instrucao("MOV r0, #1")
        ctx.emit(f"{label_loop}:")
        ctx.emit_instrucao(f"CMP r3, #0")
        ctx.emit_instrucao(f"BLE {label_fim}")
        ctx.emit_instrucao("MUL r0, r0, r2    @ r0 *= base")
        ctx.emit_instrucao("SUB r3, r3, #1    @ decrementa expoente")
        ctx.emit_instrucao(f"B {label_loop}")
        ctx.emit(f"{label_fim}:")
    elif op in {">", "<", ">=", "<=", "==", "!="}:
        _emitir_relacional(op, ctx)
    else:
        ctx.emit_instrucao(f"@ operador nao implementado: {op}")

#Emite comparacao: r0 = (r0 op r1) ? 1 : 0
def _emitir_relacional(op: str, ctx: GeradorCodigoARM) -> None:
    label_verdadeiro = ctx.novo_label("CMP_T")
    label_fim        = ctx.novo_label("CMP_END")
    ctx.emit_instrucao("CMP r0, r1")
    branch = {">" : "BGT", "<" : "BLT", ">=" : "BGE",
              "<=" : "BLE", "==" : "BEQ", "!=" : "BNE"}[op]
    ctx.emit_instrucao(f"{branch} {label_verdadeiro}")
    ctx.emit_instrucao("MOV r0, #0")
    ctx.emit_instrucao(f"B {label_fim}")
    ctx.emit(f"{label_verdadeiro}:")
    ctx.emit_instrucao("MOV r0, #1")
    ctx.emit(f"{label_fim}:")

# Gera Assembly para (COND THEN ELSE IF).
def _gerar_if(no_p: NoArvore, ctx: GeradorCodigoARM) -> None:
    elementos = _extrair_elementos_corpo(no_p)
    sub_nos = [v for t, v in elementos if t == "no"]

    label_else = ctx.novo_label("IF_ELSE")
    label_fim  = ctx.novo_label("IF_END")

    if len(sub_nos) >= 1:
        _gerar_p(sub_nos[0], ctx)
    ctx.emit_instrucao("CMP r0, #0")
    ctx.emit_instrucao(f"BEQ {label_else}   @ se falso, vai para ELSE")

    # Ramo THEN
    if len(sub_nos) >= 2:
        _gerar_p(sub_nos[1], ctx)
    ctx.emit_instrucao(f"B {label_fim}")

    # Ramo ELSE
    ctx.emit(f"{label_else}:")
    if len(sub_nos) >= 3:
        _gerar_p(sub_nos[2], ctx)

    ctx.emit(f"{label_fim}:")

#Gera Assembly para (COND CORPO FOR).
def _gerar_for(no_p: NoArvore, ctx: GeradorCodigoARM) -> None:
    elementos = _extrair_elementos_corpo(no_p)
    sub_nos = [v for t, v in elementos if t == "no"]

    label_inicio = ctx.novo_label("FOR_START")
    label_fim    = ctx.novo_label("FOR_END")

    ctx.emit(f"{label_inicio}:")

    # Avalia condicao
    if len(sub_nos) >= 1:
        _gerar_p(sub_nos[0], ctx)
    ctx.emit_instrucao("CMP r0, #0")
    ctx.emit_instrucao(f"BEQ {label_fim}   @ sai se condicao falsa")

    # Corpo do laco
    if len(sub_nos) >= 2:
        _gerar_p(sub_nos[1], ctx)

    ctx.emit_instrucao(f"B {label_inicio}  @ volta para condicao")
    ctx.emit(f"{label_fim}:")

#Gera Assembly para (N RES): carrega __res[N] em r0.
def _gerar_res(folhas: list[str], ctx: GeradorCodigoARM) -> None:
    n_str = folhas[0] if folhas else "0"
    n = _valor_inteiro(n_str)
    idx = max(0, ctx.num_resultados - n)
    ctx.emit_instrucao(f"LDR r1, =__res")
    ctx.emit_instrucao(f"MOV r2, #{idx}")
    ctx.emit_instrucao(f"LDR r0, [r1, r2, LSL #2]  @ r0 = __res[{idx}]")

#Gera Assembly para (V MEM): armazena literal V na variavel MEM.
def _gerar_store_mem(valor_str: str, nome_var: str, ctx: GeradorCodigoARM) -> None:
    ctx.variaveis.add(nome_var)
    ctx.emit_comentario(f"MEM store: {nome_var} = {valor_str}")
    if _eh_numero(valor_str):
        ctx.emit_instrucao(f"MOV r0, #{_valor_inteiro(valor_str)}")
    elif _eh_variavel(valor_str):
        ctx.variaveis.add(valor_str)
        ctx.emit_instrucao(f"LDR r1, =_var_{valor_str}")
        ctx.emit_instrucao(f"LDR r0, [r1]")
    ctx.emit_instrucao(f"LDR r1, =_var_{nome_var}")
    ctx.emit_instrucao(f"STR r0, [r1]")

#Gera Assembly para (MEM): carrega valor da variavel MEM em r0.
def _gerar_load_mem(nome_var: str, ctx: GeradorCodigoARM) -> None:
    ctx.variaveis.add(nome_var)
    ctx.emit_comentario(f"MEM load: r0 = {nome_var}")
    ctx.emit_instrucao(f"LDR r1, =_var_{nome_var}")
    ctx.emit_instrucao(f"LDR r0, [r1]")

#Gera o codigo Assembly ARMv7 completo para todas as arvores validas
def gerarAssembly(arvores: list[tuple], numero_arquivo: int) -> str:
    ctx = GeradorCodigoARM()

    ctx.emit(".section .text")
    ctx.emit(".global _start")
    ctx.emit("")
    ctx.emit("_start:")
    ctx.emit_instrucao("MOV sp, #0x20000")
    ctx.emit("")

    # =-=-=-=-=- Gera codigo para cada linha -=-=-=-=-
    for arvore, numero_linha in arvores:
        ctx.emit(f"    @ -=-=-=-=-= Linha {numero_linha} -=-=-=-=-=")
        elementos = _extrair_elementos_corpo(arvore)
        ultimo = elementos[-1] if elementos else None

        _gerar_p(arvore, ctx)

        # Salva resultado em __res
        ctx.emit_instrucao(f"LDR r1, =__res")
        ctx.emit_instrucao(f"MOV r2, #{ctx.num_resultados}")
        ctx.emit_instrucao(f"STR r0, [r1, r2, LSL #2]")
        ctx.num_resultados += 1
        ctx.emit("")

    # =-=-=-=-= Fim do programa =-=-=-=-=-
    ctx.emit("_end:")
    ctx.emit_instrucao("B _end   @ loop infinito (halt)")
    ctx.emit("")

    # =-=-=-=-= Secao de dados =-=-=-=-=-
    ctx.emit(".section .data")
    ctx.emit(f"__res: .space {max(ctx.num_resultados, 1) * 4}  @ vetor de resultados")
    for nome in sorted(ctx.variaveis):
        ctx.emit(f"_var_{nome}: .word 0   @ variavel {nome}")

    return "\n".join(ctx.instrucoes)

# Salva o codigo Assembly em um arquivo .s.
def salvarAssembly(codigo: str, numero_arquivo: int) -> str:
    filename = f"programa_{numero_arquivo}.s"
    with open(filename, "w", encoding="utf-8") as fh:
        fh.write(codigo)
    print(f"Assembly salvo em: {filename}")
    return filename
