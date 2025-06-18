
import os           
import pyfiglet
from colorama import Fore, Back, Style, init  # ■ COLORAMA PARA COLORES EN TERMINAL....por si se quiere usar colores para 'ayudas'

# ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
# El objeto de estas pruebas ■■■■■■■■■■■■■■■■■■■■■■■■■■■■
from Franky import Rango as Rango     # Clase para crear Rangos de Celdas. Version simplificada de F_r_a_n_k_y. solo para Memoria.
from Franky import F_r_a_n_k_y        # Clase para crear Tableros con Rangos de Celdas. Head / Body / Pie.

# ■■■■■■■■■■■■■■■■■■■■■■■■■■■■
# El Menu de todo Esto ■■■■■■■
# from classMenuDvd.classXindeX import XindeX     # Versión simplificada de Over_Main.
from classIndeX.classXindeX import Over_Main      # Versión de Lanzamiento de XindeX como Demonio y Background, Modo Like, Modo Sub-Menu.

# ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
# Cachar Datos Seguros por Teclado 
from Sdata import Sdata     # Clase de complemento de Over_Main para cachar datos (permite NULL, valores por defecto, validacion de tipos...) por teclado.


# ====================================================================================
# DEF: Desarrollo y memoria de la clase F_r_a_n_k_y 
# ====================================================================================
F_RANK_Y = F_r_a_n_k_y( dimension =  "4x6" , 
                        head_datapush = f"{Fore.YELLOW}Mensaje Head{Style.RESET_ALL}: Opcional: str, list, matriz" , 
                        pie_datapush =  f'{Fore.YELLOW}Mensaje Pie{Style.RESET_ALL}: Salir {Fore.GREEN}<<<{Style.RESET_ALL}  ■ Help-Exec {Fore.CYAN}?{Style.RESET_ALL}  ■ Repeat {Fore.CYAN}<{Style.RESET_ALL} ■ (Info)  {Fore.CYAN}??{Style.RESET_ALL}' , 
                        pad_x=5 )
# F_RANK_Y = F_r_a_n_k_y(dimension =  "10x10" , pie_datapush = "Mensaje Salida" , pad_x=5 )
# F_RANK_Y = F_r_a_n_k_y(dimension =  "10x10" , head_datapush = "Mensaje Entrada Algo Mas Largo"  , pad_x=5 )


# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
#                               XINDEX 
# 
# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
def main():
    # 1 ███████████████  INSTANCIO EL OBJETO XINDEX 
    # The_X_Men = XindeX()
    The_X_Men = Over_Main(tipo_index='a', b_mode_all=True, b_loop=True )

    # 2 ███████████████ CREO LOS MENUS Y SUS FUNCIONES ASOCIADAS ?????? aqui no se pueden poner colores!!!!!!!!!!!!
    The_X_Men.addX( titulo='MenuPpal',  
                    padre=None, 
                    ipadre=None ,  
                    lst_items=[ (f"F_RANK_Y" , info_TABLERO) , 
                                ('IMPRIMIR', info_IMPRIMIR) , 
                                ("GET", info_GETTING), 
                                ("PUSH" , info_push), 
                                ("DEL" , info_DEL), 
                                ("RANGOS" , info_RANGO) , 
                                ('MISCELANEA', None)
                                ])
    The_X_Men.addX( titulo='SUB_CREAR', 
                    padre='MenuPpal' , 
                    ipadre="F_RANK_Y"  , 
                    lst_items = [(f"{Fore.GREEN}CREAR FRANKY{Style.RESET_ALL}... Crea un Tablero ",crear_tablero), 
                                    (f"INICIALIZA Tablero {Fore.GREEN}(default)", iniciar_tablero),
                                    (f"Mode {Fore.GREEN}(Excel)", mode_excel)] 
                                    )  
    The_X_Men.addX( titulo='SUB_IMPR' , 
                    padre='MenuPpal' , 
                    ipadre="IMPRIMIR" , 
                    lst_items = [("IMPRIMIR Modo Max",print_max),
                                 (f"IMPRIMIR Modo Literal / {Fore.GREEN}Mosaico{Style.RESET_ALL}",print_literal) , 
                                 ("IMPRIMIR Modo Fixed",print_fixed), 
                                 (f'IMPRIMIR Modo {Fore.CYAN}Lista', print_personal),                #
                                 ('IMPRIMIR x Nombre Rango', print_rango), 
                                 (f'IMPRIMIR {Fore.YELLOW}ALL IN ONE{Style.RESET_ALL} (FROM-TO)', print_from_to)] )        # 
    The_X_Men.addX( titulo='SUB_GET'  , 
                    padre='MenuPpal' , 
                    ipadre="GET"      , 
                    lst_items = [(f"GETTING {Fore.GREEN}{Fore.CYAN}Fila",get_fila), 
                                 (f"{Fore.CYAN}GETTING Columna",get_columna), 
                                 (f"GETTING Valor By {Fore.GREEN}Fila-Columna{Style.RESET_ALL}", get_fila_columna), 
                                 (f"GETTING Valor By {Fore.GREEN}Celda{Style.RESET_ALL}(A:0)", get_celda), 
                                 ("GETTING Matriz Values", get_matriz_values)])
    The_X_Men.addX( titulo='SUB_PUSH' , 
                    padre='MenuPpal' , 
                    ipadre="PUSH"     , 
                    lst_items = [(f"PUSH {Fore.GREEN}MATRIZ",matriz_to_tablero), 
                                 (f"PUSH {Fore.GREEN}LISTA", push_lista) ,
                                 (f"PUSH OVER {Fore.GREEN}Fila",push_valor_over_fila), 
                                 (f"PUSH OVER {Fore.GREEN}Column",push_valor_over_columna), 
                                 (f'PUSH Valor {Fore.GREEN}By Celda (C:3)', push_celda), 
                                 (f'PUSH valor {Fore.GREEN}By fila / columna', push_fila_columna)] )
    The_X_Men.addX( titulo='SUB_DEL'  , 
                    padre='MenuPpal' , 
                    ipadre="DEL"      , 
                    lst_items = [(f"DEL {Fore.CYAN}Fila{Style.RESET_ALL} Over F_RANK_Y",del_fila), (f"Del {Fore.CYAN}Column{Style.RESET_ALL}",del_columna), (f"Del {Fore.CYAN}Celda{Style.RESET_ALL}", del_celda)] )    
    The_X_Men.addX( titulo='SUB_RANGOS', 
                    padre='MenuPpal', 
                    ipadre="RANGOS"   , 
                    lst_items = [(f"{Fore.GREEN}CREAR{Style.RESET_ALL} Rango",crear_rango), (f"{Fore.GREEN}BUSCAR{Style.RESET_ALL} Rango",buscar_rango), (f"{Fore.GREEN}ELIMINAR{Style.RESET_ALL} Rango",delete_rango) , (f'{Fore.GREEN}VER{Style.RESET_ALL} INFO Rangos Tablero', ver_info_rangos), (f'{Fore.GREEN}PULL TO{Style.RESET_ALL} RANGO', pull)] )  
    The_X_Men.addX( titulo='SUB_MISC'  , 
                    padre='MenuPpal', ipadre="MISCELANEA" , 
                    lst_items=[("Prueba Impresion Masiva" , impresion_masiva), 
                                (f'Get {Fore.GREEN} General Data {Style.RESET_ALL}', get_datos_generales), 
                                (f'Ejemplo Colorama', ejemplo_colorama), 
                                ('Cambia HEAD', cambia_cabecera) , 
                                ('Cambia PIE', cambia_pie) ,
                                ('Set Color Marco', set_color_marco) ,
                                ('Set Tipo de Marco', set_estilo_marco)                                 
                                ] )    

    # 3 ███████████████ LLAMO A MYSTYCA PARA VISUALIZAR EL MENU 
    retorno = The_X_Men.mystyca( titulo='MenuPpal', head_datapush  = f" XINDEX - {Fore.CYAN}OVER-FRANKY{Style.RESET_ALL}" , pad_x=5 )

    # 4 ███████████████ SALE DEL MENU ________________________________________________________________
    print(f"::: THE END en MAIN() ::: {retorno if retorno else 'no retorno'} ")    
    

# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  FUNCIONES REFERENCIADAS EN EL XINDEX  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
def info_TABLERO():
    print(""" 
        ■■■■■■■■  I N F O R M E   F R A N K Y   ■■■■■■■■

        F_RANK_Y CREA 3 TABLEROS(HEAD, BODY Y PIE) Y LES PONE UN MARCO DE CELDAS VIRTUALES DONDE SE PUEDE: 
            ■ IMPRIMIR, OBTENER Y DEVOLVER DATOS EN MÚLTIPLES FORMATOS EN EL SCREEN.

        Puedes: 
        ■ [Crear] Franky:   Crea un Tablero Franky con marco para imprimir datos. 
                            Es un Rango, que a su vez es un Conjunto Ordenado y con nombre de Objetos Celdas.
        ■ [Iniciar] (Borrar) un Tablero: con un valor de inicio para todas las celdas del tablero. 
        ■ [Imprimir] el Tablero en Multiples Formatos.
        ■ [getting] Obtiene datos , listas o matrices de valores o celdas o listas de celdas o matrices de celdas
        ■ [push], Pone datos en el tablero. Sobre filas, columnas, celdas y los datos pueden ser datos, listas , matrices.
        ■ CRUD de [Rangos internos].
        ■ [pull] lleva los valores del tablero hacia un Rango
        ■ [pull_all] lleva los valores del tablero hacia todos los Rangos que no sean b_ghost == True
        ■ [delete] filas, columnas, celdas.

    """)

# CREA UN F_RANK_Y Y BORRA EL ANTERIOR.
def crear_tablero(): 
    global F_RANK_Y
    print()
    dat = Sdata.get_data( key_dict='F', tipo=int , permite_nulo=False, msg_entrada='\nINTRUDUCE NUMERO DE FILAS (1/5)')
    dat = Sdata.get_data( dicc= dat, key_dict='C', tipo=int, permite_nulo=False, msg_entrada='INTRUDUCE NUMERO DE COLUMNAS (2/5)')
    dat = Sdata.get_data( dicc= dat, key_dict='P', tipo=int, permite_nulo=False, msg_entrada='INTRUDUCE EL PAD DERECHO (3/5)')

    dat = Sdata.get_data( dicc= dat, key_dict='E', tipo=str, permite_nulo = True, msg_entrada='INTRUDUCE MENSAJE DE CABECERA (4/5)')
    dat = Sdata.get_data( dicc= dat, key_dict='S', tipo=str, permite_nulo = True, msg_entrada='INTRUDUCE MENSAJE DEL PIE (5/5)')
    # _______________________
    # Pregunta de Seguridad
    continuar = Sdata.get_data( key_dict='if', tipo=bool, permite_nulo = True , msg_entrada=f'\nSeguro que Quieres Continuar?')    
    if continuar['if']==False: 
        print('Crear Anulado... Chaoooo')
        return

    F_RANK_Y = F_r_a_n_k_y(dimension =  f'{dat['F']}X{dat['C']}' , head_datapush = dat['E'] , pie_datapush = dat['S'] , pad_x = dat['P'] )
    print('\nCREAR F_RANK_Y ;)\n')

# PONE EL MISMO VALOR EN TODO EL F_RANK_Y.
def iniciar_tablero():
    global F_RANK_Y 
    val = Sdata.get_data( key_dict='val', tipo=str, permite_nulo = True , msg_entrada='\nValor Inicial (este Valor Se pondrá en toda la Tabla) ')    
    # Seguridad_____________
    continuar = Sdata.get_data( key_dict='if', tipo=str, permite_nulo = True , msg_entrada=f'\nSeguro que Quieres Continuar?')    
    if continuar['if']==False: 
        print('Iniciar Anulado... Chaoooo\n')
        return
    F_RANK_Y.iniciar(valor = val['val'])

def mode_excel():
    global F_RANK_Y
    print(f'\n{Fore.YELLOW} CAMBIO A MODO EXCEL{Style.RESET_ALL} (Pone el ancho de las columnas al maximo de cada columna) ')
    dat = Sdata.get_data( key_dict='if', tipo=bool, permite_nulo = True , msg_entrada=f'Intro Booleano para Modo Excel (True/False)')    
    if F_RANK_Y.set_excel(b_head_excel = dat['if'])  == True:
        print(f'Modo Excel {Fore.GREEN}Activado{Style.RESET_ALL} :)')
    else:
        print(f'Modo Excel {Fore.RED}Desactivado{Style.RESET_ALL} :( ')

# █████████████████████████████████████████████████████████████████████
# ███████████████████████████  IMPRIMIR  ██████████████████████████████
# █████████████████████████████████████████████████████████████████████
def info_IMPRIMIR():
    print(""" 
        ■■■■■■■■  I N F O R M E   I M P R I M I R    ■■■■■■■■

        ■■■■ Imprime el Rango con configuracion. Es la base de impresion sobre todo. 
            ■ [sp_between] (int): el espacio entre columnas        
                ■ ■ 0 ==> sin espacio entre las columnas(en cualquier ancho).
                ■ ■ n ==> con espacio n entre las columnas
            ■ [ancho_columna](int)  = ancho_columna de columna fixed. 
                ■ ■ 0 ==> modo literal y mosaico. sin ancho. se basa en las longitudes de las filas para calcular el marco.
                ■ ■ n ==> ancho fixed. Las columnas tienen todas ese ancho.
                ■ ■ None ==> calcula el ancho MAX de cada columna y ajusta la columna a este tamaño.
            ■ [lista](list) = lista de anchos para cada columna. 
                ■ ■ None ==> No se tiene en cuenta la columna y se trabaja con toda la tabla por su ancho_columna y su sp_between.
                ■ ■ lista(int) ==>  Las columnas son del tamaño fixed de la lista y el resto que esté fuera de la lista, se rigen por ancho y sp_between.
                                    Se pueden poner el mismo tamaño de lista que columnas o mas o menos ....iguala las listas

        Ejemplos:
        ■ imprimir( ) => ajusta al maximo de cada columna ( MAX-sin/sp )
        ■ imprimir( sp_between = 2 ) => maximo de cada columna ( MAX-con/sp )        
        ■ imprimir( ancho_columna = 0 , sp_between = 0 ) => ( LITERAL PURO ) ....XindeX
        ■ imprimir( ancho_columna = 0 , sp_between = 2 ) => (LITERAL) (sin espacio para las celdas pero con espacio entre las columnas.)(No muy usado)
        ■ imprimir( ancho_columna = 15 , sp_between = 5 ) => columnas al 15 todas. █ sp_between = 5: espacio entre columnas de 5 char
        ■ imprimir( lista = [0,1,5,4,3,2] , sp_between = 5 ) => cada columna a su ajuste personalizado y si falta de la lista al max █ 5 entre columnas
        ■ imprimir( ancho_columna = 15 , lista = [0,1,5,4,3,2] , sp_between = 3 ) => cada columna a la lista y si falta el resto al ancho_columna=15. █ deja 3 entre columnas.

        ■ baseline_format: ■ lista = None ■ sp_between=1 ■ ancho_columna=0      ■ (mosaico)
        {:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}  
        ■ baseline_format: ■ lista = None ■ sp_between=1 ■ ancho_columna=None   ■ (max)
        {:<11}{:<1}{:<4}{:<1}{:<5}{:<1}{:<4}{:<1}{:<6}{:<1}{:<0}{:<1}{:<0}{:<1}{:<17}{:<1}{:<0}{:<1}{:<0}{:<1}
        ■ baseline_format: ■ lista = None ■ sp_between=1 ■ ancho_columna=5      ■ (fix)
        {:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}
        
        ■ baseline-format: ■ lista= [7,7] ■ sp_between=1 ■ ancho_columna=0      ■ (mosaico)(list-mosaico)
        {:<7}{:<1}{:<7}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}{:<0}{:<1}
        ■ baseline-format: ■ lista= [7,7] ■ sp_between=1 ■ ancho_columna=None   ■ (max)(list-max)
        {:<7}{:<1}{:<7}{:<1}{:<5}{:<1}{:<4}{:<1}{:<6}{:<1}{:<0}{:<1}{:<0}{:<1}{:<17}{:<1}{:<0}{:<1}{:<0}{:<1}
        ■ baseline_format: ■ lista= [7,7] ■ sp_between=1 ■ ancho_columna=5      ■ (fix)(list-fix)
        {:<7}{:<1}{:<7}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1}{:<5}{:<1} 

        
    """)

# B1
def print_max():
    global F_RANK_Y  
    
    msg_titulo = pyfiglet.figlet_format(f"Max Columna", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
    print(f'{Fore.YELLOW}{msg_titulo}{Style.RESET_ALL}')
    
    dat = Sdata.get_data( key_dict='SP', tipo = int , permite_nulo = True , msg_entrada='Introduce El Espacio Enntre Las Columnas... si 0 => Impresion Literal')        

    # print(f'■ {Fore.YELLOW}MAXIMO-COLUMNAS{Style.RESET_ALL}  ,ESPACIO  ENTRE COLUMNAS  {Fore.YELLOW}sp_between = {dat['SP']}{Style.RESET_ALL}')    
    
    if dat['SP'] == 0:
        F_RANK_Y.imprimir()
    else:
        F_RANK_Y.imprimir(sp_between = dat['SP'])    

# B2
def print_literal():
    global F_RANK_Y          
    # print(f'\n■ IMPRIMIR {Fore.YELLOW}LITERAL / MOSAICO ')    
    
    msg_titulo = pyfiglet.figlet_format(f"Mosaico / Literal", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
    print(f'{Fore.YELLOW}{msg_titulo}{Style.RESET_ALL}')

    dat = Sdata.get_data( key_dict='SP', tipo = int , permite_nulo = True , msg_entrada='INTRODUCE EL ESPACIO ENNTRE LAS COLUMNAS') 
    
    print(f'ANCHO COLUMNAA = 0  ■  ESPACIO ENTRE COLUMNAS = {dat['SP']}')
    
    if dat['SP'] == 0:
        print('IMPRIMIR LITERAL')
        F_RANK_Y.imprimir( ancho_columna = 0 )
    else:
        print('IPRIMIR MOSAICO')    
        F_RANK_Y.imprimir( sp_between = dat['SP'] , ancho_columna = 0 )

# B3
def print_fixed():
    global F_RANK_Y
    
    msg_titulo = pyfiglet.figlet_format(f"Fixed", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
    print(f'{Fore.YELLOW}{msg_titulo}{Style.RESET_ALL}', end=' ')

    print(f'■ si Espacio == Null, Imprime sin Espacio s/sp')    
    dat = Sdata.get_data( key_dict='A', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE El Ancho de las Columnas (0 byDef)')
    dat = Sdata.get_data( dicc= dat, key_dict='B', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE el Espacio entre columnas(sp_between)(0 byDef) ')

    F_RANK_Y.imprimir( ancho_columna = dat['A'] , sp_between = dat['B'] )

# B4
def print_personal():
    global F_RANK_Y  
    
    msg_titulo = pyfiglet.figlet_format(f"Lista", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
    print(f'{Fore.YELLOW}{msg_titulo}{Style.RESET_ALL}')

    # LLEVA A LIST_MOSAICO O A LIST_FIXED(CON Y SI ESPACIO BETWEEN)        
    print()
    dat = Sdata.get_data( key_dict='L', tipo=list , msg_entrada='Introduce Lista Separando Por Comas (1,2,3,...)', permite_nulo=False)
    
    Sdata.set_valor_bydef(int,None)
    dat = Sdata.get_data( dicc= dat, key_dict='A', tipo=int, permite_nulo = True , msg_entrada=f'Introduce El {Fore.CYAN}Ancho{Style.RESET_ALL} Fijo De Las Columnas Del Resto(0 byDef)')
    Sdata.reset_valores_bydef()    
    dat = Sdata.get_data( dicc= dat, key_dict='S', tipo=int, permite_nulo = True , msg_entrada=f'Introduce El {Fore.CYAN}Espacio {Style.RESET_ALL}Enntre Las Columnas(0 byDef)')

    print(f'■ {Fore.BLUE}lista{Style.RESET_ALL} = {dat['L']}  ■  {Fore.BLUE}sp_between{Style.RESET_ALL} = {dat['S']}  ■  {Fore.BLUE}ancho_columna{Style.RESET_ALL} = {dat['A']} ')

    F_RANK_Y.imprimir( lista = dat['L'] , sp_between = dat['S'], ancho_columna = dat['A'] )

# B5
def print_rango():
    global F_RANK_Y  
    msg_titulo = pyfiglet.figlet_format(f"Imprime Rango", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
    print(f'{Fore.YELLOW}{msg_titulo}{Style.RESET_ALL}')

    dat = Sdata.get_data( key_dict='R', tipo=str, permite_nulo = False , msg_entrada='Introduce el Nombre del Rango a IMPRIMIR')    

    print(f'{Fore.YELLOW}IMPRIMIR RANGO{Style.RESET_ALL} {dat['R']} ■ {Fore.YELLOW}MAX-COLUMNA{Style.RESET_ALL} ■ {Fore.YELLOW}ESPACIO ENTRE-COLUMNAS{Style.RESET_ALL} = 2 ■ {Fore.YELLOW}LISTA{Style.RESET_ALL} = None')

    rango = F_RANK_Y.buscar_rango(nombre_rango = dat['R'])
    if not rango:
        print(f'Rango {dat['R']} NOT FOUND :(  ')
        return
    rango.imprimir(sp_between = 2)  # maximo de la columna con espacio entre columnas

# B7
def print_from_to():
    from colorama import Fore      # Colores
    global F_RANK_Y  
    msg_titulo = pyfiglet.figlet_format(f"FROM FILA TO FILA", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
    print(f'{Fore.YELLOW}{msg_titulo}{Style.RESET_ALL}')
    # print('\nIMPRIME FROM FILA TO FILA')    

    dat = Sdata.get_data( key_dict='F', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE FILA FROM ')
    Sdata.set_valor_bydef(int,None)
    dat = Sdata.get_data( dicc= dat, key_dict='T', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE FILA TO ')
    Sdata.set_valor_bydef(list,None)
    dat = Sdata.get_data( dicc= dat, key_dict='L', tipo=list , msg_entrada='INTRODUCE LISTA DE ANCHOS DE COLUMNA FIXED SEPARANDO POR COMAS (1,2,3,...)', permite_nulo=True)
    dat = Sdata.get_data( dicc= dat, key_dict='A', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ANCHO FIJO DE LAS COLUMNAS DEL RESTO(None byDef)')
    Sdata.reset_valores_bydef()
    dat = Sdata.get_data( dicc= dat, key_dict='S', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ESPACIO ENTRE LAS COLUMNAS ')

    # F_RANK_Y.head.push(data_push='En un Lugar de la Mancha', celda_inicio='B:0' , b_lineal=False)    
    F_RANK_Y.set_head(data_push=[['New Head ']])
    F_RANK_Y.set_pie(data_push=[['New Pie Mensaje Salida'], ['Ahora con PUSH Matrices']])
    F_RANK_Y.pie.push(data_push=' Tb Puedo añadir al PIE/HEAD ya Creado', celda_inicio='E:1')

    F_RANK_Y.imprimir(  lista = dat['L'] , 
                        sp_between = dat['S'], 
                        ancho_columna = dat['A'] , 
                        fila_from=dat['F'], fila_to=dat['T'] )

# ███████████████████████████████████████████████████████████████████████████████████
# ██████████████████████████████████  GETTING  ██████████████████████████████████████
# ███████████████████████████████████████████████████████████████████████████████████

def info_GETTING():
    msg_titulo = pyfiglet.figlet_format(f"INFORME  GETTING", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
    print(f'{Fore.YELLOW}{msg_titulo}{Style.RESET_ALL}')
    print(f""" ■■■ OBTENEMOS DATOS DEL TABLERO F_RANK_Y.

        ■ valor_celda = F_RANK_Y.getting( celda = cel_v['celda'] , b_valor=True )  => Devuelve el valor de la celda. el Valor va Tipado.
        ■ celda = F_RANK_Y.getting( celda = cel_v['celda'] , b_valor=False ) => Devuelve el Objeto Celda.
        
        ■ celda = F_RANK_Y.getting( fila=fc['f'], columna=fc['c'], b_valor=False )     => Devuelve el Objeto Celda.
        ■ valor_celda = F_RANK_Y.getting( fila=fc['f'], columna=fc['c'], b_valor=True )      => Devuleve el valor de la celda definida por fila y columna.

        ■ matriz_filas = F_RANK_Y.getting( fila=dh['fd'], fila_to=dh['fh'], b_valor=True )    => Devuelve una matriz de filas de valores desde 'fila' hasta 'fila_to'
        ■ matriz_filas = F_RANK_Y.getting( fila=dh['fd'], fila_to=dh['fh'], b_valor=False )   => Devuelve una matriz de filas de celdas desde 'fila' hasta 'fila_to' 

        ■ matriz_columnas = F_RANK_Y.getting( columna=col['f'], columna_to=col['t'], b_valor=True ) => Devuelve una matriz de columnas de valores desde 'columna' hasta 'columna_to'
        ■ matriz_columnass = F_RANK_Y.getting( columna=col['f'], columna_to=col['t'], b_valor=False ) => Devuelve una matriz de columnas de celdas desde 'columna' hasta 'columna_to'

        ■ get_values() => Devuelve la matriz de valores de tablero.(list de list)
        ■ get_lst_rangos()  => Devuelve la lista de los rangos usados en tablero (todos los de fila y columna como minimo.)
    """)
# RETORNA UN VALOR DEL F_RANK_Y CUANDO INTRODUCES UNA Cimprime_a_caponELDA (A:0, C:3)
def get_celda():
    cel_v = Sdata.get_data( key_dict='celda', tipo=str, permite_nulo = True , msg_entrada='Introduce Nombre-Celda( B:2 pej.) ')
    cel_v = Sdata.get_data( dicc=cel_v , key_dict='elige', tipo='BETWEEN', permite_nulo = False , 
                            msg_entrada='Elige Entre: VALOR = 1 , CELDA = 2', valores_between=[1 , 2])

    if cel_v['elige'] == 1:
        getting = F_RANK_Y.getting( celda = cel_v['celda'] , b_valor=True )
    elif cel_v['elige'] == 2:
        getting = F_RANK_Y.getting( celda = cel_v['celda'] , b_valor=False )
    else:
        return None

    print(getting) if getting else f'GET CELDA :('

# OBTIENE UN VALOR DEL F_RANK_Y x FILA Y COLUMNA
def get_fila_columna(): 
    global F_RANK_Y
    fc = Sdata.get_data( key_dict='f', tipo=int ,  permite_nulo=False, msg_entrada='INTRODUCE FILA ')    
    fc = Sdata.get_data( dicc = fc, key_dict='c', tipo=int ,  permite_nulo=False, msg_entrada='INTRODUCE COLUMNA ')    
    getting = F_RANK_Y.getting( fila=fc['f'], columna=fc['c'], b_valor=False )
    print(getting) if getting else f'GETTING :('

# OBTIENE UNA FILA
def get_fila():
    global F_RANK_Y
    print('OBTIENE UNA LISTA DE DICCIONARIO DE UNA FILA ENTERA')
    dh = Sdata.get_data( key_dict='fd', tipo=int ,  permite_nulo=False, msg_entrada ='(Get Fila) INTRODUCE FILA DESDE ')    
    dh = Sdata.get_data( dicc=dh , key_dict='fh', tipo=int ,  permite_nulo=False, msg_entrada='(Get Fila) INTRODUCE FILA HASTA ')    

    getting = F_RANK_Y.getting( fila=dh['fd'], fila_to=dh['fh'], b_valor=True )
    print(getting) if getting else f'GETTING :('

# OBTIENE UNA COLUMNA
def get_columna():
    global F_RANK_Y
    col = Sdata.get_data( key_dict='f', tipo=int, msg_entrada='(GET COLUMNA )INTRODUCE COLUMNA DESDE')    
    col = Sdata.get_data( dicc= col, key_dict='t', tipo=int, msg_entrada='(GET COLUMNA )INTRODUCE COLUMNA HASTA')    

    # lst_columnas = F_RANK_Y.get_columnas(columna_from=col['f'], columna_to=col['t'], b_valor=True)
    getting = F_RANK_Y.getting( columna=col['f'], columna_to=col['t'], b_valor=True )
    print (getting) if getting else f'GET COLUMNAS :('

def get_matriz_values():
    global F_RANK_Y
    lst_values = F_RANK_Y.get_values()
    print(lst_values)


# ███████████████████████████████████████████████████████████████████████████████████
# █████████████████████████████████████  DEL ████████████████████████████████████████
# ███████████████████████████████████████████████████████████████████████████████████
def info_DEL():
    print(""" 
        ■■■■■■■■  I N F O R M E   D E L E T E   ■■■■■■■■

        ■■■■ ELIMINA LOS DATOS DEL F_RANK_Y PONIENDO EL VALOR_INICIAL DE F_RANK_Y.
        SE PUEDEN ELIMINAR:
            ■ Valores en Objeto Celda
            ■ Valores en Columna
            ■ Valores en Fila
            ■ Valores en Rango, no borra el rango. Para borrar el rango está self.delete_rango()

        AL FINAL HAY QUE HACER UN PULL_ALL PARA QUE SE ACTUALIZEN TODOS LOS RANGOS DEL TABLERO(Se lo dejo al usuario ;)
        
        ■■■■ DICCIONARIO DE ENTRADA:
        fila = kwargs.get('fila', None)           ■■ BORRA una FILA, ... En combinación con COLUMNA, BORRA una CELDA.
        columna = kwargs.get('columna', None)     ■■ BORRA  EL VALOR de una COLUMNA, En combinación con FILA, BORRA una CELDA.
        celda = kwargs.get('celda', None)         ■■ BORRA  EL VALOR de UNA CELDA.
        rango = kwargs.get('rango', None)         ■■ BORRA LOS DATOS DE UN RANGO
        del_rango = kwargs.get('b_rango', False)  ■■ Sólo para rango y es una opicion que si se pone a True elimina el rango de self.lst_rangos
        
        ■■■■ EJEMPLOS:
        >>> F_RANK_Y.delete(fila=dat['F'], columna=dat['C'])    ■■ BORRA EL VALOR UNA CELDA X FILA/COLUMNA. (x valor_inicial) 
        >>> F_RANK_Y.delete(fila=dat['F'])              ■■ BORRA EL VALOR de TODA UNA FILA. (x valor_inicial) 
        >>> F_RANK_Y.delete(columna = celda.columna)    ■■ BORRA EL VALOR de TODA LA COLUMNA. (x valor_inicial) 
        >>> F_RANK_Y.iniciar(valor = val['val'])        ■■ BORRA  EL VALOR de TODOS LOS DATOS DEL TABLERO FRANKY. (x valor_inicial) 
        
    """)
# PONE EL VALOR DE F_RANK_Y.valor_inicial EN TODO EL F_RANK_Y.
def del_celda():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='F', tipo=int, msg_entrada='INTRODUCE FILA A BORRAR')    
    dat = Sdata.get_data( dicc = dat, key_dict='C', tipo=str, msg_entrada='INTRODUCE COLUMNA A BORRAR [0, "a", "A"] ')
    
    # OBTENEMOS LA CELDA DEL F_RANK_Y
    celda = F_RANK_Y.getting(fila=dat['F'], columna=dat['C'])    # b_valor = False byDef
    if not celda: return

    # LE PONEMOS EL VALOR INICIAL EN SU LUGAR
    
    F_RANK_Y.delete(fila=dat['F'], columna=dat['C'])
    # F_RANK_Y.push(data_push=F_RANK_Y.get_valor_inicial(), celda_inicio=celda.nombre_celda)

# ELIMINA LOS VALORES DE TODA UNA FILA Y DEJA EL VALOR INICIAL
def del_fila():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='F', tipo=int, msg_entrada='INTRODUCE FILA TO DEL')        
    
    # ■■ OBTENGO LA FILA A BORRAR. AQUÍ SE PODRÍAN ELIMINAR VARIAS FILAS A LA VEZ.
    matriz = F_RANK_Y.getting(fila=dat['F'], fila_to=dat['F'] , b_valor = False )
    if not matriz: return    

    # UN AVISO AL ELIMINAR, ES CORTESÍA
    dat = Sdata.get_data( dicc = dat, key_dict='IF', tipo=bool, msg_entrada=f'\nSeguro que Quieres Continuar?')        
    if dat['IF']==False: 
        print('Crear Anulado... Chaoooo') 
        return 
    # ■■ OPERO. TB PUEDO HACER UN PUSH DEL VALOR INICIAL SOBRE LA FILA CON b_repetir = TRUE 
    F_RANK_Y.delete(fila=dat['F'])
    # for fila in matriz:
    #     for celda in fila:
    #         celda.valor = F_RANK_Y.get_valor_inicial()

# ELIMINA LOS VALORES DE TODA UNA COLUMNA Y DEJA EL VALOR INICIAL
# USO OTRO MÉTODO(PUSH) DISTINTO QUE EN DEL_FILA (OPERO)
def del_columna():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='C', tipo=str, msg_entrada='INTRODUCE LA COLUMNA A BORRAR [0, "a", "A"] ')    
    celda = F_RANK_Y.get_celda(fila=0, columna=dat['C'])
    if not celda: 
        return
    # UN AVISO AL ELIMINAR, ES CORTESÍA
    dat = Sdata.get_data( dicc = dat, key_dict='IF', tipo=bool, msg_entrada=f'\nSeguro que Quieres Continuar?')        
    if dat['IF']==False: 
        print('Crear Anulado... Chaoooo') 
        return 

    F_RANK_Y.delete(columna = celda.columna)
    # F_RANK_Y.push(data_push=F_RANK_Y.get_valor_inicial(), celda_inicio=f'{celda.letra}:0', b_lineal=False, repetir=True, eje='Y')



# █████████████████████████████████████████████████████████████████████████████
# ██████████████████████████████████  RANGO  ██████████████████████████████████
# █████████████████████████████████████████████████████████████████████████████
def info_RANGO():
    print(""" 
        ■■■■■■■■  I N F O R M E   R A N G O   ■■■■■■■■
    GESTIONA LA LISTA lst_rangos del Objeto F_RANK_Y.

    • [crear_rango] Dentro del Objeto F_RANK_Y se pueden creaar Objetos Rango() .... self.lst_rangos(list)
                  Se necesita un nombre(str) y una dimension(str) que puede ser: celda_fin  ó  filasXcolumnas
                  [valor_entrada] Se va a introducir siempre 'plano' si es un iterable y su valor si no es iterable. puede ser una matriz.
    
    • [buscar_rango] = Da informacion sobre el objeto rango. Si No se introduce el Nombre del rango, Da información sobre el Tablero.
    
    • [delet e_rango] = Elimina un Objeto Rango de self.lst_rangos. Devuelve el objeto Rango.
    
    • [ver_info_rangos] = Da información de los rangos de F_RANK_Y. puedes filtrar X  like_name y X  flag   para el listado.
    
    • [pull] = Lleva los datos desde F_RANK_Y hasta el rango pasado como argumento.
    
    • [pull_All] = Lleva los datos desde F_RANK_Y hasta todos los rangos. Admite FILTRO LIKE para nombre.

    """)

#  CREACION DE UN RANGO DENTRO DE F_RANK_Y
def crear_rango():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='R', tipo=str, msg_entrada='NOMBRE DEL RANGO')    
    dat = Sdata.get_data( dicc= dat, key_dict='C', tipo=str, msg_entrada='CELDA DE INICIO ( A:0 ) ')    
    dat = Sdata.get_data( dicc= dat, key_dict='D', tipo=str, msg_entrada='DIMENSION ( 3x4 ) ó  CELDA-FIN ( M:8 )')  

    # rango = Rango(nombre_rango = dat['nm'], celda_inicio = dat['cld'], dimension = dat['dim'] , valor_inicial = '-') 

    # print('RANGO CREADO :)') if rango else f'REVISA LOS DATOS DE ENTRADA, EL RANGO NO HA SIDO CREADO :('

    rango = F_RANK_Y.crear_rango(nombre=dat['R'], celda_inicio=dat['C'], dimension=dat['D'])
    print('RANGO CREADO :)') if rango else f'REVISA LOS DATOS DE ENTRADA, EL RANGO NO HA SIDO CREADO :('

# BUSCAR UN RANGO POR NOMBRE
def buscar_rango():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='n', tipo=str, msg_entrada='NOMBRE DEL RANGO A BUSCAR', permite_nulo=True)    
    if dat['n'] == '':
        print(F_RANK_Y)
    else:
        rango = F_RANK_Y.buscar_rango(nombre_rango=dat['n'])
        print (rango) if rango else f'BUSCAR RANGO :('

def delete_rango():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='R', tipo=str, msg_entrada='NOMBRE DEL RANGO A ELIMINAR')    
    # rango = F_RANK_Y.delete_rango(rango = dat['R'])
    retorno = F_RANK_Y.delete(rango=dat['R'], b_rango=True)
    print(retorno) if retorno else f'BORRAR RANGO :('

def ver_info_rangos():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='N', tipo=str, msg_entrada='Nombre Del Rango A Buscar', permite_nulo=True)    
    dat = Sdata.get_data( dicc = dat, key_dict='L', tipo=str, msg_entrada='LIKE NAME', permite_nulo=True)    
    dat = Sdata.get_data( dicc = dat, key_dict='F', tipo=str, msg_entrada='FLAG', permite_nulo=True)    
    F_RANK_Y.ver_rangos(nombre_rango = dat['N'] , like_name = dat['L'] , flag = dat['F'])
       
def pull():    
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='R', tipo=str, msg_entrada='Nombre Del Rango A Buscar( NULL = ALL )', permite_nulo=True)    

    if dat['R'] == '':       # BUSCA TODOS LOS RANGOS
        F_RANK_Y.pull_all()
    else:
        F_RANK_Y.pull(rango = dat['R'])



# ██████████████████████████████████████████████████████████████████████████████        
# ██████████████████████████████████  PUSH  ████████████████████████████████████
# ██████████████████████████████████████████████████████████████████████████████        
def info_push():
    print(""" 
        ■■■■■■■■  I N F O R M E   P U S H  ■■■■■■■■


        
        CREA UN RANGO CON data_push EN CELDA_INICIO, LO FORMATEA SEGUN  b_lineal, eje y repetir. 
        
        [data_push](any, matriz): LOS DATOS PUEDEN SER TIPOS PYTHON, ITERADORES(LIST, TUPLE, SET), MATRICES.
        [celda_inicio](Objeto Celda) Celda de inicio del Rango donde se va a introducir data_push. 
                                     Entra como objeto para tener acceso a filas y columnas para formar las dimensiones para el Rango.
        ■■  'eje' = 'X' o 'Y'  ■ solo en caso de que data_push sea list.
        ■■  'b_repetir': True, False ■ solo en caso de que data_push sea str 
        ■■  b_lineal: True, si se hace el cruce lineal (como vengan las celdas en linea)(self.__push_plana)
                    False, Si el cruce Celda a Celda coincidente(self.cross())
                                        
                    En caso de que data_push sea un str, se puede introducir:
                    'H' para b_repetir data_push horizontalmente celda_inicio hasta fin linea
                    'V', para b_repetir data_push verticalmente  desde celda_inicio hasta fin columna.

        • LOS ARGUMENTOS ( excepto data_push ) VIENEN VALIDADOS DE self.push().
        • CREO UN OBJETO ■ Rango  CON ■ data_push CON ■ celda_inicio  COMO PRIMERA CELDA DEL RANGO.
        • EN EL RANGO SIEMPRE SE METEN LOS DATOS DE FORMA PLANA.
        ENTONCES LO QUE HAGO ES JUGAR CON LAS ■ DIMENSIONES  PARA CONTROLAR COMO ENTRAN LOS DATOS EN EL RANGO. 
        • PARA MATRICES, A VECES, HAY QUE HACER RELLENOS, QUE SE HACEN CON self.valor_inicial
        • HAY 10 TIPOS DE OBJETOS RANGOS DISTINTOS QUE SE PUEDEN FORMAR:
        ████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████
        █ 1- MATRIZ_LINEAL  █ 2- MATRIZ_CUADRADA     █ 3- RANGO-RANGO             █ 4- LISTA_VERTICAL      █ 5-  LISTA_HORIZONTAL                  █
        █ 6- STR_CELDA      █ 7- STR_REPETIDO_FILA   █ 8- STR_REPETIDO_COLUMNA    █ 9- STR_TO_LISTAWORDS   █ 10- X_TO_CELDA (int, float, bool,...) █
        ████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████
         
        ■■■ F_RANK_Y.push( data_push = '◙◙◙' )  ▓  celda_inicio = 'A:0' ▓ b_lineal = False ▓ repetir = False ▓ eje = 'X'
            SI MATRIZ ◙◙◙   Mete la matriz en 'A:0' de forma matricial. ni ■ eje ni ■ repetir tienen efecto.
            SI LIST   ◙◙◙   Mete la lista de forma Horizontal. 
            SI STR    ◙◙◙   Intro 'Loren Ipsum' desde A:0  ocupando una celda.
            SI OTRO   ◙◙◙   Intro X desde A:0 ocupando una celda.
        
        ■■■ F_RANK_Y.push( data_push = '◙◙◙' , celda_inicio = 'C:3')   ▓ b_lineal = False  ▓ repetir = False ▓ eje = 'X'
            SI MATRIZ ◙◙◙   Mete la matriz en 'C:3' de forma matricial. ni ■ eje ni ■ repetir tienen efecto.
            SI LIST   ◙◙◙   Mete la lista de forma Horizontal.
            SI STR    ◙◙◙   Intro 'Loren Ipsum' desde A:0  ocupando una celda.
            SI OTRO   ◙◙◙   Intro X desde A:0 ocupando una celda.
        
        ■■■ F_RANK_Y.push( data_push = '◙◙◙', celda_inicio = 'C:3' , b_lineal = False )    ▓ repetir = False ▓ eje = 'X'
            SI MATRIZ ◙◙◙   Mete la matriz en C:3 de Forma MATRICIAL (b_lineal = False ). ni ■ eje ni ■ repetir tienen efecto.
            SI LIST   ◙◙◙   Mete la list(items separados por comas) en C:3 , b_lineal no le afecta(una lista siempre es plana), si eje = None, en list pasa a 'X' (horizontal) byDef 
            SI STR    ◙◙◙   Mete el str en C:3. 
                            Si b_lineal = False (byDef) introduce la cadena en la celda. 
            SI OTRO   ◙◙◙   Mete X en C:3.
        
        ■■■ F_RANK_Y.push( data_push = '◙◙◙', celda_inicio = 'C:3' , b_lineal = True)      ▓ repetir = False ▓ eje = 'X'
            SI MATRIZ ◙◙◙   Mete la matriz en C:3 de Forma LINEAL (b_lineal = True ). ni ■ eje ni ■ repetir tienen efecto.
            SI LIST   ◙◙◙   Mete la list(items separados por comas) en C:3 , b_lineal no le afecta(una lista siempre es plana), 
                            Si eje = None es 'X' (horizontal) byDef 
            SI STR    ◙◙◙   Si b_lineal = True introduce la cadena separando las palabras como una lista a partir de la celda en el eje X. DIMESION 1 X n
            SI OTRO   ◙◙◙   Mete X en C:3. [eje] no le afecta. [repetir] no le afecta. [b_lineal] no le afecta. DIMESION 1 X 1
        
        ■■■ F_RANK_Y.push( data_push = '◙◙◙', celda_inicio = 'C:3', b_lineal = True ,  eje = 'Y' , repetir = True  ) 
            SI MATRIZ ◙◙◙   Mete la matriz en C:3 de forma LINEAL pero manteniendo la Matriz. ni ■ eje ni ■ repetir tienen efecto.
                            Coge los items de entrada en plano y los mete en la matriz con la dimension según las filas y columnas de data_push.(no ideal)
                            ni [eje] ni [repetir] le afectan. DIMESION n X m
            SI LIST   ◙◙◙   Mete la List en C:3. [eje] = 'Y' mete la lista VERTICAL. [repetir] no le afecta. DIMESION n x 1
            SI STR    ◙◙◙   Mete el str en C:3. [eje] = 'Y' no le afecta. [repetir] hace que repita el string  desde C:3 hasta el final de la fila.
            SI OTRO   ◙◙◙   Mete X en C:3. [eje] 'Y' no le afecta. [repetir] no le afecta. [b_lineal] no le afecta. DIMESION 1X1
        
        ■■■ F_RANK_Y.push(data_push = '◙◙◙', celda_inicio = 'C:3', b_lineal = False, eje = 'X' , repetir = True )  
            SI MATRIZ ◙◙◙ Mete la matriz de forma MATRICIAL. ni ■ eje ni ■ repetir tienen efecto.   DIMESION n X m
            SI LIST   ◙◙◙ Mete la lista de forma lineal sobre el eje X (HORIZONTL). ■ b_lineal no tiene efecto pq una LISTA siempre es LINEAL. DIMESION 1 X n
            SI STR    ◙◙◙ Mete el string en la celda de inicio. DIMESION 1X1 
            SI OTRO   ◙◙◙ Mete el datoX(int, float, bool) en la celda de inicio. DIMESION 1X1
        
        ■■■ F_RANK_Y.push(data_push = '◙◙◙', celda_inicio = 'C:3', b_lineal = False, eje = 'X'   )  ▓ repetir = False
            SI MATRIZ ◙◙◙ Mete la matriz de forma MATRICIAL. ni ■ eje ni ■ repetir tienen efecto. DIMESION n X m
            SI LIST   ◙◙◙ Mete la lista de forma lineal sobre el eje X (HORIZONTL)  DIMESION 1Xn
            SI STR    ◙◙◙ Mete el string en la celda de inicio.                  DIMESION 1X1
            SI OTRO   ◙◙◙ Mete el datoX(int, float, bool) en la celda de inicio. DIMESION 1X1
        
        ■■■ F_RANK_Y.push(data_push = '◙◙◙', celda_inicio = 'C:3', b_lineal = False, eje = 'Y'   )  ▓ repetir = False
            SI MATRIZ ◙◙◙ Mete la matriz de forma LINEAL (le da igual la estructura de datos, los va a aplanar y meter uno x uno en la matriz.)
            SI LIST   ◙◙◙ Mete la lista de forma lineal sobre el eje Y (VERTICAL)
            SI STR    ◙◙◙ Mete el string en la celda de inicio. ni ■ eje ni ■ repetir tienen efecto.
            SI OTRO   ◙◙◙ Mete el datoX(int, float, bool) en la celda de inicio. ni ■ eje ni ■ repetir tienen efecto.
    
    """)

# PUSH MATRIZ
def matriz_to_tablero():
    global F_RANK_Y
    matriz = [
        [False, None, 'Kun'],
        [f'{Fore.MAGENTA}4', 5.5,6, f'{Fore.CYAN}Ey{Style.RESET_ALL} You'],
        [f'{Fore.BLUE}True', 1, 'Vygostsky']
    ]
    # {Fore.RED}{Back.GREEN}
    # {Style.RESET_ALL}
    print(f'{Fore.CYAN}MATRIZ{Style.RESET_ALL} A PUSHAR: {Fore.YELLOW}{matriz}{Style.RESET_ALL}')
    print(f'Hidalgo Caballero in ► {Fore.BLUE}H:2{Style.RESET_ALL} Loren Ipsum ► {Fore.CYAN}A:0')
    dat = Sdata.get_data( key_dict='C', tipo=str, permite_nulo=True, msg_entrada='INTRODUCE CELDA ( pejem: M:8 ) Xa Posicionar la MATRIZ')

    F_RANK_Y.push(data_push = f'{Fore.GREEN}Loren{Style.RESET_ALL} Ipsum que estas en los cielos', celda_inicio = 'A:0' , b_lineal = False)
    F_RANK_Y.push(data_push = f'Hidalgo {Fore.CYAN}Caballero', celda_inicio ='H:2' , b_lineal = False)
    F_RANK_Y.push(data_push = f'{Fore.MAGENTA}Globus{Fore.CYAN} Palidus', celda_inicio ='H:4' , b_lineal = False)
    retorno = F_RANK_Y.push(data_push = matriz , celda_inicio = dat['C'] )
    # F_RANK_Y.push(data_push = f'Amigdala', celda_inicio ='I:4')

    # if retorno:    
    #     print('\nMATRIZ TO F_RANK_Y')
    F_RANK_Y.imprimir(sp_between = 0 , ancho_columna = 0)

# ESTABLECE UN VALOR EN UNA CELDA PIDIENDO FILA Y COLUMNA
def push_fila_columna():      
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='F', tipo=int, permite_nulo=False, msg_entrada='INTRODUCE FILA TO PUSH')
    dat = Sdata.get_data( dicc=dat, key_dict='C' , tipo=int, permite_nulo=False, msg_entrada='INTRODUCE COLUMNA TO PUSH')
    dat = Sdata.get_data( dicc=dat, key_dict='V', tipo=str, permite_nulo=False, msg_entrada='INTRODUCE VALOR')
    
    celda_inicio = F_RANK_Y.getting(fila = dat['F'], columna = dat['C'])

    if celda_inicio:
        F_RANK_Y.push(data_push = dat['V'], celda_inicio = celda_inicio.nombre_celda , b_lineal=False )

# ESTABLECE UN VALOR EN UNA CELDA (A:0)
def push_celda():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='C', tipo=str, permite_nulo=True, msg_entrada='INTRODUCE CELDA TO PUSH')
    dat = Sdata.get_data( dicc=dat,  key_dict='V', tipo=str, permite_nulo=True, msg_entrada='INTRODUCE VALOR')
    dat = Sdata.get_data( dicc=dat , key_dict='CL', tipo='between' , msg_entrada='Elige Entre: (L)ista ó (C)adena', permite_nulo=False, valores_between=['L','C'])    
    
    b_lineal = False
    if dat['CL'] == 'L':
        b_lineal = True
    elif dat['CL'] == 'C':
        b_lineal = False

    F_RANK_Y.push(data_push = dat['V'], celda_inicio = dat['C'] , b_lineal = b_lineal)

# ESTABLECE UN VALOR EN UNA FILA
def push_valor_over_fila():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='F', tipo=int, permite_nulo=False , msg_entrada='INTRODUCE FILA TO PUSH')            
    dat = Sdata.get_data( dicc=dat,  key_dict='V', tipo=str, permite_nulo=True, msg_entrada=f'INTRODUCE VALOR')    
    
    # celda_inicio = f'{F_RANK_Y.celda_inicio.letra}:{dat['F']}'
    celda_inicio = F_RANK_Y.getting(celda=f'{F_RANK_Y.celda_inicio.letra}:{dat['F']}')    

    if celda_inicio:
        F_RANK_Y.push(data_push = dat['V'], celda_inicio = celda_inicio.nombre_celda, b_lineal=False, eje='X' , repetir = True )
    
# ESTABLECE UNA COLUMNA
def push_valor_over_columna():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='C', tipo=int, permite_nulo=False, msg_entrada='INTRODUCE COLUMNA TO PUSH')    
    dat = Sdata.get_data( dicc=dat, key_dict='V', tipo=str, permite_nulo=False, msg_entrada=f'INTRODUCE VALOR')    
            
    celda_inicio = F_RANK_Y.getting(columna=dat['C'], fila=0)

    if celda_inicio:
        F_RANK_Y.push(data_push = dat['V'], celda_inicio = celda_inicio.nombre_celda, b_lineal=False, eje='Y' , repetir = True  )

def push_lista():
    global F_RANK_Y
    b_lineal = None
    dat = Sdata.get_data( key_dict='L', tipo=list , msg_entrada='INTRODUCE LISTA SEPARANDO POR COMAS (1,2,3,...)', permite_nulo=False)
    dat = Sdata.get_data( dicc=dat , key_dict='i', tipo=str , msg_entrada='INTRODUCE CELDA DE INICIO', permite_nulo=False)
    dat = Sdata.get_data( dicc=dat , key_dict='VH', tipo='between' , msg_entrada=['(Y)VERTICAL', '(X)HORIZONTAL'], permite_nulo=False, valores_between=['X','Y'])    
    
    # if dat['VH'] == 'V':
    #     b_lineal = True
    # else:
    #     b_lineal = False
    F_RANK_Y.push(data_push=dat['L'], celda_inicio=dat['i'] , b_lineal=True, eje = dat['VH'])

def get_datos_generales():
    global F_RANK_Y
    ultima_fila_usada = F_RANK_Y.last_fila_used()
    print(f'\nÚltima Fila Usada ■ {ultima_fila_usada}')
    print(f'Última Columna Usada ■ {F_RANK_Y.last_columna_used()}')

    print(f'\nLista de {Fore.CYAN}MAX-Columnas{Style.RESET_ALL} ■ {F_RANK_Y.get_lst_max_columnas()}')    
    print(f'Lista de {Fore.CYAN}Len Between{Style.RESET_ALL} c/Lista: ■ {F_RANK_Y.get_lst_len_between(len_lista_fixed=2, sp_between=1)}')
    
    print(f'Lista de {Fore.CYAN}Len Values{Style.RESET_ALL}  c/Lista: ■ {F_RANK_Y.get_lst_len_values(len_lista_fixed=2)}')
    print(f'Lista {Fore.CYAN}Len-Filas{Style.RESET_ALL} s/Lista: ■ {F_RANK_Y.get_lstlen_valores_xfila()}')


def ejemplo_colorama():
    print(f" Se introduce un texto y se Pone un {Fore.CYAN}Color{Style.RESET_ALL} y un {Fore.CYAN}Fondo{Style.RESET_ALL}. Se muestran los resultados de la función analizar_longitudes_colorama")
    dat = Sdata.get_data(key_dict='T', tipo=str , msg_entrada=f'Introduce {Fore.GREEN}Texto{Style.RESET_ALL}', permite_nulo=False)

    texto1 = f"{Fore.RED}{Back.GREEN}{dat['T']}{Style.RESET_ALL}"
    print(f'\nTexto: {texto1} ,Repr: {repr(texto1)}')
    pre, txt, post = F_RANK_Y.analizar_longitudes_colorama(texto=texto1)
    print(f"Pre: {pre}, Texto: {txt}, Post: {post}")
    
    print()
    texto1 = f"{Fore.RED}{dat['T']}{Style.RESET_ALL}"
    print(f'\nTexto: {texto1} ,Repr: {repr(texto1)}')
    pre, txt, post = F_RANK_Y.analizar_longitudes_colorama(texto=texto1)
    print(f"Pre: {pre}, Texto: {txt}, Post: {post}")
    
    print()
    texto1 = f"{Fore.RED}{dat['T']}"
    print(f'\nTexto: {texto1} ,Repr: {repr(texto1)}')
    pre, txt, post = F_RANK_Y.analizar_longitudes_colorama(texto=texto1)
    print(f"Pre: {pre}, Texto: {txt}, Post: {post}")
    
    print()
    texto1 = f"{dat['T']}"
    print(f'\nTexto: {texto1} ,Repr: {repr(texto1)}')
    pre, txt, post = F_RANK_Y.analizar_longitudes_colorama(texto=texto1)
    print(f"Pre: {pre}, Texto: {txt}, Post: {post}")

# ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄

def impresion_masiva():
    global F_RANK_Y
    matriz_pruebas = [  ['wIP', 12, '14', 16], 
                        [23 , '25', 27], 
                        [True, "WIP" , None ]]

    print(f'■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■')
    print(f'IMPRESION MASIVA SOBRE UN RANGO Y AL FINAL SOBRE UN TABLERO FRANKY. USO UNA MATRIZ PARA VISUALIZAR LOS DATOS\n{matriz_pruebas}')
    print(f'■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■')
    
    rango = Rango(nombre_rango= "r2d2", celda_inicio="B:0", dimension="5X5" , valor_inicial = "-")
    
    print('\nRANGO CREADO: Rango(nombre_rango= "r2d2", celda_inicio="B:0", dimension="5X5" , valor_inicial = "-")')
    print(rango)
    print(f'matriz_pruebas Usada para la impresión masiva: {matriz_pruebas}')
    rango.push(data_push = matriz_pruebas , celda_inicio = "C:2")

    print('\nGET VALUES:')
    rango.get_values()
    
    print('\nVER RANGO:')
    rango.ver_matriz()
    
    print('\n MAXIMO ANCHO COLUMNA : ■ ANCHO COLUMNA = NONE    ■ SP_BETWEEN = 0\n')    
    rango.imprimir()
    
    print('\n MAXIMO ANCHO COLUMNA : ■ ANCHO COLUMNA = NONE    ■ SP_BETWEEN = 2\n')    
    rango.imprimir(sp_between=2)
    
    print('\nLITERAL PURO ■ ANCHO COLUMNA = 0    ■ SP_BETWEEN = 0 \n')    
    rango.imprimir( ancho_columna = 0 , sp_between = 0 )
            
    print('\nIMPRIME FIXED: ■ ANCHO COLUMNA = 2   ■ SP_BETWEEN = 0 \n')    
    rango.imprimir( ancho_columna = 2 , sp_between = 0 )
    
    print('\nIMPRIME FIXED: ■ ANCHO COLUMNA = 5   ■ SP_BETWEEN = 2 \n')    
    rango.imprimir( ancho_columna = 5 , sp_between = 2 )
    
    print('\nIMPRIME CON LISTA PERSONAL: ■ lista = [3,3,4,4]    ■ SP_BETWEEN = 0  \n')    
    rango.imprimir( lista = [3,3,4,4] , sp_between = 0 )
    
    print('\nIMPRIME AMBIGUOUS: ■ ANCHO(RESTO) = 3   ■ LISTA = [7,5]   ■ SP_BETWEEN = 0   \n')    
    rango.imprimir( ancho_columna = 3 , lista = [7,5] , sp_between = 0 )

    print('AHORA CREO UN F_R_A_N_K_Y / LE AÑADO UNA MATRIZ Y HAGO UN PUSH DE LA MATRIZ EN UNA CELDA')
    tablero = F_r_a_n_k_y(dimension = "20x30" , head_datapush = "Cabecera de Prueba Masiva" , pie_datapush = "Masive Pie - Salida - ")

    retorno = tablero.push(data_push = matriz_pruebas , celda_inicio = "C:2")
    # tablero.push(data_push = [1,2,'3',4,[5,6]], celda_inicio = 'B:1' )

    if retorno:    
        print(f"\nMATRIZ USADA: {matriz_pruebas}")
        print('\nIMPRIME TABLERO:  ■ CON PUSH ■ TAMAÑO DE COLUMNA NONE = MAX ■ ESPACIO ENTRE COLUMNAS = 3 \n')
        tablero.imprimir( sp_between = 3 )
    else:
        print('NO SE HA HECHO EL PUSH :(')
        return

def cambia_cabecera():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='H', tipo=str, permite_nulo=True, msg_entrada='INTRODUCE Nueva Cabecera')    
    if dat['H'] == '':
        print('SIN CAMBIOS EN LA CABECERA')
        return
    
    F_RANK_Y.set_head(data_push = dat['H'])
    print('CAMBIOS EN EL HEAD :)')

def cambia_pie():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='P', tipo=list, permite_nulo=True, msg_entrada='INTRODUCE NUEVO PIE. Separa las filas por comas (1,2,3,...) ')    
    if dat['P'] == '':
        print('SIN CAMBIOS EN EL PIE')
        return
    
    F_RANK_Y.set_pie(data_push = dat['P'])
    print('CAMBIOS EN EL PIE :)')

# CAMBIA EL ESTILO DEL MARCO
def set_estilo_marco():
    global F_RANK_Y
    sdata = Sdata.get_data( key_dict='S', tipo=str, 
                            msg_entrada='Nombre Estilo( franky/default/unicode/doble/vacio/moderno/elegante )', 
                            permite_nulo=False)
    F_RANK_Y.style(estilo=sdata['S'])
    print(f'::: Estilo Marco cambiado a {sdata["S"]} ::: ')

    F_RANK_Y.imprimir()
    # ■ (Alternativa) (POR EJEMPLO)
    # F_RANK_Y.style(char_head    = '┬' , 
        #                up_body      = '┬' , 
        #                down_body    = '─' ,                   
        #                char_pie     = '─' ,
        #                char_marco   = '┼' , 
        #                pad_x        = 7   , 
        #                x_pad        = 2
        #                )

    # ■ (Alternativa) F_RANK_Y.style(estilo="ascii")

    # ■ (Alternativa) F_RANK_Y.style(estilo="elegant", char_head='═')

    # ■ (Alternativa) F_RANK_Y.style() ► estilo por defecto(franky)

def set_color_marco():
    sdata = Sdata.get_data( key_dict='S', tipo=str, msg_entrada='Introduce color(red, green, blue, yellow, magenta, cyan, white)', permite_nulo=False)
    F_RANK_Y.color_marco(color=sdata['S'])
    
    F_RANK_Y.imprimir()
    # ■ (Alternativa) Cambiar color usando constante de Colorama
    # ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
    # mi_marco.color_marco(Fore.GREEN)  # Cambia todo el marco a verde

    # ■ (Alternativa) Cambiar componentes específicos
    # ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
    # F_RANK_Y.set_color_marco(
    #     char_head=Fore.YELLOW + "■",  # Solo cambia la cabeza
    #     char_pie=Fore.BLUE + "═"      # Y el pie
    # )

# ██████████████████████████████████████████████████████████████████████████████████████████████████
# █████████████████████████████████████████  M A I N  ██████████████████████████████████████████████
# ██████████████████████████████████████████████████████████████████████████████████████████████████
if __name__ == "__main__":
    # ---- Limpio la terminal 
    os.system('cls')
    print('\n') 
    Bienvenida = pyfiglet.figlet_format(f"F r a n k y - XindeX", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom 
    print(Bienvenida)
    
    # ---- Empezamos!!
    main() 
    

