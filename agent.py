import json
import re
import sys
from pathlib import Path

ANS_FILE = Path(__file__).with_name('predefined_answers.json')

class LocalAgent:
    def __init__(self, answers_path=ANS_FILE):
        if not answers_path.exists():
            raise FileNotFoundError(f"Predefined answers file not found: {answers_path}")
        with open(answers_path, 'r', encoding='utf-8') as f:
            self.answers = json.load(f)

    def answer(self, prompt: str) -> str:
        prompt = prompt.strip()
        if not prompt:
            return "Please ask a question."

        # Exact match for predefined keys
        if prompt in self.answers.get('exact', {}):
            return self.answers['exact'][prompt]

        # Simple regex/key matching
        for pattern, resp in self.answers.get('patterns', {}).items():
            if re.search(pattern, prompt, re.IGNORECASE):
                return resp

        # Fallback: try simple keyword scoring
        keywords = self.answers.get('keywords', {})
        scores = {}
        for k, r in keywords.items():
            for kw in k.split('|'):
                if re.search(r"\\b" + re.escape(kw) + r"\\b", prompt, re.IGNORECASE):
                    scores[r] = scores.get(r, 0) + 1
        if scores:
            # return response with highest score
            best = max(scores.items(), key=lambda x: x[1])[0]
            return best

        # If nothing matches, build a polite default
        return self._compose_default(prompt)

    def _compose_default(self, prompt: str) -> str:
        return (
            "Please connect with me on LinkedIn or email me at mahul2203@gmail.com for further assistance. "
            "I am always happy to help and provide guidance. Thank you for reaching out!"
        )


def main():
    agent = LocalAgent()
    if len(sys.argv) > 1:
        q = ' '.join(sys.argv[1:])
        print(agent.answer(q))
        return

    print("LocalAgent interactive mode. Type 'exit' to quit.")
    while True:
        try:
            q = input('You: ').strip()
        except (EOFError, KeyboardInterrupt):
            print('\nGoodbye')
            return
        if q.lower() in {'exit', 'quit'}:
            print('Goodbye')
            return
        print('Agent:', agent.answer(q))


if __name__ == '__main__':
    main()
