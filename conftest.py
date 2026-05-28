import os
import sqlite3
import pytest


@pytest.fixture(scope="session")
def db_conection():
    current_dir =os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(current_dir, "test.db")
    connection= sqlite3.connect(db_path)
    yield connection
    connection.close()


@pytest.fixture(scope="session")
def prepare_blacklist(db_conection):
    cursor=db_conection.cursor()
    cursor.execute("DROP TABLE IF EXISTS blacklist")
    cursor.execute("CREATE TABLE  blacklist(name TEXT,reason TEXT)")
    cursor.execute("INSERT INTO blacklist VALUES('bot_clicker','spam') ")
    db_conection.commit()
    yield cursor
    cursor.execute("DROP TABLE blacklist")












