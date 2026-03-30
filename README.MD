# Restart or upgrade Python
Remove-Item -Recurse -Force .venv
python -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt
adk web

#Every time start working:
.\.venv\Scripts\Activate
adk web

#When you clone the repo on a new machine:
python -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt

#API key to .env or

#Set API key in Windows user environment
setx GOOGLE_API_KEY "your_api_key_here"
echo $env:GOOGLE_API_KEY
