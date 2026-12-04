# LangChain AI Agent + Streamlit Chatbot

This project is prepared for the Task 2 requirements in the Emerging Tools and Applications lab examination.

## Features
- LLM integration using Groq ChatGroq.
- LangChain agent with tool selection.
- Web search using DuckDuckGo.
- Additional calculator tool.
- Streamlit chat interface with session chat history.

## 1. Requirements
- Python 3.10 or newer (Python 3.11 is recommended).
- Internet connection.
- A Groq API key.

## 2. Setup on Windows

Open this folder in VS Code, then open Terminal and run:

```powershell
py -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt, or run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 3. Configure the API key

1. Open https://console.groq.com/ and create an API key.
2. Copy `.env.example` and rename the copy to `.env`.
3. Open `.env` and replace `paste_your_groq_api_key_here` with your key.
4. Do not share or submit `.env`. It contains your private API key.

The default model is `llama-3.3-70b-versatile`. If that model is unavailable in your Groq account, set `GROQ_MODEL` in `.env` to a currently available tool-capable model from your Groq console.

## 4. Run the command-line agent

```powershell
python LangChainAgent.py
```

Try:
- `Explain artificial intelligence in simple words.`
- `Calculate 250 * 45 + 100.`
- `Search the web for recent developments in artificial intelligence.`

Type `exit` to stop.

## 5. Run the Streamlit chatbot

```powershell
streamlit run StreamlitChatbot.py
```

Streamlit normally opens the app at http://localhost:8501.

## 6. Notebook

Open `LangChainAgent.ipynb` in VS Code or Jupyter and run its cells from top to bottom. It imports the same implementation from `LangChainAgent.py`, so keep both files in this folder.

## 7. Files to submit

- Your PRN-and-name version of `LangChainAgent.ipynb`
- Your PRN-and-name version of `LangChainAgent.py`
- Your PRN-and-name version of `StreamlitChatbot.py`
- Screenshots showing general LLM answers, web search, calculator use, and the Streamlit interface

Rename the three source files according to your college's required naming convention. Do not submit `.env` or your API key.

## Troubleshooting

- **GROQ_API_KEY missing:** confirm `.env` is in this project folder and contains `GROQ_API_KEY=...`.
- **Model not found / decommissioned:** select a currently available model in Groq Console and set `GROQ_MODEL` in `.env`.
- **Package/import error:** activate the virtual environment and run `pip install -r requirements.txt` again.
- **Search error:** check your internet connection and retry. DuckDuckGo search availability can vary.
- **Port in use:** run `streamlit run StreamlitChatbot.py --server.port 8502`.

This project is a learning starter. Test it in your environment before your practical demonstration.
