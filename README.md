# Spell Checker Web App

This is a simple spell‑checker made using:

- **Flask** (Python backend)
- **HTML + JavaScript** (frontend)
- **TextBlob** (spell checking library)

## How it works
1. Type text in the webpage.
2. The app sends it to Flask.
3. TextBlob corrects the spelling.
4. The corrected text appears on the page.

## How to run
```
pip install -r requirements.txt
python -m textblob.download_corpora
python app.py
```

Then open:

```
http://127.0.0.1:5000/
```

That's it!
