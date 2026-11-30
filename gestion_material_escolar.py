from pymongo import MongoClient
import os
from dotenv import load_dotenv

# -----------------------------------------
#   CONEXION CON MONGODB ATLAS

load_dotenv()
client = None
URI = os.getenv("URI")

if not URI: # Comprobar que la URI existe
    raise ValueError("No se ha encontrado la variable URI en el archivo .env")


try:
    client = MongoClient(URI, serverSelectionTimeoutMS=5000)

    # Comprobar conexion
    client.admin.command("ping")

    print("====================================")
    print(" GESTION DE MATERIAL ESCOLAR")
    print("====================================")
    print("Conexion con MongoDB correcta.")

    # Crear base de datos y coleccion
    base_datos = client["gestion_escolar"]
    coleccion = base_datos["materiales"]


    # -----------------------------------------
    #   DATOS INICIALES DE EJEMPLO

    def preparar_datos():

        datos = [

            {
                "codigo": "LAP001",
                "nombre": "Lapiz HB",
                "categoria": "escritura",
                "cantidad": 50,
                "precio": 0.35,
                "aula": "A101",
                "estado": "disponible",
                "proveedor": "Papeleria Sol",
                "asignaturas": ["Dibujo", "Matematicas"],
                "stock_minimo": 10
            },

            {
                "codigo": "CUA001",
                "nombre": "Cuaderno A4",
                "categoria": "papeleria",
                "cantidad": 25,
                "precio": 2.50,
                "aula": "A101",
                "estado": "disponible",
                "proveedor": "OfiCentro",
                "asignaturas": ["Lengua", "Matematicas"],
                "stock_minimo": 5
            },

            {
                "codigo": "ROT001",
                "nombre": "Rotuladores",
                "categoria": "dibujo",
                "cantidad": 8,
                "precio": 4.20,
                "aula": None,
                "estado": "disponible",
                "proveedor": "Colorin",
                "asignaturas": ["Dibujo", "Plastica"],
                "stock_minimo": 5
            },

            {
                "codigo": "REG001",
                "nombre": "Regla 30 cm",
                "categoria": "geometria",
                "cantidad": 15,
                "precio": 1.10,
                "aula": "B202",
                "estado": "disponible",
                "proveedor": "Papeleria Sol",
                "asignaturas": ["Matematicas"],
                "stock_minimo": 5
            },

            {
                "codigo": "BOR001",
                "nombre": "Borrador",
                "categoria": "escritura",
                "cantidad": 3,
                "precio": 0.60,
                "aula": "B202",
                "estado": "agotado",
                "asignaturas": ["Dibujo"],
                "stock_minimo": 5
            },

            {
                "codigo": "CAR001",
                "nombre": "Carpeta A4",
                "categoria": "papeleria",
                "cantidad": 6,
                "precio": 1.80,
                "aula": None,
                "estado": "disponible",
                "proveedor": "OfiCentro",
                "asignaturas": ["Lengua", "Historia"],
                "stock_minimo": 3
            },

            {
                "codigo": "PEG001",
                "nombre": "Pegamento",
                "categoria": "manualidades",
                "cantidad": 18,
                "precio": 1.25,
                "aula": "C303",
                "estado": "disponible",
                "proveedor": "Materiales Sur",
                "asignaturas": ["Plastica"],
                "stock_minimo": 6
            },

            {
                "codigo": "GOM001",
                "nombre": "Goma eva",
                "categoria": "manualidades",
                "cantidad": 30,
                "precio": 0.75,
                "aula": "C303",
                "estado": "agotado",
                "proveedor": "Materiales Sur",
                "asignaturas": ["Plastica", "Dibujo"],
                "stock_minimo": 8
            },

            {
                "codigo": "BOL001",
                "nombre": "Boligrafo azul",
                "categoria": "escritura",
                "cantidad": 40,
                "precio": 0.45,
                "aula": "B202",
                "estado": "disponible",
                "proveedor": "Papeleria Sol",
                "asignaturas": ["Lengua"],
                "stock_minimo": 10
            },

            {
                "codigo": "FOL001",
                "nombre": "Folios A4",
                "categoria": "papeleria",
                "cantidad": 100,
                "precio": 3.50,
                "aula": "A101",
                "estado": "pendiente",
                "proveedor": "OfiCentro",
                "asignaturas": ["Lengua", "Matematicas"],
                "stock_minimo": 20
            },

            {
                "codigo": "PIN001",
                "nombre": "Pinceles",
                "categoria": "dibujo",
                "cantidad": 11,
                "precio": 2.20,
                "aula": "D404",
                "estado": "disponible",
                "proveedor": "Colorin",
                "asignaturas": ["Dibujo", "Plastica"],
                "stock_minimo": 4
            },

            {
                "codigo": "CAR002",
                "nombre": "Cartulina azul",
                "categoria": "manualidades",
                "cantidad": 12,
                "precio": 0.50,
                "estado": "disponible",
                "asignaturas": ["Plastica", "Dibujo"],
                "stock_minimo": 4
            }

        ]

        if coleccion.count_documents({}) == 0:
            resultado = coleccion.insert_many(datos)

            print("\nDatos iniciales insertados correctamente.")
            print("Cantidad de materiales:", len(resultado.inserted_ids))
            mostrar_documentos(coleccion.find({}), "MATERIALES INICIALES")

        else:
            print("\nYa existen materiales en la coleccion.")


    # -----------------------------------------
    #   FUNCION PARA MOSTRAR DOCUMENTOS

    def mostrar_documentos(documentos, titulo):

        documentos = list(documentos)

        print("\n====================================")
        print(titulo)
        print("====================================")

        if len(documentos) == 0:
            print("No se han encontrado documentos.")

        else:
            for documento in documentos:
                print(documento)

            print("\nTotal de documentos:", len(documentos))


    # -----------------------------------------
    # 1. INSERTAR UN REGISTRO

    def insertar_uno():

        documento = {
            "codigo": "AGEN001",
            "nombre": "Agenda escolar",
            "categoria": "papeleria",
            "cantidad": 20,
            "precio": 3.50,
            "aula": "A101",
            "estado": "disponible",
            "proveedor": "OfiCentro",
            "asignaturas": ["Lengua"],
            "stock_minimo": 5
        }

        if coleccion.find_one({"codigo": "AGEN001"}):
            print("La agenda ya existe.")
            return


        resultado = coleccion.insert_one(documento)
        print("\nRegistro insertado correctamente.")
        print("ID creado:", resultado.inserted_id)

        mostrar_documentos(
            coleccion.find({"_id": resultado.inserted_id}),
            "REGISTRO INSERTADO"
        )


    # -----------------------------------------
    # 2. INSERTAR VARIOS REGISTROS

    def insertar_varios():

        documentos = [

            {
                "codigo": "MAR001",
                "nombre": "Marcadores",
                "categoria": "dibujo",
                "cantidad": 15,
                "precio": 2.50,
                "aula": "D404",
                "estado": "disponible",
                "proveedor": "Colorin",
                "asignaturas": ["Dibujo"],
                "stock_minimo": 5
            },

            {
                "codigo": "FUN001",
                "nombre": "Fundas plasticas",
                "categoria": "papeleria",
                "cantidad": 50,
                "precio": 1.50,
                "aula": "A101",
                "estado": "disponible",
                "proveedor": "OfiCentro",
                "asignaturas": ["Lengua"],
                "stock_minimo": 10
            },

            {
                "codigo": "NOT001",
                "nombre": "Notas adhesivas",
                "categoria": "papeleria",
                "cantidad": 30,
                "precio": 1.20,
                "aula": "B202",
                "estado": "disponible",
                "proveedor": "Papeleria Sol",
                "asignaturas": ["Lengua"],
                "stock_minimo": 5
            }

        ]

        nuevos = []

        for documento in documentos:
            if not coleccion.find_one({"codigo": documento["codigo"]}):
                nuevos.append(documento)

        if len(nuevos) == 0:
            print("Los materiales ya existen.")
            return

        resultado = coleccion.insert_many(nuevos)
        print("\nRegistros insertados:", len(resultado.inserted_ids))

        mostrar_documentos(
            coleccion.find({"_id": {"$in": resultado.inserted_ids}}),
            "REGISTROS INSERTADOS"
        )


    # -----------------------------------------
    # 3. ACTUALIZAR UN REGISTRO

    def actualizar_uno():
        filtro = {"codigo": "LAP001"}
        nuevos_datos = {"$set": {"precio": 0.40}}

        resultado = coleccion.update_one(filtro, nuevos_datos)
        print("\nRegistros encontrados:", resultado.matched_count)
        print("Registros modificados:", resultado.modified_count)

        mostrar_documentos(
            coleccion.find(filtro),
            "REGISTRO ACTUALIZADO"
        )


    # -----------------------------------------
    # 4. ACTUALIZAR VARIOS REGISTROS

    def actualizar_varios():

        filtro = {"categoria": "escritura"}
        nuevos_datos = {"$inc": {"cantidad": 1}}

        resultado = coleccion.update_many(filtro, nuevos_datos)
        print("\nRegistros encontrados:", resultado.matched_count)
        print("Registros modificados:", resultado.modified_count)

        mostrar_documentos(
            coleccion.find(filtro),
            "REGISTROS ACTUALIZADOS"
        )


    # -----------------------------------------
    # 5. BUSCAR POR UN ATRIBUTO

    def buscar_un_atributo():
        filtro = {"categoria": "escritura"}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES DE ESCRITURA"
        )


    # -----------------------------------------
    # 6. BUSCAR POR VARIOS ATRIBUTOS

    def buscar_varios_atributos():
        filtro = {"categoria": "papeleria","cantidad": {"$gte": 10}}

        mostrar_documentos(
            coleccion.find(filtro),
            "PAPELERIA CON 10 UNIDADES O MAS"
        )


    # -----------------------------------------
    # 7. BUSCAR ATRIBUTOS NO NULOS

    def buscar_no_nulos():
        filtro = {"aula": {"$ne": None}}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES CON AULA NO NULA"
        )


    # -----------------------------------------
    # 8. BUSCAR DOCUMENTOS SIN UN ATRIBUTO

    def buscar_sin_atributo():
        filtro = {"proveedor": {"$exists": False}}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES SIN ATRIBUTO PROVEEDOR"
        )


    # -----------------------------------------
    # 9. BUSCAR VALORES DE UNA LISTA

    def buscar_lista_valores():
        filtro = {"estado": {"$in": ["agotado", "pendiente"]}}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES AGOTADOS O PENDIENTES"
        )


    # -----------------------------------------
    # 10. BUSCAR VALOR NUMERICO SUPERIOR

    def buscar_valor_superior():
        filtro = {"cantidad": {"$gt": 10}}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES CON MAS DE 10 UNIDADES"
        )


    # -----------------------------------------
    # 11. CONDICION U OTRA CONDICION

    def buscar_condicion_or():
        filtro = {"$or": [{"categoria": "escritura"},{"estado": "agotado"}]}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES DE ESCRITURA O AGOTADOS"
        )


    # -----------------------------------------
    # 12. BUSCAR LOS QUE NO CUMPLEN UNA CONDICION

    def buscar_no_condicion():
        filtro = {"$nor": [{"estado": "agotado"}]}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES QUE NO ESTAN AGOTADOS"
        )


    # -----------------------------------------
    # 13. ELIMINAR UN REGISTRO

    def eliminar_uno():
        filtro = {"codigo": "CAR001"}

        encontrados = list(coleccion.find(filtro))
        mostrar_documentos(encontrados, "REGISTRO QUE SE VA A ELIMINAR")

        resultado = coleccion.delete_one(filtro)
        print("\nRegistros eliminados:", resultado.deleted_count)


    # -----------------------------------------
    # 14. ELIMINAR VARIOS REGISTROS

    def eliminar_varios():
        filtro = {"estado": "agotado"}

        encontrados = list(coleccion.find(filtro))
        mostrar_documentos(encontrados, "REGISTROS QUE SE VAN A ELIMINAR")

        resultado = coleccion.delete_many(filtro)
        print("\nRegistros eliminados:", resultado.deleted_count)


    # -----------------------------------------
    # 15. ORDEN ASCENDENTE

    def ordenar_ascendente():
        resultado = coleccion.find({}).sort("precio", 1)

        mostrar_documentos(
            resultado,
            "MATERIALES ORDENADOS POR PRECIO ASCENDENTE"
        )


    # -----------------------------------------
    # 16. ORDEN DESCENDENTE

    def ordenar_descendente():
        resultado = coleccion.find({}).sort("cantidad", -1)

        mostrar_documentos(
            resultado,
            "MATERIALES ORDENADOS POR CANTIDAD DESCENDENTE"
        )


    # -----------------------------------------
    # 17. LIMITAR A 10 REGISTROS

    def limitar_registros():
        resultado = coleccion.find({}).limit(10)

        mostrar_documentos(
            resultado,
            "LISTADO LIMITADO A 10 MATERIALES"
        )


    # -----------------------------------------
    # 18. BUSQUEDA CON EXPRESION REGULAR

    def buscar_regex():
        filtro = {"nombre": {"$regex": "rot","$options": "i"}}

        mostrar_documentos(
            coleccion.find(filtro),
            "BUSQUEDA CON EXPRESION REGULAR"
        )


    # -----------------------------------------
    # 19. OPERACION DE TIPO ARRAY

    def buscar_array():
        filtro = {"asignaturas": {"$all": ["Dibujo", "Plastica"]}}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES DE DIBUJO Y PLASTICA"
        )


    # -----------------------------------------
    # 20. OPERACION DE TIPO EVALUATION

    def buscar_evaluation():
        filtro = {"$expr": {"$gt": ["$cantidad","$stock_minimo"]}}

        mostrar_documentos(
            coleccion.find(filtro),
            "MATERIALES POR ENCIMA DEL STOCK MINIMO"
        )


    # -----------------------------------------
    # MENU PRINCIPAL
    # -----------------------------------------

    def menu():

        while True:

            print("\n====================================")
            print("       MENU PRINCIPAL")
            print("====================================")

            print("1. Insertar un registro")
            print("2. Insertar varios registros")
            print("3. Actualizar un registro")
            print("4. Actualizar varios registros")
            print("5. Buscar por un atributo")
            print("6. Buscar por varios atributos")
            print("7. Buscar valores no nulos")
            print("8. Buscar documentos sin un atributo")
            print("9. Buscar valores de una lista")
            print("10. Buscar valores numericos superiores")
            print("11. Buscar condicion OR")
            print("12. Buscar registros que no cumplan una condicion")
            print("13. Eliminar un registro")
            print("14. Eliminar varios registros")
            print("15. Orden ascendente")
            print("16. Orden descendente")
            print("17. Limitar a 10 registros")
            print("18. Buscar mediante Regex")
            print("19. Buscar mediante Array")
            print("20. Buscar mediante Evaluation")

            print("0. Salir")

            print("====================================")

            opcion = input("Selecciona una operacion: ")

            acciones = {

                "1": insertar_uno,
                "2": insertar_varios,
                "3": actualizar_uno,
                "4": actualizar_varios,
                "5": buscar_un_atributo,
                "6": buscar_varios_atributos,
                "7": buscar_no_nulos,
                "8": buscar_sin_atributo,
                "9": buscar_lista_valores,
                "10": buscar_valor_superior,
                "11": buscar_condicion_or,
                "12": buscar_no_condicion,
                "13": eliminar_uno,
                "14": eliminar_varios,
                "15": ordenar_ascendente,
                "16": ordenar_descendente,
                "17": limitar_registros,
                "18": buscar_regex,
                "19": buscar_array,
                "20": buscar_evaluation

            }

            if opcion == "0":
                print("Saliendo de la aplicacion...")
                break

            elif opcion in acciones:
                try:
                    acciones[opcion]()

                except Exception as error:
                    print("Error al realizar la operacion:", error)

            else:
                print("Opcion no valida. Introduce un numero del 0 al 20.")


    # -----------------------------------------
    # INICIO DE LA APLICACION
    # -----------------------------------------

    preparar_datos()
    menu()

except Exception as error:
    print("\nError de conexion o ejecucion:", error)


finally:
    if client is not None:
        client.close()
        print("\nConexion con MongoDB cerrada.")