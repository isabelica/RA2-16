# Integrantes do grupo (ordem alfabética):
# Isabella Barbosa de Brito - isabelica
#
# Nome do grupo no Canvas: RA2 16

import os
import re

# Expressoes regulares e conjuntos para validacao lexica
_RE_NUMERO   = re.compile(r'^-?\d+(\.\d+)?$')
_RE_VARIAVEL = re.compile(r'^[A-Z][A-Z0-9_]*$')
_OPERADORES  = frozenset({'+', '-', '*', '/', '|', '%', '^',
                          '>', '<', '>=', '<=', '==', '!='})
_KEYWORDS    = frozenset({'RES', 'IF', 'FOR', 'START', 'END'})
_PARENTESES  = frozenset({'(', ')'})

# Retorna (True, '') se valido, ou (False, mensagem) se invalido.
def _validar_token(token: str, numero_linha: int) -> tuple:
    if token in _PARENTESES:
        return True, ''
    if token in _OPERADORES:
        return True, ''
    if token in _KEYWORDS:
        return True, ''
    if _RE_NUMERO.match(token):
        return True, ''
    if _RE_VARIAVEL.match(token):
        return True, ''
    return False, (f"Erro lexico na linha {numero_linha}: "
                   f"token invalido '{token}'")


def lerTokens(arquivo: str) -> list:
    if not os.path.isfile(arquivo):
        raise FileNotFoundError(f"Erro ao abrir arquivo: {arquivo}")

    linhas_de_tokens = []

    with open(arquivo, 'r', encoding='utf-8') as fh:
        for num_linha, linha in enumerate(fh, start=1):
            linha = linha.strip()
            if not linha:
                continue
            
            linha = linha.replace('(START)', '( START )')
            linha = linha.replace('(END)',   '( END )')

            tokens = linha.split()
            if not tokens:
                continue

            for tok in tokens:
                valido, msg = _validar_token(tok, num_linha)
                if not valido:
                    print(f"AVISO: {msg}")

            linhas_de_tokens.append(tokens)

    return linhas_de_tokens
