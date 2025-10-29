from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from src import config
from src.libs.database import schemas

master_database_settings = schemas.DatabaseSettings.model_validate(config.settings.DATABASE.MASTER)
engine = create_engine(master_database_settings.async_url)

Base = declarative_base()
Session = sessionmaker(bind=engine)
