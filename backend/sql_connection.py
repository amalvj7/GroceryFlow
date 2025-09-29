import mysql.connector

__cnx  = None

def get_sql_connection():
    global __cnx
    if __cnx is None:
        __cnx  = mysql.connector.connect(user='root', password='Mysql27@2002' ,
                                    host='127.0.0.1',
                                    database='grocery_app_database')
    
    return __cnx