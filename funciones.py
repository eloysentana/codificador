class Datos:
    from string import ascii_letters, digits, punctuation
    # base =        "qwertyui0opa'sdfghjklzxcvbnm., 123456789()?-+*/=%@!"
    base = ascii_letters + digits + punctuation + ' '
    numbers_key = """#+bETSXQA.82jI!06k?(q>guJ":=L71,3c*MG &}dz@`U'P\p[Bx-VrK_NvOl<F^)iay|t9w5YW~{se]$h%DHn4;RfCoZm/"""

def destildar(text):
    text = list(text)
    equivalents = {
        'á' : 'a',
        'é' : 'e',
        'í' : 'i',
        'ó' : 'o',
        'ú' : 'u',
        'ñ' : 'n',
        'ö' : 'o',
        'ü' : 'u',
        '"' : "'"
    }
    for index, characters in enumerate(text):
        if characters in [elements for elements in equivalents]:
            text[index] = equivalents.get(characters)
    return ''.join(text)

def clean_string(text, base): # para evitar errores, reemplaza las letras que no estan en la base por la 'x'
    text = destildar(text)
    text = list(text)
    for index, elements in enumerate(text):
        if elements not in base:
            text[index] = 'x'
    return ''.join(text)

def replace_string(text, index_, string_to_replace):
    text = list(text)
    text[index_] = string_to_replace
    return ''.join(text)

def encrypt(base, key, text):
    for index_in_text, characters in enumerate(text):
        pos = base.find(characters)
        text = replace_string(text, index_in_text, key[pos])
    return text

def split_string(string, split_by_n_characters):
    output = []
    for index in range(0, len(string), split_by_n_characters ):
        output.append(string[index : index + split_by_n_characters])  #sacado de https://www.kite.com/python/answers/how-to-split-a-string-at-every-nth-character-in-python
    return output

def decrypt(base, text, list_of_keys):
    datos = Datos()
    splitter = text[0:5]
    splitted_text = text.split(splitter)
    text = splitter + splitted_text[1]
    decryption_keys = list(encrypt(datos.numbers_key, datos.base, splitted_text[2]))
    slicing_factor = int(decryption_keys[-1])
    del decryption_keys[-1]
    sliced_text = split_string(text, slicing_factor)
    output = []
    for index_of_factor, elements in enumerate(sliced_text):
        for index_of_character, characters in enumerate(elements):
            pos = list_of_keys[int(decryption_keys[index_of_factor])].find(characters)
            letter = base[pos]
            characters = replace_string(elements, index_of_character, letter)
            output.append(characters[index_of_character])
    return ''.join(output)

def check_input(question, convert_to):
    while True:
        answer = input(question)
        try:
            if convert_to == 'int':
                answer = int(answer)
            elif convert_to == 'float':
                answer = float(answer)
            elif convert_to == 'string': #esto realmente no tiene sentido pq todos los outputs son strings
                answer = str(answer)
            elif convert_to == 'list':
                answer = list(answer.split(","))
            else:
                return "¡¡Has introducido un método no soportado (int, float, list y str)!!"
                break
        except:
            print("Has introducido una respuesta no válida")
            print(f"Introduce solo caracteres de tipo {convert_to}\n")
        else:
            return answer
            break

def is_real_text(text):
    def average_blankspace(text):
        try:
            if len(text)/text.count(' ') < 8:
                return True
            else:
                return False
        except ZeroDivisionError:
            return False

    def common_short_expressions(text):
        common_expr = [ # lista de expresiones cortas 
            'ok',
            'vale',
            'si',
            'no',
            'sisi',
            'voy',
            'ya',
            'lo se',
            'claro',
            'obvio',
            'hola',
            'nope'
        ]
        if text in common_expr:
            return True

    def n_consonantess_seguidas(text, number):
        vowels = 'aeiou'
        count = 0
        for items in text:
            if items not in vowels:
                count = count + 1
            elif items in vowels:
                count = 0
            if count == number:
                return False
    if (n_consonantess_seguidas(text, 4) != False) and ((average_blankspace(text) == True) or (common_short_expressions(text) == True)):
        return True
    else:
        return False

def generate_key():
    print("El contenido del archivo 'keys.txt' se borrará y se sobreescribirán las nuevas claves")
    f= open("keys.txt","w")
    f. close()
    number_of_times = int(input('Number of keys generated: '))    
    for i in range(number_of_times):
        # from funciones import Datos
        datos = Datos()
        base = datos.base
        result = list('_'*len(base))
        added = []
        import random
        def get_position():
            return random.randint(0, len(base)-1)
            
        for characters in base:
            while True:
                pos = get_position()
                if pos not in added:
                    break
            result[pos] = characters
            added.append(pos)

        print(''.join(result))
        f= open("keys.txt","a+")
        f.write(''.join(result)+'\n')
    f.close()