import sqlite3

def connect_db():
    conn = sqlite3.connect('usuarios.sqlite')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS Usuarios (username TEXT, password TEXT, name TEXT, encrypted_seed TEXT, nonce TEXT)')
    return { "conn": conn, "cursor": cursor }

def close_db(conn):
    conn.close()

def store_data(cursor, uname, pswd, name, seed, nonce):
    ''' Use:
        db = connect_db()
        cursor = db["cursor"]
        store_data(cursor, ...)
    '''
    cursor.execute('INSERT INTO Usuarios VALUES (?, ?, ?, ?, ?)', (uname, pswd, name, seed, nonce))

def change_row():
    return None

def show_rows(cursor):
    cursor.execute('SELECT * FROM Usuarios')
    print(cursor.fetchall())

if __name__ == "__main__":
    '''conn = sqlite3.connect('usuarios.sqlite')
    cursor = conn.cursor()

    cursor.execute('CREATE TABLE IF NOT EXISTS Usuarios (username TEXT, password TEXT, name TEXT, encrypted_seed TEXT, nonce TEXT)')

    cursor.execute('INSERT INTO Usuarios VALUES (?, ?, ?, ?, ?)', ('lola', 'Lola1234..', 'Lola López', 'klasdmaldmkaldk21434', '321321321'))
    cursor.execute('INSERT INTO Usuarios VALUES (?, ?, ?, ?, ?)', ('lola', 'Lola1234..', 'Lola López', 'klasdmaldmkaldk21434', '321321321'))
    '''
    db = connect_db()
    conn = db["conn"]
    cursor = db["cursor"]
    store_data(cursor, "Ana", "Anastasia.123", "Ana López", "woefiwoeim12323", "")
    cursor.execute('SELECT * FROM Usuarios')

    conn.commit()

    print(cursor.fetchall())

    conn.close()