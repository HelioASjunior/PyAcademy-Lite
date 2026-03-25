from dotenv import load_dotenv

load_dotenv()

from src.app_factory import create_app

app = create_app()
