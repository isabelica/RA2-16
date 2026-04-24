# Integrantes do grupo (ordem alfabética):
# Isabella Barbosa de Brito - isabelica
#
# Nome do grupo no Canvas: RA2 16

import sys
from gramatica  import construirGramatica
from analisador import parsear, mapear_token_para_terminal
from arvore     import gerarArvore, imprimirArvore
from leitor     import lerTokens, _validar_token

# Contadores globais de resultado
_PASSOU = 0
_FALHOU = 0

# Registra e exibe resultado de um caso de teste
def _checar(descricao: str, condicao: bool) -> None:
    global _PASSOU, _FALHOU
    status = "PASSOU" if condicao else "FALHOU"
    simbolo = "v" if condicao else "x"
    print(f"  [{simbolo}] {status}: {descricao}")
    if condicao:
        _PASSOU += 1
    else:
        _FALHOU += 1


# =-=-=-=-=-= Suite 1 — Validacao lexica =-=-=-=-=-=-=

# Testa a funcao _validar_token do leitor
def testar_lexer():
    print("\n=-=-=-=-=- Grupo 1: Validacao Lexica =-=-=-=-=-=")

    casos_validos = [
        ("42",    "numero inteiro"),
        ("3.14",  "numero real"),
        ("-5",    "numero negativo"),
        ("3.14",  "numero real positivo"),
        ("+",     "operador adicao"),
        ("-",     "operador subtracao"),
        ("*",     "operador multiplicacao"),
        ("/",     "operador divisao inteira"),
        ("|",     "operador divisao real"),
        ("%",     "operador resto"),
        ("^",     "operador potencia"),
        (">",     "operador maior"),
        ("<",     "operador menor"),
        (">=",    "operador maior ou igual"),
        ("<=",    "operador menor ou igual"),
        ("==",    "operador igual"),
        ("!=",    "operador diferente"),
        ("(",     "parentese esquerdo"),
        (")",     "parentese direito"),
        ("RES",   "keyword RES"),
        ("IF",    "keyword IF"),
        ("FOR",   "keyword FOR"),
        ("A",     "variavel simples"),
        ("MEM",   "variavel MEM"),
        ("CONTADOR", "variavel longa"),
    ]

    casos_invalidos = [
        ("abc",   "letras minusculas"),
        ("@",     "simbolo arroba"),
        ("#",     "simbolo hash"),
        ("3..14", "numero malformado"),
        ("1e2x",  "notacao invalida"),
        ("xVar",  "inicia com minuscula"),
    ]

    for tok, desc in casos_validos:
        valido, _ = _validar_token(tok, 1)
        _checar(f"Token valido '{tok}' ({desc})", valido)

    for tok, desc in casos_invalidos:
        valido, _ = _validar_token(tok, 1)
        _checar(f"Token invalido '{tok}' ({desc}) rejeitado", not valido)



# Grupo 2 — Expressoes simples validas

# Testa expressoes RPN simples com todos os operadores
def testar_expressoes_simples(g):
    print("\n=-=-=-=-=- Grupo 2: Expressoes Simples Validas =-=-=-=-=-=")

    casos = [
        (["(", "10", "5", "+", ")"],            "adicao inteiros"),
        (["(", "20", "4", "-", ")"],            "subtracao"),
        (["(", "7", "3", "*", ")"],             "multiplicacao"),
        (["(", "15", "3", "/", ")"],            "divisao inteira"),
        (["(", "22", "7", "%", ")"],            "resto"),
        (["(", "2", "8", "^", ")"],             "potenciacao"),
        (["(", "100", "25", "|", ")"],          "divisao real"),
        (["(", "3.14", "2.5", "+", ")"],        "adicao reais"),
        (["(", "50", "A", ")"],                 "store MEM"),
        (["(", "A", ")"],                       "load MEM"),
        (["(", "1", "RES", ")"],                "RES"),
        (["(", "A", "10", ">", ")"],            "relacional maior"),
        (["(", "X", "40", ">=", ")"],           "relacional maior igual"),
        (["(", "Y", "X", "==", ")"],            "relacional igual"),
        (["(", "Y", "X", "!=", ")"],            "relacional diferente"),
    ]

    for tokens, desc in casos:
        der = parsear(tokens, g)
        _checar(f"Valida: {desc} {tokens}", der.sucesso)

# Grupo 3 — Expressoes aninhadas

# Testa expressoes aninhadas em varios niveis.   
def testar_aninhamento(g):
    print("\n=-=-=-=-=- Grupo 3: Expressoes Aninhadas =-=-=-=-=-=")

    casos = [
        (["(", "(", "A", "B", "%", ")", "(", "D", "E", "*", ")", "/", ")"],
         "divisao de (A%B) por (D*E)"),
        (["(", "(", "A", "B", "+", ")", "(", "C", "D", "*", ")", "|", ")"],
         "divisao real de (A+B) por (C*D)"),
        (["(", "(", "8", "4", "+", ")", "(", "3", "2", "*", ")", "-", ")"],
         "subtracao de sub-expressoes"),
        # Aninhamento 3 niveis
        (["(", "(", "(", "2", "3", "+", ")", "4", "*", ")", "5", "-", ")"],
         "aninhamento 3 niveis"),
    ]

    for tokens, desc in casos:
        der = parsear(tokens, g)
        _checar(f"Valida aninhada: {desc}", der.sucesso)

# Grupo 4 — Estruturas de controle

#Testa IF e FOR validos.
def testar_controle(g):
    print("\n=-=-=-=-=- Grupo 4: Estruturas de Controle =-=-=-=-=-=")

    # IF: ( COND THEN ELSE IF )
    if_simples = ["(", "(", "A", "10", ">", ")", "(", "A", "2", "*", ")",
                  "(", "0", ")", "IF", ")"]
    _checar("IF simples valido", parsear(if_simples, g).sucesso)

    # FOR: ( COND CORPO FOR )
    for_simples = ["(", "(", "X", "100", ">", ")", "(", "X", "10", "+", ")",
                   "FOR", ")"]
    _checar("FOR simples valido", parsear(for_simples, g).sucesso)

    # IF com sub-expressoes aninhadas na condicao
    if_aninhado = ["(", "(", "(", "A", "B", "<", ")", ")", "(", "A", "B", "+", ")",
                   "(", "A", "B", "-", ")", "IF", ")"]
    _checar("IF com condicao aninhada valido", parsear(if_aninhado, g).sucesso)

    # FOR com condicao composta
    for_aninhado = ["(", "(", "(", "Y", "X", "!=", ")", ")",
                    "(", "Y", "5", "*", ")", "FOR", ")"]
    _checar("FOR com condicao aninhada valido", parsear(for_aninhado, g).sucesso)

# Grupo 5 — Erros sintaticos (entradas invalidas)

def testar_erros_sintaticos(g):
    """Testa que o parser rejeita entradas invalidas."""
    print("\n=-=-=-=-=- Grupo 5: Erros Sintaticos =-=-=-=-=-=")

    casos_invalidos = [
        ([], "entrada vazia"),
        (["10", "5", "+"], "sem parenteses externos"),
        (["(", "7", "8", "*"], "parentese direito faltando"),
        (["(", "A", "B", "+", ")", ")"], "paren extra apos fechamento"),
        (["(", ")"], "expressao vazia entre parenteses"),
        (["(", "(", "1", "2", "+", ")"], "parentese externo nao fechado"),
    ]

    for tokens, desc in casos_invalidos:
        der = parsear(tokens, g)
        _checar(f"Rejeita invalido: {desc}", not der.sucesso)

# Grupo 6 — Casos extremos

# Testa casos limites e extremos
def testar_casos_extremos(g):
    print("\n=-=-=-=-=- Grupo 6: Casos Extremos =-=-=-=-=-=")

    # Numero negativo
    neg = ["(", "-5", "3", "+", ")"]
    _checar("Numero negativo valido", parsear(neg, g).sucesso)

    # Numero real com ponto
    real = ["(", "3.14", "2.71", "*", ")"]
    _checar("Numeros reais validos", parsear(real, g).sucesso)

    # Aninhamento profundo (5 niveis)
    deep = ["(", "(", "(", "(", "(", "1", "2", "+", ")",
            "3", "+", ")", "4", "+", ")", "5", "+", ")", "6", "+", ")"]
    _checar("Aninhamento 5 niveis", parsear(deep, g).sucesso)

    # Variavel longa
    var_longa = ["(", "CONTADOR", "1", "+", ")"]
    _checar("Variavel com nome longo valida", parsear(var_longa, g).sucesso)

    # Mapeamento de tokens
    _checar("Mapeia '42' para 'num'",
            mapear_token_para_terminal("42") == "num")
    _checar("Mapeia '3.14' para 'num'",
            mapear_token_para_terminal("3.14") == "num")
    _checar("Mapeia 'RES' para 'res'",
            mapear_token_para_terminal("RES") == "res")
    _checar("Mapeia 'IF' para 'if'",
            mapear_token_para_terminal("IF") == "if")
    _checar("Mapeia 'FOR' para 'for'",
            mapear_token_para_terminal("FOR") == "for")
    _checar("Mapeia 'MEM' para 'var'",
            mapear_token_para_terminal("MEM") == "var")
    _checar("Mapeia '+' para '+'",
            mapear_token_para_terminal("+") == "+")

# Grupo 7 — Teste de arquivo completo (end-to-end)

#Testa o processamento end-to-end dos arquivos de teste
def testar_arquivos_completos(g):
    import os
    print("\n=-=-=-=-=- Grupo 7: Arquivos Completos (end-to-end) =-=-=-=-=-=")

    arquivos = ["teste1.txt", "teste2.txt", "teste3.txt"]

    for nome in arquivos:
        if not os.path.isfile(nome):
            _checar(f"Arquivo {nome} encontrado", False)
            continue

        _checar(f"Arquivo {nome} encontrado", True)

        try:
            linhas = lerTokens(nome)
            # Verifica START e END
            tem_start = linhas and linhas[0] == ['(', 'START', ')']
            tem_end   = linhas and linhas[-1] == ['(', 'END', ')']
            _checar(f"  {nome}: comeca com ( START )", tem_start)
            _checar(f"  {nome}: termina com ( END )", tem_end)

            # Conta sucessos de parsing
            internas = linhas[1:-1] if (tem_start and tem_end) else linhas
            ok = sum(1 for t in internas if parsear(t, g).sucesso)
            _checar(f"  {nome}: todas as linhas validas analisadas ({ok}/{len(internas)})",
                    ok > 0)
        except Exception as e:
            _checar(f"  {nome}: sem excecao ({e})", False)

# Ponto de entrada

def main():
    print("=" * 50)
    print("GRUPO DE TESTES — AnalisadorSintatico LL(1)")
    print("=" * 50)

    print("\nConstruindo gramatica para os testes...")
    g = construirGramatica()

    testar_lexer()
    testar_expressoes_simples(g)
    testar_aninhamento(g)
    testar_controle(g)
    testar_erros_sintaticos(g)
    testar_casos_extremos(g)
    testar_arquivos_completos(g)

    print("\n" + "=" * 50)
    print(f"RESULTADO FINAL: {_PASSOU} passou / {_FALHOU} falhou")
    print("=" * 50)

    return 0 if _FALHOU == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
