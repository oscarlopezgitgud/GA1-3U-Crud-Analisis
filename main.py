# Importa la función iniciar_sesion desde el archivo login.py
from login import iniciar_sesion

# Importa los menús desde el archivo biblioteca.py
from biblioteca import menu_administrador, menu_usuario

# Ejecuta el login y guarda el rol del usuario
rol = iniciar_sesion()

# Verifica si el rol es administrador
if rol == "administrador":

    # Muestra el menú con todas las opciones
    menu_administrador()

# Verifica si el rol es usuario normal
elif rol == "usuario":

    # Muestra el menú limitado del usuario normal
    menu_usuario()

# Si el rol no coincide con ninguno de los anteriores
else:

    # Muestra mensaje de error
    print("❌ Rol no reconocido.")


    # Define el menú para el administrador
    def menu_administrador():

        # Inicia un bucle para mostrar el menú repetidamente
        while True:

            # Muestra el título del menú administrador
            print("===== MENÚ ADMINISTRADOR =====")

            # Muestra la opción para agregar libros
            print("1. Agregar un libro")

            # Muestra la opción para eliminar libros
            print("2. Eliminar un libro")

            # Muestra la opción para mostrar libros
            print("3. Mostrar catálogo de libros")

            # Muestra la opción para salir
            print("4. Salir")

            # Solicita al usuario una opción
            opcion = input("Seleccione una opción: ")

            # Si el usuario elige la opción 1
            if opcion == "1":

                # Llama a la función agregar_libro
                agregar_libro()

            # Si el usuario elige la opción 2
            elif opcion == "2":

                # Llama a la función eliminar_libro
                eliminar_libro()

            # Si el usuario elige la opción 3
            elif opcion == "3":

                # Llama a la función mostrar_libros
                mostrar_libros()

            # Si el usuario elige la opción 4
            elif opcion == "4":

                # Muestra mensaje de despedida
                print("\n👋 Gracias por usar el sistema.")

                # Rompe el bucle y sale del menú
                break

            # Si el usuario escribe una opción incorrecta
            else:

                # Muestra mensaje de error
                print("\n❌ Opción inválida.\n")

# Define el menú para el usuario normal
def menu_usuario():

    # Inicia un bucle para mostrar el menú repetidamente
    while True:

        # Muestra el título del menú usuario
        print("===== MENÚ USUARIO =====")

        # Muestra la opción para ver libros
        print("1. Mostrar catálogo de libros")

        # Muestra la opción para salir
        print("2. Salir")

        # Solicita al usuario una opción
        opcion = input("Seleccione una opción: ")

        # Si el usuario elige la opción 1
        if opcion == "1":

            # Llama a la función mostrar_libros
            mostrar_libros()

        # Si el usuario elige la opción 2
        elif opcion == "2":

            # Muestra mensaje de despedida
            print("\n👋 Gracias por usar el sistema.")

            # Rompe el bucle y sale del menú
            break

        # Si el usuario escribe una opción incorrecta
        else:

            # Muestra mensaje de error
            print("\n❌ Opción inválida.\n")