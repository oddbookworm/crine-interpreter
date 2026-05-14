class Tokeniser:
    def __init__(self):
        self.tokens = []
    
    def tokenise(self, __contents):
        in_comment = 0
        for char in __contents:
            if char == "\n":
                in_comment = 0
                continue
            elif char == "#":
                in_comment = 1
            elif in_comment:
                continue
            elif char == "😭":
                self.tokens.append("+")    # convert to bf-like syntax so I don't have to mess with emojis
            elif char == "🥹":
                self.tokens.append("-")
            elif char == "💀":
                self.tokens.append(">")
            elif char == "🙏":
                self.tokens.append("<")
            elif char == "🗣":
                self.tokens.append(".")
            elif char == "✌":
                self.tokens.append(",")
            elif char == "🥀":
                self.tokens.append("[")
            elif char == "😔":
                self.tokens.append("]")
        self.tokens.append("END")
        return self.tokens