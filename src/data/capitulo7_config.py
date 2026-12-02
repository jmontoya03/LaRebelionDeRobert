"""Guion, recursos, objetivos y parámetros del capítulo VII.

Los puntos usan coordenadas de los fondos originales de 1920 x 540.
La escena transforma estas coordenadas al tamaño real del mundo.
"""

CINEMATICAS = {
 'inicio': [('torre_alegria_inicio_01', '', 'Siete jinetes atraviesan las montañas.'),
 ('torre_alegria_inicio_02', 'Howland', 'Los caballos necesitan descansar.'),
 ('torre_alegria_inicio_02', 'Ned', 'Descansaremos cuando lleguemos.'),
 ('torre_alegria_inicio_02', 'Howland', 'Si está allí, necesitaremos fuerzas.'),
 ('torre_alegria_inicio_03', 'Ned', 'Si está allí, ya ha esperado demasiado.')],
 'guardia': [('guardia_real_torre_01', 'Ned', 'No os encontré en el Tridente.'),
 ('guardia_real_torre_01', 'Gerold', 'Nuestro puesto estaba aquí.'),
 ('guardia_real_torre_01', 'Gerold', 'El príncipe Rhaegar nos encomendó permanecer en esta torre.'),
 ('guardia_real_torre_02', 'Ned', 'La capital ha caído. El rey y el príncipe han muerto.'),
 ('guardia_real_torre_02', 'Arthur', 'Son noticias amargas, Lord Stark.'),
 ('guardia_real_torre_02', 'Ned', 'Robert Baratheon es el nuevo rey. Puedo hablar en vuestro favor y ofreceros su perdón.'),
 ('guardia_real_torre_02', 'Ned', 'No tiene por qué haber más muertes aquí.'),
 ('guardia_real_torre_02', 'Gerold', 'Agradecemos vuestra oferta, pero nuestros juramentos pertenecen a la casa Targaryen.'),
 ('guardia_real_torre_02', 'Oswell', 'Vivimos a su servicio, Lord Stark. Si es nuestro destino, también moriremos por ella.'),
 ('guardia_real_torre_03', 'Ned', 'He venido por mi hermana, Sir Arthur. Os pido que me dejéis llegar hasta ella.'),
 ('guardia_real_torre_03', 'Arthur', 'Comprendo lo que os trae hasta aquí, Lord Stark. Ojalá pudiéramos recibiros de otra manera.'),
 ('guardia_real_torre_03', 'Arthur', 'Pero el príncipe nos confió este puesto. No podemos abandonarlo.'),
 ('guardia_real_torre_04', 'Ned', 'Entonces lamento que debamos enfrentarnos. Habría preferido conoceros en tiempos de paz.'),
 ('guardia_real_torre_04', 'Arthur', 'También yo. Que la fortuna os acompañe, Lord Stark.'),
 ('guardia_real_torre_04', 'Ned', 'Y a vos, Sir Arthur.')],
 'arthur': [('duelo_arthur_01', '', 'El acero pesa. Arthur se interpone entre Ned y la torre.'),
 ('duelo_arthur_02', 'Ned', 'Sir Arthur… Dejadme llegar hasta ella. Ya hemos perdido demasiado.'),
 ('duelo_arthur_02', 'Arthur', 'Lo sé, Lord Stark. Pero mi deber sigue siendo el mismo.')],
 'negro': [(None, '', '')],
 'despues': [('despues_del_acero_01', '', 'Ned se incorpora con dificultad. Howland permanece cerca, agotado.'),
 ('despues_del_acero_02', '', 'La entrada está libre. No intercambian explicaciones.'),
 ('despues_del_acero_02', 'Lyanna', 'Ned…')],
 'lyanna': [('lecho_de_sangre_01', 'Ned', 'Lyanna…'),
 ('lecho_de_sangre_02', 'Lyanna', 'Ned.'),
 ('lecho_de_sangre_02', 'Ned', 'Estoy aquí.'),
 ('lecho_de_sangre_03', 'Lyanna', 'Acércate.'),
 ('lecho_de_sangre_03', '', 'Ned se inclina. Las palabras de Lyanna quedan entre ellos.'),
 (None, 'Lyanna', 'Prométemelo, Ned.'), (None, 'Ned', 'Te lo prometo.')],
 'silencio': [('habitacion_silencio_01', '', 'La mano de Lyanna permanece inmóvil entre las de Ned.'),
 ('habitacion_silencio_02', 'Howland', 'Ned…'),
 ('habitacion_silencio_02', '', 'Ned permanece junto a ella, sin responder.')],
 'partida': [('partida_torre_01', 'Howland', '¿Podéis continuar?'),
 ('partida_torre_01', 'Ned', 'Tenemos que hacerlo.'),
 ('partida_torre_02', '', 'La torre queda atrás.')],
}

DIALOGOS = {clave: [(quien,texto) for _,quien,texto in planos]
            for clave,planos in CINEMATICAS.items()}

MISIONES = ['Alcanza la torre', 'Abre paso ante Oswell', 'Resiste ante Arthur',
            'Encuentra la escalera', 'Encuentra a Lyanna']
TITULO = 'Capítulo VII · Torre de la Alegría'
CARPETA_FONDOS = 'assets/backgrounds/capitulo_07'
FONDO_COMBATE = 'exterior_torre'

ZONAS = {
    'sendero': {'fondo':'sendero_torre','objetivo':MISIONES[0], 'paso':0,
                'inicio_x':150,'punto':(1628,410),'marcador_y':310,'radio':80,
                'accion':'Entrar en la torre','destino':('cine','guardia')},
    'interior': {'fondo':'interior_torre','objetivo':MISIONES[3], 'paso':3,
                'inicio_x':180,'punto':(1320,430),'marcador_y':320,'radio':90,
                'accion':'Subir las escaleras','destino':('exploracion','pasillo')},
    'pasillo': {'fondo':'pasillo_torre','objetivo':MISIONES[4], 'paso':4,
                'inicio_x':380,'punto':(1545,450),'marcador_y':105,'radio':85,
                'accion':'Entrar en la habitación','destino':('cine','lyanna')},
}
TRANSICIONES = {
    'inicio':('exploracion','sendero'), 'guardia':('combate','oswell_whent'),
    'arthur':('combate','arthur_dayne'), 'negro':('cine','despues'),
    'despues':('exploracion','interior'), 'lyanna':('cine','silencio'),
    'silencio':('cine','partida'), 'partida':('fin',None),
}
PARAMETROS = {'referencia':(1920,540), 'ancho_mundo':2, 'suelo':.87,
              'altura_actor':.26, 'velocidad_exploracion':230, 'velocidad_combate':225,
              'vida_ned':100, 'vida_oswell':100, 'vida_arthur':140,
              'pausa_dialogo':.25, 'negro':1.4}
ANIMACIONES = {'idle':'idle','walk':'walk','attack_normal':'attack',
               'attack_heavy':'attack_heavy','block':'block','hurt':'hurt','death':'defeat'}
CONTROLES = {
    'combate': ('CONTROLES DE COMBATE','Controlas a Eddard Stark',
        [('A / D o flechas','Desplazarse'),('J / K','Ataque normal / fuerte'),
         ('L / ESPACIO','Bloquear / esquivar'),('H / F1 / ENTER','Cerrar controles'),
         ('ESC','Cerrar controles')],
        'Observa la preparación del rival antes de responder.'),
    'exploracion': ('CONTROLES DE EXPLORACIÓN','Controlas a Eddard Stark',
        [('A / D o flechas','Desplazarse'),('E','Interactuar'),
         ('H / F1 / ENTER','Cerrar controles'),('ESC','Cerrar controles')],
        'Sigue las misiones. ESC fuera de esta ayuda: menú.'),
    'cine': ('CONTROLES NARRATIVOS','La Torre de la Alegría',
        [('ENTER / ESPACIO','Avanzar diálogo'),('H / F1 / ENTER','Cerrar controles'),
         ('ESC','Cerrar controles')], 'Avanza la historia cuando quieras.'),
}
