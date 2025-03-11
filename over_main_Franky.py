# xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# OBJETO     T A B L E R O
# xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
import os           

# xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# El objeto de estas pruebas xxxxxxxxxxxxxxxxxxxxxxxxxx
# from classMenuDvd.Franky import Rangutan as Rangutan
from Franky import Rango as Rango
from Franky import F_r_a_n_k_y

# mmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm
# El Menu de todo Esto mmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm
from classMenuDvd.classXindeX import XindeX 
# _____________________________________________________________________________
# Cachar Datos Seguros por Teclado 
from classTeclado.Sdata import Sdata
# ____________________________________________________________
# Para validar: mail, valores entre, fechas... 
from classTeclado.Sdata import StringTo as VAL

# ====================================================================================
# DEF: Desarrollo y memoria de la clase F_r_a_n_k_y 
# ====================================================================================
F_RANK_Y = F_r_a_n_k_y(dimension =  "10x10" , head_datapush = "Mensaje Entrada Algo Mas Largo" , pie_datapush = "Mensaje Salida" , pad_x=5 )
# F_RANK_Y = F_r_a_n_k_y(dimension =  "10x10" , pie_datapush = "Mensaje Salida" , pad_x=5 )
# F_RANK_Y = F_r_a_n_k_y(dimension =  "10x10" , head_datapush = "Mensaje Entrada Algo Mas Largo"  , pad_x=5 )


# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
#                               XINDEX 
# 
# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
def main():
    # 1 ■■■■■■■■■■ INSTANCIO EL OBJETO XINDEX 
    The_X_Men = XindeX()
    # 2 ■■■■■■■■■■ CREO LOS MENUS Y SUS FUNCIONES ASOCIADAS ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬
    The_X_Men.addX(titulo='MenuPpal',  padre=None, ipadre=None ,  
                    fraseHead="| - M A I N    O V E R   T A B L E R O - "  , 
                    lst_items=[ ("F_RANK_Y" , info_TABLERO) , ('IMPRIMIR', info_IMPRIMIR) , ("GET" , info_GETTING) , ("PUSH" , info_push) , ("DEL" , info_DEL) , ("RANGOS" , info_RANGO) , ('MISCELANEA', None)] 
                    )
    The_X_Men.addX( titulo='SUB_CREAR', padre='MenuPpal' , ipadre="F_RANK_Y"  , lst_items = [("CREAR FRANKY",crear_tablero), ("INICIAR Tablero", iniciar_tablero)] )  
    The_X_Men.addX( titulo='SUB_IMPR' , padre='MenuPpal' , ipadre="IMPRIMIR" , lst_items = [("IMPRIMIR Modo Max sin/sp",print_max_ssp),("IMPRIMIR Modo Max con/sp",print_max_csp) , ("IMPRIMIR Modo Literal FROM-TO",print_literal) , ('IMPRIMIR Modo Fixed sin/sp', print_fixed_ssp), ("IMPRIMIR Modo Fixed con/sp",print_fixed_csp), ('IMPRIMIR Modo Personal', print_personal), ('IMPRIMIR Ambbigous', print_ambigous), ('IMPRIMIR RANGO', print_rango), ('IMPRIMIR ALL IN ONE (FROM-TO)', print_from_to)] )
    The_X_Men.addX( titulo='SUB_GET'  , padre='MenuPpal' , ipadre="GET"      , lst_items = [("GETTING Fila",get_fila), ("GETTING Columna",get_columna), ("GETTING Valor By Fila-Columna", get_fila_columna), ("GETTING Valor By Celda(A:0)", get_celda), ("GETTING Matriz Values", get_matriz_values)])
    The_X_Men.addX( titulo='SUB_PUSH' , padre='MenuPpal' , ipadre="PUSH"     , lst_items = [("PUSH MATRIZ",matriz_to_tablero), ("PUSH LISTA", push_lista) ,("PUSH OVER Fila",push_valor_over_fila), ("PUSH OVER Column",push_valor_over_columna), ('PUSH Valor By Celda (C:3)', push_celda), ('PUSH valor by fila / columna', push_fila_columna)] )
    The_X_Men.addX( titulo='SUB_DEL'  , padre='MenuPpal' , ipadre="DEL"      , lst_items = [("DEL Fila Over F_RANK_Y",del_fila), ("Del Column",del_columna), ("Del Celda", del_celda)] )    
    The_X_Men.addX( titulo='SUB_RANGOS', padre='MenuPpal', ipadre="RANGOS"   , lst_items = [("CREAR Rango",crear_rango), ("BUSCAR Rango",buscar_rango), ("ELIMINAR Rango",delete_rango) , ('VER INFO Rangos Tablero', ver_info_rangos), ('PULL TO RANGO', pull)] )  
    The_X_Men.addX( titulo='SUB_MISC'  , padre='MenuPpal', ipadre="MISCELANEA" , lst_items=[("Prueba Impresion Masiva" , impresion_masiva), ('ULTIMA FILA USADA', last_fila_used), ('SET ESTYLE IMPRESION', estilos), ('CAMBIA HEAD', cambia_cabecera) , ('CAMBIA PIE', cambia_pie)] )    

    # 3 ■■■■■■■■■■ LLAMO A MYSTYCA PARA VISUALIZAR EL MENU 
    retorno = The_X_Men.Mystyca(titulo='MenuPpal', configurado=True, execFunc=True, tipo_marcador='a', execAll=True, Loop=True , padX=50)
    # 4 ■■■■■■■■■■ SALE DEL MENU ________________________________________________________________
    print(f"::: THE END en MAIN() ::: {retorno if retorno else 'no retorno'} ")    
    

# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  F_RANK_Y  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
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
    dat = Sdata.get_data( key_dict='F', tipo=int, permite_nulo=False, msg_entrada='\nINTRUDUCE NUMERO DE FILAS (1/5)')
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


# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  IMPRIMIR  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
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
        ■ mprimir( ancho_columna = 0 , sp_between = 2 ) => (LITERAL) (sin espacio para las celdas pero con espacio entre las columnas.)(No muy usado)
        ■ imprimir( ancho_columna = 15 , sp_between = 5 ) => columnas al 15 todas. █ sp_between = 5: espacio entre columnas de 5 char
        ■ imprimir( lista = [0,1,5,4,3,2] , sp_between = 5 ) => cada columna a su ajuste personalizado y si falta de la lista al max █ 5 entre columnas
        ■ imprimir( ancho_columna = 15 , lista = [0,1,5,4,3,2] , sp_between = 3 ) => cada columna a la lista y si falta el resto al ancho_columna=15. █ deja 3 entre columnas.

    """)

# B1
def print_max_ssp():
    global F_RANK_Y
    # print() 
    # val = Sdata.get_data( key_dict='val', tipo=int, permite_nulo = True , msg_entrada='\nTamaño Columna (0 by def)')    
    print('ANCHO-COLUMNA MAXIMO  |  sp_between = 0')    
    
    F_RANK_Y.imprimir()

# B2
def print_max_csp():
    global F_RANK_Y  
    dat = Sdata.get_data( key_dict='P', tipo = int , permite_nulo = True , msg_entrada='INTRODUCE EL ESPACIO ENNTRE LAS COLUMNAS')        
    print(f'\nIMPRIMIR MAXIMO-COLUMNA: ESPACIO ENTRE COLUMNAS = {dat['P']}')    
    
    F_RANK_Y.imprimir(sp_between = dat['P'])    

# B3
def print_literal():
    global F_RANK_Y          
    dat = Sdata.get_data( key_dict='SP', tipo = int , permite_nulo = True , msg_entrada='INTRODUCE EL ESPACIO ENNTRE LAS COLUMNAS') 
    dat = Sdata.get_data( dicc= dat, key_dict='F', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE FILA FROM ')
    Sdata.set_valor_bydef(int,None)
    dat = Sdata.get_data( dicc= dat, key_dict='T', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE FILA TO ')
    Sdata.reset_valores_bydef()
       
    print(f'ANCHO COLUMNAA = 0  ■  ESPACIO ENTRE COLUMNAS = {dat['SP']}')
    if dat['SP'] == 0:
        print('IMPRIMIR LITERAL')
    else:
        print('\nMIPRIMIR MOSAICO')    

    F_RANK_Y.imprimir( sp_between = dat['SP'] , ancho_columna = 0 , fila_from=dat['F'], fila_to=dat['T'])

# B4
def print_fixed_ssp():
    global F_RANK_Y  
    print('\nI m p r i m i r   F i x e d  s/sp\n')    
    print('sp_between = 0')
    
    dat = Sdata.get_data( key_dict='x' , tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ANCHO DE  COLUMNA')

    F_RANK_Y.imprimir( ancho_columna = dat['x'] , sp_between = 0 )

# B5
def print_fixed_csp():
    global F_RANK_Y  
    print('\nI m p r i m i r   F i x e d  c/sp\n')    
    dat = Sdata.get_data( key_dict='A', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ANCHO DE  COLUMNA ')
    dat = Sdata.get_data( dicc= dat, key_dict='B', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ESPACIO ENNTRE LAS COLUMNAS ')

    F_RANK_Y.imprimir( ancho_columna = dat['A'] , sp_between = dat['B'] )

# B6
def print_personal():
    global F_RANK_Y  
    
    # LLEVA A LIST_MOSAICO O A LIST_FIXED(CON Y SI ESPACIO BETWEEN)    
    print(f'\nIMPRIME CON UNA LISTA DE ENTEROS PERSONAL ■ SI ANCHO == 0 Y BETWEEN == 0 => LISTA_LITERAL(MOSAICO) ■ SI ANCHO == 0 Y BETWEEN > 0 => LISTA_MOSAICO ■ SI ANCHO > 0 => LISTA_FIXED\n')    
    dat = Sdata.get_data( key_dict='L', tipo=list , msg_entrada='INTRODUCE LISTA SEPARANDO POR COMAS (1,2,3,...)', permite_nulo=False)
    dat = Sdata.get_data( dicc= dat, key_dict='A', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ANCHO FIJO DE LAS COLUMNAS DEL RESTO(0 byDef)')
    dat = Sdata.get_data( dicc= dat, key_dict='S', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ESPACIO ENNTRE LAS COLUMNAS(0 byDef)')

    print(f'lista = {dat['L']}  ■  sp_between = {dat['S']}  ■  ancho_columna = {dat['A']} ')

    F_RANK_Y.imprimir( lista = dat['L'] , sp_between = dat['S'], ancho_columna = dat['A'] )

# B7
def print_ambigous():
    global F_RANK_Y  
    lista = [3, 4, 6]
    
    print('\nIMPRIME LISTA DE ENTEROS PERO CON ANCHO COLUMNA = NONE (AMBIGUOUS) .... EL RESTO DE COLUMNAS SE AJUSTAN AL MAXIMO-COLUMNA')    
    dat = Sdata.get_data( key_dict='L', tipo=list , msg_entrada='INTRODUCE LISTA SEPARANDO POR COMAS (1,2,3,...)', permite_nulo=False)
    dat = Sdata.get_data( dicc= dat, key_dict='S', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ESPACIO ENTRE LAS COLUMNAS ')
    print(f'\nIMPRIMIR AMBIGUOUS:')    
    print(f'lista = {dat['L']}  |  sp_between = {dat['S']}  |  ancho_columna = {None} ')
    
    F_RANK_Y.imprimir( ancho_columna = None , lista = dat['L'] , sp_between = dat['S'], fila_to=5)

# B8
def print_rango():
    global F_RANK_Y  
    dat = Sdata.get_data( key_dict='R', tipo=str, permite_nulo = False , msg_entrada='INTRODUCE EL RANGO A IMPRIMIR')    
    print(f'IMPRIMIR RANGO {dat['R']} ■ MAX-COLUMNA ■ ESPACIO ENTRE-COLUMNAS = 2 ■ LISTA = None\n')

    rango = F_RANK_Y.buscar_rango(nombre_rango = dat['R'])
    if not rango:
        print(f'Rango {dat['R']} NOT FOUND :(  ')
        return
    rango.imprimir(sp_between = 2)  # maximo de la columna con espacio entre columnas

# B9
def print_from_to():
    from colorama import Fore      # Colores
    global F_RANK_Y  
    print('\nIMPRIME FROM FILA TO FILA')    

    dat = Sdata.get_data( key_dict='F', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE FILA FROM ')
    Sdata.set_valor_bydef(int,None)
    dat = Sdata.get_data( dicc= dat, key_dict='T', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE FILA TO ')
    dat = Sdata.get_data( dicc= dat, key_dict='L', tipo=list , msg_entrada='INTRODUCE LISTA DE ANCHOS DE COLUMNA FIXED SEPARANDO POR COMAS (1,2,3,...)', permite_nulo=True)
    dat = Sdata.get_data( dicc= dat, key_dict='A', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ANCHO FIJO DE LAS COLUMNAS DEL RESTO(0 byDef)')
    Sdata.reset_valores_bydef()
    dat = Sdata.get_data( dicc= dat, key_dict='S', tipo=int, permite_nulo = True , msg_entrada='INTRODUCE EL ESPACIO ENTRE LAS COLUMNAS ')

    # F_RANK_Y.head.push(data_push='En un Lugar de la Mancha', celda_inicio='B:0' , b_lineal=False)    
    F_RANK_Y.set_head(data_push=[['Mensaje del Head Nuevo']])
    F_RANK_Y.set_pie(data_push=[['New Mensaje Salida'], ['Ahora con Matrices']])
    F_RANK_Y.pie.push(data_push=' Tb Puedo añadir al PIE/HEAD ya Creado', celda_inicio='E:1')

    F_RANK_Y.imprimir( lista = dat['L'] , sp_between = dat['S'], ancho_columna = dat['A'] , fila_from=dat['F'], fila_to=dat['T'] )



# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  GETTING  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
def info_GETTING():
    print(""" 
        ■■■■■■■■  I N F O R M E   G E T T I N G    ■■■■■■■■

        ■■■ OBTENEMOS DATOS DEL TABLERO F_RANK_Y.

        ■ getting = F_RANK_Y.getting( celda = cel_v['celda'] , b_valor=True )  => Devuelve el valor de la celda. el Valor va Tipado.
        ■ getting = F_RANK_Y.getting( celda = cel_v['celda'] , b_valor=False ) => Devuelve el Objeto Celda.
        
        ■ getting = F_RANK_Y.getting( fila=fc['f'], columna=fc['c'], b_valor=False )     => Devuelve el Objeto Celda.
        ■ getting = F_RANK_Y.getting( fila=fc['f'], columna=fc['c'], b_valor=True )      => Devuleve el valor de la celda definida por fila y columna.

        ■ getting = F_RANK_Y.getting( fila=dh['fd'], fila_to=dh['fh'], b_valor=True )    => Devuelve una matriz de filas de valores desde 'fila' hasta 'fila_to'
        ■ getting = F_RANK_Y.getting( fila=dh['fd'], fila_to=dh['fh'], b_valor=False )   => Devuelve una matriz de filas de celdas desde 'fila' hasta 'fila_to' 

        ■ getting = F_RANK_Y.getting( columna=col['f'], columna_to=col['t'], b_valor=True ) => Devuelve una matriz de columnas de valores desde 'columna' hasta 'columna_to'
        ■ getting = F_RANK_Y.getting( columna=col['f'], columna_to=col['t'], b_valor=False ) => Devuelve una matriz de columnas de celdas desde 'columna' hasta 'columna_to'

        ■ get_values() => Devuelve la matriz de valores de tablero.(list de list)
        ■ get_lst_rangos()  => Devuelve la lista de los rangos usados en tablero (todos los de fila y columna como minimo.)


    """)
# RETORNA UN VALOR DEL F_RANK_Y CUANDO INTRODUCES UNA Cimprime_a_caponELDA (A:0, C:3)
def get_celda():
    cel_v = Sdata.get_data( key_dict='celda', tipo=str, permite_nulo = True , msg_entrada='INTRODUCE CELDA ')
    cel_v = Sdata.get_data(dicc=cel_v , key_dict='elige', tipo='BETWEEN', permite_nulo = True , msg_entrada='Elige Entre: VALOR = 1 , CELDA = 2', valores_between=[1,2])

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


# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  DEL  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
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



# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  RANGO  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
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
    dat = Sdata.get_data( key_dict='N', tipo=str, msg_entrada='NOMBRE DEL RANGO A BUSCAR', permite_nulo=True)    
    dat = Sdata.get_data( dicc = dat, key_dict='L', tipo=str, msg_entrada='LIKE NAME', permite_nulo=True)    
    dat = Sdata.get_data( dicc = dat, key_dict='F', tipo=str, msg_entrada='FLAG', permite_nulo=True)    
    F_RANK_Y.ver_rangos(nombre_rango = dat['N'] , like_name = dat['L'] , flag = dat['F'])
       
def pull():    
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='R', tipo=str, msg_entrada='NOMBRE DEL RANGO A BUSCAR( NULL = ALL )', permite_nulo=True)    

    if dat['R'] == '':       # BUSCA TODOS LOS RANGOS
        F_RANK_Y.pull_all()
    else:
        F_RANK_Y.pull(rango = dat['R'])



# ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  PUSH  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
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
        [1, 2, 3333],
        [4, 5,6, '7'],
        [8, 9, 'A0']
    ]
    dat = Sdata.get_data( key_dict='C', tipo=str, permite_nulo=True, msg_entrada='INTRODUCE CELDA (pejem: M:8 ) Xa Posicionar la MATRIZ')

    retorno = F_RANK_Y.push(data_push = matriz , celda_inicio = dat['C'] )
    F_RANK_Y.push(data_push = 'Hidalgo Caballero', celda_inicio ='H:2' , b_lineal = False)
    F_RANK_Y.push(data_push = 'Loren Ipsum', celda_inicio = 'A:0' , b_lineal = False)
    if retorno:    
        print('\nMATRIZ TO F_RANK_Y\n')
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

def last_fila_used():
    global F_RANK_Y
    ultima_fila_usada = F_RANK_Y.last_fila_used()
    print(f'\nULTIMA FILA USADA = {ultima_fila_usada}')
    print(f'ULTIMA COLUMNA USADA = {F_RANK_Y.last_columna_used()}')

# ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄

def impresion_masiva():
    global F_RANK_Y
    matriz_pruebas = [  ['wIP', 12, '14', 16], 
                        [23 , '25', 27], 
                        [37, "WIP" , '34' ]]

    print(f'■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■')
    print(f'IMPRESION MASIVA SOBRE UN RANGO Y AL FINAL SOBRE UN TABLERO FRANKY. USO UNA MATRIZ PARA VISUALIZAR LOS DATOS\n{matriz_pruebas}')
    print(f'■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■')
    
    rango = Rango(nombre_rango= "r2d2", celda_inicio="B:0", dimension="5X5" , valor_inicial = "-")
    
    print('\nRANGO CREADO: Rango(nombre_rango= "r2d2", celda_inicio="B:0", dimension="5X5" , valor_inicial = "-")')
    print(rango)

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

def estilos():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='S', tipo=str, permite_nulo=True, msg_entrada='INTRODUCE ESTILO A ESTABLECER ( default/unicode/doble/vacio/moderno/elegante/franky )')    
    if dat['S'] == '':        
        F_RANK_Y.style()
    else:
        F_RANK_Y.style(dat['S'])
    
    # F_RANK_Y.style(char_head    = '┬' , 
        #                up_body      = '┬' , 
        #                down_body    = '─' ,                   
        #                char_pie     = '─' ,
        #                char_marco   = '┼' , 
        #                pad_x        = 7   , 
        #                x_pad        = 2
        #                )

    # F_RANK_Y.style(estilo="ascii")
    # F_RANK_Y.style(estilo="elegant", char_head='═')

def cambia_cabecera():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='H', tipo=str, permite_nulo=True, msg_entrada='INTRODUCE CABECERA NUEVA')    
    if dat['H'] == '':
        print('SIN CAMBIOS EN LA CABECERA')
        return
    
    F_RANK_Y.set_head(data_push = dat['H'])
    print('CAMBIOS EN EL HEAD :)')

def cambia_pie():
    global F_RANK_Y
    dat = Sdata.get_data( key_dict='P', tipo=list, permite_nulo=True, msg_entrada='INTRODUCE PIE NUEVO')    
    if dat['P'] == '':
        print('SIN CAMBIOS EN EL PIE')
        return
    
    F_RANK_Y.set_pie(data_push = dat['P'])
    print('CAMBIOS EN EL PIE :)')



# ==============================================================================================
# ==============================================================================================
# ==============================================================================================
if __name__ == "__main__":
    # ---- Limpio la terminal 
    os.system('cls') 
    print('\nI N I C I O')   
    # ---- Empezamos!!
    main() 
    

