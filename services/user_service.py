from fastapi.responses import JSONResponse
import pymysql
import pymysql.cursors
from db.bd_mysql import get_db_connection
from models.user_model import User

class UserService:
    def __init__(self):
        self.con=get_db_connection()
        if self.con is None:
            print("No se pudo establecer conexión a la BD")
    
    async def get_users(self):
        """Consulta de los usuarios de la taba usuario"""
        try:
            with self.con.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("SELECT * FROM usuario")
                users=cursor.fetchall()

                return JSONResponse(
                    status_code=200,
                    content={
                        "success": True,
                        "message":"Usuarios listados correctamente",
                        "data": users if users else []
                    }
                )
        except Exception as e:
            return JSONResponse(
                    status_code=500,
                    content={
                        "success": False,
                        "message":f"Error al consultar usuarios {str(e)}",
                        "data": None
                    }
                )

    async def get_user_by_id(self, user_id):

        """Consulta de los usuarios de la tabla usuario por su id"""
        try:
            with self.con.cursor(pymysql.cursors.DictCursor) as cursor:
                sql="SELECT * FROM usuario WHERE id = %s"
                cursor.execute(sql, (user_id,))
                user=cursor.fetchone()
                print(user)

                if user:
                    return JSONResponse(
                        status_code=200,
                        content={
                            "success": True,
                            "message":"Usuario encontrado",
                            "data": user
                        }
                )
                else:
                    return JSONResponse(
                        status_code=404,
                        content={
                            "success": True,
                            "message":"Usuario no encontrado",
                            "data": None
                        }
                )

        except Exception as e:
            return JSONResponse(
                    status_code=500,
                    content={
                        "success": False,
                        "message":f"Error al consultar usuario {str(e)}",
                        "data": None
                    }
                )
        
    async def create_user(self, user_data: User):   
        
        try:
            self.con.ping(reconnect=True)
            with self.con.cursor() as cursor:
                dup="SELECT COUNT(*) from usuario WHERE correo = %s"
                cursor.execute(dup, (user_data.correo,))
                result=cursor.fetchone()
                print(result)

                if result[0] > 0:
                    return JSONResponse(
                        status_code=400,
                        content={
                            "success": False,
                            "message":"Usuario ya se encuentra registrado",
                            "data": None
                        }
                )
                
                sql="INSERT INTO usuario (nombre, apellido, numtelefono, correo, password, estado) VALUES (%s, %s, %s, %s, %s, %s)"
                cursor.execute(sql, (user_data.nombre, user_data.apellido, user_data.numtelefono, user_data.correo, user_data.password, user_data.estado))
                self.con.commit()

                if cursor.lastrowid:
                    return JSONResponse(
                        status_code=201,
                        content={
                            "success": True,
                            "message":"Se registró el usuario exitosamente",
                            "data": {"user_id" : cursor.lastrowid }
                        }
                )
                else:
                    return JSONResponse(
                        status_code=400,
                        content={
                            "success": False,
                            "message":"No se pudo registrar el usuario",
                            "data": None
                        }
                )

        except Exception as e:
            self.con.rollback()
            return JSONResponse(
                    status_code=500,
                    content={
                        "success": False,
                        "message":f"Error al registrar usuario {str(e)}",
                        "data": None
                    }
                )
        
    async def change_password(self, user_id: int, new_password:str):   
        
        try:
            self.con.ping(reconnect=True)
            with self.con.cursor() as cursor:
                dup="SELECT COUNT(*) from usuario WHERE id = %s"
                cursor.execute(dup, (user_id,))
                result=cursor.fetchone()
                print(result)

                if result[0] == 0:
                    return JSONResponse(
                        status_code=400,
                        content={
                            "success": False,
                            "message":"Usuario no se encuentra registrado",
                            "data": None
                        }
                )
                
                sql="UPDATE usuario SET password=%s WHERE id=%s"
                cursor.execute(sql, (new_password, user_id))
                self.con.commit()

                if cursor.rowcount>0:
                    return JSONResponse(
                        status_code=201,
                        content={
                            "success": True,
                            "message":"Se realizó la actualización del usuario exitosamente",
                            "data": {"filas afectadas" : cursor.rowcount }
                        }
                )
                else:
                    return JSONResponse(
                        status_code=400,
                        content={
                            "success": False,
                            "message":"No se pudo actualizar el usuario",
                            "data": None
                        }
                )

        except Exception as e:
            self.con.rollback()
            return JSONResponse(
                    status_code=500,
                    content={
                        "success": False,
                        "message":f"Error al actualizar usuario {str(e)}",
                        "data": None
                    }
                )
        
    async def toggle_user_status(self, user_id: int):
        try:
            self.con.ping(reconnect=True)
            with self.con.cursor() as cursor:
                # Obtener estado actual
                get_estado_sql = "SELECT estado FROM usuario WHERE id=%s"
                cursor.execute(get_estado_sql, (user_id,))
                result = cursor.fetchone()

                if not result:
                    return JSONResponse(content={"success": False, "message": "Usuario no encontrado."}, status_code=404)

                estado_actual = result[0]
                nuevo_estado = 0 if estado_actual == 1 else 1

                update_sql = "UPDATE usuario SET estado=%s WHERE id=%s"
                cursor.execute(update_sql, (nuevo_estado, user_id))
                self.con.commit()

                return JSONResponse(content={"success": True, "message": "Estado actualizado correctamente."}, status_code=200)
        except Exception as e:
            self.con.rollback()
            return JSONResponse(content={"success": False, "message": f"Error al cambiar estado: {str(e)}"}, status_code=500)
        
    
    async def update_user(self, user_id: int, user_data: User):
        """
        Actualiza los datos de un usuario excepto el campo 'estado'.
        """
        try:
            self.con.ping(reconnect=True)
            with self.con.cursor() as cursor:
                # Verificar si el usuario existe
                check_sql = "SELECT COUNT(*) FROM usuario WHERE id=%s"
                cursor.execute(check_sql, (user_id,))
                result = cursor.fetchone()

                if result[0] == 0:
                    return JSONResponse(content={"success": False, "message": "Usuario no encontrado."}, status_code=404)

                # Actualizar campos (excepto estado)
                update_sql = """
                    UPDATE usuario
                    SET nombre=%s, apellido=%s, numtelefono=%s, correo=%s, password=%s
                    WHERE id=%s
                """
                cursor.execute(update_sql, (
                    user_data.nombre,
                    user_data.apellido,
                    user_data.numtelefono,
                    user_data.correo,
                    user_data.password,
                    user_id
                ))
                self.con.commit()

                if cursor.rowcount > 0:
                    return JSONResponse(content={"success": True, "message": "Usuario actualizado correctamente."}, status_code=200)
                else:
                    return JSONResponse(content={"success": False, "message": "No se realizaron cambios."}, status_code=409)

        except Exception as e:
            self.con.rollback()
            return JSONResponse(content={"success": False, "message": f"Error al actualizar usuario: {str(e)}"}, status_code=500)
        