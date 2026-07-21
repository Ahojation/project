import mysql.connector
import logging
logging.basicConfig(
    level=logging.DEBUG,
    filename='libarylog.log',
    format='%(asctime)s - %(filename)s - %(levelname)s - %(message)s',
)
db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    #database='libary'
)
cursor = db.cursor()

cursor.execute('create database if not exists  library')
cursor.execute('USE library')


#cursor.execute("SET FOREIGN_KEY_CHECKS = 0")


#cursor.execute("DROP TABLE IF EXISTS LME")
#cursor.execute("DROP TABLE IF EXISTS bl")
#cursor.execute("DROP TABLE IF EXISTS b_l")
#cursor.execute("DROP TABLE IF EXISTS Workers")
#cursor.execute("DROP TABLE IF EXISTS books")
#cursor.execute("DROP TABLE IF EXISTS l_ms")


#cursor.execute("SET FOREIGN_KEY_CHECKS = 1")


cursor.execute('''
    CREATE TABLE IF NOT EXISTS books(
        bcode INT AUTO_INCREMENT PRIMARY KEY,
        bname VARCHAR(20),
        btype VARCHAR(20),
        bsection VARCHAR(20)
    ) ENGINE=InnoDB
''')

# ====== ۵. ساخت جدول Workers ======
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Workers(
        wcode INT AUTO_INCREMENT PRIMARY KEY,
        wname VARCHAR(20),
        wfamily VARCHAR(20),
        wsection VARCHAR(20),
        resp VARCHAR(20)   
    ) ENGINE=InnoDB
''')

# ====== ۶. ساخت جدول l_ms ======
cursor.execute('''
    CREATE TABLE IF NOT EXISTS l_ms(
        lcode INT AUTO_INCREMENT PRIMARY KEY,
        lname VARCHAR(20),
        lfamily VARCHAR(20),
        llevel VARCHAR(20)
    ) ENGINE=InnoDB
''')

# ====== ۷. ساخت جدول bl ======
cursor.execute('''
    CREATE TABLE IF NOT EXISTS bl(
        blcode INT AUTO_INCREMENT PRIMARY KEY,
        lcode INT,
        Stime varchar(40),
        Ftime Varchar(40),
        reason varchar(20),
        FOREIGN KEY (lcode) REFERENCES l_ms(lcode) ON DELETE CASCADE
    ) ENGINE=InnoDB
''')

# ====== ۸. ساخت جدول LME ======
cursor.execute('''
    CREATE TABLE IF NOT EXISTS LME(
        ecode INT AUTO_INCREMENT PRIMARY KEY,
        wcode INT,
        lcode INT,
        reason VARCHAR(20),
        FOREIGN KEY (wcode) REFERENCES Workers(wcode) ON DELETE CASCADE,
        FOREIGN KEY (lcode) REFERENCES l_ms(lcode) ON DELETE CASCADE
    ) ENGINE=InnoDB
''')

print("✅")

# ====== ۹. نمایش جدول‌ها ======
#cursor.execute("SHOW TABLES")
#tables = cursor.fetchall()
#print("\n📋 لیست جداول:")
#for table in tables:
#    print(f"  - {table[0]}")

#cursor.close()
#db.close()

def add_l_m(lname, lfamily,llevel):
    sql = 'insert into l_ms(lname,lfamily,llevel) values(%s,%s,%s)' 
    val = (lname,lfamily,llevel)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')

def add_books(bname, btype,bsection):
    sql = 'insert into books(bname,btype,bsection) values(%s,%s,%s)' 
    val = (bname,btype,bsection)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')

def add_workers(wname, wfamily,wsection,resp):
    sql = 'insert into workers(wname,wfamily,wsection,resp) values(%s,%s,%s,%s)' 
    val = (wname,wfamily,wsection,resp)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')

def add_black_list(lcode,reason,Stime,Ftime):
    sql = 'insert into bl(lcode,reason,Stime,Ftime) values(%s,%s,%s,%s)' 
    val = (lcode,reason,Stime,Ftime)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')
    
def add_LME(wcode, lcode,reason):
    sql = 'insert into LME(wcode,lcode,reason) values(%s,%s,%s)' 
    val = (wcode,lcode,reason)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')
    
def delete_book(bcode):
    sql = "DELETE FROM books WHERE bcode = %s"
    val = (bcode,)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')
    
def delete_worker(wcode):
    sql = "DELETE FROM workers WHERE wcode = %s"
    val = (wcode,)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')
    
def delete_l_m(lcode):
    sql = "DELETE FROM l_ms WHERE lcode = %s"
    val = (lcode,)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')
    
def delete_LME(ecode):
    sql = "DELETE FROM LME WHERE ecode = %s"
    val = (ecode,)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')
    
def delete_bl(blcode):
    sql = "DELETE FROM bl WHERE blcode = %s"
    val = (blcode,)
    cursor.execute(sql,val)
    db.commit()
    print('record saved successfully')
    
def update_student(name,code):
    sql = "UPDATE ST SET name = %s WHERE code = %s"
    val = (name,code)
    cursor.execute(sql,val)
    db.commit()
    
def update_book(bcode,bname,btype,bsection):
    if bname:
        sql = "UPDATE books SET bname = %s WHERE bcode = %s"
        val = (bname,bcode) 
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the book with code={bcode} was updated the new name = {bname}')
    if btype:
        sql = "UPDATE books SET btype = %s WHERE bcode = %s"
        val = (btype,bcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the book with code={bcode} was updated the new type = {btype}')      
    if bsection:
        sql = "UPDATE books SET bsection = %s WHERE bcode = %s"
        val = (bsection,bcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the book with code={bcode} was updated the new section = {bsection}')                  
    db.commit()


def update_worker(wcode,wname,wfamily,wresp,wsection):
    if wname:
        sql="update workers set wname = %s where wcode = %s"
        val=(wname,wcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the worker with code ={wcode} was updated the new name = {wname}')
    if wfamily:
        sql="update workers set wfamily = %s where wcode = %s"
        val=(wfamily,wcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the worker with code ={wcode} was updated the new family = {wfamily}')
    if wresp:
        sql="update workers set resp = %s where wcode = %s"
        val=(wresp,wcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the worker with code ={wcode} was updated the new resposibility = {wresp}')
    if wsection:
        sql="update workers set wsection = %s where wcode = %s"
        val=(wsection,wcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the worker with code ={wcode} was updated the new section = {wsection}')
    db.commit()

def update_l_m(lcode,lname,lfamily,llevel):
    if lname:
        sql = "update l_ms set lname = %s where lcode = %s"
        val =(lname,lcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the libary member with code ={lcode} was updated the new name = {lname}')
    if lfamily:
        sql = "update l_ms set lfamily = %s where lcode = %s"
        val = (lfamily,lcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the libary member with code ={lcode} was updated the new family = {lfamily}')
    if llevel:
        sql = "update l_ms set llevel = %s where lcode = %s"
        val = (llevel,lcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the libary member with code ={lcode} was updated the new level = {llevel}')
    db.commit()


def update_LME(ecode,lcode,wcode,reason):
    if lcode:
        sql = "update LME set lcode = %s where ecode = %s"
        val = (lcode,ecode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the libary member error with code ={ecode} was updated the new libary member code = {lcode}')
    if wcode:
        sql = "update LME set wcode = %s where ecode = %s"
        val =(wcode,ecode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the libary member error with code ={ecode} was updated worker code = {wcode}')
    if reason:
        sql = "update LME set reason = %s where ecode = %s"
        val = (reason,ecode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the libary member error with code ={ecode} was updated the reason = {reason}')
    db.commit()

def update_black_list(blcode,lcode,Stime,Ftime,reason):
    if lcode:
        sql = "update bl set lcode = %s where blcode = %s"
        val = (lcode,blcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the black list with code ={blcode} was updated the new libary member code = {lcode}')
    if Stime:
        sql = "update bl set Stime = %s where blcode = %s"
        val =(Stime,blcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the black list with code ={blcode} was updated new Stime = {Stime}')
    if Ftime:
        sql = "update bl set Ftime = %s where blcode = %s"
        val = (Ftime,blcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the black list with code ={blcode} was updated the new Ftime = {Ftime}')
    if reason:
        sql = "update bl set reason = %s where blcode = %s"
        val = (reason,blcode)
        cursor.execute(sql,val)
        print('record updated successfully')
        logging.info(f'the black list with code ={blcode} was updated the new Ftime = {Ftime}')
    db.commit()

def show_books():
    sql = 'select * from books'
    cursor.execute(sql)
    for i in cursor:
        print(i)

def show_workers():
    sql = 'select * from workers'
    cursor.execute(sql)
    for i in cursor:
        print(i)

def show_libary_member():
    sql = 'select * from l_ms'
    cursor.execute(sql)
    for i in cursor:
        print(i)

def show_black_list():
    sql = 'select * from bl'
    cursor.execute(sql)
    for i in cursor:
        print(i)

def show_LME():
    sql = 'select * from LME'
    cursor.execute(sql)
    for i in cursor:
        print(i)

def search_book(bcode):
    sql = 'select * from books where bcode = %s'
    val =(bcode,)
    cursor.execute(sql,val)
    for i in cursor:
        print(i)

def search_workers(wcode):
    sql = 'select * from workers where wcode = %s'
    val =(wcode,)
    cursor.execute(sql,val)
    for i in cursor:
        print(i)

def search_libary_member(lcode):
    sql = 'select * from l_ms where lcode = %s'
    val =(lcode,)
    cursor.execute(sql,val)
    for i in cursor:
        print(i)

def search_black_list(blcode):
    sql = 'select * from bl where blcode = %s'
    val =(blcode,)
    cursor.execute(sql,val)
    for i in cursor:
        print(i)

def search_LME(bcode):
    sql = 'select * from LME where ecode = %s'
    val =(bcode,)
    cursor.execute(sql,val)
    for i in cursor:
        print(i)
    
def show_students():
    sql = 'select * from ST'
    cursor.execute(sql)
    for i in cursor:
        print(i)
        
#add_student('ali','reza')
#show_students()
#delete_student(1)
#update_student('abbbbbbbbbbbbbas',2)