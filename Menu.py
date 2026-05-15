from GestionCursos import GestionCursos

class Menu:
    
    def __init__(self):
        self.Gestion_cursos= GestionCursos()

    def mostrar_menu(self):
        while True:
            print("\n --- Menu Cursos ---")
            print("1. Consultar Cursos")
            print("2. Insertar Cursos")
            print("3. Actualizar Cursos")
            print("4. Eliminar Registros")
            print("5. Salir del programa")
            
            opcion=int(input("Ingrese una opcion: \n"))
            
            if  opcion==1:
                rows=self.Gestion_cursos.consultar_registros()
                for row in rows:
                    print (row)
                
                
            elif opcion==2:
                idcurso=int(input("Ingresa el Id del Curso: "))
                nombreCurso=input("Ingresa el nombre del curso: ")
                descripcion= input("Ingresa la descripcion del curso: ")
                precioxHora= float(input("Ingresa el precio por hora: "))
                TipoCurso = input("Ingresa el tipo de curso: ")
                self.Gestion_cursos.insertar_Registros(idcurso,nombreCurso,descripcion,precioxHora,TipoCurso)
                
            elif opcion==3:
                idcurso=int(input("Ingresa el id del curso a actualizar: "))
                nombreCurso=input("Ingresa el nombre del curso: ")
                descripcion= input("Ingresa la descripcion del curso: ")
                precioxHora= float(input("Ingresa el precio por hora: "))
                TipoCurso = input("Ingresa el tipo de curso: ")
                self.Gestion_cursos.actualizar_Registro(idcurso,nombreCurso,descripcion,precioxHora,TipoCurso)
            
            elif opcion ==4:
                idcurso=int(input("Ingresa el id del curso a Eliminar: "))
                self.Gestion_cursos.eliminar_Registros(idcurso)
            
            elif opcion == 5:
                break
            else:
                print("Opcion Invalida")
                
            
            
            
