from backend.src import config as c


POSTGRES_DB = "new_wheels_test"
db_url = f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/{POSTGRES_DB}"

