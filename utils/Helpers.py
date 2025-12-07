import os
from colorama import init, Fore, Style

#iniciamos colorama
init(autoreset=True)

def limpiar_pantalla():
    os.system('cls' if os.name== 'nt' else 'clear')

def mostrar_titulo(texto):
    print(f"\n{Fore.CYAN}{Style.BRIGHT} === {texto.upper()} === {Style.RESET_ALL}")

def mostrar_error(texto):
    print(f"{Fore.RED} Error: {texto}{Style.RESET_ALL}")

def mostrar_correcto(texto):
    print(f"{Fore.GREEN} {texto}{Style.RESET_ALL}")

def validar_input_string(prompt):
    while True:
        dato = input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}").strip()
        if dato:
            return dato
        mostrar_error ("El campo no puede estar vacio") 

def validar_input_float(prompt):
    while True:
        try:
            dato = float(input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}"))
            if dato >= 0:
                return dato
            mostrar_error("El número debe ser un número positivo.")
        except ValueError:    
            mostrar_error("El campo debe ser un número valido.")

def validar_input_int(prompt):
    while True:
        try:
            dato = int(input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}"))
            if dato >= 0:
                return dato
            mostrar_error("El número debe ser un número positivo.")
        except ValueError:    
            mostrar_error("El campo debe ser un número valido.")
