# bipartite-dimension-sat

Tento projekt dokáže danému grafu G nájsť jeho bipartitnú dimenziu, teda minimálny počet bipartitných klík, ktoré sú podgrafy grafu G, ktorých zjednotenie obsahuje všetky hrany G.

Prvé pozorovanie je, že ak sa G dá rozložiť na k bipartitných klík, tak sa dá rozložiť aj na ľubovoľné väčšie množstvo bipartitných klík menšie ako počet hrán G (každú bipartitnú môžeme rozdeliť na dve, ak má aspoň tri vrcholy).

Stačí mi mať funkciu, ktorá dokáže vypočítať, či sa G dá rozdeliť na k bipartitných klík. Binárnym vyhľadávaním za pomoci tejto funkcie nájdem bipartitnú dimenziu.

**Čo bude počítať SAT-solver**

Chceme teda zistiť, či existuje k bipartitných klík, ktoré pokrývajú G.

Majme množiny vrcholov $a_0...a_{2k-1}$. Pre $i<k$ budú $a_i, a_{i+k}$ prislúchať partitám bipartitnej kliky.

Nech $p_{v,i}$ je prvovýrok, ktorý platí práve vtedy, keď vrchol v je v množine i.

Úlohou je teda zistiť, či dokážeme vrcholy rozdeliť do množín $a_0...a_{2k-1}$ tak, aby:
1. pre každú hranu grafu (u, v) platilo, že je v nejakej bipartitnej klike, teda $(p_{u,i}\land p_{v,i+k})\lor(p_{u,i+n}\land p_{v,i})$ pre nejaké i. Teda musí platiť $\lor_{i<k}(p_{u,i}\land p_{v,i+k})\lor(p_{u,i+n}\land p_{v,i})$. Toto je formula v DNF, ktorú prevediem do CNF, nech je kompatibilná so zvyškom výpočtu.

2. Pre každé $i<k$ musí byť bipartitný graf $a_i, a_{i+k}$ klika. Teda pre každú dvojicu vrcholov takých, že medzi nimi nie je hrana, musí platiť, že nie sú v protiľahlých partitách. Teda $(\neg p_{ui}\lor \neg p_{v2i})\land(\neg p_{u2i}\lor \neg p_{vi})$. Musí teda platiť konjunkcia tejto formuly pre všetky $i<k$ a všetky nehranové dvojice vrcholov u,v. To je vlastne formula v CNF.

Týmto získavam dve formuly v CNF, ktoré musia platiť, teda musí platiť ich konjunkcia, teda vlastne musí platiť formula v CNF, ktorá je konjunkciou oboch týchto formúl. Túto výslednú CNF formulu zadám SAT solveru.

V prípade splniteľnosti pomocou hodnôt prvovýrokov skonštruujem množiny $a_i$ pre každé i, a pomocou nich príslušné bipartitné kliky.

**Formát vstupu**

Na prvom riadku sú dve čísla n,m, označujúce postupne počet vrcholov a počet hrán vstupného grafu. Na ďalších m riadkoch sú dvojice čísel z intervalu [0,n) označujúce hranu medzi danými dvoma vrcholmi.

Napríklad:
'''text
6 12
1 2
1 3
1 4
1 5
2 3
2 4
2 0
3 5
3 0
4 5
4 0
5 0
'''
(bipartitná dimenzia je 2)

Tento vstup trval viac ako 30 sekúnd (dlhšie sa mi nechcelo čakať) (je to $K_10$):
'''text
10 45
0 1
0 2
0 3
0 4
0 5
0 6
0 7
0 8
0 9
1 2
1 3
1 4
1 5
1 6
1 7
1 8
1 9
2 3
2 4
2 5
2 6
2 7
2 8
2 9
3 4
3 5
3 6
3 7
3 8
3 9
4 5
4 6
4 7
4 8
4 9
5 6
5 7
5 8
5 9
6 7
6 8
6 9
7 8
7 9
8 9
'''

**Formát výstupu**

Program vráti stručný popis výstupu, bipartitnú dimenziu vstupného grafu, bipartitné kliky prislúchajúce tejto dimenzii. Každé dva po sebe idúce riadky prislúchajú jednej bipartitnej klike.