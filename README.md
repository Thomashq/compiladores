# UFC Lang v3 — Front-end + REPL com modos e avaliador

Estrutura:
- grammar/
  - ebnf.txt
  - cfg_tokens.txt
- src/
  - ast_nodes.py
  - lexer.py
  - parser.py
  - evaluator.py
  - repl.py
- examples/
  - tests.txt
  - tokens_jflap.txt

## Rodar
```bash
python3 src/repl.py
```
Modos do REPL:
- `:modo arvore`    → imprime Tokens e AST
- `:modo execucao`  → avalia e imprime resultados (padrão)
- `:modo tokens`    → imprime apenas Tokens

Sair: `:q`
