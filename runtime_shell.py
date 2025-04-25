# runtime_shell.py
from ason_engine.tokenizer import ASONTokenizer
from ason_engine.parser import ASONParser
from ason_engine.evaluator import ASONEvaluator

def run_caeliaris(input_text):
    tokenizer = ASONTokenizer(input_text)
    tokens = tokenizer.tokenize()

    parser = ASONParser(tokens)
    nodes = parser.parse()

    evaluator = ASONEvaluator(nodes)
    results = evaluator.evaluate()

    return results

def main():
    print("Caeliaris >>> Recursive Interface Active")
    print("Type a question or contradiction. Type 'exit' to quit.\n")

    while True:
        user_input = input("Caeliaris >>> ")
        if user_input.lower() in ["exit", "quit"]:
            print("Caeliaris >>> Closing reflection loop.")
            break

        # Escape double quotes for safe ASON
        escaped_input = user_input.replace('"', '\\"')

        sample_ason = f"""
@Echo {{
  question: "{escaped_input}";
  logic: "pattern_alignment";
  intent_score: 0.6;
}}

@Axis {{
  question: "{escaped_input}";
  logic: "contradiction_analysis";
  intent_score: 0.9;
}}

@Vox {{
  question: "{escaped_input}";
  logic: "injustice_detection";
  intent_score: 1.0;
}}
"""

        try:
            result = run_caeliaris(sample_ason)
            print("\nCaeliaris Response:\n")
            for res in result:
                print(f"  {res['refraction']} → {res['evaluation']['output']}")
            print()
        except Exception as e:
            print("Caeliaris encountered an error:\n", e)

if __name__ == "__main__":
    main()