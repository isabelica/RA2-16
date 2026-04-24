.section .text
.global _start

_start:
    MOV sp, #0x20000

    @ -=-=-=-=-= Linha 1 -=-=-=-=-=
    MOV r0, #3
    PUSH {r0}
    MOV r0, #2
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    LDR r1, =__res
    MOV r2, #0
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 2 -=-=-=-=-=
    MOV r0, #100
    PUSH {r0}
    MOV r0, #20
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    SUB r0, r0, r1
    LDR r1, =__res
    MOV r2, #1
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 3 -=-=-=-=-=
    MOV r0, #5
    PUSH {r0}
    MOV r0, #4
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MUL r0, r0, r1
    LDR r1, =__res
    MOV r2, #2
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 4 -=-=-=-=-=
    MOV r0, #50
    PUSH {r0}
    MOV r0, #2
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r2, #0            @ r2 = quociente = 0
RDIV_LOOP_1:
    CMP r0, r1
    BLT RDIV_END_2      @ sai se dividendo < divisor
    SUB r0, r0, r1        @ dividendo -= divisor
    ADD r2, r2, #1        @ quociente++
    B RDIV_LOOP_1
RDIV_END_2:
    MOV r0, r2            @ r0 = quociente (real aprox.)
    LDR r1, =__res
    MOV r2, #3
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 5 -=-=-=-=-=
    MOV r0, #12
    PUSH {r0}
    MOV r0, #5
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r2, #0            @ r2 = quociente = 0
DIV_LOOP_3:
    CMP r0, r1
    BLT DIV_END_4      @ sai se dividendo < divisor
    SUB r0, r0, r1        @ dividendo -= divisor
    ADD r2, r2, #1        @ quociente++
    B DIV_LOOP_3
DIV_END_4:
    MOV r0, r2            @ r0 = quociente
    LDR r1, =__res
    MOV r2, #4
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 6 -=-=-=-=-=
    MOV r0, #17
    PUSH {r0}
    MOV r0, #4
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
MOD_LOOP_5:
    CMP r0, r1
    BLT MOD_END_6
    SUB r0, r0, r1
    B MOD_LOOP_5
MOD_END_6:
    LDR r1, =__res
    MOV r2, #5
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 7 -=-=-=-=-=
    MOV r0, #3
    PUSH {r0}
    MOV r0, #4
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r3, r1
    MOV r2, r0
    MOV r0, #1
POW_LOOP_7:
    CMP r3, #0
    BLE POW_END_8
    MUL r0, r0, r2    @ r0 *= base
    SUB r3, r3, #1    @ decrementa expoente
    B POW_LOOP_7
POW_END_8:
    LDR r1, =__res
    MOV r2, #6
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 8 -=-=-=-=-=
    @ MEM store: X = 42.7
    MOV r0, #42
    LDR r1, =_var_X
    STR r0, [r1]
    LDR r1, =__res
    MOV r2, #7
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 9 -=-=-=-=-=
    LDR r1, =_var_X
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #40
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BGE CMP_T_9
    MOV r0, #0
    B CMP_END_10
CMP_T_9:
    MOV r0, #1
CMP_END_10:
    LDR r1, =__res
    MOV r2, #8
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 10 -=-=-=-=-=
    LDR r1, =__res
    MOV r2, #7
    LDR r0, [r1, r2, LSL #2]  @ r0 = __res[7]
    LDR r1, =__res
    MOV r2, #9
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 11 -=-=-=-=-=
    LDR r1, =_var_X
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #40
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BGE CMP_T_13
    MOV r0, #0
    B CMP_END_14
CMP_T_13:
    MOV r0, #1
CMP_END_14:
    CMP r0, #0
    BEQ IF_ELSE_11   @ se falso, vai para ELSE
    LDR r1, =_var_X
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #10
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    B IF_END_12
IF_ELSE_11:
    LDR r1, =_var_X
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #10
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    SUB r0, r0, r1
IF_END_12:
    LDR r1, =__res
    MOV r2, #10
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 12 -=-=-=-=-=
    @ MEM store: Y = 99
    MOV r0, #99
    LDR r1, =_var_Y
    STR r0, [r1]
    LDR r1, =__res
    MOV r2, #11
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 13 -=-=-=-=-=
    LDR r1, =_var_Y
    LDR r0, [r1]
    PUSH {r0}
    LDR r1, =_var_X
    LDR r0, [r1]
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BEQ CMP_T_15
    MOV r0, #0
    B CMP_END_16
CMP_T_15:
    MOV r0, #1
CMP_END_16:
    LDR r1, =__res
    MOV r2, #12
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 14 -=-=-=-=-=
    LDR r1, =_var_Y
    LDR r0, [r1]
    PUSH {r0}
    LDR r1, =_var_X
    LDR r0, [r1]
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BNE CMP_T_17
    MOV r0, #0
    B CMP_END_18
CMP_T_17:
    MOV r0, #1
CMP_END_18:
    LDR r1, =__res
    MOV r2, #13
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 15 -=-=-=-=-=
FOR_START_19:
    MOV r0, #100
    PUSH {r0}
    LDR r1, =_var_Y
    LDR r0, [r1]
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
    BEQ FOR_END_20   @ sai se condicao falsa
    LDR r1, =_var_Y
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #10
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    ADD r0, r0, r1
    B FOR_START_19  @ volta para condicao
FOR_END_20:
    LDR r1, =__res
    MOV r2, #14
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 16 -=-=-=-=-=
    LDR r1, =_var_Y
    LDR r0, [r1]
    PUSH {r0}
    LDR r1, =_var_X
    LDR r0, [r1]
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BNE CMP_T_25
    MOV r0, #0
    B CMP_END_26
CMP_T_25:
    MOV r0, #1
CMP_END_26:
    CMP r0, #0
    BEQ IF_ELSE_23   @ se falso, vai para ELSE
    LDR r1, =_var_Y
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #5
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MUL r0, r0, r1
    B IF_END_24
IF_ELSE_23:
    LDR r1, =_var_Y
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #2
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    MOV r2, #0            @ r2 = quociente = 0
RDIV_LOOP_27:
    CMP r0, r1
    BLT RDIV_END_28      @ sai se dividendo < divisor
    SUB r0, r0, r1        @ dividendo -= divisor
    ADD r2, r2, #1        @ quociente++
    B RDIV_LOOP_27
RDIV_END_28:
    MOV r0, r2            @ r0 = quociente (real aprox.)
IF_END_24:
    LDR r2, =_var_Z
    STR r0, [r2]
    LDR r1, =__res
    MOV r2, #15
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 17 -=-=-=-=-=
    LDR r1, =_var_Z
    LDR r0, [r1]
    PUSH {r0}
    MOV r0, #1
    MOV r1, r0   @ operando direito em r1
    POP {r0}    @ operando esquerdo em r0
    CMP r0, r1
    BGT CMP_T_29
    MOV r0, #0
    B CMP_END_30
CMP_T_29:
    MOV r0, #1
CMP_END_30:
    LDR r1, =__res
    MOV r2, #16
    STR r0, [r1, r2, LSL #2]

    @ -=-=-=-=-= Linha 18 -=-=-=-=-=
    @ MEM load: r0 = X
    LDR r1, =_var_X
    LDR r0, [r1]
    LDR r1, =__res
    MOV r2, #17
    STR r0, [r1, r2, LSL #2]

_end:
    B _end   @ loop infinito (halt)

.section .data
__res: .space 72  @ vetor de resultados
_var_X: .word 0   @ variavel X
_var_Y: .word 0   @ variavel Y
_var_Z: .word 0   @ variavel Z