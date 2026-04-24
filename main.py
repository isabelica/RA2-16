# Integrantes do grupo (ordem alfabética):
# Isabella Barbosa de Brito - isabelica
#
# Nome do grupo no Canvas: RA2 16

import sys

from leitor     import lerTokens
from gramatica  import construirGramatica
from analisador import parsear
from arvore     import (gerarArvore, imprimirArvore,
                        salvarArvoreJSON, salvarArvoreMarkdown)
from assembly   import gerarAssembly, salvarAssembly

# Tokens que marcam inicio e fim de programa
_TOKEN_START = ['(', 'START', ')']
_TOKEN_END   = ['(', 'END',   ')']

#  Verifica se o programa comeca com ( START ) e termina com ( END ).
def _validar_estrutura_programa(linhas: list) -> tuple:
    if not linhas:
        return False, "Arquivo vazio."

    if linhas[0] != _TOKEN_START:
        encontrado = ' '.join(linhas[0])
        return False, (f"Programa deve comecar com ( START ), "
                       f"encontrado: '{encontrado}'")

    if linhas[-1] != _TOKEN_END:
        encontrado = ' '.join(linhas[-1])
        return False, (f"Programa deve terminar com ( END ), "
                       f"encontrado: '{encontrado}'")
    return True, linhas[1:-1]


def main() -> int:
    if len(sys.argv) < 2:
        print("Uso: python main.py <arquivo_tokens.txt>", file=sys.stderr)
        return 1

    nome_arquivo = sys.argv[1]
    num_arquivo = "".join(filter(str.isdigit, nome_arquivo)) or "1"

    try:
        
        # =-=-=-=-= Etapa 1 -> Gramatica =-=-=-=-=                                            
    
        print("Construindo gramatica...")
        gramatica = construirGramatica()

        # =-=-=-=-= Etapa 2 -> Leitura dos tokens =-=-=-=-=                                    

        print(f"\nLendo tokens de: {nome_arquivo}")
        todas_linhas = lerTokens(nome_arquivo)
        print(f"Total de linhas lidas: {len(todas_linhas)}")

        # =-=-=-=-= Etapa 3 —> Validacao da estrutura  =-=-=-=-=                 

        ok, resultado = _validar_estrutura_programa(todas_linhas)
        if not ok:
            print(f"\nERRO ESTRUTURAL: {resultado}", file=sys.stderr)
            return 1

        linhas_de_tokens = resultado
        print(f"Linhas a processar (entre START e END): {len(linhas_de_tokens)}")

        # =-=-=-=-= Etapa 4 —> Parsing linha a linha  =-=-=-=-=                                 

        sucessos = 0
        falhas   = 0
        arvores_validas = []  

        for i, tokens in enumerate(linhas_de_tokens):
            numero_linha = i + 1

            print("\n" + "=" * 40)
            print(f"LINHA {numero_linha}")
            print("=" * 40)
            print("Tokens:", " ".join(tokens))
    

            derivacao = parsear(tokens, gramatica)

            if not derivacao.sucesso:
                print(f"ERRO sintático na linha {numero_linha}: "
                      f"{derivacao.mensagem_erro}", file=sys.stderr)
                falhas += 1
                continue

            print("SUCESSO!")
            sucessos += 1

            print("\nPrimeiros passos da derivacao:")
            for passo in derivacao.passos[:5]:
                print(f"  {passo}")
            if len(derivacao.passos) > 5:
                print(f"  ... (total de {len(derivacao.passos)} passos)")
                
            # =-=-=-=-= Etapa 5 —> Arvore sintatica =-=-=-=-=

            arvore = gerarArvore(derivacao)
            if arvore:
                print("\nArvore Sintatica:")
                imprimirArvore(arvore)
                salvarArvoreJSON(arvore, numero_linha)
                arvores_validas.append((arvore, numero_linha))

        # =-=-=-=-= Etapa 6 —> Persiste arvores no Markdown =-=-=-=-=
        open("arvore_sintatica.md", "w", encoding="utf-8").close()  # limpa antes de escrever
        for arvore, numero_linha in arvores_validas:
            salvarArvoreMarkdown(arvore, numero_linha)

        # =-=-=-=-= Etapa 7 —> Geracao de Assembly ARMv7 =-=-=-=-=
        if arvores_validas:
            print("\n")
            print("=-" * 20)
            codigo_asm = gerarAssembly(arvores_validas, num_arquivo)
            salvarAssembly(codigo_asm, num_arquivo)
        else:
            print("\nNenhuma arvore valida. Assembly nao gerado.")

        # =-=-=-=-= Resumo final =-=-=-=-=
   
        print("\n=-=-=-=-=-=-=-=- RESUMO -=-=-=-=-=-=-=-=-")
        print(f"Total de linhas processadas : {len(linhas_de_tokens)}")
        print(f"Sucessos                    : {sucessos}")
        print(f"Falhas                      : {falhas}")

        print("\n=-=-=-=-= ANALISE CONCLUIDA =-=-=-=-=")
        print("\nArquivos gerados:")
        print("  - gramatica.md         (regras de producao EBNF)")
        print("  - first_follow.md      (conjuntos FIRST e FOLLOW)")
        print("  - tabela_ll1.md        (tabela de analise LL(1))")
        print("  - arvore_sintatica.md  (arvore sintatica de cada linha valida)")
        print("  - arvore_linha_N.json  (arvore sintatica de cada linha valida)")
        print(f"  - programa_{num_arquivo}.s        (Assembly ARMv7 para CPUlator)")

    except FileNotFoundError as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print(f"ERRO inesperado: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
