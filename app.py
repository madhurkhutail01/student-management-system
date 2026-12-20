import sqlite3
from contextlib import contextmanager
from pathlib import Path

class StudentStore:
    def __init__(self, path):
        self.path = path
        with self.connection() as db:
            db.execute('''CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY, name TEXT NOT NULL,
                course TEXT NOT NULL, marks REAL NOT NULL CHECK(marks BETWEEN 0 AND 100))''')

    @contextmanager
    def connection(self):
        db = sqlite3.connect(self.path)
        try:
            with db:
                yield db
        finally:
            db.close()

    @staticmethod
    def validate(name, course, marks):
        name, course, marks = name.strip(), course.strip(), float(marks)
        if not name or not course or not 0 <= marks <= 100:
            raise ValueError('Name and course are required; marks must be 0–100.')
        return name, course, marks

    def add(self, name, course, marks):
        with self.connection() as db:
            return db.execute('INSERT INTO students(name,course,marks) VALUES (?,?,?)', self.validate(name,course,marks)).lastrowid

    def list(self, search=''):
        with self.connection() as db:
            return db.execute('SELECT * FROM students WHERE instr(lower(name),lower(?)) > 0 OR instr(lower(course),lower(?)) > 0 OR ? = \'\' ORDER BY id', (search,search,search)).fetchall()

    def update(self, student_id, name, course, marks):
        with self.connection() as db:
            return db.execute('UPDATE students SET name=?,course=?,marks=? WHERE id=?', (*self.validate(name,course,marks),student_id)).rowcount > 0

    def delete(self, student_id):
        with self.connection() as db:
            return db.execute('DELETE FROM students WHERE id=?',(student_id,)).rowcount > 0

    def summary(self):
        """Treat course labels that differ only by case as one group."""
        with self.connection() as db:
            return db.execute("""
                SELECT UPPER(TRIM(course)) AS label, COUNT(*), ROUND(AVG(marks), 2)
                FROM students GROUP BY label ORDER BY label
            """).fetchall()

    def seed(self):
        with self.connection() as db:
            if db.execute('SELECT COUNT(*) FROM students').fetchone()[0]:
                return False
            db.executemany('INSERT INTO students(name,course,marks) VALUES (?,?,?)', [('Aarav Demo','BCA',82),('Meera Demo','BBA',91),('Riya Demo','BCA',76)])
            return True

def details():
    return input('Name: '), input('Course: '), input('Marks (0–100): ')

def main():
    store = StudentStore(Path(__file__).with_name('students.db'))
    while True:
        print('\n1 Add | 2 List | 3 Search | 4 Update | 5 Delete | 6 Load demo data | 7 Course summary | 0 Exit')
        try:
            choice = input('Choice: ').strip()
            if choice == '0': return
            if choice == '1': print('Added ID:', store.add(*details()))
            elif choice in ('2','3'):
                rows = store.list(input('Search: ') if choice == '3' else '')
                print('Matching records:', len(rows))
                print('ID | Name | Course | Marks')
                for row in rows: print(' | '.join(map(str,row)))
                if not rows: print('No records found.')
            elif choice == '4': print('Updated.' if store.update(int(input('ID: ')), *details()) else 'ID not found.')
            elif choice == '5':
                student_id = int(input('ID: '))
                if input('Confirm deletion (y/n): ').lower() == 'y':
                    print('Deleted.' if store.delete(student_id) else 'ID not found.')
            elif choice == '6': print('Demo data added.' if store.seed() else 'Skipped: database already contains records.')
            elif choice == '7':
                results = store.summary()
                print('Course | Students | Average')
                for label, count, average in results:
                    print(f'{label} | {count} | {average:.2f}')
                if not results:
                    print('No records found.')
            else: print('Choose a listed option.')
        except (ValueError, sqlite3.Error) as error: print('Error:', error)
        except (EOFError, KeyboardInterrupt): return

if __name__ == '__main__':
    main()
