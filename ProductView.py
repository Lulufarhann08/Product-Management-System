import os
from mysql import connector
from dotenv import load_dotenv

load_dotenv()
class ProductManager:
    def __init__(self):
        self.connection = connector.connect(
            user =os.getenv("DB_USER"),
            password = os.getenv("DB_PASSWORD"),
            database = os.getenv("DB_NAME"),
            host = os.getenv("DB_HOST")
        )
        
        print("Database connected successfully....!")
        
    def get_object(self, id=None):
        try:
            self.cursor = self.connection.cursor()
            query = "select * from product where id=%s"
            values = (id,)
            self.cursor.execute(query,values)
            record = self.cursor.fetchone()
            return record
        except Exception as e:
            print(e)
           
    def post(self, **kwargs):
        try:
            self.cursor = self.connection.cursor()
            query = """insert into product(name,category,price,quantity,manufacturer)
                        values(%s,%s,%s,%s,%s)"""
            values = [v for v in kwargs.values()]
            self.cursor.execute(query,values)
            self.connection.commit()
            print("Data inserted successfully....!")
        except Exception as e:
            print(e)
        
    def get(self):
        try:
            self.cursor = self.connection.cursor()
            query = "select * from product"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            for i in record:
                print(i)
        except Exception as e:
            print(e)
            
    def retrieve(self, id=None):
        try:
            record = self.get_object(id=id)
            if record==None:
                print("No record found")
            print(record)           
        except Exception as e:
            print(e)
                    
            
    def delete(self, id=None):
        try:
            record = self.get_object(id=id)
            if record != None:
                query = "delete from product where id=%s"
                self.cursor.execute(query,(id,))
                self.connection.commit()
                print("product deleted successfully....!")
            else:
                print("No record found...!")
        except Exception as e:
            print(e)
                
                
    def put(self, id= None, **kwargs):
        try:
            record = self.get_object(id=id)
            if record != None:
                self.cursor = self.connection.cursor()
                placeholder = ""
                for k in kwargs.keys():
                    placeholder += k + "=%s, "
                placeholder = placeholder.rstrip(", ")
                query = f"update product set {placeholder} where id=%s"
                values = [v for v in kwargs.values()]
                values.append(id)
                self.cursor.execute(query, values)
                self.connection.commit()
                print("product updated successfully....!")
            else:
                print("No record found...!")
        except Exception as e:
            print(e)

            
product_instance = ProductManager()

#product_instance.post(name = "Riya", category = "Grocery", price = 6000, quantity = 10, manufacturer = "Ajmi")
#product_instance.post(name = "Lulu", category = "Grocery", price = 3000, quantity = 6, manufacturer = "Adidhi")
#product_instance.post(name = "Laliya", category = "Stationary", price = 2000, quantity = 6, manufacturer = "saathi")
#product_instance.retrieve(id=4)
product_instance.get()
#product_instance.delete(id =3)
#product_instance.put(id=4,name = "Riya", category = "Stationary", price = 6000, quantity = 10, manufacturer = "classmate")