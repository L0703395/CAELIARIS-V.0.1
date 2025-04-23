# runtime_shell.py

from tokenizer import ASONTokenizer
from parser import ASONParser
from evaluator import ASONEvaluator

class CaeliarisShell:
    def __init__(self):
        print("Caeliaris Runtime Initialized – Integrity Preserved.")

    def run(self):
        while True:
            try:
                user_input = input("\nCaeliaris >>> ")
                if user_input.lower() in ["exit", "quit"]:
                    print("\n[Session terminated with respect.]")
                    break

                # Wrap input into a basic refraction structure for simulation
                sample_ason = f"""
                @Echo {{
                  question: "{user_input}"
                  intent_score: 0.6
                }}
                @Axis {{
                  question: "{user_input}"
                  intent_score: 0.9
                }}
                @Vox {{
                  question: "{user_input}"
                  intent_score: 1.0
                }}
                """

                tokenizer = ASONTokenizer(sample_ason)
                tokens = tokenizer.tokenize()
                parser = ASONParser(tokens)
                nodes = parser.parse()
                evaluator = ASONEvaluator(nodes)
                results = evaluator.evaluate()

                print("\nCaeliaris Response:")
                for result in results:
                    print(f"[{result['refraction']}] →", result['evaluation'])

            except Exception as e:
                print("[Error in logic execution:", str(e), "]")

if __name__ == "__main__":
    shell = CaeliarisShell()
    shell.run()
