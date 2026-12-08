import sfx
VOZ="it-IT-GiuseppeMultilingualNeural"; PASTA="mc"; ARQ="MaryCeleste"; PARTICULA="nenhuma"; CAPA="mc1_capa"
TITULO=[("O NAVIO FANTASMA",70,(255,255,255),430),("MARY",130,(255,210,40),520),("CELESTE",130,(255,210,40),660),("Oceano Atlântico, 1872",54,(220,220,235),820)]
def ambiente(d): return sfx.waves(d,0.12)
PARTES={
1:[("mc1_capa","Oceano Atlântico, 1872. Um navio é encontrado navegando sozinho, sem ninguém a bordo. Até hoje, ninguém sabe o que aconteceu com a tripulação.","ninguém"),
 ("mc1_partida","Em novembro, o Mary Celeste saiu de Nova York com destino à Itália, levando mais de mil e setecentos barris de álcool.",None),
 ("mc1_bordo","A bordo estavam o capitão Benjamin Briggs, a esposa dele, a filha de dois anos e sete tripulantes. Eram dez pessoas no total.","dez"),
 ("mc1_encontro","Um mês depois, entre os Açores e Portugal, a tripulação de outro navio, o Dei Gratia, avistou o Mary Celeste navegando de um jeito estranho.",None),
 ("mc1_vazio","Eles subiram a bordo, e encontraram o navio completamente vazio.","vazio"),
 ("mc1_comida","Havia comida e água para seis meses. As roupas e os objetos pessoais de todos ainda estavam lá.",None),
 ("mc1_gancho","Mas uma coisa estava faltando, e ela pode ser a chave do mistério. Me segue, e não perde a parte dois.","faltando")],
2:[("mc2_recap","Na parte um, um navio foi encontrado no meio do oceano, sem ninguém a bordo.",None),
 ("mc2_bote","O que estava faltando era o bote salva-vidas. Ou seja, eles abandonaram o navio por conta própria.","bote"),
 ("mc2_diario","No diário de bordo, a última anotação foi feita no dia vinte e cinco de novembro, perto de uma ilha dos Açores.","última"),
 ("mc2_instrumentos","Os instrumentos de navegação também tinham sumido, junto com os documentos do navio.","sumido"),
 ("mc2_agua","No porão, havia cerca de um metro de água. Era muito, mas não o suficiente para afundar o navio.",None),
 ("mc2_sonda","No convés, encontraram uma vara de medir a água jogada no chão, e uma das bombas estava desmontada.",None),
 ("mc2_gancho","Por que um capitão experiente abandonaria um navio que não estava afundando? Me segue, e não perde a parte três.","afundando")],
3:[("mc3_tribunal","O caso foi parar num tribunal em Gibraltar. E o juiz desconfiou da tripulação que encontrou o navio.","desconfiou"),
 ("mc3_suspeita","Ele achava que eles tinham matado todos a bordo, para ficar com a recompensa pelo resgate.","matado"),
 ("mc3_provas","Mas não havia sangue, nem sinais de luta, nem nenhuma prova. Eles foram inocentados.",None),
 ("mc3_lenda","Anos depois, um escritor publicou uma história dizendo que o chá ainda estava quente na mesa, e o navio ficou famoso no mundo todo.",None),
 ("mc3_doyle","Esse escritor era Arthur Conan Doyle, o criador de Sherlock Holmes. E boa parte da lenda que você já ouviu, foi inventada por ele.","inventada"),
 ("mc3_gancho","Então, o que realmente aconteceu com aquelas dez pessoas? Na última parte, as teorias. Me segue, e não perde o final.",None)],
4:[("mc4_teorias","Teriam sido piratas? Mas nada foi roubado. Um motim da tripulação? Mas não havia sinal de briga. Ou será que foi um monstro marinho? Isso é muito pouco provável.",None),
 ("mc4_alcool","Uma das teorias mais fortes envolve a carga. Nove barris de álcool estavam vazios quando o navio chegou ao destino.","vazios"),
 ("mc4_explosao","O capitão pode ter sentido um cheiro forte de álcool, e com medo de uma explosão, mandou todos entrarem no bote.","explosão"),
 ("mc4_corda","A ideia seria esperar ali perto, presos ao navio por uma corda. Mas se a corda arrebentou, o navio seguiu sozinho, e eles ficaram para trás no meio do oceano.","arrebentou"),
 ("mc4_fim","O bote nunca foi encontrado. E o Mary Celeste? Anos depois, foi afundado de propósito, num golpe para receber o seguro.","nunca"),
 ("mc4_cta","E você, o que acha que aconteceu com as dez pessoas do Mary Celeste? Comenta aí. E me segue pro próximo mistério.",None)],
}
FINAL={1:[("CONTINUA NA",(255,255,255)),("PARTE 2",(255,210,40))],2:[("CONTINUA NA",(255,255,255)),("PARTE 3",(255,210,40))],
3:[("CONTINUA NA",(255,255,255)),("PARTE FINAL",(255,210,40))],4:[("O QUE ACONTECEU",(255,255,255)),("COM AS 10 PESSOAS?",(255,60,60)),("COMENTA AÍ",(255,210,40))]}
FON={"1872":"mil oitocentos e setenta e dois"}
NUM={"mil oitocentos e setenta e dois":"1872"}
VOLTA={}
DEST={"OCEANO":"b","1872":"y","SOZINHO":"r","NINGUÉM":"r","CELESTE":"y","MARY":"y","ÁLCOOL":"y","BARRIS":"y","DEZ":"r","FILHA":"y","VAZIO":"r","VAZIOS":"r","SEIS":"y","MESES":"y","FALTANDO":"r",
"BOTE":"y","ÚLTIMA":"r","AÇORES":"y","SUMIDO":"r","METRO":"b","ÁGUA":"b","VARA":"y","BOMBAS":"y","AFUNDANDO":"r","TRIBUNAL":"y","GIBRALTAR":"y","DESCONFIOU":"r","MATADO":"r","RECOMPENSA":"y",
"SANGUE":"r","PROVA":"y","INOCENTADOS":"g","QUENTE":"r","DOYLE":"y","SHERLOCK":"y","HOLMES":"y","INVENTADA":"r","PIRATAS":"r","MOTIM":"r","MONSTRO":"r","EXPLOSÃO":"r","CORDA":"y","ARREBENTOU":"r","NUNCA":"r","SEGURO":"y","PESSOAS":"r"}
FINAL_Y={1:1420,2:1450,3:700,4:520}
