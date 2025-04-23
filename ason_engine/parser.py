# parser.py

class ASONParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def parse(self):
        nodes = []
        while self.position < len(self.tokens):
            if self.tokens[self.position] == "@":
                self.position += 1
                refraction = self.tokens[self.position]
                self.position += 1
                if self.tokens[self.position] != "{":
                    raise SyntaxError("Expected '{' after refraction label")
                self.position += 1
                node = {"refraction": refraction, "properties": {}}
                while self.tokens[self.position] != "}":
                    key = self.tokens[self.position]
                    self.position += 1
                    if self.tokens[self.position] != ":":
                        raise SyntaxError("Expected ':' after key")
                    self.position += 1
                    value = self.tokens[self.position]
                    self.position += 1
                    node["properties"][key] = value
                    if self.tokens[self.position] == ",":
                        self.position += 1  # Skip comma
                self.position += 1  # Skip closing brace
                nodes.append(node)
            else:
                self.position += 1  # Skip unrecognized tokens
        return nodes
