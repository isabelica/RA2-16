# Analisador Sintático LL(1) — Linguagem RPN

**Instituição**: Pontifícia Universidade Católica do Paraná  
**Ano**: 2026  
**Disciplina**: Compiladores — Fase 2  
**Professor**: Frank Coelho de Alcantara

## Integrantes do Grupo (ordem alfabética)

- Isabella Barbosa de Brito

**Nome do grupo no Canvas**: RA2 16

## 1. Descrição

Este projeto implementa um analisador sintático descendente recursivo conforme a metodologia **LL(1)** para uma linguagem de programação imperativa simplificada baseada em **Notação Polonesa Reversa (RPN)**. 

O sistema executa as seguintes operações em sequência:
- Leitura de arquivo de entrada contendo sequências de tokens
- Validação léxica com detecção de anomalias em símbolos e formatos numéricos
- Construção automática da gramática LL(1) com cálculo dos conjuntos FIRST e FOLLOW
- Análise sintática linha a linha gerando derivações e árvore de análise
- Serialização da árvore sintática em formatos JSON e Markdown para documentação
- Compilação para código Assembly ARMv7 compatível com simulador CPUlator 

## 2. Estrutura do Projeto

modelos.py       — Estruturas de dados: NoArvore, Derivacao, Gramatica
leitor.py        — lerTokens() + validação léxica
gramatica.py     — construirGramatica(), FIRST, FOLLOW, tabela LL(1)
analisador.py    — parsear()
arvore.py        — gerarArvore(), JSON, Markdown
assembly.py      — gerarAssembly() — ARMv7 para CPUlator
main.py          — ponto de entrada e orquestração
testes.py        — testes automatizados
teste1.txt       — Arquivo de teste 1
teste2.txt       — Arquivo de teste 2 (números reais)
teste3.txt       — Arquivo de teste 3 (expressões aninhadas)
teste_erros.txt  — Arquivo com erros léxicos e sintáticos intencionais

## 3. Execução

### Execução do Analisador Principal

O analisador é invocado via linha de comando, recebendo um arquivo de entrada como parâmetro:

python main.py teste1.txt
python main.py teste2.txt
python main.py teste3.txt
python main.py teste_erros.txt

### Executar os testes automatizados

python testes.py

### Saídas geradas por execução

gramatica.md        -> Regras de produção da gramática (EBNF)
first_follow.md     -> Conjuntos NULLABLE, FIRST e FOLLOW
tabela_ll1.md       -> Tabela de análise LL(1)
arvore_sintatica.md -> Árvore sintática de todas as linhas válidas (Markdown)
arvore_linha_N.json -> Árvore sintática de cada linha válida (JSON)
programa_N.s        -> Código Assembly ARMv7 para CPUlator

## 4. Gramática LL(1)

Notação: letras minúsculas = não-terminais, maiúsculas = terminais.

P             → ( CORPO )
CORPO         → E CORPO'
CORPO'        → E CORPO' | ε
E             → E_ARITIMETICO | E_ESPECIAL | OP
E_ARITIMETICO → num | P
E_ESPECIAL    → var | res | if | for
OP            → + | - | * | % | / | | | ^ | > | < | >= | <= | == | !=

**NULLABLE** = { CORPO' }

Consulte os arquivos gerados na execução para detalhes completos:
- `first_follow.md` — conjuntos FIRST, FOLLOW e NULLABLE
- `tabela_ll1.md` — tabela de análise LL(1)
- `arvore_sintatica.md` — árvore sintática das linhas processadas

## 5. Sintaxe das Estruturas de Controle

### Estrutura de Programa

Todo programa deve começar com ( START ) e terminar com ( END )
As expressões e comandos ficam entre essas marcas

( START )
  ... expressões e comandos ...
( END )

### Decisão Condicional — IF

( CONDICAO RAMO_VERDADEIRO RAMO_FALSO IF )

Semântica: se CONDICAO ≠ 0, executa RAMO_VERDADEIRO; caso contrário,
executa RAMO_FALSO.

### Laço de Repetição — FOR

( CONDICAO CORPO FOR )

Semântica: enquanto CONDICAO ≠ 0, executa CORPO (equivalente a `while`).

## 6. Comandos Especiais

( N RES ) -> Retorna o resultado de N linhas anteriores 
( V MEM ) -> Armazena o valor V na memória MEM 
( MEM ) ->Retorna o valor armazenado em MEM (0 se não inicializado) 

## 7. Operadores Suportados

O processamento de expressões suporta o seguinte conjunto de operadores:

**Operadores Aritméticos:**
- Adição: `+`
- Subtração: `-`
- Multiplicação: `*`
- Divisão inteira: `/`
- Divisão em ponto flutuante: `\|`
- Resto (módulo): `%`
- Potenciação: `^`

**Operadores Relacionais:**
- Maior que: `>`
- Menor que: `<`
- Maior ou igual a: `>=`
- Menor ou igual a: `<=`
- Igualdade: `==`
- Desigualdade: `!=` 

## 8. Tratamento de Erros

O analisador implementa detecção e relatório de dois tipos de erro durante o processamento:

**Erros Léxicos** (fase de `leitor.py`):
Identificação de sequências de caracteres que violam as regras de tokenização, incluindo identificadores com caracteres minúsculos (`aaa`), símbolos não reconhecidos (`&$`) e números com formato inválido (`3..14`).

**Erros Sintáticos** (fase de `analisador.py`):
Detecção de construções que violam a gramática LL(1), como omissão de parênteses delimitadores (`5 6 +`), parênteses não balanceados (`( 3 5 *`) e presença de sequências supérfluas (`( 15 4 - ) ( 6 8 + )`).

## 9. Testes Automatizados

O arquivo `testes.py` implementa uma bateria com 83 casos de teste que contemplam:

- **Análise léxica**: validação de tokens válidos e detecção de sequências inválidas (25 variações)
- **Operadores**: cobertura completa dos operadores aritméticos, lógicos e relacionais
- **Aninhamento**: expressões em múltiplos níveis de profundidade
- **Estruturas de controle**: IF condicional e FOR iterativo
- **Rejeição de entradas**: garantia de detecção de construções sintáticamente incorretas
- **Limites**: casos extremos incluindo números negativos, reais e aninhamentos profundos
- **Integração**: validação end-to-end executando os 3 arquivos de teste do projeto

---

## 10. Geração de Código Assembly ARMv7

**Convenção de registradores:**
- `r0` — resultado da expressão atual (acumulador)
- `r1` — operando direito temporário
- `r2` / `r3` — auxiliares (resto, potenciação, loops)
- `sp` — pilha ARM para aninhamento de expressões

