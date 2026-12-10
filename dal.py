import mysql.connector

def mydb():
    mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kodkod",
    database="full_crud"
    )
    return mydb

def sql_query():
    pass
    
def created_store_db_table(mydb):
    try:
        mycursor = mydb.cursor()
        mycursor.execute('''
        CREATE TABLE IF NOT EXISTS store_db(  
            id int NOT NULL PRIMARY KEY AUTO_INCREMENT COMMENT 'Primary Key',
            name VARCHAR(100) NOT NULL,
            description VARCHAR(255) NOT NULL,
            price DECIMAL(10,2) NOT NULL,
            quantity INT NOT NULL,
            category VARCHAR(50) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );''')
    finally:
        mycursor.close()

def add_product(mydb, name, description, price, quantity, category):
    try:
        mycursor = mydb.cursor()
        mycursor.execute("INSERT INTO `store_db`(`name`,`description`,`price`,`quantity`,`category`) VALUES(%s, %s, %s, %s, %s);", (name, description, price, quantity, category))
        mydb.commit()
    finally:
        mycursor.close()

def update_product(mydb, field, equal, product_id):
    try:
        mycursor = mydb.cursor()
        mycursor.execute(f"UPDATE `store_db` SET {field} = %s WHERE `id`= %s", (equal, product_id,))
        mydb.commit()
    finally:
        mycursor.close()

def delete_product(mydb, product_id):
    try:
        mycursor = mydb.cursor()
        mycursor.execute(f'DELETE FROM `store_db` WHERE `id`=%s', (product_id,))
        mydb.commit()
    finally:
        mycursor.close()

def get_all_product(mydb):
    try:
        mycursor = mydb.cursor()
        mycursor.execute('''SELECT * FROM store_db''')
        return mycursor.fetchall()
    finally:
        mycursor.close()

def get_product_by_id(mydb, product_id):
    try:
        mycursor = mydb.cursor()
        mycursor.execute(f'SELECT * FROM store_db WHERE id = %s', (product_id,))
        return mycursor.fetchall()
    finally:
        mycursor.close()


if __name__ == "__main__":
    update_product(mydb(), "name", "asdfdgfhjkhgfdfghjkghdffg", 2)
    add_product("hi", "as", 50, 40, "ds")
    print(get_all_product())
    created_store_db_table(mydb())