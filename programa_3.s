.section .text
.global _start

_start:
    MOV sp, #0x20000

    @ -=-=-=-=-= Linha 1 -=-=-=-=-=
    MOV r0, #15
    PUSH {r0}
    MOV r0, #10
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    LDR r1, =__res
    MOV r2, #0
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 2 -=-=-=-=-=
    MOV r0, #25
    PUSH {r0}
    MOV r0, #15
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    SUB r0, r0, r1
    LDR r1, =__res
    MOV r2, #1
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 3 -=-=-=-=-=
    MOV r0, #8
    PUSH {r0}
    MOV r0, #7
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MUL r0, r0, r1
    LDR r1, =__res
    MOV r2, #2
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 4 -=-=-=-=-=
    MOV r0, #144
    PUSH {r0}
    MOV r0, #12
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r2, #0            @ r2 = quociente = 0
DIV_LOOP_1:
    CMP r0, r1
    BLT DIV_END_2      @ sai se dividendo < divisor
    SUB r0, r0, r1        @ dividendo -= divisor
    ADD r2, r2, #1        @ quociente++
    B DIV_LOOP_1
DIV_END_2:
    MOV r0, r2            @ r0 = quociente
    LDR r1, =__res
    MOV r2, #3
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 5 -=-=-=-=-=
    MOV r0, #23
    PUSH {r0}
    MOV r0, #5
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
MOD_LOOP_3:
    CMP r0, r1
    BLT MOD_END_4
    SUB r0, r0, r1
    B MOD_LOOP_3
MOD_END_4:
    LDR r1, =__res
    MOV r2, #4
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 6 -=-=-=-=-=
    MOV r0, #5
    PUSH {r0}
    MOV r0, #3
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r3, r1
    MOV r2, r0
    MOV r0, #1
POW_LOOP_5:
    CMP r3, #0
    BLE POW_END_6
    MUL r0, r0, r2    @ r0 *= base
    SUB r3, r3, #1    @ decrementa expoente
    B POW_LOOP_5
POW_END_6:
    LDR r1, =__res
    MOV r2, #5
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 7 -=-=-=-=-=
    MOV r0, #88
    PUSH {r0}
    MOV r0, #44
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r2, #0            @ r2 = quociente = 0
RDIV_LOOP_7:
    CMP r0, r1
    BLT RDIV_END_8      @ sai se dividendo < divisor
    SUB r0, r0, r1        @ dividendo -= divisor
    ADD r2, r2, #1        @ quociente++
    B RDIV_LOOP_7
RDIV_END_8:
    MOV r0, r2            @ r0 = quociente (real aprox.)
    LDR r1, =__res
    MOV r2, #6
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 8 -=-=-=-=-=
    @ MEM store: RESULT = 77
    MOV r0, #77
    LDR r1, =_var_RESULT
    STR r0, [r1]
    LDR r1, =__res
    MOV r2, #7
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 9 -=-=-=-=-=
    LDR r1, =_var_RESULT
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #50
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BLE CMP_T_9
    MOV r0, #0
    B CMP_END_10
CMP_T_9:
    MOV r0, #1
CMP_END_10:
    LDR r1, =__res
    MOV r2, #8
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 10 -=-=-=-=-=
    LDR r1, =_var_RESULT
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #50
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BLE CMP_T_13
    MOV r0, #0
    B CMP_END_14
CMP_T_13:
    MOV r0, #1
CMP_END_14:
    CMP r0, #0
    BEQ IF_ELSE_11   @ se falso, vai para ELSE
    LDR r1, =_var_RESULT
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #2
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r3, r1
    MOV r2, r0
    MOV r0, #1
POW_LOOP_15:
    CMP r3, #0
    BLE POW_END_16
    MUL r0, r0, r2    @ r0 *= base
    SUB r3, r3, #1    @ decrementa expoente
    B POW_LOOP_15
POW_END_16:
    B IF_END_12
IF_ELSE_11:
    LDR r1, =_var_RESULT
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #2
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r2, #0            @ r2 = quociente = 0
DIV_LOOP_17:
    CMP r0, r1
    BLT DIV_END_18      @ sai se dividendo < divisor
    SUB r0, r0, r1        @ dividendo -= divisor
    ADD r2, r2, #1        @ quociente++
    B DIV_LOOP_17
DIV_END_18:
    MOV r0, r2            @ r0 = quociente
IF_END_12:
    LDR r1, =__res
    MOV r2, #9
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 11 -=-=-=-=-=
    LDR r1, =__res
    MOV r2, #7
    LDR r0, [r1, r2, LSL #2]  @ r0 = __res[7]
    LDR r1, =__res
    MOV r2, #10
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 12 -=-=-=-=-=
    MOV r0, #100
    PUSH {r0}
    MOV r0, #200
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    LDR r1, =__res
    MOV r2, #11
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 13 -=-=-=-=-=
    MOV r0, #7
    PUSH {r0}
    MOV r0, #8
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MUL r0, r0, r1
    LDR r1, =__res
    MOV r2, #12
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 14 -=-=-=-=-=
    MOV r0, #30
    PUSH {r0}
    MOV r0, #5
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    SUB r0, r0, r1
    LDR r1, =__res
    MOV r2, #13
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 15 -=-=-=-=-=
    MOV r0, #10
    PUSH {r0}
    MOV r0, #5
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BGT CMP_T_21
    MOV r0, #0
    B CMP_END_22
CMP_T_21:
    MOV r0, #1
CMP_END_22:
    CMP r0, #0
    BEQ IF_ELSE_19   @ se falso, vai para ELSE
    MOV r0, #20
    B IF_END_20
IF_ELSE_19:
    MOV r0, #10
IF_END_20:
    LDR r1, =__res
    MOV r2, #14
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 16 -=-=-=-=-=
    @ MEM store: VAR1 = 150
    MOV r0, #150
    LDR r1, =_var_VAR1
    STR r0, [r1]
    LDR r1, =__res
    MOV r2, #15
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 17 -=-=-=-=-=
    @ MEM store: VAR2 = 150
    MOV r0, #150
    LDR r1, =_var_VAR2
    STR r0, [r1]
    LDR r1, =__res
    MOV r2, #16
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 18 -=-=-=-=-=
FOR_START_23:
    MOV r0, #100
    PUSH {r0}
    MOV r0, #200
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BGT CMP_T_25
    MOV r0, #0
    B CMP_END_26
CMP_T_25:
    MOV r0, #1
CMP_END_26:
    CMP r0, #0
    BEQ FOR_END_24   @ sai se condicao falsa
    LDR r1, =_var_VAR1
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #10
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    B FOR_START_23  @ volta para condicao
FOR_END_24:
    LDR r1, =__res
    MOV r2, #17
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 19 -=-=-=-=-=
    LDR r1, =_var_VAR1
    LDR r0, [r1]
    PUSH {r0}
    LDR r1, =_var_VAR2
    LDR r0, [r1]
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BEQ CMP_T_27
    MOV r0, #0
    B CMP_END_28
CMP_T_27:
    MOV r0, #1
CMP_END_28:
    LDR r1, =__res
    MOV r2, #18
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 20 -=-=-=-=-=
    @ MEM load: r0 = RESULT
    LDR r1, =_var_RESULT
    LDR r0, [r1]
    LDR r1, =__res
    MOV r2, #19
    STR r0, [r1, r2, LSL #2]

_end:
    B _end   @ loop infinito (halt)

.section .data
__res: .space 80  @ vetor de resultados
_var_RESULT: .word 0   @ variavel RESULT
_var_VAR1: .word 0   @ variavel VAR1
_var_VAR2: .word 0   @ variavel VAR2