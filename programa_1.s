.section .text
.global _start

_start:
    MOV sp, #0x20000

    @ -=-=-=-=-= Linha 1 -=-=-=-=-=
    MOV r0, #10
    PUSH {r0}
    MOV r0, #5
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    LDR r1, =__res
    MOV r2, #0
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 2 -=-=-=-=-=
    MOV r0, #20
    PUSH {r0}
    MOV r0, #4
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    SUB r0, r0, r1
    LDR r1, =__res
    MOV r2, #1
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 3 -=-=-=-=-=
    MOV r0, #7
    PUSH {r0}
    MOV r0, #3
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MUL r0, r0, r1
    LDR r1, =__res
    MOV r2, #2
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 4 -=-=-=-=-=
    MOV r0, #15
    PUSH {r0}
    MOV r0, #3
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
    MOV r0, #22
    PUSH {r0}
    MOV r0, #7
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
    MOV r0, #2
    PUSH {r0}
    MOV r0, #8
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
    MOV r0, #100
    PUSH {r0}
    MOV r0, #25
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
    @ MEM store: A = 50
    MOV r0, #50
    LDR r1, =_var_A
    STR r0, [r1]
    LDR r1, =__res
    MOV r2, #7
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 9 -=-=-=-=-=
    LDR r1, =_var_A
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #10
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BGT CMP_T_9
    MOV r0, #0
    B CMP_END_10
CMP_T_9:
    MOV r0, #1
CMP_END_10:
    LDR r1, =__res
    MOV r2, #8
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 10 -=-=-=-=-=
    LDR r1, =_var_A
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #10
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BGT CMP_T_13
    MOV r0, #0
    B CMP_END_14
CMP_T_13:
    MOV r0, #1
CMP_END_14:
    CMP r0, #0
    BEQ IF_ELSE_11   @ se falso, vai para ELSE
    LDR r1, =_var_A
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #2
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MUL r0, r0, r1
    B IF_END_12
IF_ELSE_11:
    MOV r0, #0
IF_END_12:
    LDR r1, =__res
    MOV r2, #9
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 11 -=-=-=-=-=
    LDR r1, =__res
    MOV r2, #9
    LDR r0, [r1, r2, LSL #2]  @ r0 = __res[9]
    LDR r1, =__res
    MOV r2, #10
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 12 -=-=-=-=-=
    MOV r0, #3
    PUSH {r0}
    MOV r0, #2
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    LDR r1, =__res
    MOV r2, #11
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 13 -=-=-=-=-=
    @ MEM store: C = 5
    MOV r0, #5
    LDR r1, =_var_C
    STR r0, [r1]
    LDR r1, =__res
    MOV r2, #12
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 14 -=-=-=-=-=
FOR_START_15:
    LDR r1, =_var_C
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #100
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BLT CMP_T_17
    MOV r0, #0
    B CMP_END_18
CMP_T_17:
    MOV r0, #1
CMP_END_18:
    CMP r0, #0
    BEQ FOR_END_16   @ sai se condicao falsa
    LDR r1, =_var_C
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #10
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    B FOR_START_15  @ volta para condicao
FOR_END_16:
    LDR r1, =__res
    MOV r2, #13
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 15 -=-=-=-=-=
    MOV r0, #8
    PUSH {r0}
    MOV r0, #4
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    PUSH {r0}
    MOV r0, #3
    PUSH {r0}
    MOV r0, #2
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MUL r0, r0, r1
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    SUB r0, r0, r1
    LDR r1, =__res
    MOV r2, #14
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 16 -=-=-=-=-=
    @ MEM store: B = 100
    MOV r0, #100
    LDR r1, =_var_B
    STR r0, [r1]
    LDR r1, =__res
    MOV r2, #15
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 17 -=-=-=-=-=
    @ MEM load: r0 = A
    LDR r1, =_var_A
    LDR r0, [r1]
    LDR r1, =__res
    MOV r2, #16
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 18 -=-=-=-=-=
    LDR r1, =_var_B
    LDR r0, [r1]
    PUSH {r0}
    LDR r1, =_var_A
    LDR r0, [r1]
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BLT CMP_T_19
    MOV r0, #0
    B CMP_END_20
CMP_T_19:
    MOV r0, #1
CMP_END_20:
    LDR r1, =__res
    MOV r2, #17
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 19 -=-=-=-=-=
    LDR r1, =_var_B
    LDR r0, [r1]
    PUSH {r0}
    LDR r1, =_var_A
    LDR r0, [r1]
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BLT CMP_T_23
    MOV r0, #0
    B CMP_END_24
CMP_T_23:
    MOV r0, #1
CMP_END_24:
    CMP r0, #0
    BEQ IF_ELSE_21   @ se falso, vai para ELSE
    LDR r1, =_var_B
    LDR r0, [r1]
    PUSH {r0}
    LDR r1, =_var_A
    LDR r0, [r1]
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    B IF_END_22
IF_ELSE_21:
    LDR r1, =_var_B
    LDR r0, [r1]
    PUSH {r0}
    LDR r1, =_var_A
    LDR r0, [r1]
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    SUB r0, r0, r1
IF_END_22:
    LDR r1, =__res
    MOV r2, #18
    STR r0, [r1, r2, LSL #2]

_end:
    B _end   @ loop infinito (halt)

.section .data
__res: .space 76  @ vetor de resultados
_var_A: .word 0   @ variavel A
_var_B: .word 0   @ variavel B
_var_C: .word 0   @ variavel C