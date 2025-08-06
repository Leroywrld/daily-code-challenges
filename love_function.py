def even_odd(n):
    if n%2 == 0:
        return 'even'
    else:
        return 'odd'


def lovefunc( flower1, flower2 ):
    if ((even_odd(flower1) == 'even') and (even_odd(flower2) == 'odd')):
        return True
    elif ((even_odd(flower1) == 'odd') and (even_odd(flower2) == 'even')):
        return True
    else:
        return False