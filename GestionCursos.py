from DatabaseConnection import DatabaseConnection

class GestionCursos:

    def __init__(self):
        self.db=DatabaseConnection()
    
    def consultar_registros(self):
        conexion=self.db.connectDatabase("SQL Server")
        cursorCursos=conexion.cursor()
        cursorCursos.execute('Select top 20 * from Cursos')
        rows=cursorCursos.fetchall()
        conexion.close()
        
        return rows
    
    def insertar_Registros(self,idCurso,nombreCurso,Descripcion,PrecioxHora,TipoCurso):
        conexion=self.db.connectDatabase("SQL Server")
        cursorCursos=conexion.cursor()
        cursorCursos.execute("Insert into Cursos (IDCurso,NombreCurso,Descripcion,PrecioxHora,TipoCurso)"
                             + "values(?,?,?,?,?)", (idCurso,nombreCurso,Descripcion,PrecioxHora,TipoCurso))
        conexion.commit()
        conexion.close()
        
    def eliminar_Registros(self,idCurso):
        conexion=self.db.connectDatabase("SQL Server")
        cursorCursos=conexion.cursor()
        cursorCursos.execute("Delete from Cursos where Idcurso = ?",(idCurso,))
        conexion.commit()
        conexion.close()
        
    def actualizar_Registro(self,idCurso,nombreCurso,Descripcion,PrecioxHora,TipoCurso):
        conexion=self.db.connectDatabase("SQL Server")
        cursorCurso=conexion.cursor()
        cursorCurso.execute(
            "update Cursos set NombreCurso=?,Descripcion=?,PrecioxHora=?,TipoCurso=? Where IDCurso=?",
            (nombreCurso,Descripcion,PrecioxHora,TipoCurso,idCurso))
        conexion.commit()
        conexion.close()
        
    