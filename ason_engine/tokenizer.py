# tokenizer.py

class ASONTokenizer:
    def __init__(self, text):
        self.text = text

    def tokenize(self):
        tokens = []
        current_token = ""
        for char in self.text:
            if char.isspace():
                if current_token:
                    tokens.append(current_token)
                    current_token = ""
            elif char in ["{", "}", ":", "@", ","]:
                if current_token:
                    tokens.append(current_token)
                    current_token = ""
                tokens.append(char)
            else:
                current_token += char

        if current_token:
            tokens.append(current_token)

        return tokens
