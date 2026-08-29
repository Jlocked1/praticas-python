# Tradutor de código morse simples

class CodigoMorse:
    def __init__(self):
        self.dicionarioLetrasNumeros = {
            "a":".-",
            "b":"-...",
            "c":"-.-.",
            "d":"-..",
            "e":".",
            "f":"..-.",
            "g":"--.",
            "h":"....",
            "i":"..",
            "j":".---",
            "k":"-.-",
            "l":".-..",
            "m":"--",
            "n":"-.",
            "o":"---",
            "p":".--.",
            "q":"--.-",
            "r":".-.",
            "s":"...",
            "t":"-",
            "u":"..-",
            "v":"...-",
            "w":".--",
            "x":"-..-",
            "y":"-.--",
            "z":"--..",
            "0":"-----",
            "1":".----",
            "2":"..---",
            "3":"...--",
            "4":"....-",
            "5":".....",
            "6":"-....",
            "7":"--...",
            "8":"---..",
            "9":"----.",
        }

def main():
    letras = CodigoMorse()
    elementos = letras.dicionarioLetrasNumeros.items()
    palavra = input("Digite uma palavra: ")
        
    # laço externo: garante a ordem da palavra; interno: busca a chave no dicionário
    for i in palavra:
        for c, v in elementos:
            if(c == i):
                print(v, end=' ')
    print()
            

if __name__ == "__main__":
    main()