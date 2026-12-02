"""Códice de consulta libre: ninguna entrada depende del progreso de campaña.
Contenido situado durante la rebelión y el epílogo del juego.
Las descripciones de campaña siguen los guiones del proyecto.
Historia y familias: marco de la rebelión (282–283 d. C.) y epílogo.
Referencias de heráldica y contexto, sin acontecimientos posteriores:
https://westeros.org/Citadel/Heraldry/Mottoes/House
https://awoiaf.westeros.org/index.php/House
https://awoiaf.westeros.org/index.php/Robert%27s_rebellion
https://awoiaf.westeros.org/index.php/Quellon_Greyjoy
https://awoiaf.westeros.org/index.php/House_Stark
https://awoiaf.westeros.org/index.php/House_Arryn
https://awoiaf.westeros.org/index.php/House_Baratheon
https://awoiaf.westeros.org/index.php/House_Tully
https://awoiaf.westeros.org/index.php/House_Lannister
https://awoiaf.westeros.org/index.php/House_Tyrell
https://awoiaf.westeros.org/index.php/House_Martell
https://awoiaf.westeros.org/index.php/House_Greyjoy
https://awoiaf.westeros.org/index.php/House_Targaryen
https://awoiaf.westeros.org/index.php/Small_council
https://awoiaf.westeros.org/index.php/Kingsguard
https://awoiaf.westeros.org/index.php/Feudalism
https://awoiaf.westeros.org/index.php/Warden
https://awoiaf.westeros.org/index.php/Seven_Kingdoms
https://awoiaf.westeros.org/index.php/Hand_of_the_King
https://awoiaf.westeros.org/index.php/Knight
"""
CATEGORIAS = [('casas', 'Grandes casas'), ('personajes', 'Personajes'), ('lugares', 'Castillos y lugares'), ('reino', 'Reino y poder')]

ENTRADAS = [{'id': 'casas_00',
  'categoria': 'casas',
  'titulo': 'Casa Arryn',
  'subtitulo': 'Valle de Arryn',
  'secciones': [('Historia',
                 'Los Arryn descienden de los señores ándalos que conquistaron el Valle. Ser Artys '
                 'Arryn, recordado como el Caballero del Halcón, dio origen a la dinastía de los '
                 'Reyes de la Montaña y el Valle. Tras la Conquista conservaron sus tierras bajo '
                 'soberanía Targaryen. Desde el Nido de Águilas gobiernan una región protegida por '
                 'montañas y ligada a las tradiciones de la caballería.'),
                ('Señor durante la rebelión',
                 'Lord Jon Arryn, señor del Nido de Águilas, Defensor del Valle y Guardián del '
                 'Oriente. Al terminar la guerra acepta el cargo de Mano del rey Robert.'),
                ('Esposa e hijos',
                 'Jon comienza la rebelión viudo y sin hijos vivos. Durante la guerra contrae '
                 'matrimonio con Lysa Tully, hija de lord Hoster. En este período no tienen un '
                 'heredero nacido de su matrimonio.'),
                ('Familia y pupilos',
                 'Su sobrino y heredero Elbert Arryn muere por orden de Aerys. Ser Denys Arryn, '
                 'otro pariente vinculado a la sucesión, cae durante la guerra. Eddard Stark y '
                 'Robert Baratheon, sus antiguos pupilos, reciben de Jon una protección casi '
                 'paternal.'),
                ('Lema', 'Tan alto como el honor'),
                ('Blasón', 'Halcón y luna creciente blancos dentro de un aro sobre azul claro'),
                ('Sede', 'Nido de Águilas'),
                ('Durante la rebelión',
                 'Jon Arryn se niega a entregar a sus pupilos y levanta sus estandartes contra '
                 'Aerys II.')],
  'imagen': 'assets/codex/casas/casa_arryn.png'},
 {'id': 'casas_01',
  'categoria': 'casas',
  'titulo': 'Casa Baratheon',
  'subtitulo': 'Tierras de la Tormenta',
  'secciones': [('Historia',
                 'La casa nace durante la Conquista, cuando Orys Baratheon derrota al último Rey '
                 'de la Tormenta y se casa con su hija, Argella Durrandon. Orys adopta el '
                 'castillo, el venado y el lema de la antigua dinastía. Sus descendientes '
                 'gobiernan las Tierras de la Tormenta desde Bastión de Tormentas, y sus vínculos '
                 'matrimoniales con los Targaryen unen también sus linajes.'),
                ('Señor durante la rebelión',
                 'Lord Robert Baratheon, señor de Bastión de Tormentas tras la muerte de su padre, '
                 'Steffon. La victoria rebelde lo convierte en rey al final de la campaña.'),
                ('Padres y hermanos',
                 'Hijo de lord Steffon Baratheon y lady Cassana Estermont, fallecidos antes de la '
                 'rebelión. Sus hermanos menores son Stannis, encargado de defender Bastión de '
                 'Tormentas, y Renly, todavía un niño.'),
                ('Prometida y descendencia',
                 'Robert está prometido a Lyanna Stark al comenzar el conflicto. Mya Piedra es su '
                 'hija natural, nacida en el Valle antes de la guerra. En el epílogo acepta el '
                 'compromiso con Cersei Lannister; aún no se presentan hijos de esa unión.'),
                ('Lema', 'Nuestra es la furia'),
                ('Blasón', 'Venado negro coronado sobre oro'),
                ('Sede', 'Bastión de Tormentas'),
                ('Durante la rebelión',
                 'Robert encabeza la rebelión. Sus hermanos Stannis y Renly permanecen en Bastión '
                 'de Tormentas durante el asedio.')],
  'imagen': 'assets/codex/casas/casa_baratheon.png'},
 {'id': 'casas_02',
  'categoria': 'casas',
  'titulo': 'Casa Greyjoy',
  'subtitulo': 'Islas del Hierro',
  'secciones': [('Historia',
                 'Los Greyjoy proceden de los antiguos linajes de las Islas del Hierro, cuya '
                 'fuerza se apoya en sus capitanes y barcos. Tras la caída de Harren el Negro, los '
                 'isleños eligen a Vickon Greyjoy para gobernarlos bajo la autoridad de Aegon el '
                 'Conquistador. Desde Pyke, la casa conserva el culto al Dios Ahogado y una '
                 'tradición de independencia frente a los señores del continente.'),
                ('Señor durante la rebelión',
                 'Lord Quellon Greyjoy, señor de las Islas del Hierro y lord Segador de Pyke. Su '
                 'muerte al final de la guerra da paso a su primogénito superviviente, Balon.'),
                ('Esposa e hijos de Quellon',
                 'Su tercera esposa pertenece a la Casa Piper; su hijo es Robin. De su anterior '
                 'matrimonio con una Sunderly proceden Balon, Euron, Victarion y Aeron. Otro hijo '
                 'de ese matrimonio, Urrigon, había muerto antes de la rebelión.'),
                ('La rama de Balon',
                 'Balon está casado con Alannys Harlaw. Sus hijos son Rodrik, Maron, Asha y Theon, '
                 'aún jóvenes en este período.'),
                ('Lema', 'Nosotros no sembramos'),
                ('Blasón', 'Kraken dorado sobre negro'),
                ('Sede', 'Pyke'),
                ('Durante la rebelión',
                 'Su poder procede del mar y de las flotas isleñas. Quellon Greyjoy interviene al '
                 'final de la rebelión contra partidarios de la Corona; la casa no tiene una '
                 'secuencia propia en esta campaña.')],
  'imagen': 'assets/codex/casas/casa_greyjoy.png'},
 {'id': 'casas_03',
  'categoria': 'casas',
  'titulo': 'Casa Lannister',
  'subtitulo': 'Tierras del Oeste',
  'secciones': [('Historia',
                 'Los Lannister remontan su origen a Lann el Astuto, que según las leyendas obtuvo '
                 'Roca Casterly mediante engaños. Sus descendientes reinaron en el Oeste hasta '
                 'someterse a Aegon tras el Campo de Fuego. El oro de sus tierras sostiene su '
                 'riqueza y su influencia. Bajo Tywin, la casa ha recuperado una autoridad que '
                 'había quedado debilitada durante el gobierno de su padre, Tytos.'),
                ('Señor durante la rebelión',
                 'Lord Tywin Lannister, señor de Roca Casterly, Escudo de Lannisport y Guardián '
                 'del Occidente. Fue Mano de Aerys II antes de retirarse de la corte.'),
                ('Esposa e hijos',
                 'Viudo de lady Joanna Lannister, fallecida al dar a luz a Tyrion. Sus hijos son '
                 'los mellizos Cersei y Jaime, y el menor, Tyrion. Jaime sirve en la Guardia Real; '
                 'Cersei queda vinculada al nuevo rey mediante el compromiso acordado al final de '
                 'la campaña.'),
                ('Hermanos',
                 'Kevan, Genna, Tygett y Gerion Lannister. Kevan es uno de los apoyos más cercanos '
                 'de Tywin en los asuntos de la casa.'),
                ('Lema', '¡Oye mi rugido!'),
                ('Blasón', 'León dorado sobre carmesí'),
                ('Sede', 'Roca Casterly'),
                ('Durante la rebelión',
                 'Tywin permanece al margen durante buena parte del conflicto. Su entrada en la '
                 'capital precipita la caída de Desembarco del Rey.')],
  'imagen': 'assets/codex/casas/casa_lannister.png'},
 {'id': 'casas_04',
  'categoria': 'casas',
  'titulo': 'Casa Martell',
  'subtitulo': 'Dorne',
  'secciones': [('Historia',
                 'La casa Nymeros Martell une la antigua sangre de los Martell con la herencia '
                 'rhoynar de Nymeria. Su matrimonio con Mors Martell permitió reunir Dorne bajo '
                 'una misma autoridad. Los príncipes dornienses resistieron la Conquista y '
                 'conservaron su independencia hasta incorporarse a los Siete Reinos mediante '
                 'pactos matrimoniales. En Dorne, la herencia favorece al primogénito sin '
                 'distinguir entre hijo e hija.'),
                ('Señor durante la rebelión',
                 'El príncipe Doran Nymeros Martell, señor de Lanza del Sol y príncipe de Dorne. '
                 'Su título es principesco, no el de lord de una provincia.'),
                ('Esposa e hijos',
                 'Casado con Mellario de Norvos. Durante la rebelión sus hijos son Arianne, la '
                 'primogénita y heredera, y Quentyn. Ambos son niños.'),
                ('Hermanos y sobrinos',
                 'Sus hermanos son Elia, esposa de Rhaegar Targaryen, y Oberyn Martell. Elia y '
                 'Rhaegar tienen dos hijos pequeños, Rhaenys y Aegon; ese matrimonio vincula a los '
                 'Martell con la familia real.'),
                ('Lema', 'Nunca doblegado, nunca roto'),
                ('Blasón', 'Sol rojo atravesado por una lanza dorada sobre naranja'),
                ('Sede', 'Lanza del Sol'),
                ('Durante la rebelión',
                 'El matrimonio de Elia Martell con Rhaegar vincula a Dorne con la dinastía '
                 'Targaryen. Fuerzas dornienses apoyan al ejército realista.')],
  'imagen': 'assets/codex/casas/casa_martell.png'},
 {'id': 'casas_05',
  'categoria': 'casas',
  'titulo': 'Casa Stark',
  'subtitulo': 'El Norte',
  'secciones': [('Historia',
                 'Los Stark son un linaje de los Primeros Hombres que atribuye su fundación a '
                 'Brandon el Constructor. Durante siglos gobernaron como Reyes del Invierno desde '
                 'Invernalia. Torrhen Stark renunció a su corona ante Aegon el Conquistador para '
                 'preservar a su pueblo. Desde entonces la casa gobierna el Norte, donde conserva '
                 'el culto a los antiguos dioses y una estrecha relación con la Guardia de la '
                 'Noche.'),
                ('Señor durante la rebelión',
                 'Lord Rickard Stark gobierna al comenzar la crisis. Tras su ejecución y la muerte '
                 'de su heredero Brandon, Eddard hereda Invernalia y el título de Guardián del '
                 'Norte.'),
                ('La familia de Rickard',
                 'Rickard y Lyarra Stark son los padres de Brandon, Eddard, Lyanna y Benjen. '
                 'Brandon muere en la capital; Lyanna es la hermana a la que Ned busca durante la '
                 'campaña. Benjen es el menor de los cuatro.'),
                ('La familia de Eddard',
                 'Eddard se casa durante la guerra con Catelyn Tully, antes prometida de Brandon. '
                 'Su primogénito, Robb, nace en ese período. Al regresar de Dorne, Ned presenta al '
                 'pequeño Jon Nieve como su hijo y lo lleva consigo al Norte.'),
                ('Lema', 'Se acerca el invierno'),
                ('Blasón', 'Cabeza de lobo huargo gris sobre beige y verde'),
                ('Sede', 'Invernalia'),
                ('Durante la rebelión',
                 'Las ejecuciones de Rickard y Brandon Stark ponen a la familia en el centro de la '
                 'crisis. Eddard reúne a los norteños y combate junto a Robert.')],
  'imagen': 'assets/codex/casas/casa_stark.png'},
 {'id': 'casas_06',
  'categoria': 'casas',
  'titulo': 'Casa Targaryen',
  'subtitulo': 'Tierras de la Corona',
  'secciones': [('Historia',
                 'Originarios de Valyria, los Targaryen se establecieron en Rocadragón antes de la '
                 'Maldición que destruyó su tierra natal. Aegon y sus hermanas Visenya y Rhaenys '
                 'conquistaron gran parte de Poniente con sus dragones y fundaron la dinastía del '
                 'Trono de Hierro. Casi tres siglos después, sin dragones vivos que sostengan su '
                 'poder, la Corona depende de sus ejércitos, matrimonios y juramentos de lealtad.'),
                ('Cabeza de la casa durante la rebelión',
                 'El rey Aerys II Targaryen, señor de los Siete Reinos y Protector del Reino. Su '
                 'hijo Rhaegar es el príncipe heredero y príncipe de Rocadragón.'),
                ('Esposa e hijos del rey',
                 'Aerys está casado con su hermana Rhaella. Rhaegar y el joven Viserys son sus '
                 'hijos vivos al comenzar la rebelión.'),
                ('La familia del heredero',
                 'Rhaegar está casado con la princesa Elia Martell. Sus hijos son Rhaenys y Aegon. '
                 'La presencia de Elia y los pequeños en la capital adquiere un peso decisivo '
                 'durante el desenlace de la guerra.'),
                ('Lema', 'Fuego y sangre'),
                ('Blasón', 'Dragón rojo de tres cabezas sobre negro'),
                ('Sede', 'Rocadragón; corte en la Fortaleza Roja'),
                ('Durante la rebelión',
                 'Aerys II ocupa el Trono de Hierro al comenzar la rebelión. Su hijo Rhaegar '
                 'dirige las fuerzas reales en el Tridente.')],
  'imagen': 'assets/codex/casas/casa_targaryen.png'},
 {'id': 'casas_07',
  'categoria': 'casas',
  'titulo': 'Casa Tully',
  'subtitulo': 'Tierras de los Ríos',
  'secciones': [('Historia',
                 'Los Tully fueron señores de Aguasdulces mucho antes de gobernar las Tierras de '
                 'los Ríos. Durante la Conquista, Edmyn Tully se alzó contra Harren el Negro y '
                 'apoyó a Aegon. Como recompensa recibió la autoridad sobre los señores del '
                 'Tridente. Su posición exige mantener alianzas entre casas poderosas de una '
                 'región abierta, atravesada por ríos y expuesta al paso de ejércitos.'),
                ('Señor durante la rebelión',
                 'Lord Hoster Tully, señor de Aguasdulces y señor supremo del Tridente. Su apoyo '
                 'une a los ribereños con Stark, Arryn y Baratheon.'),
                ('Esposa e hijos',
                 'Viudo de lady Minisa Whent. Sus hijos supervivientes son Catelyn, Lysa y Edmure, '
                 'el heredero. Durante la guerra, Catelyn se casa con Eddard Stark y Lysa con Jon '
                 'Arryn, estrechando los vínculos de la alianza rebelde.'),
                ('Hermano y nieto',
                 'Ser Brynden Tully, llamado el Pez Negro, es el hermano menor de Hoster. Robb '
                 'Stark, hijo de Catelyn y Eddard, nace durante la guerra y es nieto del señor de '
                 'Aguasdulces.'),
                ('Lema', 'Familia, deber, honor'),
                ('Blasón', 'Trucha plateada sobre ondas rojas y azules'),
                ('Sede', 'Aguasdulces'),
                ('Durante la rebelión',
                 'Hoster Tully aporta hombres a la alianza rebelde. Las Tierras de los Ríos son '
                 'escenario de encuentros decisivos de la campaña.')],
  'imagen': 'assets/codex/casas/casa_tully.png'},
 {'id': 'casas_08',
  'categoria': 'casas',
  'titulo': 'Casa Tyrell',
  'subtitulo': 'El Dominio',
  'secciones': [('Historia',
                 'Los Tyrell fueron mayordomos hereditarios de los reyes Gardener de Altojardín. '
                 'Cuando la dinastía real del Dominio pereció en el Campo de Fuego, Harlan Tyrell '
                 'entregó el castillo a Aegon el Conquistador. Aegon lo confirmó como señor de '
                 'Altojardín y le concedió autoridad sobre el Dominio. La fertilidad de sus '
                 'tierras y sus numerosas casas vasallas sostienen uno de los mayores poderes '
                 'militares de Poniente.'),
                ('Señor durante la rebelión',
                 'Lord Mace Tyrell, señor de Altojardín y Guardián del Sur. Permanece del lado de '
                 'Aerys y dirige el cerco de Bastión de Tormentas.'),
                ('Esposa e hijos',
                 'Casado con lady Alerie Hightower. Sus hijos Willas, el heredero, Garlan y Loras '
                 'son todavía niños; Loras nace al comienzo del conflicto. Su hija Margaery nace '
                 'en el año final de la rebelión.'),
                ('Madre y hermanas',
                 'Lady Olenna Redwyne, viuda de Luthor Tyrell, es la madre de Mace. Sus hermanas '
                 'son Mina, casada con Paxter Redwyne, y Janna, casada con Jon Fossoway. Estas '
                 'uniones refuerzan sus vínculos con otras familias del Dominio.'),
                ('Lema', 'Crecer fuerte'),
                ('Blasón', 'Rosa dorada sobre verde'),
                ('Sede', 'Altojardín'),
                ('Durante la rebelión',
                 'La casa sostiene la causa de Aerys II. Mace Tyrell dirige el cerco terrestre de '
                 'Bastión de Tormentas, acompañado por el bloqueo naval Redwyne.')],
  'imagen': 'assets/codex/casas/casa_tyrell.png'},
 {'id': 'lugares_09',
  'categoria': 'lugares',
  'titulo': 'Aguasdulces',
  'subtitulo': 'Tierras de los Ríos',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Tully'),
                ('Descripción',
                 'Sede de Hoster Tully, vinculada a los ríos Piedra Caída y Forca Roja. Es el '
                 'centro del poder de sus aliados ribereños.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_10',
  'categoria': 'lugares',
  'titulo': 'Altojardín',
  'subtitulo': 'El Dominio',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Tyrell'),
                ('Descripción',
                 'Sede de los Tyrell y centro de su dominio sobre una región fértil. La casa reúne '
                 'las fuerzas que asedian Bastión de Tormentas.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_11',
  'categoria': 'lugares',
  'titulo': 'Bastión de Tormentas',
  'subtitulo': 'Tierras de la Tormenta',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Baratheon'),
                ('Descripción',
                 'Fortaleza costera defendida por Stannis durante el cerco Tyrell. Sus murallas, '
                 'patio, almacén y acceso marítimo forman parte del capítulo VI.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_12',
  'categoria': 'lugares',
  'titulo': 'Desembarco del Rey',
  'subtitulo': 'Tierras de la Corona',
  'secciones': [('Tipo', 'Ciudad'),
                ('Vínculo', 'Capital de los Siete Reinos'),
                ('Descripción',
                 'Ciudad de la corte y de la Fortaleza Roja. El capítulo V recorre sus accesos y '
                 'calles durante la entrada de las fuerzas Lannister.')],
  'tipo': 'Ciudad'},
 {'id': 'lugares_13',
  'categoria': 'lugares',
  'titulo': 'El Tridente',
  'subtitulo': 'Tierras de los Ríos',
  'secciones': [('Tipo', 'Río y campo de batalla'),
                ('Vínculo', 'Escenario del duelo de Robert y Rhaegar'),
                ('Descripción',
                 'Sistema fluvial que da nombre a la batalla decisiva del capítulo IV. El combate '
                 'de Robert y Rhaegar se desarrolla en uno de sus vados.')],
  'tipo': 'Río y campo de batalla'},
 {'id': 'lugares_14',
  'categoria': 'lugares',
  'titulo': 'Fortaleza Roja',
  'subtitulo': 'Desembarco del Rey',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Sede de la corte real'),
                ('Descripción',
                 'Castillo que alberga el Trono de Hierro. Es escenario de la caída de Aerys, el '
                 'encuentro de Ned con Jaime y la coronación de Robert.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_15',
  'categoria': 'lugares',
  'titulo': 'Harrenhal',
  'subtitulo': 'Tierras de los Ríos',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Whent durante el torneo'),
                ('Descripción',
                 'Enorme castillo donde se celebra el torneo del primer capítulo. Reúne a los '
                 'personajes antes de la rebelión y de la elección de Lyanna como reina del amor y '
                 'la belleza.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_16',
  'categoria': 'lugares',
  'titulo': 'Invernalia',
  'subtitulo': 'El Norte',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Stark'),
                ('Descripción',
                 'Sede ancestral de los Stark. Representa el hogar al que Eddard desea regresar al '
                 'final de la campaña.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_17',
  'categoria': 'lugares',
  'titulo': 'Lanza del Sol',
  'subtitulo': 'Dorne',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Martell'),
                ('Descripción',
                 'Sede principesca de los Martell. Permite conocer a la casa de Elia aunque la '
                 'campaña no viaje a esta fortaleza.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_18',
  'categoria': 'lugares',
  'titulo': 'Nido de Águilas',
  'subtitulo': 'Valle de Arryn',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Arryn'),
                ('Descripción',
                 'Fortaleza de montaña y sede de Jon Arryn. En ella Robert y Eddard reciben '
                 'noticias de la crisis y se plantea la negativa a someterse a Aerys.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_19',
  'categoria': 'lugares',
  'titulo': 'Puerto Gaviota',
  'subtitulo': 'Valle de Arryn',
  'secciones': [('Tipo', 'Ciudad'),
                ('Vínculo', 'Puerto del Valle'),
                ('Descripción',
                 'Ciudad portuaria vinculada a los primeros combates de la rebelión en el Valle. '
                 'La campaña la utiliza en el desarrollo del capítulo II.')],
  'tipo': 'Ciudad'},
 {'id': 'lugares_20',
  'categoria': 'lugares',
  'titulo': 'Pyke',
  'subtitulo': 'Islas del Hierro',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Greyjoy'),
                ('Descripción',
                 'Fortaleza insular de los Greyjoy, asentada sobre rocas separadas por el mar. Su '
                 'ficha está disponible aunque no aparezca como escenario.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_21',
  'categoria': 'lugares',
  'titulo': 'Roca Casterly',
  'subtitulo': 'Tierras del Oeste',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Lannister'),
                ('Descripción',
                 'Sede de los Lannister, construida en una enorme formación rocosa sobre la costa. '
                 'Su riqueza sostiene el poder de Tywin.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_22',
  'categoria': 'lugares',
  'titulo': 'Rocadragón',
  'subtitulo': 'Tierras de la Corona',
  'secciones': [('Tipo', 'Castillo'),
                ('Vínculo', 'Casa Targaryen'),
                ('Descripción',
                 'Fortaleza isleña y sede ancestral de los Targaryen en Poniente. Se distingue de '
                 'la Fortaleza Roja, donde se encuentra la corte de Aerys.')],
  'tipo': 'Castillo'},
 {'id': 'lugares_23',
  'categoria': 'lugares',
  'titulo': 'Septo de Piedra',
  'subtitulo': 'Tierras de los Ríos',
  'secciones': [('Tipo', 'Ciudad'),
                ('Vínculo', 'Escenario de las Campanas'),
                ('Descripción',
                 'Ciudad donde Robert encuentra refugio mientras los realistas lo buscan. El '
                 'repique de sus campanas acompaña la llegada de sus aliados.')],
  'tipo': 'Ciudad'},
 {'id': 'lugares_24',
  'categoria': 'lugares',
  'titulo': 'Torre de la Alegría',
  'subtitulo': 'Dorne',
  'secciones': [('Tipo', 'Torre'),
                ('Vínculo', 'Custodiada por la Guardia Real'),
                ('Descripción',
                 'Torre donde Ned busca a Lyanna. Arthur Dayne, Gerold Hightower y Oswell Whent '
                 'mantienen su puesto por encargo de Rhaegar.')],
  'tipo': 'Torre'},
 {'id': 'lugares_25',
  'categoria': 'lugares',
  'titulo': 'Vado Ceniza',
  'subtitulo': 'El Dominio',
  'secciones': [('Tipo', 'Localidad'),
                ('Vínculo', 'Escenario de una derrota rebelde'),
                ('Descripción',
                 'La narración recuerda aquí el revés de Robert frente a las fuerzas de Randyll '
                 'Tarly.')],
  'tipo': 'Localidad'},
 {'id': 'personajes_26',
  'categoria': 'personajes',
  'titulo': 'Aerys II Targaryen',
  'subtitulo': 'Casa Targaryen',
  'secciones': [('Título o función', 'Rey de los Siete Reinos'),
                ('Historia en la campaña',
                 'Conocido como el Rey Loco. Sus decisiones y ejecuciones agravan la ruptura con '
                 'las grandes casas. En la caída de la capital ordena a Rossart ejecutar su plan '
                 'de fuego valyrio.')],
  'sprite': 'assets/characters/aerys/idle/idle_01.png'},
 {'id': 'personajes_27',
  'categoria': 'personajes',
  'titulo': 'Arthur Dayne',
  'subtitulo': 'Casa Dayne',
  'secciones': [('Título o función', 'Ser Arthur; Espada del Amanecer'),
                ('Historia en la campaña',
                 'Caballero de la Guardia Real apostado en la Torre de la Alegría. Explica que '
                 'Rhaegar les encomendó permanecer allí. Él y lord Stark se tratan con respeto '
                 'antes de enfrentarse.')],
  'sprite': 'assets/characters/arthur_dayne/idle/idle_01.png'},
 {'id': 'personajes_28',
  'categoria': 'personajes',
  'titulo': 'Barristan Selmy',
  'subtitulo': 'Casa Selmy',
  'secciones': [('Título o función', 'Caballero de la Guardia Real'),
                ('Historia en la campaña',
                 'Guerrero respetado por su habilidad y lealtad. Combate por la Corona en el '
                 'Tridente. Robert reconoce su valor y ordena que reciba asistencia.')],
  'sprite': 'assets/characters/barristan_selmy/mounted/idle_01.png'},
 {'id': 'personajes_29',
  'categoria': 'personajes',
  'titulo': 'Brandon Stark',
  'subtitulo': 'Casa Stark',
  'secciones': [('Título o función', 'Heredero de Invernalia al inicio'),
                ('Historia en la campaña',
                 'Hermano mayor de Eddard y Lyanna. Acude a la capital para exigir respuestas por '
                 'su hermana. Aerys ordena su muerte y la de su padre.')],
  'sprite': 'assets/characters/brandon/idle/idle_01.png'},
 {'id': 'personajes_30',
  'categoria': 'personajes',
  'titulo': 'Capitán de Bastión',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Oficial de la guarnición que informa a Stannis sobre la defensa, los relevos y '
                 'las provisiones.')],
  'sprite': 'assets/characters/capitan_bastion/idle/idle_01.png'},
 {'id': 'personajes_31',
  'categoria': 'personajes',
  'titulo': 'Capitán Lannister',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Oficial que transmite y ejecuta las órdenes de Tywin durante la ocupación de la '
                 'capital.')],
  'sprite': 'assets/characters/capitan_lannister/idle/idle_01.png'},
 {'id': 'personajes_32',
  'categoria': 'personajes',
  'titulo': 'Capitán realista',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Oficial enemigo al que Robert se enfrenta en la campaña de las Campanas. Su '
                 'derrota permite abrir paso entre las fuerzas de Connington.')],
  'sprite': 'assets/characters/capitan_targaryen/idle/idle_01.png'},
 {'id': 'personajes_33',
  'categoria': 'personajes',
  'titulo': 'Cersei Lannister',
  'subtitulo': 'Casa Lannister',
  'secciones': [('Título o función', 'Hija de Tywin'),
                ('Historia en la campaña',
                 'Su padre propone unirla en matrimonio con Robert. El nuevo rey consulta con Jon '
                 'Arryn antes de aceptar el compromiso.')],
  'imagen': 'assets/codex/personajes/cersei.png'},
 {'id': 'personajes_34',
  'categoria': 'personajes',
  'titulo': 'Comerciante',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Civil que representa la vida cotidiana de los habitantes, alterada por la guerra '
                 'y el paso de los ejércitos.')],
  'sprite': 'assets/characters/comerciante/idle/idle_01.png'},
 {'id': 'personajes_35',
  'categoria': 'personajes',
  'titulo': 'Compañeros norteños',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Cinco hombres del Norte acompañan a Eddard y Howland hasta la Torre de la '
                 'Alegría. Comparten el peligro del viaje y del enfrentamiento con la Guardia '
                 'Real.')],
  'sprite': 'assets/characters/companero_norte_01/idle/idle_01.png'},
 {'id': 'personajes_36',
  'categoria': 'personajes',
  'titulo': 'Davos',
  'subtitulo': 'Sin casa noble al comienzo',
  'secciones': [('Título o función', 'Contrabandista; nombrado caballero'),
                ('Historia en la campaña',
                 'Atraviesa el bloqueo con alimentos para Bastión de Tormentas. Su llegada permite '
                 'alimentar a los defensores. Stannis reconoce su servicio y le concede el título '
                 'de caballero.')],
  'imagen': 'assets/codex/personajes/davos.png'},
 {'id': 'personajes_37',
  'categoria': 'personajes',
  'titulo': 'Defensores de Bastión',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Soldados que mantienen los muros pese al hambre y el agotamiento del asedio.')],
  'sprite': 'assets/characters/defensor_bastion/idle/idle_01.png'},
 {'id': 'personajes_38',
  'categoria': 'personajes',
  'titulo': 'Eddard Stark',
  'subtitulo': 'Casa Stark',
  'secciones': [('Título o función', 'Señor de Invernalia'),
                ('Historia en la campaña',
                 'Pupilo de Jon Arryn y amigo de Robert. Tras la muerte de su padre y su hermano, '
                 'asume el mando del Norte. Participa en la rebelión y viaja a la Torre de la '
                 'Alegría para encontrar a Lyanna. En el epílogo presenta a Jon como su hijo.')],
  'sprite': 'assets/characters/eddard/idle/idle_01.png'},
 {'id': 'personajes_39',
  'categoria': 'personajes',
  'titulo': 'Elia Martell',
  'subtitulo': 'Casa Martell',
  'secciones': [('Título o función', 'Princesa de Dorne; esposa de Rhaegar'),
                ('Historia en la campaña',
                 'Madre de los hijos de Rhaegar. La narración del torneo señala cómo el príncipe '
                 'pasa de largo ante ella. El capítulo de la caída de la capital aborda el destino '
                 'de su familia.')],
  'imagen': 'assets/codex/personajes/elia_martell.png'},
 {'id': 'personajes_40',
  'categoria': 'personajes',
  'titulo': 'Encargado del almacén',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Responsable del recuento y reparto de las provisiones de Bastión de Tormentas.')],
  'sprite': 'assets/characters/encargado_almacen/idle/idle_01.png'},
 {'id': 'personajes_41',
  'categoria': 'personajes',
  'titulo': 'Gerold Hightower',
  'subtitulo': 'Casa Hightower',
  'secciones': [('Título o función', 'Lord comandante de la Guardia Real'),
                ('Historia en la campaña',
                 'Conocido como el Toro Blanco. Permanece junto a Arthur y Oswell en la Torre de '
                 'la Alegría, fiel al deber que recibió.')],
  'sprite': 'assets/characters/gerold_hightower/idle/idle_01.png'},
 {'id': 'personajes_42',
  'categoria': 'personajes',
  'titulo': 'Habitantes de Septo de Piedra',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Civiles con los que Robert puede hablar durante su búsqueda de refugio y el '
                 'avance por la ciudad.')],
  'sprite': 'assets/characters/habitante_1/idle/idle_01.png'},
 {'id': 'personajes_43',
  'categoria': 'personajes',
  'titulo': 'Hoster Tully',
  'subtitulo': 'Casa Tully',
  'secciones': [('Título o función', 'Señor de Aguasdulces'),
                ('Historia en la campaña',
                 'Uno de los grandes señores de la alianza rebelde. En el capítulo de las Campanas '
                 'coordina el apoyo de sus hombres a Robert y Eddard.')],
  'sprite': 'assets/characters/hoster/idle/idle_01.png'},
 {'id': 'personajes_44',
  'categoria': 'personajes',
  'titulo': 'Howland Reed',
  'subtitulo': 'Casa Reed',
  'secciones': [('Título o función', 'Aliado de Eddard'),
                ('Historia en la campaña',
                 'Señor de los lacustres y compañero de Ned. En el capítulo VII aparece en las '
                 'cinemáticas. Regresa de la torre y acompaña a Ned y al pequeño Jon en el viaje '
                 'hacia el norte.')],
  'sprite': 'assets/characters/howland/idle/idle_01.png'},
 {'id': 'personajes_45',
  'categoria': 'personajes',
  'titulo': 'Jaime Lannister',
  'subtitulo': 'Casa Lannister',
  'secciones': [('Título o función', 'Caballero de la Guardia Real'),
                ('Historia en la campaña',
                 'Hijo de Tywin, al servicio de Aerys II. Se enfrenta al plan de incendiar la '
                 'capital, detiene a Rossart y mata al rey. Ned lo encuentra junto al Trono de '
                 'Hierro.')],
  'sprite': 'assets/characters/jaime/idle/idle_01.png'},
 {'id': 'personajes_46',
  'categoria': 'personajes',
  'titulo': 'Jon Arryn',
  'subtitulo': 'Casa Arryn',
  'secciones': [('Título o función', 'Señor del Nido de Águilas; Mano del Rey'),
                ('Historia en la campaña',
                 'Cría a Eddard y Robert como pupilos. Su negativa a entregarlos a Aerys II inicia '
                 'el levantamiento del Valle. En el epílogo acepta servir como Mano de Robert y lo '
                 'aconseja sobre el compromiso con Cersei.')],
  'sprite': 'assets/characters/jon_arryn/idle/idle_01.png'},
 {'id': 'personajes_47',
  'categoria': 'personajes',
  'titulo': 'Jon Connington',
  'subtitulo': 'Casa Connington',
  'secciones': [('Título o función', 'Comandante realista'),
                ('Historia en la campaña',
                 'Defiende la causa de Aerys y dirige la búsqueda de Robert en Septo de Piedra. El '
                 'jugador combate a su guardia; Connington consigue retirarse.')],
  'sprite': 'assets/characters/connington/retreat/retreat_01.png'},
 {'id': 'personajes_48',
  'categoria': 'personajes',
  'titulo': 'Jon Nieve',
  'subtitulo': 'Presentado como hijo de Eddard',
  'secciones': [('Título o función', 'Recién nacido'),
                ('Historia en la campaña',
                 'Ned regresa con él y lo presenta a Robert como su hijo. Howland ayuda a cuidarlo '
                 'antes de la partida. El niño viaja con Ned al norte; el códice no revela otra '
                 'ascendencia.')],
  'imagen': 'assets/codex/personajes/jon_nieve.png'},
 {'id': 'personajes_49',
  'categoria': 'personajes',
  'titulo': 'Lyanna Stark',
  'subtitulo': 'Casa Stark',
  'secciones': [('Título o función', 'Hermana de Eddard'),
                ('Historia en la campaña',
                 'Prometida de Robert. En Harrenhal recibe de Rhaegar la corona de reina del amor '
                 'y la belleza. Su desaparición está en el origen del conflicto. Ned la encuentra '
                 'al final del capítulo VII.')],
  'sprite': 'assets/characters/lyanna/idle/idle_01.png'},
 {'id': 'personajes_50',
  'categoria': 'personajes',
  'titulo': 'Mace Tyrell',
  'subtitulo': 'Casa Tyrell',
  'secciones': [('Título o función', 'Señor de Altojardín'),
                ('Historia en la campaña',
                 'Dirige el asedio de Bastión de Tormentas por tierra. La llegada de Eddard tras '
                 'la caída de la capital conduce al levantamiento del cerco.')],
  'imagen': 'assets/codex/personajes/mace_tyrell.png'},
 {'id': 'personajes_51',
  'categoria': 'personajes',
  'titulo': 'Mensajero Lannister',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Comunica novedades al mando Lannister durante la marcha y la caída de Desembarco '
                 'del Rey.')],
  'sprite': 'assets/characters/mensajero_lannister/idle/idle_01.png'},
 {'id': 'personajes_52',
  'categoria': 'personajes',
  'titulo': 'Oficiales y exploradores Tyrell',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Informan a Mace sobre la situación del cerco y la llegada de Eddard.')],
  'imagen': 'assets/codex/personajes/oficial_tyrell.png'},
 {'id': 'personajes_53',
  'categoria': 'personajes',
  'titulo': 'Oswell Whent',
  'subtitulo': 'Casa Whent',
  'secciones': [('Título o función', 'Caballero de la Guardia Real'),
                ('Historia en la campaña',
                 'Uno de los tres guardias que custodian la Torre de la Alegría. El capítulo VII '
                 'presenta su enfrentamiento con Eddard.')],
  'sprite': 'assets/characters/oswell_whent/idle/idle_01.png'},
 {'id': 'personajes_54',
  'categoria': 'personajes',
  'titulo': 'Pycelle',
  'subtitulo': 'Ciudadela; corte real',
  'secciones': [('Título o función', 'Gran maestre'),
                ('Historia en la campaña',
                 'Consejero de Aerys II. En la crisis de Desembarco del Rey defiende que se '
                 'permita entrar a las fuerzas de Tywin.')],
  'sprite': 'assets/characters/pycelle/idle/idle_01.png'},
 {'id': 'personajes_55',
  'categoria': 'personajes',
  'titulo': 'Randyll Tarly',
  'subtitulo': 'Casa Tarly',
  'secciones': [('Título o función', 'Comandante del Dominio'),
                ('Historia en la campaña',
                 'La narración lo identifica como el comandante realista que detiene el avance de '
                 'Robert en Vado Ceniza.')],
  'imagen': 'assets/codex/personajes/randyll_tarly.png'},
 {'id': 'personajes_56',
  'categoria': 'personajes',
  'titulo': 'Renly Baratheon',
  'subtitulo': 'Casa Baratheon',
  'secciones': [('Título o función', 'Hermano menor de Robert y Stannis'),
                ('Historia en la campaña',
                 'Todavía un niño durante la rebelión. Permanece en Bastión de Tormentas y sufre '
                 'el hambre del asedio junto a la guarnición.')],
  'sprite': 'assets/characters/renly/idle/idle_01.png'},
 {'id': 'personajes_57',
  'categoria': 'personajes',
  'titulo': 'Rhaegar Targaryen',
  'subtitulo': 'Casa Targaryen',
  'secciones': [('Título o función', 'Príncipe heredero'),
                ('Historia en la campaña',
                 'Hijo de Aerys II y esposo de Elia Martell. Destaca en el torneo de Harrenhal. Su '
                 'relación con Lyanna altera el equilibrio político; más tarde se enfrenta a '
                 'Robert en el Tridente.')],
  'sprite': 'assets/characters/rhaegar/idle/idle_01.png'},
 {'id': 'personajes_58',
  'categoria': 'personajes',
  'titulo': 'Rickard Stark',
  'subtitulo': 'Casa Stark',
  'secciones': [('Título o función', 'Señor de Invernalia al inicio'),
                ('Historia en la campaña',
                 'Padre de Brandon, Eddard, Lyanna y Benjen. Su ejecución por orden de Aerys forma '
                 'parte del desencadenamiento de la rebelión.')],
  'imagen': 'assets/codex/personajes/rickard_stark.png'},
 {'id': 'personajes_59',
  'categoria': 'personajes',
  'titulo': 'Robert Baratheon',
  'subtitulo': 'Casa Baratheon',
  'secciones': [('Título o función', 'Señor de Bastión de Tormentas; nuevo rey'),
                ('Historia en la campaña',
                 'Guerrero de gran fuerza, amigo de Eddard y antiguo pupilo de Jon Arryn. Su '
                 'rebelión lo enfrenta a la dinastía Targaryen. Empuña un martillo de guerra y '
                 'derrota a Rhaegar en el Tridente.')],
  'sprite': 'assets/characters/robert/idle/idle_01.png'},
 {'id': 'personajes_60',
  'categoria': 'personajes',
  'titulo': 'Rossart',
  'subtitulo': 'Gremio de Alquimistas',
  'secciones': [('Título o función', 'Piromante al servicio de Aerys'),
                ('Historia en la campaña',
                 'Recibe la orden de ejecutar el plan de fuego valyrio. Jaime debe impedir que '
                 'llegue a cumplirla durante la caída de la capital.')],
  'sprite': 'assets/characters/rossart/idle/idle_01.png'},
 {'id': 'personajes_61',
  'categoria': 'personajes',
  'titulo': 'Soldados Lannister',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Tropas de las Tierras del Oeste que participan en la entrada y ocupación de la '
                 'capital.')],
  'sprite': 'assets/characters/soldado_lannister/idle/idle_01.png'},
 {'id': 'personajes_62',
  'categoria': 'personajes',
  'titulo': 'Stannis Baratheon',
  'subtitulo': 'Casa Baratheon',
  'secciones': [('Título o función', 'Defensor de Bastión de Tormentas'),
                ('Historia en la campaña',
                 'Hermano de Robert. Mantiene el castillo durante el asedio Tyrell, administra las '
                 'escasas provisiones y protege a Renly. Recibe la ayuda de Davos.')],
  'sprite': 'assets/characters/stannis/idle/idle_01.png'},
 {'id': 'personajes_63',
  'categoria': 'personajes',
  'titulo': 'Tripulación de Davos',
  'subtitulo': 'Personajes secundarios',
  'secciones': [('Papel en el juego',
                 'Ayuda a llevar la embarcación y sus alimentos a través del bloqueo.')],
  'imagen': 'assets/codex/personajes/tripulante_davos.png'},
 {'id': 'personajes_64',
  'categoria': 'personajes',
  'titulo': 'Tywin Lannister',
  'subtitulo': 'Casa Lannister',
  'secciones': [('Título o función', 'Señor de Roca Casterly'),
                ('Historia en la campaña',
                 'Antiguo Mano de Aerys. Marcha con sus fuerzas hacia Desembarco del Rey y ordena '
                 'ocupar la ciudad. Su propuesta de matrimonio entre Cersei y Robert se trata en '
                 'el epílogo.')],
  'sprite': 'assets/characters/tywin/idle/idle_01.png'},
 {'id': 'personajes_65',
  'categoria': 'personajes',
  'titulo': 'Varys',
  'subtitulo': 'Corte de Aerys II',
  'secciones': [('Título o función', 'Consejero de la corte'),
                ('Historia en la campaña',
                 'Interviene en la discusión sobre la llegada del ejército Lannister a las puertas '
                 'de la capital. Su consejo y el de Pycelle presentan posiciones distintas.')],
  'sprite': 'assets/characters/varys/idle_01.png'},
 {'id': 'personajes_66',
  'categoria': 'personajes',
  'titulo': 'Yohn Royce',
  'subtitulo': 'Casa Royce',
  'secciones': [('Título o función', 'Noble del Valle'),
                ('Historia en la campaña',
                 'Caballero y vasallo de los Arryn. Su lealtad se vincula al señor del Nido de '
                 'Águilas.')],
  'sprite': 'assets/characters/yohn_royce/mounted/idle_01.png'},
 {'id': 'reino_consejo',
  'categoria': 'reino',
  'titulo': 'El Consejo Privado',
  'subtitulo': 'Los consejeros de la Corona',
  'secciones': [('Su propósito',
                 'El Consejo Privado reúne a quienes asesoran al rey sobre la administración del '
                 'reino. La Mano encabeza sus trabajos y cada cargo aporta una especialidad. Sus '
                 'acuerdos orientan al monarca; no sustituyen su autoridad.'),
                ('Cargos habituales',
                 'Mano del Rey: coordinación del gobierno.\n'
                 'Consejero de la Moneda: tesoro e ingresos.\n'
                 'Consejero de Leyes: asuntos de justicia.\n'
                 'Consejero Naval: flota real.\n'
                 'Consejero de los Rumores: información y espionaje.\n'
                 'Gran Maestre: consejo erudito y medicina.\n'
                 'Lord comandante de la Guardia Real: protección del rey.'),
                ('Las personas cambian',
                 'Los ocupantes dependen del reinado y de los nombramientos. Durante la campaña '
                 'aparecen Pycelle y Varys; al terminar la rebelión, Jon Arryn acepta ser Mano. No '
                 'todos los grandes señores tienen un asiento por pertenecer a una gran casa.')]},
 {'id': 'reino_jerarquia',
  'categoria': 'reino',
  'titulo': 'Jerarquía entre casas',
  'subtitulo': 'Casas gobernantes, vasallos y señores menores',
  'secciones': [('Una red de lealtades',
                 'La Corona recibe el juramento de los grandes señores. Estos gobiernan regiones y '
                 'reciben a su vez la lealtad de casas vasallas, algunas con sus propios '
                 'subordinados. Es una red de obligaciones, no una lista en la que todas las '
                 'familias tengan la misma fuerza.'),
                ('Ejemplos',
                 'Stark: señores del Norte; los Reed son vasallos suyos.\n'
                 'Tyrell: señores del Dominio; los Tarly les deben lealtad.\n'
                 'Arryn: señores del Valle; los Royce les deben lealtad.'),
                ('Un mismo tratamiento, distinto poder',
                 'Muchos nobles reciben el tratamiento de lord aunque su autoridad sea diferente. '
                 'Un señor menor no se vuelve igual de poderoso que Tywin o Hoster por compartir '
                 'ese título. La riqueza, las tierras y las alianzas también cuentan.'),
                ('La excepción dorniense',
                 'Los Martell conservan el título de príncipes de Dorne. Su rango regional no '
                 'significa que Dorne sea independiente del Trono de Hierro durante la '
                 'rebelión.')]},
 {'id': 'reino_juramentos',
  'categoria': 'reino',
  'titulo': 'Juramentos y vasallaje',
  'subtitulo': 'Deberes entre un señor y quienes lo siguen',
  'secciones': [('Obligaciones compartidas',
                 'Un vasallo debe lealtad, ayuda militar y las prestaciones acordadas a su señor. '
                 'A cambio espera protección y reconocimiento de sus derechos y tierras. Cuando se '
                 'convocan los estandartes, cada casa reúne a sus hombres.'),
                ('El ejército feudal',
                 'Buena parte de las fuerzas de una gran casa procede de sus vasallos. Esa '
                 'dependencia hace que una disputa personal pueda extenderse a castillos, aldeas y '
                 'regiones enteras.'),
                ('Durante la rebelión',
                 'Jon Arryn rechaza la exigencia de entregar a Robert y Eddard. Desde ese momento '
                 'las casas deben decidir qué juramento sostener. Ni siquiera todas las familias '
                 'de una misma región eligen necesariamente el mismo bando.')]},
 {'id': 'reino_corona',
  'categoria': 'reino',
  'titulo': 'La Corona',
  'subtitulo': 'El Trono de Hierro y la autoridad del monarca',
  'secciones': [('El centro del reino',
                 'El rey gobierna desde Desembarco del Rey y recibe la lealtad de los grandes '
                 'señores. Su autoridad se sostiene en la sucesión dinástica, los juramentos, las '
                 'alianzas y la fuerza de los ejércitos. La corona no elimina el poder de las '
                 'casas regionales: necesita de ellas para mantener el territorio.'),
                ('Gobernar y delegar',
                 'La Mano y el Consejo Privado atienden los asuntos de la Corona. El rey puede '
                 'delegar tareas y decisiones, pero conserva la autoridad para nombrar o apartar a '
                 'sus servidores.'),
                ('Durante la campaña',
                 'Aerys II ocupa el trono al comienzo. La rebelión rompe los juramentos que lo '
                 'sostenían y culmina con la coronación de Robert Baratheon.')]},
 {'id': 'reino_guardia',
  'categoria': 'reino',
  'titulo': 'La Guardia Real',
  'subtitulo': 'Los siete caballeros de capa blanca',
  'secciones': [('Un juramento personal',
                 'La Guardia Real protege al rey y, por orden suya, a miembros de la familia real. '
                 'Sus siete caballeros sirven bajo un lord comandante. La capa blanca representa '
                 'un compromiso vitalicio: renuncian al matrimonio, a tener hijos y a poseer '
                 'tierras.'),
                ('La guardia de Aerys II',
                 'Lord comandante: ser Gerold Hightower.\n'
                 'Ser Arthur Dayne.\n'
                 'Ser Barristan Selmy.\n'
                 'Ser Oswell Whent.\n'
                 'Príncipe Lewyn Martell.\n'
                 'Ser Jonothor Darry.\n'
                 'Ser Jaime Lannister.'),
                ('Lealtades en conflicto',
                 'Los juramentos no borran los dilemas. Jaime debe decidir ante las órdenes de '
                 'Aerys; Arthur, Gerold y Oswell permanecen en la Torre de la Alegría por encargo '
                 'de Rhaegar. Su deber con la familia real puede enfrentarlos a su propia casa.')]},
 {'id': 'reino_mano',
  'categoria': 'reino',
  'titulo': 'La Mano del Rey',
  'subtitulo': 'La principal autoridad delegada por el monarca',
  'secciones': [('Funciones',
                 'La Mano dirige los asuntos cotidianos del gobierno en nombre del rey. Puede '
                 'presidir el consejo, recibir peticiones, impartir justicia o dirigir fuerzas '
                 'cuando el monarca le confía esas tareas.'),
                ('El cargo y la familia',
                 'Es un nombramiento real, no un título que pase automáticamente de padre a hijo. '
                 'Una casa puede ganar influencia con el cargo, pero la Mano sirve a la Corona.'),
                ('La insignia',
                 'El broche de la Mano identifica a quien ejerce el puesto. En el epílogo Robert '
                 'ofrece el cargo a Jon Arryn, que lo acepta y lo aconseja sobre la propuesta de '
                 'Tywin.')]},
 {'id': 'reino_guardianes',
  'categoria': 'reino',
  'titulo': 'Los Guardianes del reino',
  'subtitulo': 'Mando militar por designación de la Corona',
  'secciones': [('Qué significa ser Guardián',
                 'Los Guardianes del Norte, Sur, Oriente y Occidente ejercen una autoridad militar '
                 'vinculada a la defensa del reino. Aunque los cargos se asocian por tradición a '
                 'determinadas familias, la Corona puede concederlos a otra persona.'),
                ('Casas asociadas',
                 'Norte: Casa Stark.\n'
                 'Sur: Casa Tyrell.\n'
                 'Oriente: Casa Arryn.\n'
                 'Occidente: Casa Lannister.'),
                ('Un cargo distinto del señorío',
                 'Ser Guardián no convierte a alguien en propietario de todos los castillos de una '
                 'región ni reemplaza los vínculos de vasallaje. La dignidad militar y el dominio '
                 'hereditario de una casa son cosas distintas.')]},
 {'id': 'reino_territorios',
  'categoria': 'reino',
  'titulo': 'Los Siete Reinos',
  'subtitulo': 'Un nombre histórico para nueve regiones',
  'secciones': [('El origen del nombre',
                 'El nombre recuerda los reinos anteriores a la unificación. Durante la rebelión '
                 'el territorio gobernado desde el Trono de Hierro se organiza en nueve grandes '
                 'regiones, aunque se siga hablando de los Siete Reinos.'),
                ('Las regiones y sus casas',
                 'El Norte: Stark.\n'
                 'El Valle: Arryn.\n'
                 'Tierras de los Ríos: Tully.\n'
                 'Tierras del Oeste: Lannister.\n'
                 'Tierras de la Tormenta: Baratheon.\n'
                 'El Dominio: Tyrell.\n'
                 'Dorne: Martell.\n'
                 'Islas del Hierro: Greyjoy.\n'
                 'Tierras de la Corona: dominio directo de la Corona, bajo los Targaryen al '
                 'comenzar la guerra.'),
                ('La capital',
                 'Desembarco del Rey alberga la corte y el Trono de Hierro. La caída de Aerys y el '
                 'ascenso de Robert cambian la dinastía que gobierna desde allí.')]},
 {'id': 'reino_titulos',
  'categoria': 'reino',
  'titulo': 'Títulos y caballería',
  'subtitulo': 'Lord, príncipe, ser y escudero',
  'secciones': [('Lord y lady',
                 'Tratamientos vinculados a la nobleza. Pueden emplearse para señores de autoridad '
                 'muy diferente; no describen por sí solos el tamaño de sus dominios.'),
                ('Príncipe y princesa',
                 'En la familia real indican pertenencia a la dinastía y, en algunos casos, una '
                 'dignidad concreta como príncipe de Rocadragón. En Dorne, los Martell conservan '
                 'su título principesco por tradición.'),
                ('Ser y caballero',
                 'Ser es el tratamiento de un caballero. La caballería es una dignidad personal y '
                 'no se hereda automáticamente. No todos los nobles son caballeros: Eddard es lord '
                 'Stark, mientras Arthur Dayne recibe el tratamiento de ser Arthur.'),
                ('El escudero',
                 'Asiste a un caballero y se forma en el uso de las armas y sus deberes. Es una '
                 'etapa de aprendizaje, no otro nivel hereditario entre las grandes casas.')]}]
