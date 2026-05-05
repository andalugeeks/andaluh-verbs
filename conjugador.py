import json
import logging
import os
import sys
import urllib.parse
import andaluh
import verbecc

logging.getLogger('verbecc').setLevel(logging.WARNING)


verbo_mappings = {
    '-abahâh': 'abajâh',
    'abaneçerçe': 'abaneserçe',
    'abâtteçêh': 'abastecêh',
    'âbbertîh': 'advertîh',
    '-abentahâh': 'aventajâh',
    'abergonçâh': 'Avergonzâh',
    'abiçâh': 'Avisâh',
    'abolîh': 'habolîh',
    'abraçâh': 'Abrazâh',
    'abroxâh': 'Abrochâh',
    'abuçâh': 'Abusâh',
    'aburgeçarçe': 'aburgesâh',
    'açâh': 'Asâh',
    'açarâh': 'azarâh',
    'açararçe': 'azararçe',
    'açareâh': 'azareâh',
    'açarearçe': 'azareâh',
    'açêh': 'haçêh',
    'açexâh': 'Açechâh',
    'açîh': 'asîh',
    'acoçâh': 'Acosâh',
    'acohêh': 'Acogêh',
    'açolâh': 'Asolâh',
    'aconçehâh': 'Aconçejâh',
    'açorâh': 'azorâh',
    'açordâh': 'azordâh',
    'açotâh': 'Azotâh',
    'acôttâh': 'Acostâh',
    'acuçâh': 'Acusâh',
    'açuçâh': 'Azuzâh',
    'açulâh': 'azulâh',
    'âdduçîh': 'abduçîh',
    'adergaçâh': 'Adergazâh',
    'aderîh': 'Adherîh',
    'adîh': 'hadîh',
    'adurîh': 'hadurîh',
    'afiançâh': 'Afianzâh',
    'aflihîh': 'Afligîh',
    'aflohâh': 'Aflojâh',
    'agaçahâh': 'Agaçajâh',
    'agaxâh': 'Agachâh',
    'agihâh': 'aguijâh',
    'agihoneâh': 'aguijoneâh',
    'agredîh': 'agredêh',
    'agudiçâh': 'Agudizâh',
    'aguebâh': 'agüebâh',
    'aguebonâh': 'agüebonâh',
    'aguebonearçe': 'agüebonearçe',
    'âhhetibâh': 'adjetibâh',
    'âhhudicâh': 'Adjudicâh',
    'âhhuntâh': 'Adjuntâh',
    'âhhurâh': 'Adjurâh',
    '-ahiçâh': 'ajiçâh',
    'ahiliçâh': 'agilizâh',
    '-ahitâh': 'Agitâh',
    'ahônnalâh': 'ajornalâh',
    'ahorâh': 'ajorâh',
    '-ahorrâh': 'ajorrâh',
    'ahûttâh': 'Ajustâh',
    'ahûttiçiâh': 'ajûstiçiâh',
    'aliçâh': 'Alisâh',
    'aloqueçêh': 'aloquecêh',
    'amaçâh': 'Amasâh',
    'amanâh': 'hamanâh',
    'amobêh': 'amovêh',
    'anêççâh': 'Anexâh',
    'anoxeçêh': 'anochecêh',
    'antolohiçâh': 'antolojizâh',
    'añehâh': 'hañejâh',
    'añudâh': 'hañudâh',
    'apunarçe': 'hapunarçe',
    'armorçâh': 'almorzâh',
    'arrebentâh': 'arreventâh',
    'arreborbêh': 'arrevolvêh',
    'arreçîh': 'arrecêh',
    'atrabeçâh': 'Atraveçâh',
    'âttreñîh': 'astreñîh',
    'axabacanâh': 'achabacanâh',
    'axacâh': 'achacâh',
    'axaflanâh': 'achaflanâh',
    'axâh': 'achâh',
    'barbuçîh': 'balbusîh',
    'bêh': 'vêh',
    'bêttîh': 'Vestîh',
    'biahâh': 'Viajâh',
    'bihilâh': 'Bigilâh',
    'borbêh': 'volvêh',
    'bruhîh': 'brujîh',
    'buyîh': 'bullîh',
    'çabêh': 'sabêh',
    'çableâh': 'sableâh',
    'çaçeâh': 'zazeâh',
    'çaneâh': 'Saneâh',
    'çanhuaneâh': 'sanjuaneâh',
    'cañeâh': 'kañear',
    'çapâh': 'zapâh',
    'çapeâh': 'Zapeâh',
    'çardâh': 'Saldâh',
    'çargâh': 'sargâh',
    'çarteâh': 'Salteâh',
    'çaxâh': 'saxâh',
    'çeduçîh': 'Seduçîh',
    'çêh': 'Sêh',
    'çembrâh': 'Sembrâh',
    'çênnêh': 'zesnêh',
    'çênnîh': 'cernîh',
    'çeñâh': 'señâh',
    'çerbîh': 'Servîh',
    'çihilâh': 'çijilâh',
    'çobihâh': 'zobihâh',
    'çobrâh': 'sobrâh',
    'çobrebertêh': 'zobrevertêh',
    'çobreberterçe': 'zobreverterçe',
    'çobrebêttîh': 'sobrevestîh',
    'çobrebolâh': 'Sobrevolâh',
    'çobrehirâh': 'çobrejirâh',
    'çocâh': 'socâh',
    'coçêh': 'Cocêh',
    'codirihîh': 'codirijîh',
    'cohêh': 'Cojêh',
    'cohexâh': 'cojexâh',
    'çohûggâh': 'sojuzgâh',
    'çolâh': 'solâh',
    'çoleâh': 'soleâh',
    'colehîh': 'colejîh',
    'colorîh': 'colorâh',
    'comberhîh': 'comberjîh',
    'compadeçêh': 'Compadecêh',
    'compahinâh': 'Compaginâh',
    'compareçêh': 'Comparecêh',
    'compelîh': 'compelêh',
    'complaçêh': 'Complacêh',
    'compunhîh': 'compunjîh',
    'çonâh': 'Sonâh',
    'conçegîh': 'Conseguîh',
    'conçênnîh': 'koncernîh',
    'condoleçerçe': 'condolecerçe',
    'conflihîh': 'konflijîh',
    'conhelâh': 'Congelâh',
    'conheniâh': 'Congeniâh',
    'conhêttionâh': 'conjestionâh',
    'conheturâh': 'Conjeturâh',
    'conhugâh': 'Conjugâh',
    'conhuntâh': 'conjuntâh',
    'conhurâh': 'Conjurâh',
    'conhuramentâh': 'conjuramentâh',
    'conhuramentarçe': 'conjuramentarçe',
    'çônniheâh': 'çônnijeâh',
    'conoçêh': 'Conocêh',
    'çonreîh': 'Sonreîh',
    'contahiâh': 'Contagiâh',
    'contorçerçe': 'contorcerçe',
    "contra'rgumentâh": "contra'rgumentâh", 
    'contraaçêh': 'contrahaçêh',
    'çoñâh': 'Soñâh',
    'çopâh': 'zopâh',
    'çopeâh': 'zopeâh',
    'çoqueteâh': 'zoqueteâh',
    'corcuçîh': 'corcucîh',
    'corgâh': 'Colgâh',
    'correhîh': 'Corregîh',
    'çortâh': 'Soltâh',
    'cosêh': 'Cosêh',
    'cotehâh': 'Cotejâh',
    'côttâh': 'Costâh',
    'côttreñîh': 'constreñîh',
    'cuahâh': 'Cuajâh',
    'cuçîh': 'cucîh',
    'çuherîh': 'Çujerîh',
    'çuhetâh': 'Çujetâh',
    'çuhêttionâh': 'sujestionâh',
    'çurrâh': 'zurrâh',
    'çurrarçe': 'zurrarçe',
    'çurrearçe': 'zurrearçe',
    'çurtîh': 'surtîh',
    'dêbbeçerrâh': 'desbecerrâh',
    'deçaçîh': 'desasîh',
    'deçapareçêh': 'desaparecêh',
    'dêççeñîh': 'desceñîh',
    'dêccohonarçe': 'dêccojonarçe',
    'dêccolorîh': 'descolorâh',
    'dêcconhêttionâh': 'dêcconjestionâh',
    'deçêmmoeçêh': 'deçêmmoecêh',
    'deçenhaeçâh': 'deçenjaeçâh',
    'deçenharmâh': 'deçenjarmâh',
    'deçenhaulâh': 'deçenjaulâh',
    'deçexiçâh': 'desechizâh',
    'deçobedeçêh': 'deçobedecêh',
    'deçôççihenâh': 'deçôççijenâh',
    'deçumedeçêh': 'deshumedecêh',
    'deçunçîh': 'desunçîh',
    'dêddeçîh': 'desdeçîh',
    'dêddibuhâh': 'dêddibujâh',
    'dêddibuharçe': 'dêddibujarçe',
    'dêffayeçêh': 'dêffayecêh',
    'dêffrunçîh': 'desfrunçîh',
    'dêggânnatarçe': 'desgaznatarçe',
    'dêgginçâh': 'desginzâh',
    'dehenerâh': 'dejenerâh',
    'dêhharretâh': 'desjarretâh',
    'dêl-lehitimâh': 'dêl-lejitimâh',
    'dêl-lexugiyâh': 'dêl-lechugiyâh',
    'dêl-luçîh': 'deslucîh',
    'dêmmehorâh': 'dêmmejorâh',
    'dêpprotehêh': 'dêpprotejêh',
    'derexiçâh': 'derechizâh',
    'dêrrabâh': 'desrabâh',
    'dêrramâh': 'desramâh',
    'dêrrengâh': 'desrengâh',
    'dêtteñîh': 'desteñîh',
    'dêttoçerçe': 'destoserçe',
    'donhuaneâh': 'donjuaneâh',
    'êccabuyîh': 'escabuyîh',
    'edêh': 'hedêh',
    'ehabrîh': 'ejabrîh',
    'ehecutâh': 'ejecutâh',
    'eherçêh': 'ejercêh',
    'embeyeçêh': 'embeyecêh',
    'embôqqueçêh': 'embôqquecêh',
    'emboxinxâh': 'embochinchâh',
    'êmmariyeçerçe': 'esmariyeçerçe',
    'êmmoyeçêh': 'esmoyecêh',
    'empaboreçêh': 'empaborecêh',
    'empalideçêh': 'empalidecêh',
    'empedênnîh': '%empedeznîh',
    'empeyêh': 'empellêh',
    'encanâh': '%encanâh',
    'encanarçe': 'encanar',
    'ençañâh': 'ensañâh',
    'ençartâh': 'ensartâh',
    'encayeçêh': 'encalleçêh',
    'encloqueçêh': 'encloquecêh',
    'ençobrâh': 'enzobrâh',
    'ençoñâh': 'ensoñâh',
    'encoñar': 'enkoñar',
    'encoñarçe': 'enkoñarçe',
    'ençordâh': 'ensordâh',
    'encrueleçêh': 'encruelecêh',
    'enerhiçâh': 'enerjiçâh',
    'enexiçâh': 'enechizâh',
    'enferboreçêh': 'enferborecêh',
    'enfiereçerçe': 'enfierecerçe',
    'enflaqueçêh': 'enflaquecêh',
    'enfranqueçêh': 'enfranquecêh',
    'enfuçîh': 'enfucîh',
    'engerâh': 'hengerâh',
    'engiharrâh': 'engijarrâh',
    'enrihideçêh': 'enrijidecêh',
    'enroheçêh': 'enrojecêh',
    'enronâh': 'henronâh',
    'enronqueçêh': 'enronquecêh',
    'entayeçêh': 'entayecêh',
    'entoñâh': 'hentoñâh',
    'entuyeçêh': 'entuyecêh',
    'enxîh': 'enchîh',
    'enyenteçêh': 'enyentecêh',
    'eñîh': 'heñîh',
    'êppadañâh': 'espadañâh',
    'êpparçîh': 'esparzîh',
    'erbîh': 'hervîh',
    'erîh': 'herîh',
    'êttâh': 'Estâh',
    'êttarçîh': 'êttarcîh',
    'êttreñîh': 'estreñîh',
    'exiçâh': 'echizâh',
    'garantîh': 'garantizâh',
    'inçurhîh': 'insurjîh',
    'indihêttâh': 'indijestâh',
    'indihêttarçe': 'indijestarçe',
    'inxîh': 'hinxîh',
    'jâppeâh': 'jaspeâh',
    'jâttarçe': 'jactarçe',
    'jêttâh': 'jectâh',
    'jêtteâh': 'jesteâh',
    'jêtticulâh': 'jesticulâh',
    'jêttionâh': 'jestionâh',
    'jônnalâh': 'jornalâh',
    'jônnaleâh': 'jornaleâh',
    'jûggâh': 'juzgâh',
    'junçîh': 'juncîh',
    'jûttâh': 'justâh',
    'jûttiçiâh': 'justiçiâh',
    'jûttificâh': 'justificâh',
    'jûttipreçiâh': 'justipreçiâh',
    'lehîl-lâh': 'lejislâh',
    'lentehuelâh': 'lentejuelâh',
    'lobregeçêh': 'lobregecêh',
    'luhuriâh': 'lujuriâh',
    'manîh': '%manîh',
    'mardeçîh': 'Maldecîh',
    'marhinâh': 'marjinâh',
    'marparîh': 'malparîh',
    'mehêh': 'mejêh',
    'mobêh': 'movêh',
    'muçîh': 'mucîh',
    'muçirçe': 'mucirçe',
    'muyîh': 'mullîh',
    'oheçêh': 'ohecêh',
    'ôhhetâh': 'objetâh',
    'ôhhetibâh': 'objetibâh',
    'omoheneiçâh': 'omojeneiçâh',
    'paçâh': 'pasar',
    'paçâh': 'pazâh',
    'paeçêh': 'Paecêh',
    'perhudicâh': 'perjudicâh',
    'piçoteâh': 'pisoteâh',
    'pimpoyeçêh': 'pimpoyecêh',
    'poêh': 'Podêh',
    'preçumîh': 'presumîh',
    'preêççîttîh': 'preexîstîh',
    'prehubilâh': 'prejubilâh',
    'prehûggâh': 'prejuzgâh',
    'reabâtteçêh': 'reabâttecêh',
    'reaçumîh': 'reasumîh',
    'reçabêh': 'resabêh',
    'reçarçîh': 'resarçîh',
    'reçobrâh': 'rezobrâh',
    'rehîttrâh': 'rejistrâh',
    'rehubeneçêh': 'rejubenecêh',
    'remuyîh': 'remullîh',
    'retayeçêh': 'retayecêh',
    'retrâmmitîh': 'retransmitîh',
    'tarhâh': 'tarjâh',
    'tarheteâh': 'tarjeteâh',
    'tarhetearçe': 'tarjetearçe',
    'trâl-luçîh': 'trasluçîh',
    'trâl-luçirçe': '%translucîh',
    'tuyîh': 'tullîh',
    'xâl-lâh': 'charlâh',
    'xapoteâh': 'chapoteâh',
    'xâqqueâh': 'chasqueâh',
    'xîmmorreâh': 'chismorreâh',
    'xocâh': 'chocâh',
    'yaçêh': 'yacêh',
    'yobêh': 'llovêh',
}


def replace_ending(text):
    text = text.replace('çobre', 'sobre')
    text = text.replace('gui', 'güi')
    text = text.replace('gue', 'güe')
    text = text.replace('ge', 'gue')
    text = text.replace('gîh', 'guîh')
    text = text.replace('gi', 'gui')
    text = text.replace('aham', 'ajam')
    text = text.replace('ahar', 'ajar')
    text = text.replace('ahen', 'ajen')
    text = text.replace('ihad', 'ijad')
    text = text.replace('ihie', 'ijie')
    text = text.replace('ihue', 'ijue')
    text = text.replace('arhen', 'arjen')
    text = text.replace('arho', 'arjo')
    text = text.replace('anhe', 'anje')
    text = text.replace('aher', 'ajer')
    text = text.replace('ahet', 'ajet')
    text = text.replace('ahi', 'aji')
    text = text.replace('aho', 'ajo')
    text = text.replace('ahu', 'aju')
    text = text.replace('ehi', 'eji')
    text = text.replace('eho', 'ejo')
    text = text.replace('ihi', 'iji')
    text = text.replace('ihe', 'ije')
    text = text.replace('oha', 'oja')
    text = text.replace('ohe', 'oje')
    text = text.replace('ohi', 'oji')
    text = text.replace('oho', 'ojo')
    text = text.replace('ohu', 'oju')
    text = text.replace('uham', 'ujam')
    text = text.replace('axixa', 'achicha')
    text = text.replace('uxaxe', 'uchache')
    text = text.replace('oxil', 'ochil')
    text = text.replace('axixi', 'achichi')
    text = text.replace('axa', 'acha')
    text = text.replace('axe', 'ache')
    text = text.replace('axi', 'achi')
    text = text.replace('axo', 'acho')
    text = text.replace('oxa', 'ocha')
    text = text.replace('oxe', 'oche')
    text = text.replace('oxi', 'ochi')
    text = text.replace('exa', 'echa')
    text = text.replace('exe', 'eche')
    text = text.replace('exi', 'echi')
    text = text.replace('exo', 'echo')
    text = text.replace('exu', 'echu')
    text = text.replace('ixa', 'icha')
    text = text.replace('ixe', 'iche')
    text = text.replace('ixi', 'ichi')
    text = text.replace('ixo', 'icho')
    text = text.replace('ixu', 'ichu')
    text = text.replace('uxa', 'ucha')
    text = text.replace('uxe', 'uche')
    text = text.replace('uxi', 'uchi')
    text = text.replace('uxo', 'ucho')
    text = text.replace('uxu', 'uchu')
    text = text.replace('axuxa', 'achucha')
    text = text.replace('axu', 'achu')
    text = text.replace('ruhu', 'ruju')
    text = text.replace('dêhh', 'desj')
    text = text.replace('ehe', 'eje')
    text = text.replace('nh', 'nj')
    text = text.replace('rhi', 'rji')
    text = text.replace('rhe', 'rje')

    endings = {
        'ahaheâh': 'ajajeâh',
        'ohiçâh': 'ojizâh',
        'forçâh': 'forzâh',
        'corçâh': 'corzâh',
        'morçâh': 'morzâh',
        'mençâh': 'menzâh',
        'ççênnîh': 'scêrnîh',
        'çênnîh': 'cernîh',
        'çâh': 'sâh',
        'ereçêh': 'erecêh',
        'çêh': 'sêh',
        'exuxâh': 'echuchâh',
        'xâh': 'châh',
        'ahâh': 'ajâh',
        'aheâh': 'ajeâh',
        'ahadâh': 'ajadâh',
        'ahanâh': 'ajanâh',
        'ohâh': 'ojâh',
        'eheâh': 'ejeâh',
        'ehâh': 'ejâh',
        'eçerçe': 'eserçe',
        'ehacâh': 'ejacâh',
        'eherâh': 'ejerâh',
        'ehentâh': 'egentâh',
        'ehearçe': 'ejearçe',
        'ehigâh': 'egigâh',
        'ehoneâh': 'ejoneâh',
        'ehorreâh': 'ejorreâh',
        'erheâh': 'erjeâh',
        'erhâh': 'erjâh',
        'erhêh': 'erjêh',
        'ihiâh': 'ijiâh',
        'ehiâh': 'ejiâh',
        'iehâh': 'iejâh',
        'inhîh': 'injîh',
        'ixarçe': 'icharçe',
        'açarçe': 'asarçe',
        'orçarçe': 'orsarçe',
        'oharçe': 'ojarçe',
        'raharçe': 'rajarçe',
        'uhâh': 'ujâh',
        'urçîh': 'urcîh',
        'çarçe': 'sarçe',
        'uhardâh': 'ujardâh',
        'ruhâh': 'rujâh',
        'uxixiâh': 'uchichiâh',
        'uxixeâh': 'uchicheâh',
        'uxuxeâh': 'uchucheâh',
        'xeâh': 'cheâh',
        'xambrâh': 'chambrâh',
        'xarçe': 'charçe',
        'xaparçe': 'chaparçe',
        'xetâh': 'chetâh',
        'xeteâh': 'cheteâh',
        'xinâh': 'chinâh',
        'xinarçe': 'chinarçe',
        'xorrarçe': 'chorrarçe',
        'xiyâh': 'chiyâh',
        'xugâh': 'chugâh',
        'xurrâh': 'churrâh',
        'obihâh': 'obijâh',
        'ohêh': 'ojêh',
        'oheâh': 'ojeâh',
        'ohinâh': 'ojinâh',
        'ohonâh': 'ojonâh',
        'ohamâh': 'ojamâh',
        'ohelâh': 'ojelâh',
        'ihâh': 'ijâh',
        'iharâh': 'ijarâh',
        'iholâh': 'ijolâh',
        'ihoneâh': 'ijoneâh',
        'rigîh': 'riguîh',
        'guecâh': 'huecâh',
        'gueçarçe': 'hueçarçe',
        'guenâh': 'huenâh',
        'geâh': 'gueâh',
        'uherâh': 'ujerâh',
        'uhereâh': 'ujereâh',
        'ahûttâh': 'ajustâh',
        'ehetâh': 'ejetâh',
        'ehuqueâh': 'ejuqueâh',
        'uheâh': 'ujeâh',
        'ahelâh': 'ajelâh',
        'çalâh': 'salâh',
        'çalificâh': 'salificâh',
        'çaminâh': 'zaminâh',
        'çampâh': 'zampâh',
        'çampeâh': 'zampeâh',
        'çancaheâh': 'zancaheâh',
        'çangificâh': 'çanguificâh',
        'anhâh': 'anjâh',
        'inhentâh': 'injentâh',
        'uxareâh': 'uchareâh',
        'uxareteâh': 'uchareteâh',
        'forhâh': 'forjâh',
        'iherâh': 'ijerâh',
        'tehêh': 'tejêh',
        'erhîh': 'erjîh',
        'iherîh': 'ijerîh',
        'ihitâh': 'ijitâh',
        'ihençiâh': 'ijençiâh',
        'ihîh': 'ijîh',
        'ohitâh': 'ojitâh',
        'oxerâh': 'ocherâh',
        'ehîh': 'ejîh',
        'iharçe': 'ijarçe',
        'ehucâh': 'ejucâh',
        'uharçe': 'ujarçe',
        'ehilâh': 'ejilâh',
        'eharçe': 'ejarçe',
        'ehonâh': 'ejonâh',
        'nhabâh': 'njabâh',
        'ehuntâh': 'ejuntâh',
        'exocâh': 'echocâh',
        'rheâh': 'rjeâh',
        'uhîh': 'ujîh',
        'iheâh': 'ijeâh',
        'ehitâh': 'ejitâh',
        'rhitâh': 'rjitâh',
        'ahaçeâh': 'ajaçeâh',
        'ahadeâh': 'ajadeâh',
        'ahadereâh': 'ajadereâh',
        'xoneâh': 'choneâh',
        'ihenâh': 'ijenâh',
        'ehalâh': 'ejalâh',
        'ohalâh': 'ojalâh',
        'erhurâh': 'erjurâh',
        'erheñâh': 'erjeñâh',
        'humbrâh': 'jumbrâh',
        'ehîh': 'egîh',
        'urhîh': 'urjîh',
        'uhiâh': 'ujiâh',
        'ehêh': 'ejêh',
        'mobêh': 'movêh',
    }

    for ending, replacement in endings.items():
        if text.endswith(ending):
            text = text[: -len(ending)] + replacement
            break

    return text


def replace_first_h_letter(text):
    if text.startswith('h'):
        return 'j' + text[1:]
    return text


def replace_first_x_letter(text):
    if text.startswith('x'):
        return 'ch' + text[1:]
    return text


def replace_uppercase_accent(text):
    search = ['Â', 'Ê', 'Î', 'Ô', 'Û', 'Ç']
    replace = ['â', 'ê', 'î', 'ô', 'û', 'ç']
    for s, r in zip(search, replace):
        text = text.replace(s, r)
    return text


def replace_letter_k(data):
    if isinstance(data, dict):
        for key, value in data.items():
            data[key] = replace_letter_k(value)
    elif isinstance(data, list):
        return [replace_letter_k(item) for item in data]
    elif isinstance(data, str):
        return data.replace('k', 'c')
    return data


def replace_percent_symbol(data):
    if isinstance(data, dict):
        for key, value in data.items():
            data[key] = replace_percent_symbol(value)
    elif isinstance(data, list):
        return [replace_percent_symbol(item) for item in data]
    elif isinstance(data, str):
        return data.replace('%', '')
    return data


class Conjugador:
    def __init__(self, verbo):
        self.verbo = verbo
        self.conjugaciones_es = None
        self.conjugaciones_an = None
        self.terminacion = None
        self.susbtituirPor = None
        self.verbomodificado = None
        self.url = None
        self.response = None
        self.partial_transcription(self.verbo)
        self.get_conjugaciones()

    def partial_transcription(self, verbo):
        verbo = verbo.lower()
        terminacion = verbo[-2:]
        self.terminacion = terminacion
        substitutions = {
            'âh': 'ar',
            'êh': 'er',
            'îh': 'ir',
        }
        if terminacion in substitutions:
            verbo_modificado = verbo[:-2] + substitutions[terminacion]
            self.susbtituirPor = substitutions[terminacion]
        else:
            verbo_modificado = verbo
            self.susbtituirPor = None
        self.verbomodificado = verbo_modificado
        self.verbo = verbo_modificado
        if verbo_modificado == 'cañear':
            self.verbo = 'cañearse'

    def translate_array(self, arr):
        result = []
        for value in arr:
            result.append(andaluh.epa(value))
        return result

    def get_conjugaciones(self):
        conjugator = verbecc.CompleteConjugator(verbecc.LangCodeISO639_1.es)
        result = conjugator.conjugate(self.verbo)
        self.response = result.to_json()
        self.url = 'verbecc'
        response_data = json.loads(self.response)
        self.conjugaciones_es = {'value': {'moods': response_data['moods']}}

    def conjugate(self):
        data = self.conjugaciones_es['value']['moods']

        def normalize_text(item):
            c = item.get('c')
            if isinstance(c, list):
                return ' '.join(c)
            return str(c)

        def labels_by_index(mood, index):
            if mood == 'imperativo':
                return {
                    0: ['tú'],
                    4: ['ûtté'],
                    5: ['noçotrô / noçotrâ'],
                    6: ['boçotrô / boçotrâ', 'ûttedê'],
                }.get(index, [])

            return {
                0: ['yo'],
                1: ['tú'],
                3: ['él / eya'],
                4: ['él / eya'],
                5: ['ûtté'],
                6: ['noçotrô, noçotrâ'],
                7: ['boçotrô, boçotrâ', 'ûttedê'],
                8: ['eyô, eyâ'],
                9: ['eyô, eyâ'],
            }.get(index, [])

        def ordered_pronouns(mood):
            if mood == 'imperativo':
                return ['tú', 'ûtté', 'noçotrô / noçotrâ', 'boçotrô / boçotrâ', 'ûttedê']
            return ['yo', 'tú', 'ûtté', 'él / eya', 'noçotrô, noçotrâ', 'boçotrô, boçotrâ', 'ûttedê', 'eyô, eyâ']

        def ordered_tenses(mood, mood_data):
            if mood == 'indicativo':
                return [
                    'presente',
                    'pretérito-imperfecto',
                    'pretérito-perfecto-simple',
                    'futuro',
                    'pretérito-perfecto-compuesto',
                    'pretérito-pluscuamperfecto',
                    'pretérito-anterior',
                    'futuro-perfecto',
                ]
            if mood == 'subjuntivo':
                return [
                    'presente',
                    'pretérito-imperfecto-1',
                    'pretérito-imperfecto-2',
                    'futuro',
                    'pretérito-perfecto',
                    'pretérito-pluscuamperfecto-1',
                    'pretérito-pluscuamperfecto-2',
                    'futuro-perfecto',
                ]
            if mood == 'imperativo':
                return ['afirmativo', 'negativo']
            if mood == 'condicional':
                return ['presente', 'perfecto']
            return list(mood_data.keys())

        vebo_conjugado2 = {
            'es_es': {},
            'an_es': {},
        }

        mood_order = [
            'infinitivo',
            'gerundio',
            'participo',
            'indicativo',
            'subjuntivo',
            'imperativo',
            'condicional',
        ]

        for mood in mood_order:
            mood_data = data.get(mood)
            if mood_data is None:
                continue

            if mood in ('infinitivo', 'gerundio', 'participo'):
                tense = next(iter(mood_data))
                forms = [normalize_text(item) for item in mood_data[tense]]
                vebo_conjugado2['es_es'][mood] = forms
                vebo_conjugado2['an_es'][andaluh.epa(mood)] = self.translate_array(forms)
                continue

            vebo_conjugado2['es_es'][mood] = {}
            vebo_conjugado2['an_es'][andaluh.epa(mood)] = {}

            for tense in ordered_tenses(mood, mood_data):
                items = mood_data.get(tense)
                if items is None:
                    continue

                vebo_conjugado2['es_es'][mood][tense] = {}
                vebo_conjugado2['an_es'][andaluh.epa(mood)][andaluh.epa(tense)] = {}

                for index, item in enumerate(items):
                    raw_text = normalize_text(item)
                    pron = item.get('pr', '')
                    if pron and raw_text.startswith(pron + ' '):
                        form = raw_text[len(pron) + 1:]
                    else:
                        form = raw_text
                    labels = labels_by_index(mood, index)
                    if not labels:
                        continue

                    for pron in labels:
                        vebo_conjugado2['es_es'][mood][tense][pron] = form
                        vebo_conjugado2['an_es'][andaluh.epa(mood)][andaluh.epa(tense)][andaluh.epa(pron)] = andaluh.epa(form)

        self.conjugaciones_an = vebo_conjugado2['an_es']
        return self.conjugaciones_an


def get_request_params():
    q = None
    t = None
    m = None
    if 'REQUEST_METHOD' in os.environ:
        # Parse query string for CGI mode
        query_string = os.environ.get('QUERY_STRING', '')
        params = urllib.parse.parse_qs(query_string)
        q = params.get('q', [''])[0]
        t = params.get('t', [None])[0]
        m = params.get('m', [None])[0]
    else:
        import argparse
        parser = argparse.ArgumentParser(description='Conjugador Andaluz')
        parser.add_argument('--q', help='Verbo a conjugar', required=True)
        parser.add_argument('--t', help='Tiempo verbal', default=None)
        parser.add_argument('--m', help='Modo verbal', default=None)
        args = parser.parse_args()
        q = args.q
        t = args.t
        m = args.m
    return q, t, m


def output_json(data):
    body = json.dumps(data, ensure_ascii=False, indent=2, sort_keys=False)
    if 'REQUEST_METHOD' in os.environ:
        print('Content-Type: application/json; charset=utf-8')
        print()
    sys.stdout.write(body)


def main():
    request_q, request_t, request_m = get_request_params()
    request_q = request_q.lower()
    request_q = replace_first_x_letter(request_q)
    request_q = replace_first_h_letter(replace_uppercase_accent(request_q))
    verbo = verbo_mappings.get(request_q, request_q)
    verbo = replace_ending(verbo)

    conjugador = Conjugador(verbo)
    conjugaciones = conjugador.conjugate()

    if verbo in {'koncernîh', 'konflijîh', 'enkoñar', 'enkoñarçe', 'kañeâh'}:
        conjugaciones = replace_letter_k(conjugaciones)
    if verbo in {'%manîh', '%encanâh', '%empedeznîh', '%translucîh'}:
        conjugaciones = replace_percent_symbol(conjugaciones)

    if verbo.lower() == 'aferrâh':
        conjugaciones['indicatibo']['preçente']['yo'] = 'aferro'
        conjugaciones['indicatibo']['preçente']['tú'] = 'aferrâ'
        conjugaciones['indicatibo']['preçente']['ûtté'] = 'aferrâ'
        conjugaciones['indicatibo']['preçente']['él / eya'] = 'aferra'
        conjugaciones['indicatibo']['preçente']['eyô, eyâ'] = 'aferran'
        conjugaciones['çûhhuntibo']['preçente']['yo'] = 'aferre'
        conjugaciones['çûhhuntibo']['preçente']['tú'] = 'aferrê'
        conjugaciones['çûhhuntibo']['preçente']['ûtté'] = 'aferre'
        conjugaciones['çûhhuntibo']['preçente']['él / eya'] = 'aferre'
        conjugaciones['çûhhuntibo']['preçente']['eyô, eyâ'] = 'aferren'

    if verbo.lower() == 'aterrâh':
        conjugaciones['indicatibo']['preçente']['yo'] = 'aterro'
        conjugaciones['indicatibo']['preçente']['tú'] = 'aterrâ'
        conjugaciones['indicatibo']['preçente']['ûtté'] = 'aterra'
        conjugaciones['indicatibo']['preçente']['él / eya'] = 'aterra'
        conjugaciones['indicatibo']['preçente']['eyô, eyâ'] = 'aterran'
        conjugaciones['çûhhuntibo']['preçente']['yo'] = 'aterre'
        conjugaciones['çûhhuntibo']['preçente']['tú'] = 'aterrê'
        conjugaciones['çûhhuntibo']['preçente']['ûtté'] = 'aferre'
        conjugaciones['çûhhuntibo']['preçente']['él / eya'] = 'aterre'
        conjugaciones['çûhhuntibo']['preçente']['eyô, eyâ'] = 'aterren'
        conjugaciones['imperatibo']['afirmatibo']['tú'] = 'aterra'
        conjugaciones['imperatibo']['afirmatibo']['ûtté'] = 'aterre'
        conjugaciones['imperatibo']['negatibo']['tú'] = 'aterre'
        conjugaciones['imperatibo']['negatibo']['ûtté'] = 'aterre'

    if verbo.lower() == 'peîh':
        conjugaciones['indicatibo']['preçente']['yo'] = 'pío'
        conjugaciones['indicatibo']['preçente']['tú'] = 'píê'
        conjugaciones['indicatibo']['preçente']['ûtté'] = 'píe'
        conjugaciones['indicatibo']['preçente']['él / eya'] = 'píe'
        conjugaciones['indicatibo']['preçente']['eyô, eyâ'] = 'píen'
        conjugaciones['çûhhuntibo']['preçente']['yo'] = 'pía'
        conjugaciones['çûhhuntibo']['preçente']['tú'] = 'píâ'
        conjugaciones['çûhhuntibo']['preçente']['ûtté'] = 'pía'
        conjugaciones['çûhhuntibo']['preçente']['él / eya'] = 'pía'
        conjugaciones['çûhhuntibo']['preçente']['eyô, eyâ'] = 'pían'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-1']['yo'] = 'piera'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-1']['tú'] = 'pierâ'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-1']['ûtté'] = 'piera'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-1']['él / eya'] = 'piera'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-1']['noçotrô, noçotrâ'] = 'piéramô'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-1']['boçotrô, boçotrâ'] = 'pieraî'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-1']['ûttedê'] = 'pieraî'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-1']['eyô, eyâ'] = 'pieran'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-2']['yo'] = 'pieçe'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-2']['tú'] = 'pieçê'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-2']['ûtté'] = 'pieçe'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-2']['él / eya'] = 'pieçe'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-2']['noçotrô, noçotrâ'] = 'piéçemô'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-2']['boçotrô, boçotrâ'] = 'pieçeî'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-2']['ûttedê'] = 'pieçeî'
        conjugaciones['çûhhuntibo']['pretérito-imperfêtto-2']['eyô, eyâ'] = 'pieçen'
        conjugaciones['çûhhuntibo']['futuro']['yo'] = 'piere'
        conjugaciones['çûhhuntibo']['futuro']['tú'] = 'pierê'
        conjugaciones['çûhhuntibo']['futuro']['ûtté'] = 'piere'
        conjugaciones['çûhhuntibo']['futuro']['él / eya'] = 'piere'
        conjugaciones['çûhhuntibo']['futuro']['noçotrô, noçotrâ'] = 'piéremô'
        conjugaciones['çûhhuntibo']['futuro']['boçotrô, boçotrâ'] = 'piereî'
        conjugaciones['çûhhuntibo']['futuro']['ûttedê'] = 'piereî'
        conjugaciones['çûhhuntibo']['futuro']['eyô, eyâ'] = 'pieren'

    if request_t and request_m:
        singular = []
        if request_m == 'infinitibo':
            singular = [conjugaciones['infinitibo'][0]]
            output_json(singular)
            return
        for key, value in conjugaciones[request_m][request_t].items():
            singular.append({request_t: value})
        output_json(singular)
        return

    output_json(conjugaciones)


if __name__ == '__main__':
    main()