# # this file is obsolete. This function has been applied to the 'codificador' document and is no longer executable from here

# def generate_key():
#     print("El contenido del archivo se borrará y se sobreescribirán las nuevas claves")
#     f= open("keys.txt","w")
#     f. close()
#     number_of_times = int(input('Number of keys generated: '))    
#     for i in range(number_of_times):
#         from funciones import Datos
#         datos = Datos()
#         base = datos.base
#         result = list('_'*len(base))
#         added = []
#         import random
#         def get_position():
#             return random.randint(0, len(base)-1)
            
#         for characters in base:
#             while True:
#                 pos = get_position()
#                 if pos not in added:
#                     break
#             result[pos] = characters
#             added.append(pos)

#         print(''.join(result))
#         f= open("keys.txt","a+")
#         f.write(''.join(result)+'\n')
#     f.close()

def get_keys():
    from funciones import Datos
    datos = Datos()
    base = datos.base
    print("El contenido del archivo se borrará y se sobreescribirán las nuevas claves")
    f= open("keys.txt","w")
    f. close()
    from random import choices  ### aqui esta la clave de todo: en el choices
    result = []
    for i in range(9):  # regula el  numero de claves que se van a generar
        result.append(''.join(choices(datos.base, k=len(datos.base))) + '\n')
    print(''.join(result))
    f= open("keys.txt","a+")
    f.write(''.join(result)+'\n')
    f.close()
get_keys()