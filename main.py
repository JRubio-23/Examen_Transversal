import funciones as fn

def main():
        productos = {
        codigo'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, #codigo : nombre , categoria, marca, peso_kg, es_importado, es_para_cachorro
        False],
        'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False,
        False],
        'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
        'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False,
        True],
        'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True,
        False],
        'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False,
        False],
        
        }

        stock = {
        'M001': [32990, 12], #Precio/cantidad
        'M002': [9990, 0],
        'M003': [5490, 25],
        'M004': [7990, 5],
        'M005': [11990, 7],
        'M006': [24990, 3],
        
        }
        
        while True:
            print("========== MENÚ PRINCIPAL ==========")
            print("1. Unidades por categoría")
            print("2. Búsqueda de productos por rango de precio")
            print("3. Actualizar precio de producto")
            print("4. Agregar producto")
            print("5. Eliminar producto")
            print("6. Salir")
            print("====================================")
            opcion = fn.leer_opcion()

            if opcion == 1:
                buscando = input("Ingrese la categoria: ")
                fn.Unidades_categorias(buscando)
            elif opcion == 2:
                
            elif opcion == 3:
                pass
            elif opcion == 4:
                codigo = input("ingrese codigo del producto: ")
                nombre = input("ingrese nombre del producto: ")
                categoria = input("ingrese categoria del producto: ")
                marca = input("ingrese marca del producto: ")
                peso_kg = input("ingrese peso (en kgs): ")
                es_importado = input("El producto es importado?: ")
                es_para_cachorro = input("el producto es para cachorros?:")
                precio = input("ingrese precio: ")
                unidades = input("ingrese unidades:")
                fn.gregar_producto(codigo,nombre,categoria,marca,peso_kg,es_importado,es_para_cachorro,precio,unidades)
            elif opcion == 5:
                pass
            elif opcion == 6:
                print("Saliendo del programa...")
                break
            else:
                print("opcion invalida")
if __name__=="__main__":
    main()
