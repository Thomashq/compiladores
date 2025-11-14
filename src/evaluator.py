from ast_nodes import *
import math

class Env(dict):
    pass

def to_number(v):
    if isinstance(v, (int, float)):
        return v
    if isinstance(v, str):
        try:
            if "." in v:
                return float(v)
            return int(v)
        except:
            raise TypeError("valor não numérico")
    if isinstance(v, bool):
        return 1 if v else 0
    raise TypeError("valor não numérico")

def eval_node(node, env: Env):
    if isinstance(node, Program):
        outputs = []
        for st in node.statements:
            r = eval_node(st, env)
            if r is not None:
                outputs.append(r)
        return outputs
    if isinstance(node, Block):
        last = None
        for st in node.statements:
            last = eval_node(st, env)
        return last
    if isinstance(node, Let):
        v = eval_node(node.value, env)
        env[node.name] = v
        return None
    if isinstance(node, Assign):
        if node.name not in env:
            raise NameError(f"variável não declarada: {node.name}")
        v = eval_node(node.value, env)
        env[node.name] = v
        return None
    if isinstance(node, Print):
        v = eval_node(node.value, env)
        print(v)
        return None
    if isinstance(node, If):
        c = eval_node(node.cond, env)
        if bool(c):
            return eval_node(node.then_block, env)
        else:
            if node.else_block is not None:
                return eval_node(node.else_block, env)
            return None
    if isinstance(node, While):
        res = None
        while bool(eval_node(node.cond, env)):
            res = eval_node(node.body, env)
        return res
    if isinstance(node, Identifier):
        if node.name not in env:
            raise NameError(f"variável não declarada: {node.name}")
        return env[node.name]
    if isinstance(node, Number):
        s = node.value
        return float(s) if "." in s else int(s)
    if isinstance(node, String):
        return node.value
    if isinstance(node, Bool):
        return node.value
    if isinstance(node, Unary):
        v = eval_node(node.expr, env)
        if node.op == "+":
            return +to_number(v)
        if node.op == "-":
            return -to_number(v)
        raise ValueError("unário inválido")
    if isinstance(node, BinOp):
        l = eval_node(node.left, env)
        r = eval_node(node.right, env)
        if node.op == "PLUS":
            if isinstance(l, str) or isinstance(r, str):
                return str(l) + str(r)
            return to_number(l) + to_number(r)
        if node.op == "MINUS":
            return to_number(l) - to_number(r)
        if node.op == "MUL":
            return to_number(l) * to_number(r)
        if node.op == "DIV":
            return to_number(l) / to_number(r)
        if node.op == "POW":
            return math.pow(to_number(l), to_number(r))
        if node.op == "AMP":
            return str(l) + str(r)
        if node.op == "EQEQ":
            return l == r
        if node.op == "NEQ":
            return l != r
        if node.op == "LT":
            return l < r
        if node.op == "LTE":
            return l <= r
        if node.op == "GT":
            return l > r
        if node.op == "GTE":
            return l >= r
        raise ValueError("op inválido")
    raise TypeError("nó inválido")
