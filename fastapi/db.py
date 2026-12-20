import asyncio
import asyncpg
from urllib.parse import quote_plus

PROTOCOL = "postgresql"
USERNAME = "server_b2"
PASSWORD = "P@ssw0rd"
HOST = "server-1"
PORT = 5435
DATABASE = "database"

POSTGRESQL_URL = f"{PROTOCOL}://{USERNAME}:{quote_plus(PASSWORD)}@{HOST}:{PORT}/{DATABASE}"


# create table
async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        password VARCHAR(50) NOT NULL
    )
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def create_user(username, password):
    sql = """
    INSERT INTO users (username, password)
    VALUES ($1, $2)
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql, username, password)
    finally:
        await conn.close()


async def read_user():
    sql = """
    SELECT id, username FROM users ORDER BY id
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        result = await conn.fetch(sql)
        rows = [dict(row) for row in result]
        print(rows)
        return rows
    finally:
        await conn.close()


async def update_user(id, username, password):
    sql = """
    UPDATE users
    SET username = $1, password = $2
    WHERE id = $3
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql, username, password, int(id))
    finally:
        await conn.close()


async def delete_user(id):
    sql = """
    DELETE FROM users WHERE id = $1
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql, int(id))
    finally:
        await conn.close()


async def main():
    await create_table()
    await create_user("aaaaaa", "aaaaaa")
    await create_user("bbbbbb", "bbbbbb")
    await read_user()
    # await delete_user(1)
    await update_user(2, "zzzzzz", "zzzzzz")
    await read_user()
    print("success")


if __name__ == "__main__":
    asyncio.run(main())