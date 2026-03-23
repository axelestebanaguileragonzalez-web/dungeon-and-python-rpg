import random
import time
import sys

rey_cangrejo_ascii = r"""                                                                            
                              :-+#+#=*%%#*%==%%%+=.                         
                          -:*%%%%%%%%%%%#%%%%%%%%#%%%*=                     
                     . -+%--%%#*%#*##%%*%#%%###%%%*+%%###+-:--.             
               +%%%#*%%%%%##%#*%#+++#*%=#%-%%#%%###%%%##%%%*%%%%%           
              %%%%%%%*%%%%#+:-*%%+#*%%%+#%%*%%%%%#%#*##+#*%%%%%%%%          
              +%+%#-+*%+-++-+**%+==#%%%#+%%%%*%%%**-*:+%#%+%%*%%%%:         
        %%%%%%%%%+*+#%%%%++=#%#@%%%%%++%%%%%+*%@#%%%**=%%#%%@@%%%%*%%:      
      %%% .%%%##%%#*#+**-*%.:-@@@%%+=%%%%+**%@@@#**#%#%%%@@@@@%%%%%#%%+     
     %%%% %%%%%%%%%%%%%**+*+=++=+*%@@+++#%@%*++==+*##%%@@@@%%%%%%%% *%%#    
    #%*%+%%= %%%%%%%%%%%%%*++==++++*+--=++%+++++=+*%@@@@@@%%#**%+%%%#%%%    
   -%*%#*%%=  #%%%%%%%%%%#*%@#++++++#===+*%++*++*@@@%%%%%%%%###%%*%%%%#%%   
   %%%-*%%%#     +*%%%%%%%%%**#%#####++++#%%%*%@#%++##*#%##%#     %%%%%%%.  
  .%* *%%%%.   =#-+%%%%%%%**%#                  +=:.:=+==#..##=  :+%% %%%#  
 .%  .#%%%#  .%#-%*%%#*%*                           .+.:*:#.#%%% #%#%=:%%   
 .#   #%%:    #%=+%%                                      #=%%%% #%%%: +%-  
  *   #%%.    -%%%%%.                                    .:#%%%* +%%%   %=  
      :%%%     :%%*+%%%%%%:                       ====-=%%%#%%+   %%   :%   
       %%%:       -%%%%%%%%*                    %%=+++%%%%%%-   :%%   :#    
        %%-       :%%%%%%%%%%*             +==%%-%%%%%%%%%%.   :            
         %%.       #%%%%%%%%%%%%%       .#+    =%%%%%%%%%%-                 
           +%=       %%%%%%%%    *=            =%%%%%%%%.                   
                       %%%%%%%%=   .:    =%%%%%%%%%%=                       
                                                                            
                                                                            
"""

separacion = r"""

==============================================================================.
.==== | ==' | | | .== | ===== |===. .=======. '== .=. | .=====. '=. ==. | | | |
D |   |     | |   |   |   |   |   |And  |   |     | |   |     |   |   |   | P |
| | .=======' |===| ===== | ==' | | | ==' | '=====' '===' .== '=. '=. '===| '=|
'==============================================================================
"""

gruta = r"""
                       
                                     :=*+.                                            
                                  -=.. :-*                                            
                                 #....-: +-                                           
                               **::  .:.-+*.                                          
                   :=+++=--:#:=. .:. -.:-***                                          
            *+-*:.+:..  .. .:.. ..:::%-.:*+*                                          
            :-: -::....:==.-... ..=..:-:.*+*                                          
            +--  . .=+*-=--=**:  ::.:::. *+#   :.     :**:       *+=                  
            =-.:. .++=-==+++*#-  ..  ..  *=%  %.+*###+*..:%#. .*--:*:                 
            @-::... ==-=     --- +-.-::==**.---:. .:..:-:..---:-::. %+                
     -*#**@=#:. # . *+*=     -+=:%=:.    +#--:.-::.:::-:::.: ..... .::=+:             
:--===:.--:=#:. :  .*-+=     -+--.::-:-:-**.:..=:: :::::::: :::- .:---.-:%*           
::=:-=+:==-+*::.:::.=-=+     :+:-=..=-.:.+*:- .===..... :--: .- -  .-+----=#-  ..:-.. 
                                                                             
"""

# ==== ASCII ART ====
titulo = r"""
                 ____                                     
                |  _ \ _   _ _ __   __ _  ___  ___  _ __  
                | | | | | | | '_ \ / _` |/ _ \/ _ \| '_ \ 
                | |_| | |_| | | | | (_| |  __/ (_) | | | |
                |____/ \__,_|_| |_|\__, |\___|\___/|_| |_|
                              __ _ |___/  __| |           
                             / _` | '_ \ / _` |           
                            | (_| | | | | (_| |           
                     ____    \__,_|_|_|_|\__,_|           
                    |  _ \ _   _| |_| |__   ___  _ __     
                    | |_) | | | | __| '_ \ / _ \| '_ \    
                    |  __/| |_| | |_| | | | (_) | | | |   
                    |_|    \__, |\__|_| |_|\___/|_| |_|   
                           |___/                                   
"""

derrota = r"""
         ____                         ___                 _ _ 
        / ___| __ _ _ __ ___   ___   / _ \__   _____ _ __| | |
       | |  _ / _` | '_ ` _ \ / _ \ | | | \ \ / / _ \ '__| | |
       | |_| | (_| | | | | | |  __/ | |_| |\ V /  __/ |  |_|_|
        \____|\__,_|_| |_| |_|\___|  \___/  \_/ \___|_|  (_|_)
"""

victoria = r"""
      ____                _                      
     / ___|_ __ __ _  ___(_) __ _ ___            
    | |  _| '__/ _` |/ __| |/ _` / __|           
    | |_| | | | (_| | (__| | (_| \__ \           
     \____|_|  \__,_|\___|_|\__,_|___/         _ 
     _ __   ___  _ __ (_)_   _  __ _  __ _ _ __| |
    | '_ \ / _ \| '__ | | | | |/ _` |/ _` | '__| |
    | |_) | (_) | |   | | |_| | (_| | (_| | |  |_|
    | .__/ \___/|_|  _/ |\__,_|\__, |\__,_|_|  (_)
    |_|              |__/       |___/              
"""

caballero_ascii = r"""
                                                            
                                 ▒▓▓▓                       
                               ░████                        
                             ░▓████▒                        
                        ░░░▒▒░ ▒▒▒░░                        
                       ░▒          ░▓                       
                      ▒▒    ░▒▒▒░    █░                     
                     ▓▓▒▒▒▓▓░   ▒█▓▒▒▒█▒                    
                     ▓█▒        ░  ░▒▓█▒                    
                    █      ▓▒   █░    ▒▓▒                   
                    █▓▒▒█░░▓▒  ░█▒ ▒█▒▒█▒                   
                     ▓█▓▒▒▒▒▒▒▒▒▒▒▒▒▒▓█▒                    
                    ▓  ░██▓▓▓▒▒▒▓██████████                 
                  ░█▒▒▒██▒▓▓▓████       ░░▒█░               
                  ░███▓██▒▒░░▒█░█  ▓▓▒▒▓██▓█░               
                 ▒███▓▓██████████  ▒▒▒▒▒▓▒▓█░               
                ▒███  ░▓█████████  ░▒▒▒▒▒▒▓█░               
                ▒███░░▒▓██▓▓░  ░█  ▓▓▒▒▓█▓▓█░               
                ▒████████████████▒▒▒▒▒▒▓▓█▓█░               
                ▒████████▒▓████████▓░▒▒▒████░               
                ▒████████████████▓███▓▓█████░               
                      ▒▓░█▒░▓█░█▒░▓▓░█▒░                    
                     ▒▓▓▓▓▓▓▓▒░▓▓▓▓▓▓▓▓░                    
                                                             
"""

# ==== NARRACIONES ====
def narracion_inicio(nombre):
    print(separacion)
    print(f"\n Un caballero llamado {nombre} perdido cae en una gruta...")
    time.sleep(2)
    print(" Se levanta, toma su espada y guarda silencio ante la oscuridad...")
    time.sleep(2)
    print(" Respira hondo. ¡Comienza tu aventura!")
    time.sleep(2)
    print(separacion)

def narracion_final():
    print("\n El caballero avanza más adentro...")
    time.sleep(2)
    print(" Recorre los laberintos de rocas milenarios, esquivando sombras y ecos...")
    time.sleep(2)
    print(" Su paso lo conduce al corazón de la guarida del jefe...")
    time.sleep(2)

# ==== CLASES ====
class Personaje:
    def __init__(self, nombre, vida, ataque):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque

    def atacar(self):
        return random.randint(max(1, self.ataque - 3), self.ataque + 3)

    def recibir_danio(self, danio):
        self.vida -= danio
        if self.vida < 0:
            self.vida = 0

    def esta_vivo(self):
        return self.vida > 0

class Jugador(Personaje):
    def __init__(self, nombre):
        super().__init__(nombre, 50, 15)
        self.arma = "Espada de Hierro"
        self.pociones = 5

    def atacar(self):
        # Posibilidad de fallar si la vida < 10%
        if self.vida < 10 and random.random() < 0.3:
            return 0

        if self.arma == "Espadón de Cristal":
            return random.randint(20, 30)
        else:
            return random.randint(max(1, self.ataque - 2), self.ataque + 2)
        
    def usar_pocion(self):
        if self.pociones > 0:
            curacion = random.randint(30, 40)
            self.vida += curacion
            if self.vida > 50:
                self.vida = 50
            self.pociones -= 1
            print(f"El caballero {self.nombre} usó una poción y recuperó {curacion} HP. ({self.pociones} pociones restantes)")
        else:
            print(f"El caballero {self.nombre} intentó usar una poción pero no le quedaban.")
        time.sleep(1)

class Enemigo(Personaje):
    def __init__(self, nombre, vida, ataque, recompensa_pociones=0):
        super().__init__(nombre, vida, ataque)
        self.recompensa_pociones = recompensa_pociones

# ==== FUNCIONES DEL JUEGO ====
def obtener_accion():
    while True:
        entrada = input("> ").strip()
        if not entrada.isdigit() or int(entrada) <= 0:
            print(" Opción inválida. Por favor, ingresa un número positivo.")
            time.sleep(1)
            continue
        return int(entrada)

def batalla(jugador, enemigo):
    print(separacion)   
    print(f"\n ¡Comienza el combate contra {enemigo.nombre}! ")
    while jugador.esta_vivo() and enemigo.esta_vivo():
        print(f"\n Vida {jugador.nombre}: {jugador.vida} |  Pociones: {jugador.pociones}")
        print(f" Vida {enemigo.nombre}: {enemigo.vida}")
        print("\nElige una acción:")
        print("[1] Atacar")
        print("[2] Usar poción")
        print("[3] Huir")

        eleccion = obtener_accion()

        if eleccion == 1:
            danio = jugador.atacar()
            if danio == 0:
                print(f"El caballero {jugador.nombre} intentó atacar, pero falló por su debilidad.")
                time.sleep(1)
            else:
                enemigo.recibir_danio(danio)
                print(f"El caballero {jugador.nombre} atacó a {enemigo.nombre} causando {danio} de daño.")
            time.sleep(1)
        elif eleccion == 2:
            jugador.usar_pocion()
            time.sleep(1)
        elif eleccion == 3:
            print("El caballero intentó huir... ¡No puedes escapar! El enemigo te bloquea el paso.")
            time.sleep(1)
        else:
            print(" Opción inválida. Intenta de nuevo.")
            time.sleep(1)
            continue

        if enemigo.esta_vivo():
            danio_e = enemigo.atacar()
            jugador.recibir_danio(danio_e)
            print(f"El enemigo {enemigo.nombre} atacó a {jugador.nombre} causando {danio_e} de daño.")
            time.sleep(1)

        print(f"\n Vida de {jugador.nombre}: {jugador.vida}")
        print(f" Vida de {enemigo.nombre}: {enemigo.vida}")

# ==== LÓGICA DE PARTIDA ====
def jugar():
    # Nombre del jugador
    nombre = ""

    time.sleep(1)
    print(caballero_ascii)
    time.sleep(1)

    while not (1 <= len(nombre) <= 5):
        nombre = input("Ingresa el nombre de tu caballero (1-5 letras): ").strip().capitalize()
        if not (1 <= len(nombre) <= 5):
            print(" Nombre inválido. Debe tener entre 1 y 5 letras.")

    # NARRACIÓN INICIAL
    narracion_inicio(nombre)

    jugador = Jugador(nombre)

    # Listas de enemigos para cada etapa
    enemigos_etapa_1 = [
        Enemigo("Slime", 20, 6, 1),
        Enemigo("Esqueleto de copa", 22, 5, 1),
        Enemigo("Rata grande sin cola", 18, 7, 1),
        Enemigo("Zombie judío", 25, 6, 1),
        Enemigo("Raíz endemoniada", 23, 8, 1),
        Enemigo("Hada maligna", 21, 9, 1),
        Enemigo("Murcielago Culon Alan", 19, 7, 1),
    ]

    enemigos_etapa_2 = [
        Enemigo("Lobo Negro", 45, 9, 2),
        Enemigo("Zombie robusto", 50, 8, 2),
        Enemigo("Hongo Mayor loco", 40, 10, 2),
        Enemigo("Bruja De Gruta", 42, 11, 2),
        Enemigo("Sirena de lodo", 48, 9, 2),
    ]

    enemigos_etapa_3 = [
        Enemigo("Gólem de Roca", 60, 12, 3),
        Enemigo("Dragón Gárgola", 65, 11, 3),
        Enemigo("Serpiente de Cien Pies", 58, 14, 3),
        Enemigo("Rey Rata De las Profundidades", 60, 12, 3),
        Enemigo("Elfa Oscura Camila la Elegida", 58, 14, 3)
    ]

    # Enfrentamientos contra los enemigos
    
    # Etapa 1
    enemigo_1 = random.choice(enemigos_etapa_1)
    print(f"\nUn {enemigo_1.nombre} aparece frente a ti. ¡Prepárate para la batalla!")
    time.sleep(1)
    batalla(jugador, enemigo_1)

    if not jugador.esta_vivo():
        print("\n" + derrota)
        print(" El caballero ha caído. El final de la gruta está más allá de sus sueños.")
        time.sleep(2)
        return  # Vuelve al menú

    # Recompensas
    print(f"\n ¡Venciste al {enemigo_1.nombre}!")
    time.sleep(1)
    print(" Abriendo cofre...")
    time.sleep(1)
    jugador.pociones += enemigo_1.recompensa_pociones
    print(f"¡Encontraste {enemigo_1.recompensa_pociones} pociones! Ahora tienes {jugador.pociones} pociones.")
    time.sleep(1)


    # Etapa 2
    enemigo_2 = random.choice(enemigos_etapa_2)
    print(f"\nUn {enemigo_2.nombre} aparece frente a ti. ¡Prepárate para la batalla!")
    time.sleep(1)
    batalla(jugador, enemigo_2)

    if not jugador.esta_vivo():
        print("\n" + derrota)
        print(" El caballero ha caído. El final de la gruta está más allá de sus sueños.")
        time.sleep(2)
        return  # Vuelve al menú

    # Recompensas
    print(f"\n ¡Venciste al {enemigo_2.nombre}!")
    time.sleep(1)
    print(" Abriendo cofre...")
    time.sleep(1)
    jugador.pociones += enemigo_2.recompensa_pociones
    print(f"¡Encontraste {enemigo_2.recompensa_pociones} pociones! Ahora tienes {jugador.pociones} pociones.")
    time.sleep(1)


    # Etapa 3
    enemigo_3 = random.choice(enemigos_etapa_3)
    print(f"\nUn {enemigo_3.nombre} aparece frente a ti. ¡Prepárate para la batalla!")
    time.sleep(1)
    batalla(jugador, enemigo_3)

    if not jugador.esta_vivo():
        print("\n" + derrota)
        print(" El caballero ha caído. El final de la gruta está más allá de sus sueños.")
        time.sleep(2)
        return  # Vuelve al menú

    # Recompensas
    print(f"\n ¡Venciste al {enemigo_3.nombre}!")
    time.sleep(1)
    print(" Abriendo cofre...")
    time.sleep(1)
    jugador.pociones += enemigo_3.recompensa_pociones
    print(f"¡Encontraste {enemigo_3.recompensa_pociones} pociones! Ahora tienes {jugador.pociones} pociones.")
    time.sleep(1)

    # Si fue el Gólem de Roca o Dragón de Gárgola, ofrece el Espadón
    if jugador.esta_vivo() and enemigo_3.nombre in ["Gólem de Roca", "Dragón Gárgola", "Rey Rata De las Profundidades" , "Elfa Oscura Camila la Elegida"]:
        print("\n Has encontrado un Espadón de Cristal enterrado en los restos del enemigo.")
        while True:
            print("¿Quieres equiparte con el Espadón de Cristal? (Aumenta tu ataque a 30-40.)")
            print("[1] Sí")
            print("[2] No")
            decision = input("> ").strip()
            if decision == '1':
                jugador.arma = "Espadón de Cristal"
                jugador.ataque = 40   # valor máximo
                print(f" Ahora te equipaste con el {jugador.arma}! Tu ataque será de 30 a 40.")
                break
            elif decision == '2':
                print(" Decidiste no equiparte con el Espadón de Cristal.")
                time.sleep(1)
                break
            else:
                print(" Opción inválida. Elige 1 o 2.")
                time.sleep(1)


    # NARRACIÓN ANTES DEL JEFE FINAL
    narracion_final()
    time.sleep(1)

    # JEFE FINAL
    jefe = Enemigo("Rey Cangrejo Zombie", 100, 18)
    time.sleep(1)
    print("\n ¡El jefe final aparece! ")
    time.sleep(1)
    print(gruta)
    time.sleep(1)
    print(rey_cangrejo_ascii)
    time.sleep(1)
    batalla(jugador, jefe)

    if jugador.esta_vivo():
        print(victoria)
        print(" ¡Has derrotado al Rey Cangrejo Zombie y has escapado de la gruta!")
        print("¡La luz del sol te da la bienvenida a casa, valiente héroe!")
        time.sleep(2)
    else:
        print(derrota)
        print(" El caballero ha caído. El Rey Cangrejo Zombie ha reclamado una nueva víctima.")
        time.sleep(2)

# ==== MENÚ PRINCIPAL ====
def menu():
    while True:
        time.sleep(1)
        print(separacion)
        print(titulo)
        print(separacion)
        time.sleep(1)
        print("\t\t\t[1] Jugar")
        print("\t\t\t[2] Salir")
        
        try:
            opcion = int(input("\t\t> ").strip())
        except ValueError:
            print(" Opción inválida. Por favor, ingresa un número.")
            continue

        if opcion == 1:
            jugar()
        elif opcion == 2:
            time.sleep(2)
            print(" Gracias por jugar Dungeon and Python. ¡Hasta la próxima!")
            time.sleep(2)
            sys.exit()
        else:
            print(" Opción inválida, intenta de nuevo.")

# Ejecutar menú
if __name__ == "__main__":
    menu()
    
