from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Number:
    value: str

@dataclass
class String:
    value: str

@dataclass
class Bool:
    value: bool

@dataclass
class Identifier:
    name: str

@dataclass
class BinOp:
    left: 'Node'
    op: str
    right: 'Node'

@dataclass
class Unary:
    op: str
    expr: 'Node'

@dataclass
class Let:
    name: str
    value: 'Node'

@dataclass
class Assign:
    name: str
    value: 'Node'

@dataclass
class Print:
    value: 'Node'

@dataclass
class Block:
    statements: List['Node']

@dataclass
class If:
    cond: 'Node'
    then_block: Block
    else_block: Optional[Block]

@dataclass
class While:
    cond: 'Node'
    body: Block

@dataclass
class Program:
    statements: List['Node']

Node = (Number | String | Bool | Identifier | BinOp | Unary | Let | Assign | Print | Block | If | While | Program)
