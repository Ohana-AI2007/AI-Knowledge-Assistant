import sqlite3

DB_NAME = "chatbot.db"


# -------------------------
# User Functions
# -------------------------

def create_user(username, email):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO users(username, email)
        VALUES (?, ?)
        """,
        (username, email)
    )

    conn.commit()
    conn.close()


# -------------------------
# Chat Functions
# -------------------------

def create_chat(user_id, title):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chats(user_id, title)
        VALUES (?, ?)
        """,
        (user_id, title)
    )

    chat_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return chat_id


def get_chats():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, title
        FROM chats
        ORDER BY id DESC
        """
    )

    chats = cursor.fetchall()

    conn.close()

    return chats


# -------------------------
# Message Functions
# -------------------------

def save_message(chat_id, role, content):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO messages(chat_id, role, content)
        VALUES (?, ?, ?)
        """,
        (chat_id, role, content)
    )

    conn.commit()
    conn.close()


def get_messages(chat_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT role, content
        FROM messages
        WHERE chat_id = ?
        ORDER BY id ASC
        """,
        (chat_id,)
    )

    messages = cursor.fetchall()

    conn.close()

    return messages


# -------------------------
# Document Functions
# -------------------------

def save_document(chat_id, file_name, file_path):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO documents
        (chat_id, file_name, file_path)
        VALUES (?, ?, ?)
        """,
        (
            chat_id,
            file_name,
            file_path
        )
    )

    conn.commit()
    conn.close()


def get_documents(chat_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT file_name, file_path
        FROM documents
        WHERE chat_id = ?
        """,
        (chat_id,)
    )

    documents = cursor.fetchall()

    conn.close()

    return documents