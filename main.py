#------------------------------------------------------
#-- DataBase => SQLite => Retrieve Data From Database --
#-------------------------------------------------------
# - fetchone => returns a single record or None if no more rows are available
# - fetchall => fetchall all the rows of query result it returns all ths rows
#...........as a list of a tuples. An empty list is returned if there is no fetch
# - fetchmany(size) =>
#-------------------------------------------------------

#import Sqlite models
import sqlite3

db = sqlite3.connect("app.db")
#Settings Up the Cursor
cr = db.cursor()

#Create The Tables and Fields
cr.execute(
    "create table if not exists users (user_id INTEGER, name text)")
cr.execute(
    " create table if not exists skills (name TEXT, progress INTEGER, user_id INTEGER)")

#Inserting Data
# cr.execute("insert into users(user_id, name) values(1, 'Tebo')")
# cr.execute("insert into users(user_id, name) values(2, 'Dtublo')")
# cr.execute("insert into users(user_id, name) values(3, 'AI')")

#Fetch Data
#canuser 3 methode
cr.execute("select * from users")


# cr.execute("select name from users")#This 1 Methode fpr select 
# cr.execute("select * from users") #This 2 Methode for select All object in the tuple exemple 
# cr.execute("select user_id from users") #This 3 Methode  Can select users_id and name 


# print(cr.fetchone())
# print(cr.fetchone())
# print(cr.fetchone())
# print(cr.fetchone())

# print(cr.fetchall()) #this Methone Print Just All ame is The Tuple
print(cr.fetchmany(2))
#Save (commit) Chnges 
db.commit()

#Close DataBase
db.close()
