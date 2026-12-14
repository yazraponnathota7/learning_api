from sqlalchemy import text
from database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        print("successfully connected")
        print(result.fetchone()[0])

except Exception as e:
    print("connection failed")
    print(e)