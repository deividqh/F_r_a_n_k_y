
import os                                     # ■ SISTEMA OPERATIVO.  
import pyfiglet                               # ■ LETRAS GRANDES.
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

# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
# DEFINICION: Desarrollo y memoria de la clase F_r_a_n_k_y 
# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
F_RANK_Y = F_r_a_n_k_y( dimension =  "8x10" , 
                        head_datapush = f"{Fore.YELLOW}Mensaje Head{Style.RESET_ALL}: Opcional: str, list, matriz" , 
                        pie_datapush  = f'{Fore.YELLOW}Mensaje Pie{Style.RESET_ALL}: Salir {Fore.GREEN}<<<{Style.RESET_ALL}  ■ Help-Exec {Fore.CYAN}?{Style.RESET_ALL}  ■ Repeat {Fore.CYAN}<{Style.RESET_ALL} ■ (Info)  {Fore.CYAN}??{Style.RESET_ALL}' , 
                        pad_x = 5 )
# F_RANK_Y = F_r_a_n_k_y(dimension =  "10x10" , pie_datapush = "Mensaje Salida" , pad_x=5 )
# F_RANK_Y = F_r_a_n_k_y(dimension =  "10x10" , head_datapush = "Mensaje Entrada Algo Mas Largo"  , pad_x=5 )

# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
#                               XINDEX 
# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
def main():
    # █████████████████████████████████████████████  PASO 1•4 ► INSTANCIO EL OBJETO XINDEX 
    The_X_Men = Over_Main(tipo_index='a', b_mode_all=False, b_loop=True )

    # █████████████████████████████████████████████  PASO 2•4 ► CREO LOS MENUS Y SUS FUNCIONES ASOCIADAS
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
                    lst_items = [   (f"{Fore.LIGHTGREEN_EX}COMO{Fore.RESET} {Fore.RED}EMPEZAR{Fore.RESET} / {Fore.LIGHTGREEN_EX}HOW{Fore.RESET} {Fore.RED}BEGIN",info_begin), 
                                    (f"CREAR Tablero FRANKY ... y Borra el Actual ",crear_tablero), 
                                    (f"INICIALIZA Tablero (valor default)", iniciar_tablero),
                                    (f"MODE(EXCEL)", mode_excel)] 
                                    )  
    The_X_Men.addX(
                    titulo='Martin', 
                    padre='SUB_CREAR' , 
                    ipadre="MODE(EXCEL)"  , 
                    lst_items = [   ("Prueba Dvd", prueba1), 
                                    ("Prueba2", None) ] 
                                    )

    The_X_Men.addX( titulo='SUB_IMPR' , 
                    padre='MenuPpal' , 
                    ipadre="IMPRIMIR" , 
                    lst_items = [(f"IMPRIMIR Modo Max",print_max),
                                 (f"IMPRIMIR Modo Literal / Mosaico",print_literal) , 
                                 (f"IMPRIMIR Modo Fixed",print_fixed), 
                                 (f'IMPRIMIR Modo Lista', print_personal),                #
                                 (f'IMPRIMIR ALL IN ONE (FROM-TO)', print_from_to)] )        # 
    The_X_Men.addX( titulo='SUB_GET'  , 
                    padre='MenuPpal' , 
                    ipadre="GET"      , 
                    lst_items = [(f"GETTING Fila",get_fila), 
                                 (f"GETTING Columna",get_columna), 
                                 (f"GETTING Valor By Fila-Columna", get_fila_columna), 
                                 (f"GETTING Valor By Celda(A:0)", get_celda), 
                                 (f"GETTING Matriz Values", get_matriz_values)])
    The_X_Men.addX( titulo='SUB_PUSH' , 
                    padre='MenuPpal' , 
                    ipadre="PUSH"     , 
                    lst_items = [(f"PUSH MATRIZ",matriz_to_tablero), 
                                 (f"PUSH LISTA", push_lista) ,
                                 (f"PUSH OVER Fila",push_valor_over_fila), 
                                 (f"PUSH OVER Column",push_valor_over_columna), 
                                 (f'PUSH Valor By Celda (C:3)', push_celda), 
                                 (f'PUSH Valor By fila / columna', push_fila_columna)] )
    The_X_Men.addX( titulo='SUB_DEL'  , 
                    padre='MenuPpal' , 
                    ipadre="DEL"      , 
                    lst_items = [(f"DEL Fila Over F_RANK_Y",del_fila), 
                                (f"Del Column",del_columna), 
                                (f"Del Celda", del_celda)] )    
    The_X_Men.addX( titulo='SUB_RANGOS', 
                    padre='MenuPpal', 
                    ipadre="RANGOS"   , 
                    lst_items = [(f"CREAR Rango",crear_rango), 
                                (f"BUSCAR Rango",buscar_rango), 
                                (f"ELIMINAR Rango",delete_rango) , 
                                 (f'IMPRIMIR x Nombre Rango', print_rango), 
                                (f'VER INFO Rangos Tablero', ver_info_rangos), 
                                (f'PULL TO RANGO', pull)] )  
    The_X_Men.addX( titulo='SUB_MISC' , 
                    padre='MenuPpal', ipadre="MISCELANEA" , 
                    lst_items=[ (f"PUSH MASIVO",push_masivo) ,
                                (F"Prueba IMPRESION MASIVA" , impresion_masiva), 
                                (f'Get General Data', get_datos_generales), 
                                (f'Cambia HEAD', cambia_cabecera) , 
                                (f'Cambia PIE', cambia_pie) ,
                                (f'Set Color Marco', set_color_marco) ,
                                (f'Set Tipo de Marco', set_estilo_marco) , 
                                (f'Cambia Color MODE EXCEL', set_color_excel) , 
                                ('PROCESO EJECUCION LENTA DE PRUEBAS', ejecucion_lenta)
                                ] )    

    # █████████████████████████████████████████████ PASO 3•4 ► LLAMO A MYSTYCA PARA VISUALIZAR EL MENU 
    retorno = The_X_Men.mystyca( titulo='MenuPpal', head_datapush  = f" XINDEX - {Fore.CYAN}OVER-FRANKY{Style.RESET_ALL}" , pad_x=5 )

    # █████████████████████████████████████████████ PASO 4•4 ► SALE DEL MENU 
    print(f"::: THE END en MAIN() ::: {retorno if retorno else 'no retorno'} ")    
    

# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  FUNCIONES REFERENCIADAS EN EL XINDEX  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
def info_begin():
    global F_RANK_Y
    print()
    print(Sdata.big_text(texto=f'Como Empezar', color=Fore.LIGHTCYAN_EX), end='')
    texto = f""" 
    ■ El Objeto de este Indice es probar la clase F_r_a_n_k_y que representa un Tablero para Imprimir Datos en Pantalla.
        • Estas pruebas sobre Tablero definen un marco de trabajo para el desarrollo de otras clases.
        • Sobre un Tablero F_r_a_n_k_y se pueden hacer operaciones de Push, Get, Delete y CRUD de Rangos.
    
    ■ Para El Indice uso la clase Over_Main del fichero classXindeX.py para crear un Menu de Pruebas.
        • Over_Main usa Franky para Representarse.
        • Over_Main me permite crear un Menu con Sub-Menus y asociar cada Item del Menu a una función concreta.
    
    ■ La clase Sdata me permite cachar datos por teclado de forma segura, con validacion de tipos, valores por defecto, permite nulos o no... y ademas tiene una función de big_text para mostrar textos grandes en pantalla con colores.

    {Fore.CYAN}Ahora mismo{Fore.RED}, YA DISPONES!!{Fore.RESET}{Fore.CYAN} DE UN {Fore.RED}TABLERO FRANKY {Fore.CYAN}PARA PODER IMPRIMIR SOBRE EL DE DIMENSIÓN{Fore.RED} {F_RANK_Y.dimension} {Fore.RESET}
    ...Tienes la cabecera y el Pie Creados con Datos Random para que partas de algo.

    {Fore.BLUE}el MARCO DE TRABAJO  es otro Tablero, pero no se puede operar(push and pull) sobre él con este menú.{Fore.RESET} 
    {Fore.CYAN}SOLO SE PERMITEN LAS OPERACIONES QUE APARECEN EN EL PIE.{Fore.RESET}
    
    ■ PUEDES CREAR TU PROPIO TABLERO(Borrando el existente) CON LA {Fore.GREEN}OPCIÓN a.2. CREAR Tablero FRANKY{Fore.RESET}  E INICIALIZARLO CON EL VALOR QUE TU QUIERAS CON LA {Fore.GREEN}OPCION a.3.{Fore.RESET} (POR DEFECTO ESPACIO VACIO '')
    
    ■ PUEDES TRABAJAR EN 2 MODOS EN CUANTO AL {Fore.YELLOW}DISEÑO DEL TABLERO{Fore.RESET}:
        1• MODO Excel  {Fore.GREEN}opcion a.4.{Fore.RESET} == True,  (columnas = A, B, C...) (filas = 1,2,3...) , ■■■ ES UN {Fore.CYAN}AYUDANTE{Fore.RESET}. NO ESTÁ PENSADO PARA SER EL HEAD DEFINITIVO!!! ■■■ 
        .... En modo Excel hago swap con el Tablero Head, y muestro El Tablero Head-Excel en lugar de Tablero Head. 
        El Tablero PIE no se ve afectado. 

        2• MODO Normal{Fore.GREEN} opcion a.4.{Fore.RESET} == False, donde tu eliges si quieres tener un Tablero Head o No y un Tablero Pie o No
    
    ■ UNA VEZ QUE TIENES UN TABLERO PARA TRABAJAR {Fore.YELLOW} YA PUEDES IMPRIMIRLO{Style.RESET_ALL}!!!
        ► Imprime en Modo  ■ MAX (Al tamaño Máximo de columna) {Fore.GREEN}opción b.1.{Style.RESET_ALL} 
        ► Imprime en Modo  ■ FIX (Tamaño Fijo de Columna) {Fore.GREEN}opción b.2.{Style.RESET_ALL} 
        ► Imprime en Modo  ■ MOSAICO (Sin Tamaño de columna, Texto Plano) {Fore.GREEN}opción b.3. {Style.RESET_ALL}
        ► Imprime en Modo  ■ LISTA Personalizada  Primero y luego MAX, FIX o MOSAICO {Fore.GREEN}opción b.4.{Style.RESET_ALL}
        ► Imprime con  ■ Todas las opciones  incluyendo Fila de Incio y Fila Fin {Fore.GREEN}opción b.5  {Style.RESET_ALL}
    
    ■ TAMBIÉN PUEDES {Fore.YELLOW}METER DATOS EN EL TABLERO{Fore.RESET}({Fore.GREEN}d. PUSH{Fore.RESET}): SE PUEDEN METER MATRICES({Fore.GREEN}Opcion d.1.{Fore.RESET}) , LISTAS VERTICAL Y HORIZONTAL ({Fore.GREEN}Opcion d.2.{Fore.RESET}) , UN VALOR SOBRE UNA FILA ({Fore.GREEN}Opcion d.3.{Fore.RESET}) 
        un valor sobre una columna({Fore.GREEN}opción d.4.{Fore.RESET}) , Poner un valor en una celda del Tablero por nombre de celda(A:1, C:2) con la {Fore.GREEN}Opcion d.5.{Fore.RESET}  o por Fila y Columna (0,1), (2,2) {Fore.GREEN}Opcion d.6.{Fore.RESET}
    
    ■ Y PUEDES OBTENER DATOS DE UN TABLERO DIRECTAMENTE CON LA OPCION c. GET (No olvides hacer push primero para meter datos ;)
        ► lista de una fila entera {Fore.GREEN}opción c.1{Style.RESET_ALL},  ► lista de una columna entera {Fore.GREEN}opción c.2{Style.RESET_ALL} ► valor de una celda por fila y columna {Fore.GREEN}opción c:3{Style.RESET_ALL} ► valor de una celda por nombre {Fore.GREEN}opción c.4{Style.RESET_ALL}
        ► lista de listas de celda origen hasta celda fin {Fore.GREEN}opción c.5{Style.RESET_ALL}
    
    ■ PUEDES BORRAR DATOS DEL TABLERO CON LA OPCION 3. DEL:
        ► Puedes Borrar  Filas enteras ,  {Fore.GREEN}Opción e.1 {Style.RESET_ALL}    ► Puedes Borrar  Columnas enteras , {Fore.GREEN} Opción e.2{Style.RESET_ALL}
        ► Puedes Borrar  Celdas concretas,  {Fore.GREEN}Opción e.3 {Style.RESET_ALL } ► Puedes Borrar  Todos los datos  del tablero con {Fore.GREEN} Opcion a.3{Fore.RESET} (Inicializar Tablero)
    
    ■ OTRA MANERA DE MANEJAR LOS DATOS DEL TABLERO ES MEDIANTE {Fore.RED}RANGO{Fore.RESET}(CELDAS QUE HAY ENTRE UNA CELDA-INICIO Y CELDA-FIN). OPCION F.
        
        Cuando se crea un Tablero, se crean automaticamente:
            ► Un rango de todo el tablero llamado {Fore.YELLOW}'main_tablero'{Fore.RESET} sin flag , ghost = False.
            ► Un rango por cada fila con nombre {Fore.YELLOW}'rango_fila_n'{Fore.RESET}  con flag = 'ROW_SYS'.
            ► Un rango por cada columna {Fore.YELLOW}'rango_columna_n'{Fore.RESET} con flag = 'COL_SYS'. 

        {Fore.GREEN}Opcion f.1{Fore.RESET} Creas un rango poniendo un nombre y definiendo el origen(A:2) y el final (E:7) ... por ejemplo
        {Fore.GREEN}Opcion f.6{Fore.RESET}  {Fore.YELLOW}PULL{Fore.RESET} Lleva los datos del Tablero a un Rango. 
        Si haces {Fore.YELLOW}PULL-ALL{Fore.RESET}({Fore.BLUE}None{Fore.RESET} dentro de la {Fore.GREEN}Opcion f.6{Fore.RESET} ) llevas los datos del Tablero a todos los rangos que no esten definidos como ghost = True.
        Para Visualizar Rangos tienes Varias Opciones:
            ►  Valores  del Rango {Fore.GREEN}Opcion f.4 {Fore.RESET}  ► Datos  de configuración de un Rango {Fore.GREEN}Opcion f.5{Fore.RESET}  ► Todos  los Rangos {Fore.GREEN}Opcion f.5{Fore.RESET} con Nombre rango = None, {Fore.CYAN}Modo Like{Fore.RESET} , o Flags Específicas.

    """
    print(texto)

def prueba1():
    print('Martin impresion')

def info_TABLERO():
    print(Sdata.big_text(texto=f'INFORME FRANKY', color=Fore.YELLOW))
    print(F"""
        F_RANK_Y CREA 3 TABLEROS(HEAD, BODY Y PIE) Y LES PONE UN MARCO DE CELDAS VIRTUALES DONDE SE PUEDE: 
            ■ INTRODUCIR DATOS((Listas, matrices) IMPRIMIR, OBTENER Y DEVOLVER DATOS EN MÚLTIPLES FORMATOS EN EL SCREEN.

        Puedes: 
        ■ [Crear] Franky:   Crea un Tablero Franky con marco para imprimir datos. 
                            Es un Rango, que a su vez es un Conjunto Ordenado y con nombre de Objetos Celdas.
        ■ {Fore.GREEN}Iniciar{Fore.RESET} (Borrar) un Tablero: con un valor de inicio para todas las celdas del tablero. 
        ■ {Fore.GREEN}Imprimir{Fore.RESET} el Tablero en Multiples Formatos.
        ■ {Fore.GREEN}getting{Fore.RESET} Obtiene datos , listas o matrices de valores o celdas o listas de celdas o matrices de celdas
        ■ {Fore.GREEN}push{Fore.RESET}, Pone datos en el tablero. Sobre filas, columnas, celdas y los datos pueden ser datos, listas , matrices.
        ■ {Fore.GREEN}CRUD{Fore.RESET}(crear, leer, actualizar y borrar) Rangos del Tablero.
        ■ {Fore.GREEN}pull{Fore.RESET}: lleva los valores del tablero hacia un Rango
        ■ {Fore.GREEN}pull_all{Fore.RESET}: lleva los valores del tablero hacia todos los Rangos que no sean b_ghost == True
        ■ {Fore.GREEN}delete{Fore.RESET}:  filas, columnas, celdas.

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
    if F_RANK_Y.set_excel(b_excel = dat['if'])  == True:
        print(f'Modo Excel {Fore.GREEN}Activado{Style.RESET_ALL} :)')
    else:
        print(f'Modo Excel {Fore.RED}Desactivado{Style.RESET_ALL} :( ')

# █████████████████████████████████████████████████████████████████████
# ███████████████████████████  IMPRIMIR  ██████████████████████████████
# █████████████████████████████████████████████████████████████████████
def info_IMPRIMIR():
    print(Sdata.big_text(texto=f'INFORME IMPRIMIR', color=Fore.YELLOW))
    print(f"""■■■■ Imprime el Rango/Tabero con configuracion: 
            ■ [sp_between] (int): el espacio entre columnas        
                ■ ■ 0 =► sin espacio entre las columnas(en cualquier ancho).
                ■ ■ n =► con espacio n entre las columnas
            ■ [ancho_columna](int)  = ancho_columna de columna fixed. 
                ■ ■ 0 =► modo literal y mosaico. sin ancho. se basa en las longitudes de las filas para calcular el marco.
                ■ ■ n =► ancho fixed. Las columnas tienen todas ese ancho.
                ■ ■ None =► calcula el ancho MAX de cada columna y ajusta la columna a este tamaño.
            ■ [lista](list) = lista de anchos para cada columna. 
                ■ ■ None =► No se tiene en cuenta la columna y se trabaja con toda la tabla por su ancho_columna y su sp_between.
                ■ ■ lista(int) =►  Las columnas son del tamaño fixed de la lista y el resto que esté fuera de la lista, se rigen por ancho y sp_between.
                                    Se pueden poner el mismo tamaño de lista que columnas o mas o menos ....iguala las listas

        Ejemplos:
        ■ imprimir( )                                                               {Fore.CYAN}►  Ajusta al maximo de cada columna sin espacios entre ellas(MAX{Fore.RESET})
        ■ imprimir( sp_between = 2 )                                                {Fore.CYAN}►  MAX 2 espacios entre columnas.{Fore.RESET}      
        ■ imprimir( ancho_columna = 0 , sp_between = 0 )                            {Fore.CYAN}►  (LITERAL PURO), tal como viene, si quieres espacios los metes tu.{Fore.RESET}
        ■ imprimir( ancho_columna = 0 , sp_between = 2 )                            {Fore.CYAN}►  MOSAICO con 2 espacios entre celda y celda{Fore.RESET}
        ■ imprimir( ancho_columna = 15 , sp_between = 5 )                           {Fore.CYAN}►  FIX 15. espacio entre columnas de 5 char{Fore.RESET}
        ■ imprimir( lista = [0,1,5,4,3,2] , sp_between = 5 )                        {Fore.CYAN}►  cada columna a su Ajuste Personalizado y si falta de la lista al  MAX{Fore.RESET}, 5 entre columnas{Fore.RESET}
        ■ imprimir( lista = [0,1,5,4,3,2] , ancho_columna = 15 , sp_between = 3 )   {Fore.CYAN}►  cada columna a su Ajuste Personalizado y si falta el resto al ancho_columna = 15 FIX, deja 3 entre columnas.{Fore.RESET}
    """)

# B1º
def print_max():
    global F_RANK_Y  
    msg_titulo = pyfiglet.figlet_format(f"Max Columna", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
    print(f'{Fore.YELLOW}{msg_titulo}{Style.RESET_ALL}')
    dat = Sdata.get_data( key_dict='SP', tipo = int , permite_nulo = True , msg_entrada='Introduce El Espacio Enntre Las Columnas... si 0 ► Impresion Literal')        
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
    msg_titulo = pyfiglet.figlet_format(f"Lista Personal + ?", font="small") # script, big, block, brodway, digital, mini, slant, small, standard, starwars, bubble, doom   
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
    print(Sdata.big_text(texto=f'INFORME  GETTING', color=Fore.YELLOW))
    print(f"""
        ■ celda  = F_RANK_Y.getting( celda = 'B:2' , b_valor = False )         {Fore.CYAN} ► Devuelve el Objeto Celda.{Fore.RESET}
        ■ vcelda = F_RANK_Y.getting( celda = 'B:2' , b_valor = True )          {Fore.CYAN} ► Devuelve el valor de la celda. el Valor va Tipado.{Fore.RESET}
        
        ■ celda  = F_RANK_Y.getting( fila = 1, columna = 2 , b_valor = False )     {Fore.CYAN}► Devuelve el Objeto Celda.{Fore.RESET}
        ■ vcelda = F_RANK_Y.getting( fila = 1, columna = 2, b_valor = True )       {Fore.CYAN}► Devuleve el valor de la celda definida por fila y columna.{Fore.RESET}

        ■ matriz_filas = F_RANK_Y.getting( fila = 1 , fila_to = 5, b_valor = True )    {Fore.CYAN}► Devuelve una matriz de filas de valores desde 'fila' hasta 'fila_to'{Fore.RESET}
        ■ matriz_filas = F_RANK_Y.getting( fila = 1 , fila_to = 5, b_valor = False )   {Fore.CYAN}► Devuelve una matriz de filas de celdas desde 'fila' hasta 'fila_to' {Fore.RESET}

        ■ matriz_columnas = F_RANK_Y.getting( columna = 1, columna_to = 5, b_valor = True  ) {Fore.CYAN}► Devuelve una matriz de columnas de valores desde 'columna' hasta 'columna_to'{Fore.RESET}
        ■ matriz_columnas = F_RANK_Y.getting( columna = 1, columna_to = 5, b_valor = False ) {Fore.CYAN}► Devuelve una matriz de columnas de celdas desde 'columna' hasta 'columna_to'{Fore.RESET}

        ■ matriz_valores = F_RANK_Y.get_values()      {Fore.CYAN}► Devuelve la matriz de valores de tablero.(list de list){Fore.RESET}
        ■ lista_rangos   = F_RANK_Y.get_lst_rangos()  {Fore.CYAN}► Devuelve la lista de los Objetos Rango usados en tablero{Fore.RESET}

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


# █████████████████████████████████████████████▓▓▓██████████████████████████████████████
# █████████████████████████████████████  DELETE ████████████████████████████████████████
# ████████████████████████████████████████████████▓▓▓███████████████████████████████████
def info_DEL():
    print(Sdata.big_text(texto=f'INFORME DELETE', color=Fore.YELLOW)) 
    print(f"""
        ■■■■ ELIMINA LOS DATOS DEL F_RANK_Y PONIENDO EL VALOR_INICIAL DE F_RANK_Y.
        SE PUEDEN ELIMINAR:
            ■ Valores en Objeto Celda
            ■ Valores en Columna
            ■ Valores en Fila
            ■ Valores en Rango, no borra el rango. Para borrar el rango está self.delete_rango()

        AL FINAL HAY QUE HACER UN PULL_ALL PARA QUE SE ACTUALIZEN TODOS LOS RANGOS DEL TABLERO(Se lo dejo al usuario ;)
        
        ■■■■ DICCIONARIO DE ENTRADA **kwargs Y SUS VALORES POR DEFECTO :
        fila    = kwargs.get('fila', None)          {Fore.BLUE}► BORRA una FILA, ... En combinación con COLUMNA, BORRA una CELDA.{Fore.RESET}
        columna = kwargs.get('columna', None)       {Fore.BLUE}► BORRA  EL VALOR de una COLUMNA, En combinación con FILA, BORRA una CELDA.{Fore.RESET}
        celda   = kwargs.get('celda', None)         {Fore.BLUE}► BORRA  EL VALOR de UNA CELDA.{Fore.RESET}
        rango   = kwargs.get('rango', None)         {Fore.BLUE}► BORRA LOS DATOS DE UN RANGO{Fore.RESET}
        del_rango = kwargs.get('b_rango', False)    {Fore.BLUE}► Sólo para rango y es una opicion que si se pone a True elimina el rango de self.lst_rangos{Fore.RESET}
        
        ■■■■ EJEMPLOS:
        F_RANK_Y.delete( fila = 1, columna = 2 )    {Fore.CYAN}► BORRA EL VALOR UNA CELDA X FILA/COLUMNA. (x valor_inicial) {Fore.RESET}
        F_RANK_Y.delete( fila = 1 )                 {Fore.CYAN}► BORRA EL VALOR de TODA UNA FILA. (x valor_inicial) {Fore.RESET}
        F_RANK_Y.delete( columna = celda.columna )  {Fore.CYAN}► BORRA EL VALOR de TODA LA COLUMNA. (x valor_inicial) {Fore.RESET}
        F_RANK_Y.iniciar( valor = '-' )             {Fore.CYAN}► BORRA  EL VALOR de TODOS LOS DATOS DEL TABLERO FRANKY. (x valor_inicial) {Fore.RESET}
        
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
    print(Sdata.big_text(texto=f'I N F O R M E   R A N G O', color=Fore.YELLOW))
    print(f"""{Fore.LIGHTCYAN_EX}GESTIONA LA LISTA lst_rangos del Objeto F_RANK_Y.{Fore.RESET}

    • {Fore.BLUE}crear_rango{Fore.RESET} Dentro del Objeto F_RANK_Y se pueden creaar Objetos Rango() .... self.lst_rangos(list)
                  Se necesita un nombre(str) y una dimension(str) que puede ser: celda_fin  ó  filasXcolumnas
                  [valor_entrada] Se va a introducir siempre 'plano' si es un iterable y su valor si no es iterable. puede ser una matriz.
        {Fore.CYAN}F_RANK_Y.crear_rango(nombre='rango_fila_1', celda_inicio='C:2', dimension='8x7')
    
    • {Fore.BLUE}buscar_rango{Fore.RESET} = Da informacion sobre el objeto rango. Si No se introduce el Nombre del rango, Da información sobre el Tablero.
        {Fore.CYAN}F_RANK_Y.buscar_rango(nombre_rango='rango_fila_1)
    
    • {Fore.BLUE}delet e_rango{Fore.RESET} = Elimina un Objeto Rango de self.lst_rangos. Devuelve el objeto Rango.
        {Fore.CYAN}F_RANK_Y.delete(rango='rango_fila_1', b_rango=True)
    
    • {Fore.BLUE}ver_info_rangos{Fore.RESET} = Da información de los rangos de F_RANK_Y. puedes filtrar X  like_name y X  flag   para el listado.
        {Fore.CYAN}F_RANK_Y.ver_rangos(nombre_rango = dat['N'] , like_name = dat['L'] , flag = dat['F'])
    
    • {Fore.BLUE}pull{Fore.RESET} = Lleva los datos desde F_RANK_Y hasta el rango pasado como argumento.
       {Fore.CYAN}F_RANK_Y.pull( rango = 'rango_fila_1' )
    
    • {Fore.BLUE}pull_All{Fore.RESET} = Lleva los datos desde F_RANK_Y hasta todos los rangos. Admite FILTRO LIKE para nombre.
       {Fore.CYAN}F_RANK_Y.pull_all()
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

    if dat['R'] == '':       
        F_RANK_Y.pull_all()
    else:
        F_RANK_Y.pull(rango = dat['R'])



# ██████████████████████████████████████████████████████████████████████████████        
# ██████████████████████████████████  PUSH  ████████████████████████████████████
# ██████████████████████████████████████████████████████████████████████████████        
def info_push():
    print(Sdata.big_text(texto=f'I N F O R M E   P U S H', color=Fore.YELLOW))
    print(F"""■■■ OBTENEMOS DATOS DEL TABLERO F_RANK_Y.

        CREA UN RANGO CON data_push EN CELDA_INICIO, LO FORMATEA SEGUN  b_lineal, eje y repetir. 
        
        ► {Fore.CYAN}data_push{Fore.RESET}(any, matriz): LOS DATOS PUEDEN SER TIPOS PYTHON, ITERADORES(LIST, TUPLE, SET), MATRICES.
        ► {Fore.CYAN}celda_inicio{Fore.RESET}(Objeto Celda) Celda de inicio del Rango donde se va a introducir data_push. Entra como objeto para tener acceso a filas y columnas para formar las dimensiones para el Rango.
        ► {Fore.CYAN}eje{Fore.RESET} = 'X' o 'Y'  ■ solo en caso de que data_push sea list.
        ► {Fore.CYAN}b_repetir{Fore.RESET}: True, False ■ solo en caso de que data_push sea str 
        ► {Fore.CYAN}b_lineal{Fore.RESET} ► True, si se hace el cruce lineal (como vengan las celdas en linea)(self.__push_plana). ► False, El cruce es coincidente Celda a Celda ( self.cross() )
                En caso de que data_push sea un str, se puede introducir :
                ► {Fore.BLUE}eje 'X'{Fore.RESET}para b_repetir data_push Horizontalmente celda_inicio hasta fin linea
                ► {Fore.BLUE}eje 'Y'{Fore.RESET}, para b_repetir data_push Verticalmente  desde celda_inicio hasta fin columna.

        • HAY 10 TIPOS DE OBJETOS RANGOS DISTINTOS QUE SE PUEDEN FORMAR:        
         1- MATRIZ_LINEAL  ■ 2- MATRIZ_CUADRADA     ■ 3- RANGO-RANGO             ■ 4- LISTA_VERTICAL      ■ 5-  LISTA_HORIZONTAL                  ■
         6- STR_CELDA      ■ 7- STR_REPETIDO_FILA   ■ 8- STR_REPETIDO_COLUMNA    ■ 9- STR_TO_LISTAWORDS   ■ 10- X_TO_CELDA (int, float, bool,...) ■
       
        ■  
        ► F_RANK_Y.push({Fore.BLUE} data_push = XXX {Fore.RESET})  ▓  celda_inicio = 'A:0' ▓ b_lineal = False ▓ repetir = False ▓ eje = 'X'
            {Fore.CYAN}IF XXX == matriz{Fore.RESET}   Mete la matriz en 'A:0' de forma matricial. ni ■ eje ni ■ repetir tienen efecto.
            {Fore.CYAN}IF XXX == list{Fore.RESET}   Mete la lista de forma Horizontal. 
            {Fore.CYAN}IF XXX == str{Fore.RESET}   Intro 'Loren Ipsum' desde A:0  ocupando una celda.
            {Fore.CYAN}IF XXX == any{Fore.RESET}   Intro X desde A:0 ocupando una celda.
        
        ► F_RANK_Y.push({Fore.BLUE} data_push = XXX , celda_inicio = 'C:3'{Fore.RESET})   ▓ b_lineal = False  ▓ repetir = False ▓ eje = 'X'
            {Fore.CYAN}IF XXX == matriz{Fore.RESET}   Mete la matriz en 'C:3' de forma matricial. ni ■ eje ni ■ repetir tienen efecto.
            {Fore.CYAN}IF XXX == list{Fore.RESET}   Mete la lista de forma Horizontal.
            {Fore.CYAN}IF XXX == str{Fore.RESET}   Intro 'Loren Ipsum' desde A:0  ocupando una celda.
            {Fore.CYAN}IF XXX == any{Fore.RESET}   Intro X desde A:0 ocupando una celda.
        
        ► F_RANK_Y.push({Fore.BLUE} data_push = XXX, celda_inicio = 'C:3' , b_lineal = False{Fore.RESET} )    ▓ repetir = False ▓ eje = 'X'
            {Fore.CYAN}IF XXX == matriz{Fore.RESET}   Mete la matriz en C:3 de Forma MATRICIAL (b_lineal = False ). ni ■ eje ni ■ repetir tienen efecto.
            {Fore.CYAN}IF XXX == list{Fore.RESET}   Mete la list(items separados por comas) en C:3 , b_lineal no le afecta(una lista siempre es plana), si eje = None, en list pasa a 'X' (horizontal) byDef 
            {Fore.CYAN}IF XXX == str{Fore.RESET}   Mete el str en C:3. 
                            Si b_lineal = False (byDef) introduce la cadena en la celda. 
            {Fore.CYAN}IF XXX == any{Fore.RESET}   Mete X en C:3.
        
        ► F_RANK_Y.push({Fore.BLUE} data_push = XXX, celda_inicio = 'C:3' , b_lineal = True{Fore.RESET})      ▓ repetir = False ▓ eje = 'X'
            {Fore.CYAN}IF XXX == matriz{Fore.RESET}   Mete la matriz en C:3 de Forma LINEAL (b_lineal = True ). ni ■ eje ni ■ repetir tienen efecto.
            {Fore.CYAN}IF XXX == list{Fore.RESET}   Mete la list(items separados por comas) en C:3 , b_lineal no le afecta(una lista siempre es plana), 
                            Si eje = None es 'X' (horizontal) byDef 
            {Fore.CYAN}IF XXX == str{Fore.RESET}   Si b_lineal = True introduce la cadena separando las palabras como una lista a partir de la celda en el eje X. DIMESION 1 X n
            {Fore.CYAN}IF XXX == any{Fore.RESET}   Mete X en C:3. [eje] no le afecta. [repetir] no le afecta. [b_lineal] no le afecta. DIMESION 1 X 1
        
        ► F_RANK_Y.push( {Fore.BLUE}data_push = XXX, celda_inicio = 'C:3', b_lineal = True ,  eje = 'Y' , repetir = True {Fore.RESET} ) 
            {Fore.CYAN}IF XXX == matriz{Fore.RESET}   Mete la matriz en C:3 de forma LINEAL pero manteniendo la Matriz. ni ■ eje ni ■ repetir tienen efecto.
                            Coge los items de entrada en plano y los mete en la matriz con la dimension según las filas y columnas de data_push.(no ideal)
                            ni [eje] ni [repetir] le afectan. DIMESION n X m
            {Fore.CYAN}IF XXX == list{Fore.RESET}   Mete la List en C:3. [eje] = 'Y' mete la lista VERTICAL. [repetir] no le afecta. DIMESION n x 1
            {Fore.CYAN}IF XXX == str{Fore.RESET}   Mete el str en C:3. [eje] = 'Y' no le afecta. [repetir] hace que repita el string  desde C:3 hasta el final de la fila.
            {Fore.CYAN}IF XXX == any{Fore.RESET}   Mete X en C:3. [eje] 'Y' no le afecta. [repetir] no le afecta. [b_lineal] no le afecta. DIMESION 1X1
        
        ► F_RANK_Y.push( {Fore.BLUE}data_push = XXX, celda_inicio = 'C:3', b_lineal = False, eje = 'X' , repetir = True {Fore.RESET} )  
            {Fore.CYAN}IF XXX == matriz{Fore.RESET} Mete la matriz de forma MATRICIAL. ni ■ eje ni ■ repetir tienen efecto.   DIMESION n X m
            {Fore.CYAN}IF XXX == list{Fore.RESET} Mete la lista de forma lineal sobre el eje X (HORIZONTL). ■ b_lineal no tiene efecto pq una LISTA siempre es LINEAL. DIMESION 1 X n
            {Fore.CYAN}IF XXX == str{Fore.RESET} Mete el string en la celda de inicio. DIMESION 1X1 
            {Fore.CYAN}IF XXX == any{Fore.RESET} Mete el datoX(int, float, bool) en la celda de inicio. DIMESION 1X1
        
        ► F_RANK_Y.push( {Fore.BLUE}data_push = XXX, celda_inicio = 'C:3', b_lineal = False, eje = 'X'   {Fore.RESET})  ▓ repetir = False
            {Fore.CYAN}IF XXX == matriz{Fore.RESET} Mete la matriz de forma MATRICIAL. ni ■ eje ni ■ repetir tienen efecto. DIMESION n X m
            {Fore.CYAN}IF XXX == list{Fore.RESET} Mete la lista de forma lineal sobre el eje X (HORIZONTL)  DIMESION 1Xn
            {Fore.CYAN}IF XXX == str{Fore.RESET} Mete el string en la celda de inicio.                  DIMESION 1X1
            {Fore.CYAN}IF XXX == any{Fore.RESET} Mete el datoX(int, float, bool) en la celda de inicio. DIMESION 1X1
        
        ► F_RANK_Y.push( {Fore.BLUE}data_push = XXX, celda_inicio = 'C:3', b_lineal = False, eje = 'Y'  {Fore.RESET} )  ▓ repetir = False
            {Fore.CYAN}IF XXX == matriz{Fore.RESET} Mete la matriz de forma LINEAL (le da igual la estructura de datos, los va a aplanar y meter uno x uno en la matriz.)
            {Fore.CYAN}IF XXX == list{Fore.RESET} Mete la lista de forma lineal sobre el eje Y (VERTICAL)
            {Fore.CYAN}IF XXX == str{Fore.RESET} Mete el string en la celda de inicio. ni ■ eje ni ■ repetir tienen efecto.
            {Fore.CYAN}IF XXX == any{Fore.RESET} Mete el datoX(int, float, bool) en la celda de inicio. ni ■ eje ni ■ repetir tienen efecto.
    
    """)

def info_push2():
    """
    Muestra un panel de información (Dashboard) elegante antes del menú.
    Sigue el principio KISS: Limpia pantalla -> Prepara datos -> Muestra Marco.
    """
    # 1. Limpieza de pantalla para asegurar frescura visual
    os.system('cls' if os.name == 'nt' else 'clear')

    # 2. Obtención de datos dinámicos (Fecha, Hora, Usuario)
    ahora = datetime.datetime.now()
    fecha_str = ahora.strftime("%d/%m/%Y")
    hora_str = ahora.strftime("%H:%M:%S")
    usuario = os.getlogin() # O tu variable de usuario de la app

    # 3. Construcción del contenido del Dashboard
    # Usamos colores de Colorama para resaltar valores
    titulo_app = f"{Fore.CYAN}★ XINDEX SYSTEM v2.0 ★{Fore.RESET}"
    info_izq   = f"{Fore.YELLOW}User:{Fore.RESET} {usuario}"
    info_der   = f"{Fore.GREEN}Date:{Fore.RESET} {fecha_str} | {Fore.MAGENTA}Time:{Fore.RESET} {hora_str}"

    # 4. Renderizado con Franky (El toque profesional)
    # Creamos un marco simple pero efectivo. 
    # Franky se encarga de alinear y crear los bordes.
    
    dashboard = [
        [titulo_app],           # Fila 1: Título centrado (Franky lo centrará si se configura)
        ["-" * 40],             # Fila 2: Separador
        [f"{info_izq:<20} {info_der:>20}"] # Fila 3: Info alineada (Simulada con f-string aquí)
    ]

    # Instancia de Franky para dibujar este bloque específico
    # Ajusta 'pad_x' y 'char_marco' según tu gusto en Franky.py
    f = F_r_a_n_k_y() 
    
    # Imprimimos usando el motor de Franky (asumiendo método standard de print o llamada directa)
    # Si Franky.py tiene un método 'show' o 'render', úsalo. 
    # Aquí simulo el uso genérico basado en tu código:
    print(f"\n{Style.BRIGHT}")
    # Nota: Aquí deberías llamar a la función de Franky que imprime matrices.
    # Si no tienes una "one-liner", aquí tienes una simulación visual directa 
    # compatible con lo que Franky suele hacer:
    
    print(f"╔{'═'*60}╗")
    print(f"║ {titulo_app:^69} ║") # 69 por los caracteres invisibles de color
    print(f"╠{'═'*60}╣")
    print(f"║ {info_izq:<30} {info_der:>48} ║") 
    print(f"╚{'═'*60}╝{Style.RESET_ALL}\n")

    # Si tu clase F_r_a_n_k_y tiene un método estático para imprimir, úsalo así:
    # F_r_a_n_k_y.print_box([titulo_app, info_izq + " " + info_der])

# PUSH MATRIZ
def matriz_to_tablero():
    global F_RANK_Y

    i=0
    Sdata.set_valor_bydef(list,None)
    matriz_to_push=[]
    icelda = Sdata.get_data(key_dict='C', tipo = str , msg_entrada=f'Introduce {Fore.YELLOW}Celda de Inicio{Fore.RESET} de la {Fore.YELLOW}Matriz{Fore.RESET}', permite_nulo=False)
    while True:
        dat = Sdata.get_data(key_dict='L', tipo = list , msg_entrada=f'INTRODUCE {Fore.YELLOW}LISTA DE DATOS{Fore.RESET} COMO FILA DE LA MATRIZ ► {Fore.YELLOW}Fila{Fore.RESET} [ {i} ] ', permite_nulo=True)
        if dat['L'] != None:
            matriz_to_push.append(dat['L'])
            i += 1
        else:
            break        
    Sdata.reset_valores_bydef()

    if matriz_to_push: 
        retorno = F_RANK_Y.push(data_push = matriz_to_push , celda_inicio = icelda['C'] )
    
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

def push_masivo():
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
        

def get_datos_generales():
    global F_RANK_Y
    ultima_fila_usada = F_RANK_Y.last_fila_used()
    print(f'\nÚltima Fila Usada ■ {ultima_fila_usada}')
    print(f'Última Columna Usada ■ {F_RANK_Y.last_columna_used()}')

    print(f'\nLista de {Fore.CYAN}MAX-Columnas{Style.RESET_ALL} ■ {F_RANK_Y.get_lst_max_columnas()}')    
    print(f'Lista de {Fore.CYAN}Len Between{Style.RESET_ALL} c/Lista: ■ {F_RANK_Y.get_lst_len_between(len_lista_fixed=2, sp_between=1)}')
    
    print(f'Lista de {Fore.CYAN}Len Values{Style.RESET_ALL}  c/Lista: ■ {F_RANK_Y.get_lst_len_values(len_lista_fixed=2)}')
    print(f'Lista {Fore.CYAN}Len-Filas{Style.RESET_ALL} s/Lista: ■ {F_RANK_Y.get_lstlen_valores_xfila()}')

# ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄

def impresion_masiva():
    global F_RANK_Y
    matriz_pruebas = [  ['wIP', 12, '14', 16], 
                        [23 , '25', 27], 
                        [True, "WIP" , None ]]

    print(f'■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■')
    print(f'IMPRESION MASIVA SOBRE UN RANGO Y AL FINAL SOBRE UN TABLERO FRANKY. USO UNA MATRIZ PARA VISUALIZAR LOS DATOS\n{matriz_pruebas}')
    print(f'■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■')
    
    rango = Rango(nombre_rango= "r2d2", celda_inicio="B:0", dimension="5X5" , valor_default = "-")
    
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
    global F_RANK_Y
    sdata = Sdata.get_data( key_dict='S', tipo=str, msg_entrada='Introduce color(■black ■red ■green ■yellow ■blue ■magenta ■cyan ■white ■lblack ■lred ■lgreen ■lyellow ■lblue ■lmagenta ■lcyan ■lwhite ■grey ■gray ■lgrey ■dgrey ■orange ■purple ■default ■reset ■none ■pink ■lime ■aqua)', permite_nulo=False)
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
def set_color_excel():
    global F_RANK_Y
    sdata = Sdata.get_data( key_dict='S', tipo=str, msg_entrada='Introduce color(■black ■red ■green ■yellow ■blue ■magenta ■cyan ■white ■lblack ■lred ■lgreen ■lyellow ■lblue ■lmagenta ■lcyan ■lwhite ■grey ■gray ■lgrey ■dgrey ■orange ■purple ■default ■reset ■none ■pink ■lime ■aqua)', permite_nulo=False)
    color = F_RANK_Y.from_nombre_to_color(color=sdata['S'])
    if F_RANK_Y.set_color_excel(color=color) == True:
        print(f'{color}color{Fore.RESET} cambiado correctamente')
    else:
        print(f'Error Al cambiar el color :(')


# ■■■■■■■■■ FUNCION PARA PROBAR LOS PROCESOS LANZADOS
def ejecucion_lenta():
    import time
    # dat = Sdata.get_data( key_dict='M', tipo=int, permite_nulo=False, msg_entrada='INTRODUCE COLUMNA TO PUSH')    
    # minutos = dat['M']
    # segundos_totales = minutos * 60
    segundos_totales = 5 * 60
    inicio = time.time()
    
    for segundo_actual in range(1, segundos_totales + 1):
        tiempo_transcurrido = time.time() - inicio
        segundos_restantes = segundos_totales - segundo_actual
        
        # Usamos \r para volver al inicio de la línea y end='' para evitar saltos de línea
        # print(f"Segundos transcurridos: {segundo_actual} | Segundos restantes: {segundos_restantes}", end='\r')
        
        # Esperamos hasta que haya pasado exactamente 1 segundo desde la última iteración

        time.sleep(1 - (tiempo_transcurrido % 1))
    
    # Al finalizar, imprimimos un mensaje completo con salto de línea
    print("\nEjecución completada!")
# ██████████████████████████████████████████████████████████████████████████████████████████████████
# █████████████████████████████████████████  M A I N  ██████████████████████████████████████████████
# ██████████████████████████████████████████████████████████████████████████████████████████████████
if __name__ == "__main__":
    # ---- Limpio la terminal 
    os.system('cls')
    print('\n') 
    print(Sdata.big_text(texto=f'Welcome To XIndeX - Franky ', color=Fore.YELLOW))
    
    # ---- Empezamos!!
    main() 
    

