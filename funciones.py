def leer_opcion():
    try:
        opcion = int(input("Seleccione una opció(1-6): "))
        if opcion is not int and opcion < 1 or opcion > 6:
            print("[Error]: deber selecionar una opcion valida")
        return opcion
    except ValueError:
        print("[ERROR] en el ingreso de datos.")

def Unidades_categorias(categoria):
    try:
        encontrado = False
        for i in categoria:
            if i[categoria]:
                print(f"{i,{categoria}}")

    except ValueError:
        print("Error en el ingreso de datos.")

def gregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado,
es_para_cachorro, precio, unidades):
    if codigo.strip() == "" or " " in codigo:
        print("el codigo no puede estar vacio ni con espacios")
    if nombre.strip() == "" or " " in nombre:
        print("el nombre no puede estar vacio ni con espacios")