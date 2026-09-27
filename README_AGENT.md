Local Agent for MG_Portfolio

Usage

- Run interactively:

```
python agent.py
```

- Ask a single question from the command line:

```
python agent.py "Who are you?"
```

Customize

- Edit `predefined_answers.json` to add exact matches, regex patterns, or keyword mapping.
- Sections:
  - `exact`: exact string -> response
  - `patterns`: regex pattern -> response
  - `keywords`: pipe-separated keywords -> response

Notes

- This agent runs locally and does not use external APIs or keys.
- For more advanced behavior, integrate a local LLM runtime or add fuzzy-matching logic.

Web chat

- Install dependencies:

```
pip install -r requirements.txt
```

- Run the site (serves static files and chat endpoint):

```
python app.py
```

Then open http://127.0.0.1:5000/index.html and click the chat icon.
