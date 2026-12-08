import sqlite3

conn = sqlite3.connect('usuarios.sqlite')
cursor = conn.cursor()

'''cursor.execute('CREATE TABLE IF NOT EXISTS Usuarios (username TEXT, password TEXT, name TEXT, encrypted_seed TEXT, nonce TEXT)')

cursor.execute('INSERT INTO Usuarios VALUES (?, ?, ?, ?, ?)', ('lola', 'Lola1234..', 'Lola López', 'klasdmaldmkaldk21434', '321321321'))
cursor.execute('INSERT INTO Usuarios VALUES (?, ?, ?, ?, ?)', ('lola', 'Lola1234..', 'Lola López', 'klasdmaldmkaldk21434', '321321321'))
'''
cursor.execute('SELECT * FROM Usuarios')

conn.commit()

print(cursor.fetchall())

conn.close()