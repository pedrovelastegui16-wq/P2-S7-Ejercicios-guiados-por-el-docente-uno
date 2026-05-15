import json
import pyodbc

class DatabaseConnection:

    def __init__(self):
        with open("config.json") as f:
            datos_conexion = json.load(f)
            
        self.username= datos_conexion["sql_server"]["user"]
        self.password= datos_conexion["sql_server"]["password"]
        self.database= datos_conexion["sql_server"]["database"]
        self.nameServer = datos_conexion["sql_server"]["name_server"]
       
        
    def connectDatabase (self, Controlador_odbc):
        
        conectionString= f'DRIVER={Controlador_odbc};SERVER={self.nameServer};DATABASE={self.database};UID={self.username};PWD={self.password}'
        conexion=pyodbc.connect(conectionString)
        
        return conexion
    
