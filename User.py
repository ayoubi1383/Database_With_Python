import mysql.connector
from mysql.connector import Error
from Database  import * 

class User :
    def __init__(self , db):
        self.db  =  db
    
    def register( self  ,  username  , password  ,  email ):
        sql  = "INSERT INTO users (username  ,  password  ,  email) " \
        "VALUES (%s ,%s ,%s )"
        self.db.execute_query(sql , (username  , password  ,  email) )
        self.db.commit()

if __name__ == "__main__" :

    my_info = {
        "host" : "localhost" ,
        "user" : "root" , 
        "password" : "atslover1989"
    }

    db  = Database(**my_info)

    db.create_database("dbpython")
    for table in Database.tables.values() :
        db.create_table(table)

    user1 = User(db)
    user1.register("amirhossein" , "12345" , "amirhosseinayoubi83@gmail.com")
    user1.register("hande" , "3131" , "hande@gmail.com")
    user1.register("taylor" , "1313" , "swift@gmail.com")

    db.close()



