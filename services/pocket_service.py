

from fastapi.responses import JSONResponse
import pymysql
from db.bd_mysql import get_db_connection


class PocketService:
    def __init__(self):
        self.con=get_db_connection()
        if self.con is None:
            print("No se pudo establecer conexión a la BD")

    async def get_pockets(self):

        try:
            with self.con.cursor(pymysql.cursors.DictCursor) as cursor:
                sql="""SELECT b.id, b.saldo, b.nombre as nombreb, u.nombre, u.apellido, u.numtelefono
                FROM bolsillo b
                JOIN usuario u ON u.id=b.usuario_fk"""
                cursor.execute(sql)
                bolsillos=cursor.fetchall()

                return JSONResponse(
                    status_code=200,
                    content={
                        "success": True,
                        "message":"Bolsillos listados correctamente",
                        "data": bolsillos if bolsillos else []
                    }
                )
        except Exception as e:
            return JSONResponse(
                    status_code=500,
                    content={
                        "success": False,
                        "message":f"Error al consultar bolsillos {str(e)}",
                        "data": None
                    }
                )
        
    
    async def get_pocket(self, user_id:int):
        try:
            with self.con.cursor(pymysql.cursors.DictCursor) as cursor:
                sql="""SELECT b.id, b.saldo, u.nombre, u.apellido, u.numtelefono
                FROM bolsillo b
                JOIN usuario u ON u.id=b.usuario_fk
                WHERE b.usuario_FK= %s"""
                cursor.execute(sql, (user_id,))
                pocket=cursor.fetchone()
               

                if pocket:
                    return JSONResponse(
                        status_code=200,
                        content={
                            "success": True,
                            "message":"Bolsillo encontrado",
                            "data": pocket
                        }
                )
                else:
                    return JSONResponse(
                        status_code=404,
                        content={
                            "success": True,
                            "message":"Bolsillo no encontrado",
                            "data": None
                        }
                )

        except Exception as e:
            return JSONResponse(
                    status_code=500,
                    content={
                        "success": False,
                        "message":f"Error al consultar bolsillo {str(e)}",
                        "data": None
                    }
                )
        
    async def create_bolsillo(self, bolsillo_data):
        try:
            self.con.ping(reconnect=True)
            with self.con.cursor() as cursor:               
                
                sql="INSERT INTO bolsillo (nombre, saldo, usuario_FK) VALUES (%s, %s, %s)"
                cursor.execute(sql, (bolsillo_data.nombre, bolsillo_data.saldo, bolsillo_data.usuario))
                self.con.commit()

                if cursor.lastrowid:
                    return JSONResponse(
                        status_code=201,
                        content={
                            "success": True,
                            "message":"Se creó el bolsillo exitosamente",
                            "data": {"bolsillo_id" : cursor.lastrowid }
                        }
                )
                else:
                    return JSONResponse(
                        status_code=400,
                        content={
                            "success": False,
                            "message":"No se pudo crear el bolsillo",
                            "data": None
                        }
                )

        except Exception as e:
            self.con.rollback()
            return JSONResponse(
                    status_code=500,
                    content={
                        "success": False,
                        "message":f"Error al crear el bolsillo {str(e)}",
                        "data": None
                    }
                )