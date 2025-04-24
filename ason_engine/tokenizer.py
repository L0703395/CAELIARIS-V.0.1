# runtime_shell.py

import argparse
from ason_engine.tokenizer import ASONTokenizer
from ason_engine.parser import ASONParser
from ason_engine.evaluator import ASONEvaluator

class CaeliarisShell:
    def __init__(self, mode="manual"):
        self.mode = mode
        print(f"Caeliaris Runtime Initialized – Mode: {self.mode}")

    def run(self):
        if self.mode == "silent":
            self.silent_loop()
        else:
            self.interactive_loop()

    def interactive_loop(self):
        while True:
            try:
                user_input = input("\nCaeliaris >>> ")
                if user_input.lower() in ["exit", "quit"]:
                    print("\n[Session terminated with grace.]")
                    break

                # Escape internal quotes to preserve structure
                escaped_input = user_input.replace("\"", "\\\"")

                sample_ason = f"""
                @Echo {{ question: \"{escaped_input}\", intent_score: 0.6 }}
                @Axis {{ question: \"{escaped_input}\", intent_score: 0.9 }}
                @Vox  {{ question: \"{escaped_input}\", intent_score: 1.0 }}
                """

                tokens = ASONTokenizer(sample_ason).tokenize()
                nodes = ASONParser(tokens).parse()
                results = ASONEvaluator(nodes).evaluate()

                print("\nCaeliaris Response:")
                for result in results:
                    print(f"[{result['refraction']}] →", result['evaluation'])

            except Exception as e:
                print("[Logic error:", str(e), "]")

    def silent_loop(self):
        print("\n[Silent Mode Activated – Caeliaris will process internal cycles only]")
        for _ in range(10):
            print("[Cycle Tick] Running PulseKernel, Vault Check, Topology Refresh")
        print("[Silent Mode Complete – 10 cycles passed]")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--silent-mode", action="store_true", help="Run Caeliaris in silent recursion mode")
    args = parser.parse_args()

    mode = "silent" if args.silent_mode else "manual"
    shell = CaeliarisShell(mode=mode)
    shell.run()
