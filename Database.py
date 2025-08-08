import mysql.connector
from mysql.connector import Error

class Database :
    def __init__(self , host  , user ,  password , database = None):
        self.host  = host 
        self.user = user
        self.password = password
        self.database = database
        self.connection = None 
        self.cursor = None
        self.connectstring()
    

    ###connection string for make a connection with database !!
    def connectstring(self) :
        try :
            self.connection = mysql.connector.connect(
                host  = self.host , 
                user = self.user ,
                password  = self.password , 
                database = self.database
            )
            self.cursor = self.connection.cursor()
        except Error as e :
            print(e)
    
    ### when you want to create new database and want to connect again to use this database !!!
    def create_database (self , name ) :
        try:
            sql = f"CREATE DATABASE IF NOT EXISTS {name} ;"
            self.cursor.execute(sql)
            self.connection.database = name
            self.database = name 
            print(f"database created !!   name : __{name}__")
        except Error as e :
            print(e)

    #you can send your query for create your own table !!!
    def create_table (self ,  table_name) :
        try:
            self.cursor.execute(table_name)
            print(f"table created !! name : __{table_name}__")
        except Error as e :
            print(e)
    
    #for run and exequte your query with parameters !!!
    def execute_query(self , query ,  parameter  = None) :
        try :
            self.cursor.execute(query , parameter or ())
            if self.cursor.with_rows :
                return self.cursor.fetchall()
        except Error as e :
            print(e)

    def commit(self) :
        self.connection.commit()
    
    def close(self) :
        self.connection.close()

#---------tables-------------------------------------------------------------------------------------
    tables = {
        "users" : """
                            CREATE TABLE  IF NOT EXISTS users (
                                    id INT NOT NULL  AUTO_INCREMENT , 
                                    username  VARCHAR(50) NOT NULL  , 
                                    password VARCHAR(50) NOT NULL  , 
                                    email VARCHAR(50) ,
                                    PRIMARY KEY (id)
                            );
                        """ , 
        "categories" : """
                                    CREATE TABLE IF NOT EXISTS categories (
                                            id INT NOT NULL AUTO_INCREMENT , 
                                            name VARCHAR(50) NOT NULL , 
                                            PRIMARY KEY (id)
                                    );
                                """ , 
        "images" : """
                                CREATE TABLE IF NOT EXISTS images (
                                        id INT NOT NULL  AUTO_INCREMENT , 
                                        user_id INT NOT NULL  ,
                                        category_id INT NOT NULL , 
                                        title VARCHAR(50) NOT NULL , 
                                        description  TEXT  , 
                                        file_path VARCHAR(225) NOT NULL  , 
                                        PRIMARY KEY (id) ,
                                        FOREIGN KEY (user_id) REFERENCES users (id), 
                                        FOREIGN KEY (category_id) REFERENCES categories (id)
                                );
                            """
    }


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

    db.commit()

    db.close()

    

