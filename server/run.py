from app import create_app
from app.services.CodeAiService import CodeLanguageService

# create a flask app 
code_ai_service = CodeLanguageService("server/models/code_language_model.pkl")
app = create_app(code_ai_service)

if __name__ == "__main__":
    app.run(port=5001)