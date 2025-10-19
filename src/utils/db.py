import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

SQLITE_PATH = os.getenv("SQLITE_PATH", "data/db.sqlite")
if not SQLITE_PATH.startswith("/"):
    # make path relative to project root
    SQLITE_PATH = os.path.join(os.path.dirname(__file__), "../../", SQLITE_PATH)

def get_engine(sqlite_path=None):
    path = sqlite_path or SQLITE_PATH
    # Normalize path
    path = os.path.abspath(path)
    engine = create_engine(f"sqlite:///{path}", connect_args={'check_same_thread': False})
    return engine
