class Increment:
    pass
class Decrement:
    pass
class Push:
    pass
class Pop:
    pass
class Output:
    pass
class Input:
    pass
class Loop:
    def __init__(self, statements):
        self.statements = statements

class Parser:
    def __init__(self):
        self.tokens = []
        self.tree = []
        self.index = 0
    
    def peek(self, amount):
        try:
            return self.tokens[self.index + amount]
        except:
            return ""
    
    def consume(self):
        return self.tokens[self.index]

    def advance(self):
        self.index += 1
        return self.tokens[self.index - 1]

    def parse_loop(self):
        statements = []
        while self.consume() != "]":
            stmt = self.parse_stmt()

            if not stmt:
                print("twin wheres the 😔")
                exit(1)
            
            statements.append(stmt)
        return Loop(statements)

    def parse_stmt(self):
        beginning = self.advance()
        if beginning == "+":
            return Increment()
        elif beginning == "-":
            return Decrement()
        elif beginning == ">":
            return Push()
        elif beginning == "<":
            return Pop()
        elif beginning == ".":
            return Output()
        elif beginning == ",":
            return Input()
        elif beginning == "[":
            return self.parse_loop()

    def at_end(self):
        return self.consume() == "END"

    def parse(self, __tokens):
        self.tokens = __tokens
        while not self.at_end():
            node = self.parse_stmt()
            self.tree.append(node)
        return self.tree