import sqlite3

conn = None
cursor = None

def connect_db():
    global conn, cursor
    if conn is None:
        conn = sqlite3.connect('usuarios.sqlite')
        cursor = conn.cursor()
        cursor.execute('CREATE TABLE IF NOT EXISTS Usuarios (uname_hash TEXT, pswd_hash TEXT, random_salt TEXT, name TEXT, encrypted_seed TEXT, nonce TEXT)')
    return conn, cursor

def close_db():
    global conn, cursor

    if conn is not None:
        conn.commit()
        cursor.close() # type: ignore
        conn.close()
        conn = None
        cursor = None
        return conn, cursor


def store_data(cursor, uname_hash, pswd_hash, random_salt, name, encrypted_seed, nonce):
    ''' Use:
        db = connect_db()
        cursor = db["cursor"]
        store_data(cursor, ...)
    '''
    cursor.execute('INSERT INTO Usuarios VALUES (?, ?, ?, ?, ?, ?)', (uname_hash, pswd_hash, random_salt, name, encrypted_seed, nonce))

def change_row():
    return None

def show_rows(cursor):
    cursor.execute('SELECT * FROM Usuarios')
    print(cursor.fetchall())

def search_by_id(cursor, id, obj: tuple | str): #obj son los datos a buscar
    if not isinstance(obj, tuple): #convierte obj en una tupla si se pasó un solo elemento
        obj = (obj,)

    cursor.execute(f'SELECT {','.join(obj)} FROM Usuarios WHERE uname_hash = ?', (id,))
    return cursor.fetchone()

if __name__ == "__main__":
    '''conn = sqlite3.connect('usuarios.sqlite')
    cursor = conn.cursor()

    cursor.execute('CREATE TABLE IF NOT EXISTS Usuarios (username TEXT, password TEXT, name TEXT, encrypted_seed TEXT, nonce TEXT)')

    cursor.execute('INSERT INTO Usuarios VALUES (?, ?, ?, ?, ?)', ('lola', 'Lola1234..', 'Lola López', 'klasdmaldmkaldk21434', '321321321'))
    cursor.execute('INSERT INTO Usuarios VALUES (?, ?, ?, ?, ?)', ('lola', 'Lola1234..', 'Lola López', 'klasdmaldmkaldk21434', '321321321'))
    '''
    conn, cursor = connect_db()
    #search_in_id(cursor, "Ana", "password")
    #print(','.join(("lola",)))
    #store_data(cursor, "Ana", "Anastasia.123", "", "Ana López", "woefiwoeim12323", "")
    cursor.execute('SELECT * FROM Usuarios')

    print(search_by_id(cursor,"Ana","pswd_hash"))

    conn.commit()

    #print(cursor.fetchall())

    conn.close()