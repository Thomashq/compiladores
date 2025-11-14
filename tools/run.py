import argparse
import sys
import pathlib

def project_root_from_this_file():
    return pathlib.Path(__file__).resolve().parents[1]

def add_src_to_path(root):
    sys.path.append(str(root / "src"))

def load_chunks(path):
    from lexer import lex
    buf = []
    depth = 0
    def flush():
        nonlocal buf
        if buf:
            yield "\n".join(buf)
            buf = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            toks = list(lex(line + "\n"))
            opens = sum(1 for t in toks if t.type == "LBRACE")
            closes = sum(1 for t in toks if t.type == "RBRACE")
            buf.append(line)
            depth += opens - closes
            if depth == 0:
                yield from flush()
    yield from flush()

def print_header(mode, chunk):
    print("CHUNK:")
    print(chunk)

def run_tokens(chunks):
    from lexer import lex
    for chunk in chunks:
        toks = list(lex(chunk))
        print_header("tokens", chunk)
        print("Tokens:", toks)

def run_arvore(chunks):
    from lexer import lex
    from parser import Parser
    for chunk in chunks:
        print_header("arvore", chunk)
        try:
            toks = list(lex(chunk))
            ast = Parser(toks).parse_program()
            print("Tokens:", toks)
            print("AST:", ast)
        except SyntaxError as e:
            print("Tokens:", toks if 'toks' in locals() else "—")
            print(f"ERRO DE SINTAXE: {e}")
        except Exception as e:
            print(f"ERRO (inesperado): {e.__class__.__name__}: {e}")

def run_execucao(chunks):
    from lexer import lex
    from parser import Parser
    from evaluator import Env, eval_node
    env = Env()
    for chunk in chunks:
        print_header("execucao", chunk)
        try:
            toks = list(lex(chunk))
            ast = Parser(toks).parse_program()
            outs = eval_node(ast, env)
            for o in outs or []:
                print(o)
        except SyntaxError as e:
            print(f"ERRO DE SINTAXE: {e}")
        except NameError as e:
            print(f"ERRO DE EXECUÇÃO: {e}")
        except Exception as e:
            print(f"ERRO DE EXECUÇÃO (inesperado): {e.__class__.__name__}: {e}")

def run_mode(mode, file_path):
    modes = {
        "tokens": run_tokens,
        "arvore": run_arvore,
        "execucao": run_execucao,
    }
    fn = modes[mode]
    chunks = list(load_chunks(file_path))
    print(f"=== MODO: {mode} ===")
    fn(chunks)

def main():
    pr = project_root_from_this_file()
    add_src_to_path(pr)
    p = argparse.ArgumentParser()
    p.add_argument("--file", default=str(pr / "examples" / "tests.txt"))
    p.add_argument("--mode", choices=["tokens","arvore","execucao"])
    args = p.parse_args()
    if args.mode:
        run_mode(args.mode, args.file)
    else:
        for m in ("tokens","arvore","execucao"):
            run_mode(m, args.file)

if __name__ == "__main__":
    main()
