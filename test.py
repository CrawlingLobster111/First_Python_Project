status = int(input('enter https code: '))

def https(status):
    match status:
        case 400 | 401 | 403:
            return 'Bad Request'
        case 404:
            return 'Not Found'
        case 418:
            return "I'm a teapot"
        case _:
            return "Something is wrong with the internet"

print(https(status))