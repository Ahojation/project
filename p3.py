import mysql.connector


db = mysql.connector.connect(
    host = 'localhost',
    user ='root',
    password='',
    database='mft'
)
cursor = db.cursor()

cursor.execute('create database if not exists mft')
cursor.execute('''
               create table if not exists ST(
                   code int auto_increment primary key,
                   name varchar(20),
                   family varchar(20)
               )
               ''')

def add_student(name, family):
    sql = 'insert into ST(name,family) values(%s,%s)' 
    val = (name,family)
    cursor.execute(sql,val)
    db.commit()
    
    
def show_students():
    sql = 'select * from ST'
    cursor.execute(sql)
    for i in cursor:
        print(i)
        
def delete_student(code):
    sql = "DELETE FROM ST WHERE code = %s"
    val = (code,)
    cursor.execute(sql,val)
    db.commit()

def update_student(name,code):
    sql = "UPDATE ST SET name = %s WHERE code = %s"
    val = (name,code)
    cursor.execute(sql,val)
    db.commit()
    
#add_student('ali','reza')
#show_students()
#delete_student(1)
update_student('abbbbbbbbbbbbbas',2)