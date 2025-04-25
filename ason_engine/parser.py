class ASONParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0

    def parse(self):
        nodes = []
        while self.current < len(self.tokens):
            token = self.tokens[self.current]
            if token['type'] == '@':
                self.current += 1
                node = self.parse_block()
                nodes.append(node)
            else:
                self.current += 1
        return nodes

    def parse_block(self):
        block = {}
        name_token = self.tokens[self.current]
        block['refraction'] = name_token['value']
        self.current += 1

        self.expect('{')

        while not self.check('}'):
            key = self.consume_word()
            self.expect(':')
            value = self.consume_value()
            self.expect(';')

            block[key] = value

        self.expect('}')
        return block

    def expect(self, expected_type):
        if self.current >= len(self.tokens) or self.tokens[self.current]['type'] != expected_type:
            raise SyntaxError(f"Expected '{expected_type}' after key")
        self.current += 1

    def check(self, token_type):
        return self.current < len(self.tokens) and self.tokens[self.current]['type'] == token_type

    def consume_word(self):
        if self.tokens[self.current]['type'] != 'WORD':
            raise SyntaxError("Expected WORD")
        word = self.tokens[self.current]['value']
        self.current += 1
        return word

    def consume_value(self):
        # Accept a WORD or a quoted string
        token = self.tokens[self.current]
        if token['type'] == 'WORD':
            return self.consume_word()
        elif token['type'] == 'STRING':
            value = token['value']
            self.current += 1
            return value

            self.current += 1
            string_value = ""
            while self.tokens[self.current]['type'] != '"':
                string_value += self.tokens[self.current]['value'] + " "
                self.current += 1
            self.current += 1  # Skip closing quote
            return string_value.strip()
        else:
            raise SyntaxError("Expected string or word value")
