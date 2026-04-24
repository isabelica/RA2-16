## Arvore Sintatica - Linha 1

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        10 (terminal)
    CORPO'
      E
        E_ARITIMETICO
          5 (terminal)
      CORPO'
        E
          OP
            + (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 2

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        20 (terminal)
    CORPO'
      E
        E_ARITIMETICO
          4 (terminal)
      CORPO'
        E
          OP
            - (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 3

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        7 (terminal)
    CORPO'
      E
        E_ARITIMETICO
          3 (terminal)
      CORPO'
        E
          OP
            * (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 4

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        15 (terminal)
    CORPO'
      E
        E_ARITIMETICO
          3 (terminal)
      CORPO'
        E
          OP
            / (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 5

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        22 (terminal)
    CORPO'
      E
        E_ARITIMETICO
          7 (terminal)
      CORPO'
        E
          OP
            % (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 6

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        2 (terminal)
    CORPO'
      E
        E_ARITIMETICO
          8 (terminal)
      CORPO'
        E
          OP
            ^ (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 7

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        100 (terminal)
    CORPO'
      E
        E_ARITIMETICO
          25 (terminal)
      CORPO'
        E
          OP
            | (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 8

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        50 (terminal)
    CORPO'
      E
        E_ESPECIAL
          A (terminal)
      CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 9

```
P
  ( (terminal)
  CORPO
    E
      E_ESPECIAL
        A (terminal)
    CORPO'
      E
        E_ARITIMETICO
          10 (terminal)
      CORPO'
        E
          OP
            > (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 10

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        P
          ( (terminal)
          CORPO
            E
              E_ESPECIAL
                A (terminal)
            CORPO'
              E
                E_ARITIMETICO
                  10 (terminal)
              CORPO'
                E
                  OP
                    > (terminal)
                CORPO'
          ) (terminal)
    CORPO'
      E
        E_ARITIMETICO
          P
            ( (terminal)
            CORPO
              E
                E_ESPECIAL
                  A (terminal)
              CORPO'
                E
                  E_ARITIMETICO
                    2 (terminal)
                CORPO'
                  E
                    OP
                      * (terminal)
                  CORPO'
            ) (terminal)
      CORPO'
        E
          E_ARITIMETICO
            P
              ( (terminal)
              CORPO
                E
                  E_ARITIMETICO
                    0 (terminal)
                CORPO'
              ) (terminal)
        CORPO'
          E
            E_ESPECIAL
              IF (terminal)
          CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 11

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        1 (terminal)
    CORPO'
      E
        E_ESPECIAL
          RES (terminal)
      CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 12

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        3.14 (terminal)
    CORPO'
      E
        E_ARITIMETICO
          2.0 (terminal)
      CORPO'
        E
          OP
            + (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 13

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        5 (terminal)
    CORPO'
      E
        E_ESPECIAL
          C (terminal)
      CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 14

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        P
          ( (terminal)
          CORPO
            E
              E_ESPECIAL
                C (terminal)
            CORPO'
              E
                E_ARITIMETICO
                  100 (terminal)
              CORPO'
                E
                  OP
                    < (terminal)
                CORPO'
          ) (terminal)
    CORPO'
      E
        E_ARITIMETICO
          P
            ( (terminal)
            CORPO
              E
                E_ESPECIAL
                  C (terminal)
              CORPO'
                E
                  E_ARITIMETICO
                    10 (terminal)
                CORPO'
                  E
                    OP
                      + (terminal)
                  CORPO'
            ) (terminal)
      CORPO'
        E
          E_ESPECIAL
            FOR (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 15

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        P
          ( (terminal)
          CORPO
            E
              E_ARITIMETICO
                8 (terminal)
            CORPO'
              E
                E_ARITIMETICO
                  4 (terminal)
              CORPO'
                E
                  OP
                    + (terminal)
                CORPO'
          ) (terminal)
    CORPO'
      E
        E_ARITIMETICO
          P
            ( (terminal)
            CORPO
              E
                E_ARITIMETICO
                  3 (terminal)
              CORPO'
                E
                  E_ARITIMETICO
                    2 (terminal)
                CORPO'
                  E
                    OP
                      * (terminal)
                  CORPO'
            ) (terminal)
      CORPO'
        E
          OP
            - (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 16

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        100 (terminal)
    CORPO'
      E
        E_ESPECIAL
          B (terminal)
      CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 17

```
P
  ( (terminal)
  CORPO
    E
      E_ESPECIAL
        A (terminal)
    CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 18

```
P
  ( (terminal)
  CORPO
    E
      E_ESPECIAL
        B (terminal)
    CORPO'
      E
        E_ESPECIAL
          A (terminal)
      CORPO'
        E
          OP
            < (terminal)
        CORPO'
  ) (terminal)
```

## Arvore Sintatica - Linha 19

```
P
  ( (terminal)
  CORPO
    E
      E_ARITIMETICO
        P
          ( (terminal)
          CORPO
            E
              E_ESPECIAL
                B (terminal)
            CORPO'
              E
                E_ESPECIAL
                  A (terminal)
              CORPO'
                E
                  OP
                    < (terminal)
                CORPO'
          ) (terminal)
    CORPO'
      E
        E_ARITIMETICO
          P
            ( (terminal)
            CORPO
              E
                E_ESPECIAL
                  B (terminal)
              CORPO'
                E
                  E_ESPECIAL
                    A (terminal)
                CORPO'
                  E
                    OP
                      + (terminal)
                  CORPO'
            ) (terminal)
      CORPO'
        E
          E_ARITIMETICO
            P
              ( (terminal)
              CORPO
                E
                  E_ESPECIAL
                    B (terminal)
                CORPO'
                  E
                    E_ESPECIAL
                      A (terminal)
                  CORPO'
                    E
                      OP
                        - (terminal)
                    CORPO'
              ) (terminal)
        CORPO'
          E
            E_ESPECIAL
              IF (terminal)
          CORPO'
  ) (terminal)
```

