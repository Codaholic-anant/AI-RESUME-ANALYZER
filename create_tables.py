from database.db import engine
from database.models import Base

print("creating tables..")

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")

