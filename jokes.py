import pyjokes


def joke():
    joke1 = pyjokes.get_joke(language='en')
    return joke1