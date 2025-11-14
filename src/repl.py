from lexer import lex
from parser import Parser
from evaluator import Env, eval_node

def main():
    print("UFC REPL — :q para sair")
    env = Env()
    while True:
        try:
            line = input("UFC> ")
        except EOFError:
            break
        if line.strip() in (":q", ":quit", ":exit"):
            break
        if not line.strip():
            continue
        try:
            toks = list(lex(line + "\n"))
            ast = Parser(toks).parse_program()
            print("Tokens:", toks)
            print("AST:", ast)
            outs = eval_node(ast, env)
            for o in outs or []:
                print(o)
        except SyntaxError as e:
            print(f"ERRO DE SINTAXE: {e}")
        except NameError as e:
            print(f"ERRO DE EXECUÇÃO: {e}")
        except Exception as e:
            print(f"ERRO (inesperado): {e.__class__.__name__}: {e}")

if __name__ == "__main__":
    main()
