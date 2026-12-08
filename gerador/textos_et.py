import sfx
VOZ="it-IT-GiuseppeMultilingualNeural"; PASTA="et"; ARQ="ETVarginha"; PARTICULA="chuva"; CAPA="et1_capa"
SEM_PART=("et1_descricao","et2_recap","et2_hospital","et2_policial","et3_inquerito","et4_cidade","et4_ufologos","et4_meninas","et2_gancho","et3_imprensa","et3_gancho","et4_ceticos")
TITULO=[("O",70,(255,255,255),430),("ET DE",130,(255,210,40),510),("VARGINHA",130,(255,210,40),650),("Minas Gerais, 1996",54,(220,220,235),810)]
def ambiente(d): return sfx.rain(d,0.05)
PARTES={
1:[("et1_capa","Varginha, Minas Gerais, 1996. Três jovens dizem ter visto uma criatura que mudou para sempre a história da cidade.","criatura"),
 ("et1_tarde","Era uma tarde de janeiro. Tinha chovido, e as três voltavam para casa por um terreno baldio no bairro Jardim Andere.",None),
 ("et1_viu","Foi quando elas viram, encostada num muro, uma criatura agachada.","criatura"),
 ("et1_descricao","Ela tinha a pele marrom e oleosa, a cabeça com três calombos, e enormes olhos vermelhos.","vermelhos"),
 ("et1_fuga","Apavoradas, elas correram para casa. Quando a mãe de duas delas voltou ao local, a criatura já tinha sumido, mas havia um cheiro forte no ar.","sumido"),
 ("et1_gancho","Mas aquela talvez não fosse a única criatura vista em Varginha naquele dia. Me segue, e não perde a parte dois.",None)],
2:[("et2_recap","Na parte um, três jovens disseram ter visto uma criatura de olhos vermelhos em Varginha.",None),
 ("et2_bombeiros","Segundo ufólogos, naquela mesma manhã, bombeiros teriam capturado uma criatura parecida num mato perto dali.","capturado"),
 ("et2_caminhoes","Moradores também contaram ter visto caminhões do Exército circulando pela cidade naquele dia.",None),
 ("et2_hospital","E há relatos de que uma das criaturas foi levada para um hospital da cidade, e depois transferida em segredo.","segredo"),
 ("et2_policial","Um policial militar que, segundo ufólogos, teria tocado numa criatura, morreu semanas depois de uma infecção grave.","morreu"),
 ("et2_gancho","O caso apareceu na imprensa do mundo inteiro. Mas o que o Exército disse sobre tudo isso? Me segue, e não perde a parte três.",None)],
3:[("et3_imprensa","Jornalistas do Brasil e do exterior foram até Varginha, e a cidade ficou conhecida no mundo todo como a terra do ET.",None),
 ("et3_inquerito","O Exército abriu uma investigação sobre o caso, e a conclusão foi surpreendente.","surpreendente"),
 ("et3_mudinho","Segundo o inquérito, as jovens teriam visto um morador da cidade, conhecido como Mudinho, que costumava ficar agachado nas ruas, e naquele dia estava sujo e molhado pela chuva.","Mudinho"),
 ("et3_caminhoes","E os caminhões? Segundo o Exército, eram apenas veículos em atividades de rotina.","rotina"),
 ("et3_contra","Mas as testemunhas nunca aceitaram essa explicação. Elas afirmam que sabem muito bem o que viram.","nunca"),
 ("et3_gancho","Afinal, foi um engano, ou o Brasil esconde um segredo até hoje? Na última parte, o que ficou desse mistério. Me segue, e não perde o final.",None)],
4:[("et4_cidade","Hoje, Varginha abraçou o ET. A cidade tem uma caixa d'água em forma de disco voador, e o ET aparece em vários cantos da cidade.",None),
 ("et4_ufologos","Ufólogos acreditam que existem documentos sobre o caso que nunca foram divulgados ao público.","nunca"),
 ("et4_ceticos","Já os céticos dizem que tudo foi uma mistura de medo, boatos, e uma cidade que gostou da fama.","boatos"),
 ("et4_meninas","E as três jovens? Muitos anos depois, elas continuam contando a mesma história.","mesma"),
 ("et4_cta","E você, acredita no ET de Varginha, ou acha que foi tudo um grande engano? Comenta aí. E me segue pro próximo mistério.",None)],
}
FINAL={1:[("CONTINUA NA",(255,255,255)),("PARTE 2",(255,210,40))],2:[("CONTINUA NA",(255,255,255)),("PARTE 3",(255,210,40))],
3:[("CONTINUA NA",(255,255,255)),("PARTE FINAL",(255,210,40))],4:[("VOCÊ ACREDITA",(255,255,255)),("NO ET?",(255,60,60)),("COMENTA AÍ",(255,210,40))]}
FINAL_Y={}
FON={"1996":"mil novecentos e noventa e seis","ET":"etê"}
NUM={"mil novecentos e noventa e seis":"1996"}
VOLTA={"etê":"ET","Etê":"ET"}
DEST={"VARGINHA":"y","MINAS":"y","GERAIS":"y","1996":"y","CRIATURA":"r","TRÊS":"y","JANEIRO":"y","CHOVIDO":"b","BALDIO":"y","AGACHADA":"r","MARROM":"y","OLEOSA":"y","CALOMBOS":"y","VERMELHOS":"r",
"APAVORADAS":"r","SUMIDO":"r","CHEIRO":"y","BOMBEIROS":"r","CAPTURADO":"r","CAMINHÕES":"g","EXÉRCITO":"g","HOSPITAL":"b","SEGREDO":"r","POLICIAL":"b","MORREU":"r","INFECÇÃO":"r",
"IMPRENSA":"y","ET":"g","SURPREENDENTE":"r","MUDINHO":"y","AGACHADO":"y","ROTINA":"y","NUNCA":"r","ENGANO":"y","DISCO":"g","VOADOR":"g","DOCUMENTOS":"y","DIVULGADOS":"r","CÉTICOS":"b","MEDO":"r","BOATOS":"y","FAMA":"y","MESMA":"r","HISTÓRIA":"y"}
