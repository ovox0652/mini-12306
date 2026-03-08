# myapp.py
from app import create_app, LogService
from utils import response

app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
