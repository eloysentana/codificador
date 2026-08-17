#Codificador de textos para codificar y decodificar textos
from funciones import *
def iniciar():
    print("""

      █████╗  ██████╗   █████╗  ███╗   ██╗ ███████╗  ██████╗  ███╗   ██╗ ██╗  █████╗ 
     ██╔══██╗ ██╔══██╗ ██╔══██╗ ████╗  ██║ ██╔════╝ ██╔═══██╗ ████╗  ██║ ██║ ██╔══██╗
     ███████║ ██║  ██║ ███████║ ██╔██╗ ██║ ███████╗ ██║   ██║ ██╔██╗ ██║ ██║ ███████║
     ██╔══██║ ██║  ██║ ██╔══██║ ██║╚██╗██║ ╚════██║ ██║   ██║ ██║╚██╗██║ ██║ ██╔══██║
     ██║  ██║ ██████╔╝ ██║  ██║ ██║ ╚████║ ███████║ ╚██████╔╝ ██║ ╚████║ ██║ ██║  ██║
     ╚═╝  ╚═╝ ╚═════╝  ╚═╝  ╚═╝ ╚═╝  ╚═══╝ ╚══════╝  ╚═════╝  ╚═╝  ╚═══╝ ╚═╝ ╚═╝  ╚═╝
        BIENVENIDO AL ENCRIPTADOR DE TEXTOS FEA (FACTOR DE ENCRIPTACIÓN ALEATORIO) 
          *introduce 'new keys' para generar nuevas claves de (de)codificación*
    """)
    keys_file = open('keys.txt')
    read_line = keys_file.readlines()
    texto_ = destildar(input('\tTexto: '))
    def new_keys():
        pass
    def codificar(text):
        datos = Datos()
        text = destildar(text)
        text = clean_string(text, datos.base)
        import random
        slice_factor = random.randint(1, 3)
        sliced_text = split_string(text, slice_factor)
        texto = []
        used_keys = []
        for parts in sliced_text:
            current_key = random.randint(0, 8)
            used_keys.append(current_key)
            texto.append(encrypt(datos.base, read_line[current_key], parts))
        # converted_used_keys = []
        # for elements in used_keys:
        #     converted_used_keys.append(str(elements))
        # converted_used_keys = list(map(lambda elements:str(elements), used_keys))
        converted_used_keys = [str(elements) for elements in used_keys]
        converted_used_keys.append(str(slice_factor))
        texto = texto + list(''.join(texto)[0:5]) + list(encrypt(datos.base, datos.numbers_key, converted_used_keys))  
        return ''.join(texto)

    def decodificar(text):
        datos = Datos()
        # text = input('\tTexto: ')
        return decrypt(datos.base, text, read_line)

    def ask_mode(text):
        if text == 'new keys':
            print('Has iniciado el generador de claves aleatorias')
            generate_key()
        # elif is_real_text(text) == True:
        #     print(codificar(texto_))
        # elif  is_real_text(text) == False:
        #     try:
        #         print(decodificar(texto_))
        #     except:
        #         print('Try again. Decodifica algo más largo')
        # else:
        #     print('Ha ocurrido un error') # por si acaso
        else:
            while True:
                answer = check_input('\tCodificar (1) o decodificar (2)?>>> ', 'int')
                if answer == 1:
                    print(codificar(text))
                    break
                elif answer == 2:
                    print(decodificar(text))
                    break
                else:
                    print('No te he entendido, por favor, reinicia la aplicación y vuelve a probar con 1 o 2')
    ask_mode(texto_)

iniciar()