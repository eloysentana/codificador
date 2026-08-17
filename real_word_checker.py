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