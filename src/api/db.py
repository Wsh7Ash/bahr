from sqlalchemy import create_engine
import os
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./bahr.db")
engine = create_engine(DATABASE_URL)
