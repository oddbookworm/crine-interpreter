import parser

class Evaluator:
    def __init__(self):
        self.tree = []
        self.node = None
        self.accumulator = 0
        self.stack = []
    
    def evaluate_loop(self, statements):
        while self.accumulator != 0:
            for stmt in statements:
                self.evaluate_tree(stmt)
    
    def evaluate_tree(self, tree):
        if type(tree) == parser.Increment:
            self.accumulator += 1
        elif type(tree) == parser.Decrement:
            self.accumulator -= 1
        elif type(tree) == parser.Push:
            self.stack.append(self.accumulator)
        elif type(tree) == parser.Pop:
            self.accumulator = self.stack.pop()
        elif type(tree) == parser.Output:
            print(chr(self.accumulator), end="")
        elif type(tree) == parser.Input:
            self.accumulator = ord(input())
        elif type(tree) == parser.Loop:
            self.evaluate_loop(tree.statements)
    
    def evaluate(self, __tree):
        self.tree = __tree
        for __node in self.tree:
            self.node = __node
            self.evaluate_tree(self.node)