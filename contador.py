def contar_palabras(archivo):
    """
    Cuenta y devuelve el número de palabras en el archivo especificado.
    
    Parámetros:
    archivo (str): Ruta del archivo de texto a procesar.

    Retorna:
    int: Número de palabras en el archivo.
    str: Mensaje de error en caso de problemas al leer el archivo.
    """
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            texto = f.read()
            # Dividir el texto en palabras usando split()
            palabras = texto.split()
            return len(palabras)
    except FileNotFoundError:
        return "Archivo no encontrado."
    except PermissionError:
        return "Permiso denegado para leer el archivo."
    except Exception as e:
        return f"Error al leer el archivo: {str(e)}"

if __name__ == "__main__":
    # Ejemplo de uso de la función contar_palabras
    resultado = contar_palabras("texto.txt")
    print(resultado)

