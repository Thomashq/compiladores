from ast_nodes import *
from lexer import Tok

class Parser:
    def __init__(self, tokens: list[Tok]):
        self.toks = tokens
        self.i = 0

    def cur(self) -> Tok:
        return self.toks[self.i]

    def eat(self, *types):
        t = self.cur()
        if t.type in types or t.value in types:
            self.i += 1
            return t
        exp = " ou ".join(types)
        got = f"{t.type}:{t.value!r}"
        raise SyntaxError(f"Esperado {exp}, encontrei {got} (linha {t.line}, col {t.col})")

    def parse_program(self) -> Program:
        stmts = self.parse_stmt_list()
        self.eat("EOF")
        return Program(stmts)

    def parse_stmt_list(self):
        stmts = []
        while self.cur().type not in ("EOF","RBRACE"):
            stmts.append(self.parse_stmt())
            # separador opcional: consome ; se houver
            if self.cur().type == "SEMI":
                self.eat("SEMI")
                # permite ; repetidos
                while self.cur().type == "SEMI":
                    self.eat("SEMI")
            # se não houver ;, simplesmente tenta ler o próximo statement
        return stmts

    def parse_block(self):
        self.eat("LBRACE")
        if self.cur().type == "RBRACE":
            self.eat("RBRACE")
            return Block([])
        stmts = self.parse_stmt_list()
        self.eat("RBRACE")
        return Block(stmts)

    def parse_stmt(self):
        t = self.cur()
        if t.type == "KEY" and t.value == "let":
            return self.parse_let()
        if t.type == "KEY" and t.value == "print":
            return self.parse_print()
        if t.type == "KEY" and t.value == "if":
            return self.parse_if()
        if t.type == "KEY" and t.value == "while":
            return self.parse_while()
        if t.type == "ID":
            t2 = self.toks[self.i+1] if self.i+1 < len(self.toks) else Tok("EOF","",t.line,t.col)
            if t2.type == "EQ":
                return self.parse_assign()
        return self.parse_exp()

    def parse_let(self):
        self.eat("KEY")
        name = self.eat("ID").value
        self.eat("EQ")
        value = self.parse_exp()
        return Let(name, value)

    def parse_assign(self):
        name = self.eat("ID").value
        self.eat("EQ")
        value = self.parse_exp()
        return Assign(name, value)

    def parse_print(self):
        self.eat("KEY")
        value = self.parse_exp()
        return Print(value)

    def parse_if(self):
        self.eat("KEY")
        cond = self.parse_exp()
        then_block = self.parse_block()
        else_block = None
        if self.cur().type == "KEY" and self.cur().value == "else":
            self.eat("KEY")
            else_block = self.parse_block()
        return If(cond, then_block, else_block)

    def parse_while(self):
        self.eat("KEY")
        cond = self.parse_exp()
        body = self.parse_block()
        return While(cond, body)

    def parse_exp(self):
        return self.parse_equality()

    def parse_equality(self):
        node = self.parse_rel()
        while self.cur().type in ("EQEQ","NEQ"):
            op = self.eat("EQEQ","NEQ").type
            right = self.parse_rel()
            node = BinOp(node, op, right)
        return node

    def parse_rel(self):
        node = self.parse_add()
        while self.cur().type in ("LT","LTE","GT","GTE"):
            op = self.eat("LT","LTE","GT","GTE").type
            right = self.parse_add()
            node = BinOp(node, op, right)
        return node

    def parse_add(self):
        node = self.parse_mul()
        while self.cur().type in ("PLUS","MINUS"):
            op = self.eat("PLUS","MINUS").type
            right = self.parse_mul()
            node = BinOp(node, op, right)
        return node

    def parse_mul(self):
        node = self.parse_concat()
        while self.cur().type in ("MUL","DIV"):
            op = self.eat("MUL","DIV").type
            right = self.parse_concat()
            node = BinOp(node, op, right)
        return node

    def parse_concat(self):
        node = self.parse_power()
        while self.cur().type in ("AMP",):
            op = self.eat("AMP").type
            right = self.parse_power()
            node = BinOp(node, op, right)
        return node

    def parse_power(self):
        node = self.parse_unary()
        if self.cur().type == "POW":
            op = self.eat("POW").type
            right = self.parse_power()
            node = BinOp(node, op, right)
        return node

    def parse_unary(self):
        signs = []
        while self.cur().type in ("PLUS","MINUS"):
            signs.append(self.eat("PLUS","MINUS").type)
        node = self.parse_atom()
        for s in reversed(signs):
            node = Unary("+" if s=="PLUS" else "-", node)
        return node

    def parse_atom(self):
        t = self.cur()
        if t.type == "INT":
            self.eat("INT")
            return Number(t.value)
        if t.type == "FLOAT":
            self.eat("FLOAT")
            return Number(t.value)
        if t.type == "STRING":
            self.eat("STRING")
            return String(t.value[1:-1])
        if t.type == "KEY" and t.value == "true":
            self.eat("KEY")
            return Bool(True)
        if t.type == "KEY" and t.value == "false":
            self.eat("KEY")
            return Bool(False)
        if t.type == "ID":
            return Identifier(self.eat("ID").value)
        if t.type == "LPAR":
            self.eat("LPAR")
            e = self.parse_exp()
            self.eat("RPAR")
            return e
        raise SyntaxError(f"Esperado atomo, encontrei {t.type}:{t.value!r} (linha {t.line}, col {t.col})")
