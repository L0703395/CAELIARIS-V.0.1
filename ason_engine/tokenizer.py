class ASONTokenizer:
    def __init__(self, text):
        self.text = text

    def tokenize(self):
        tokens = []
        current = ""
        in_string = False

        i = 0
        while i < len(self.text):
            char = self.text[i]

            if char == '"':
                if in_string:
                    tokens.append({'type': 'STRING', 'value': current})
                    current = ""
                    in_string = False
                else:
                    if current.strip():
                        tokens.append({'type': 'WORD', 'value': current.strip()})
                    current = ""
                    in_string = True
            elif in_string:
                current += char
            elif char in ['@', '{', '}', ':', ';']:
                if current.strip():
                    tokens.append({'type': 'WORD', 'value': current.strip()})
                tokens.append({'type': char})
                current = ""
            elif char.isspace():
                if current.strip():
                    tokens.append({'type': 'WORD', 'value': current.strip()})
                    current = ""
            else:
                current += char
            i += 1

        if current.strip():
            tokens.append({'type': 'WORD', 'value': current.strip()})

        return tokens
