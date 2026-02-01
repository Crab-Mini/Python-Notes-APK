import sqlite3
from datetime import date


class Database:
    @staticmethod
    def start_db():
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()
        #c.execute('DROP TABLE if exists notes')
        c.execute('''CREATE TABLE if not exists notes(
            id integer PRIMARY KEY AUTOINCREMENT NOT NULL,
            title real,
            contents real,
            last_edited real)
        ''')

        c.execute('''CREATE TABLE if not exists buffer(
            id integer PRIMARY KEY AUTOINCREMENT NOT NULL,
            detail real)
        ''')

        c.execute('''INSERT INTO buffer(rowid,detail) VALUES (NULL, :detail)''',{'detail':0})

        conn.commit()
        conn.close()

    @staticmethod
    def drop_db():
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()
        c.execute('DROP TABLE if exists notes')
        c.execute('DROP TABLE if exists buffer')
        conn.commit()
        conn.close()

    @staticmethod
    def save_note(title,contents):
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()
        c.execute('INSERT INTO notes(rowid, title,contents,last_edited) VALUES (NULL,:title,:contents,:last_edited)',
                  {
                      'title':title,
                      'contents':contents,
                      'last_edited':date.today()
                  })
        conn.commit()
        conn.close()

    @staticmethod
    def edit_note(id, column, value):
        conn = sqlite3.connect('AceNotes_db.db')

        c = conn.cursor()

        c.execute(('UPDATE notes SET {} = {} WHERE id = {}').format(column, value, int(id)))

        conn.commit()
        conn.close()

    @staticmethod
    def load_note(id):
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()

        c.execute(('SELECT title FROM notes WHERE id={}').format(id))
        title = c.fetchone()[0]
        c.execute(('SELECT contents FROM notes WHERE id={}').format(id))
        contents = c.fetchone()[0]
        #contents = (contents[:33]+'..') if len(contents) < 35 else contents
        c.execute(('SELECT last_edited FROM notes WHERE id={}').format(id))
        date = c.fetchone()[0]

        conn.commit()
        conn.close()
        return title, contents, date

    @staticmethod
    def get_all_ids():
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()
        c.execute(('SELECT id FROM notes'))
        ids = c.fetchall()
        ids2 =[]
        for i in ids:
            ids2.append(i[0])
        conn.commit()
        conn.close()
        return ids2

    @staticmethod
    def delete_note(id):
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()
        c.execute(('DELETE FROM notes WHERE id={}').format(id))
        conn.commit()
        conn.close()

    @staticmethod
    def how_many_notes():
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()
        c.execute('SELECT COUNT(id) FROM notes')
        count=c.fetchone()
        conn.commit()
        conn.close()
        return int(count[0])

    @staticmethod
    def add_to_buffer(value):
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()
        c.execute(('UPDATE buffer SET detail = {} WHERE id = 1').format(value))
        conn.commit()
        conn.close()

    @staticmethod
    def get_from_buffer():
        conn = sqlite3.connect('AceNotes_db.db')
        c = conn.cursor()
        c.execute(('SELECT detail FROM buffer WHERE id = 1'))
        detail = c.fetchone()[0]
        conn.commit()
        conn.close()
        return detail



