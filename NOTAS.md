# Notas do projeto — Koala, George & Amigos

Arquivo de memória do projeto: decisões já tomadas, para não se perderem entre conversas.

## Regras gerais do jogo
- Sempre de dia e com sol. Temas: cuidar da natureza, das crianças, dos idosos e dos animais.
- Personagens são as pelúcias da família: Koala, George (pato amarelo), Quá-quá, Penguim e Lily (ursa rosa, desenho original).
- Nada de personagens, marcas, logotipos ou grafites copiados. Lojas sem nome; arte de muro inventada.
- As ruas do bairro são exatas e não se mexem. Lugares são refeitos olhando Street View e foto aérea.
- Poucos carros. Pessoas na escala das portas.
- Cada entrega: gerar, testar (rotas, missões, skate), enviar ao GitHub e atualizar o artefato.
- Casa da vó: Rua Dois de Dezembro, 132 (prédio rosa das varandas).
- Viagem rápida: tecla M abre o mapa com 13 destinos.

## Pista de skate do Aterro
### Decisão de rumo (26/12)
A base veio da foto aérea (retângulo interno de 16,8 x 46,6 m, cobra em S, cunhas, torre, quarters).
A pista real passou por reformas (2014 e 2023) e as referências são de épocas misturadas, então
**a prioridade deixou de ser réplica exata e passou a ser fluidez**: tem que dar para fazer linhas pela pista inteira.

### Princípios de projeto de pista que estou seguindo
- Pelo menos 3 m de piso plano entre obstáculos e entre transições que se encaram.
- O skatista ganha embalo bombeando nas transições e carrega esse embalo pelo plano.
- Parede de até 1,2 m pede raio de 1,5 a 2,1 m; parede mais alta pede raio maior.
- Toda linha principal precisa de uma parede de volta nas duas pontas. Nada de beco sem saída nem muro no meio da linha.
- Obstáculo fica em cima da linha (para ser usado) ou fora dela, nunca meio no caminho.

### Linhas da pista (conferidas por simulação)
- Oeste (u = -5,5): quarter noroeste -> pirâmide -> quarter sul e canto sudoeste. Vai e volta.
- Centro: bolso da ilha -> banco da diagonal -> plataforma -> borda (lip) -> quarter sul com a extensão. Vai e volta.
- Bolso norte: quarter norte <-> face de fora do gancho da ilha (transição dos dois lados).
- Leste: plataforma da torre -> cunha norte -> quarter no topo da cunha -> canto nordeste e quarter norte.

### Medidas atuais (metros; u = leste, v = sul; 0 = piso)
- Quarter noroeste 1,2 (raio 1,8); quarter norte 1,8 (raio 2,2); quarter sul 1,3 (raio 1,7); extensão 2,0; torre 2,8.
- Ilha 1,2 a 0,9 (raio 1,5); plataforma sul até 1,2; cunha norte até 1,8.
- Escala da pista no jogo: 1,9 unidades por metro (maior que o resto do bairro, de propósito).

### Física do skate na pista
- Velocidade é a do skate sobre o concreto: subindo a transição perde embalo, descendo ganha.
- Na transição o direcional não empurra morro acima; só faz curva.
- Aéreo: altura pelo embalo que sobrou na borda; gira meia-volta e volta para a mesma rampa; o embalo retorna na descida.
- Depois do aéreo, por 1,1 s o skate ignora empurrão de volta para a rampa.
- Parede (degrau seco maior que 0,3 m) barra quem vem por baixo. Degrau não dá impulso para cima.
- Direção em curva (carve), freio para trás, câmera que vai para trás do skate sozinha.
- Pelúcias livres andam de skate em quatro linhas quando um jogador chega perto.

### Pendências conhecidas
- Pontas da ilha com acabamento riscado. Paredes em pé levemente inclinadas (a pista é uma superfície só).
- Falta: parar equilibrado na borda, transfer com botão, medidor de especial.
- Nunca testado com teclado/controle reais por mim; só por simulação.

## Próximos lugares
Pereirão; resto da General Glicério; outros blocos do Liceu; fotos do condomínio.

## Pista — rodada da caneta vermelha (26/12, 05h)
Correções marcadas pelo pai no mapa de cima (11 notas):
- "Segundo andar" = área um pouco mais alta (SKP.H2 = 1 m) a leste da cobra, toda nivelada (antes eram duas cunhas inclinadas). Função skAndar2(u,v).
- Quarter solto + corrimão do bolso norte: removidos. No lugar, o segundo andar segue para o norte e sobe numa rampa reta de 45 graus até o deck do quarter nordeste (nota 7).
- A transição da cobra agora continua pela diagonal e pela borda sul (nota 6), com coping.
- Rampa que desce do segundo andar para o sul, ao lado da torre (nota 3).
- Torre virou miniramp: paredão atrás (3,2 m), deck 1,5 m, transição igual ao quarter sul em frente (1,5 m dos dois lados) (notas 4 e 8).
- Canto sudoeste: quarter curvo contínuo, ligado ao quarter sul (nota 5).
- Braço oeste da ilha continua para o sul até v=3 (nota 9); rampa com abas que sobe do piso oeste para o deck da ilha em v -13.4..-5.9 (nota 10).
- Curb de quina reta (peça em caixa, fora do relevo arredondado) (nota 11).
- Pirâmide foi para (-6.2, 0.5) para dar lugar ao braço da ilha.
Ainda não provado: miniramp como vai-e-vem fechado com jogador real; leitura das notas 9 e 10 foi interpretação.

## Pista — reconstrução com peças padrão (26/12, 06h)
O pai achou a rodada anterior "toda desnivelada, rampas de qualquer jeito". Causa: remendos em cima de remendos + malha grossa com média (derretia as formas).
Regras que valem daqui em diante:
- Só três tipos de peça: quarter (arco de círculo, raio 1,5–2,2 m, deck plano atrás), banco reto (30 graus; um de 45 no nordeste), patamar plano.
- Só dois níveis de piso: 0 e SKP.H2 = 1 m (segundo andar = patamar a leste da cobra + deck da ilha).
- Nenhuma parede virada para uma linha: as pontas dos quarters descem suaves até o piso (skSm). Paredes só nas costas (borda da pista) e no paredão da miniramp.
- Malha da pista: res 0.24, altura exata no vértice, sem média.
- Ilha = um caminho só (braço oeste + curva + cobra + diagonal + borda sul), quarter por dentro com coping contínuo; por fora deck de 1,2 m e banco de 30 graus (é a "rampa pro segundo andar" e ela "continua" ao longo do braço).
- Quarter sul: 1,5 m, com extensão de 2,1 m no meio subindo e descendo em rampa (escalator). Miniramp: 1,5 m dos dois lados, 2,85 m de fundo plano, paredão de 3 m atrás.
- Física: aéreo vertical só em parede com inclinação > 1,15 (quarter); banco de 45 não lança. Grind automático só se o jogador pulou (ou veio de aéreo): rolar do deck para a transição agora é drop, não grind. Em banco reto o jogador consegue remar para cima.
Teste obrigatório antes de entregar a pista: `python3 /tmp/real/tour.py` (percurso de 38 pernas com teclas de verdade, passando por todas as peças; tem de dar FALHAS 0). A câmera de perseguição fica travada no teste (pl.view.mt), senão as teclas giram.
Dúvidas abertas: nota 3 (fiz como extensão em rampa no quarter sul) e nota 4 (paredão: pus atrás da miniramp; a posição da nota ficou escondida na imagem).

## Pista — segunda rodada da caneta (26/12, 07h)
- ERRO DE LEITURA DESCOBERTO: o mapa de cima antigo era duas fotos com 6,4 m de sobreposição coladas; na metade de baixo eu lia as marcações 6,4 m fora do lugar. Corrigido: câmeras t1/t2 do j.json agora cobrem 27,5 m cada, sem sobreposição. Conversão única: u=(x-340)/26.18, v=(y-720)/26.18 (canvas 680x1440).
- Miniramp: deck de 2 m (v 13.5..15) com quarter dos dois lados; o do norte nasce no segundo andar. Quarter sul sobe para 2 m no trecho da miniramp (u>3.5).
- Paredão (foto do pai): laje alta e estreita em cima do quarter sul, |u-2.4|<1.1, 3,8 m. Posição exata ainda não confirmada.
- Abertura no coping da borda sul (u 1.4..3.4) com banco de 30 graus descendo na direção do paredão.
- Banco de 45 só no canto (u>7.2). Quarters NW e N separados, pontas retas.
- Transfer: no aéreo vertical com velocidade > 9.5, se do outro lado do deck existe descida dentro da pista, o skate passa por cima (miniramp <-> segundo andar; canal -> banco da ilha). Ar lateral mantém 80% da velocidade ao longo da parede (transfer entre quarters vizinhos).
- tour.py agora tem 52 pernas.

## Pista — paredão que dá velocidade + vídeo (26/12, 08h)
- Paredão: sem coping no trecho (q.corte), a transição do quarter sul emenda na laje. Mecânica própria em skatePost: no chão, |u-2.4|<1.05, v>21.2, indo para o sul a mais de 6 → sobe colado na laje (vy = k*1.5+4, até 19, chega perto do topo de 3,8 m) e volta com 15 a 19 de velocidade (resto da pista devolve no máximo 13) + manobra "Paredão" 300 pts.
- Vídeo antigo da pista (canal SkatistaBR, uns 12 anos, antes da reforma): visto só como inspiração, em 10 quadros pequenos. Dele veio a pedra baixa de manual (segundo andar, u 6.6, v -5.5, 0,28 m). No vídeo alguém dropa do topo do paredão: ainda não dá para subir lá em cima no jogo.

## Inventário do vídeo da pista (26/12, 08h30) — vídeo "SkatistaBR Apresenta Aterro do Flamengo" (youtube 0ngxwyvK4dM)
O pai confirmou: o vídeo É a pista que queremos reproduzir (reconstrução de 2014; a reforma de 2023 pode ter tirado peças). Vi 87 quadros (1 a cada 5 s), só como referência, nada baixado.
Peças vistas (minuto):
- Paredão (0:30-1:15, 5:40-6:00): laje na ponta direita de um quarter alto (~1,8 m) com deck e guarda-corpo amarelo atrás; as pessoas ficam em pé no deck ao lado da laje; à direita o quarter continua mais baixo. À esquerda o quarter faz canto curvo e segue como banco/borda baixa ao longo da lateral, com arquibancada de degraus do lado de fora.
- Crista tipo spine/hip (5:05-5:30, 6:05-6:15, 6:40): cumeeira com coping, transição de um lado e descida do outro; skatistas dão grind na crista e ollie por cima. Provável "cobra".
- Morro arredondado / vulcão (6:40-6:45) ao lado da crista.
- Pedra/caixote baixo no plano (2:00-2:10) ~0,4 m; outra caixa com borda (4:35-4:55) ~0,5 m x 3 m; borda baixa curva comprida (1:40-1:50).
- Corrimão amarelo reto e baixo, de pernas amarelas, no plano em cima de um banco largo (2:15, 3:20-3:55); corrimão descendo um banco (3:10).
- Muro vertical preto ~0,8 m com topo plano ao lado de um corredor largo (3:00): beirada de patamar como parede/borda, não transição.
- Banco reto com pintura (2:40); área tipo bowl com bancos e canto curvo de quarter alto com deck (2:20-2:50, 1:20, 3:15 com extensão subindo).
Nada disso foi construído ainda além do que já existia: aguardando o pai dizer onde ficam crista/morro/muro.

## Pista — primeiro grupo do vídeo (26/12, 09h)
- Paredão deslocado para oeste (centro u=1.2, antes 2.4), a pedido do pai (mais longe da miniramp).
- Caixa com borda no segundo andar (u 7.5, v 8.1..11.1, 0,45 m); corrimão amarelo reto no segundo andar (u 6.4, v 1.5..5); corrimão amarelo descendo o banco da abertura sul (u 1.75).
- Guarda-corpo dos decks altos agora segura de verdade (skParede: de deck > 1,1 m não se sai pelos fundos, a menos que esteja voando acima de 1 m do deck).
- Drop do deck sul ao lado do paredão funciona. Subir no deck de skate pela ponta suave do quarter oeste NÃO funcionou partindo parado (volta para trás); a pé não foi testado.
- Falta do vídeo: crista (spine), morro, muro preto vertical, borda curva baixa — esperando o pai marcar posição.

## Pista — ajustes (26/12, 10h)
- O pai mandou tirar: caixotes do segundo andar (pedra e caixa) e o corrimão amarelo que descia. Lição: não inventar obstáculo solto no segundo andar.
- Descida do segundo andar para o térreo (abertura sul): agora ondulada (curva suave em S, skSm) e com 1,5 m, alinhada com o pé do quarter da borda ao lado (v 13.8).
- Pirâmide (não aparece no vídeo) virou morro arredondado no mesmo lugar (raio 2 m, 0,7 m).
- Leitura minha, a confirmar: "crista" do vídeo = braço da ilha (quarter de um lado, banco do outro); "muro preto" = beirada leste do segundo andar.

## Pista — posições confirmadas pelas câmeras do pai (26/12, 11h)
O pai marcou na prancheta de onde cada trecho do vídeo foi filmado. Leituras:
- Crista (5:05/5:25 de D8 olhando SO; 6:05 de D8 olhando NE; 6:40 de E8 olhando SO): é a DIAGONAL da cobra + borda sul (a beirada do segundo andar com coping). Já existia; não mudou. O morro aparece atrás da ponta sudoeste: bate com o morro em (-6.3, 10.3).
- Muro preto (3:00, câmera em F10 olhando norte) e borda curva (1:45, F7 olhando oeste): o segundo andar NÃO vai até a borda leste. Ele acaba num muro reto de 1 m (SKP.leste), curvo no trecho norte, e a leste corre uma faixa no térreo (u até 8.4) que leva ao banco de 45 do canto NE.
- Caixa com borda (4:35, de A4 olhando leste): fica no corredor oeste, v ≈ -11. O curb virou essa caixa (1,1 x 3 m, 0,5 m) em (-7.6, -11.2).
- Corrimão amarelo reto (3:20, de A6 olhando leste): em cima do deck do braço oeste da ilha, com o banco na frente (u -3.8, v -6.5..-3.3).
- Corrimão descendo (3:10, de B5 olhando sul): na ponta sul do braço, acompanhando a descida (u -3.8, v 0.3..2.8).
- Paredão (5:45, de E11 em cima da miniramp olhando sul): fica na ponta OESTE do quarter alto da miniramp; à esquerda (leste) o quarter faz canto curvo. O pai pediu o paredão um pouco mais longe da miniramp (u 1.2) — vale o pedido dele. Canto curvo sudeste ainda não feito.
- Miniramp: o quarter norte nasce do segundo andar (u<6.2) e do térreo na faixa leste (u>6.2, 2 m de altura).
- tour.py: 64 pernas, FALHAS 0. O piloto é burro (linha reta a toda): quando falha, ver primeiro se é o piloto.

## Pista — limpeza depois das câmeras (26/12, 12h)
O pai: "mais fiel, mas voltou a ter construção estranha e não linear; faz o mesmo de mais cedo". Regra: toda vez que entrar peça nova, repetir a limpeza — peças padrão, sem parede de frente para linha, andar a pista inteira.
- Nova ferramenta /tmp/real/audit.py: varre a pista e lista toda parede/degrau > 0,45 m em 20 cm, com posição e direção. Conferir a lista a cada mudança: só podem sobrar topos de quarter, pontas retas dos quarters norte (pedido do pai), caixa, paredão, muro leste (paralelo à faixa) e a lateral da miniramp.
- Muro leste: inclinado em 30 cm (some o serrilhado na diagonal); bloqueio explícito em skParede para quem vem da faixa.
- Lateral oeste da transição sul da miniramp desce suave (não é mais parede para quem vem do piso sul).
- Caixa do corredor oeste encostada na borda (u -7.85); banco de 45 a partir de u 6.9.

## Pista — acabamento (26/12, 13h)
- Textura "estriando": a textura é projetada de cima, então em parede vertical ela estica em listras. Correção: no fim do canvas da pista, toda célula com degrau > 0,45 m em 10 cm é pintada com concreto liso (faixa de 11 px). Não usar dois materiais por triângulo (dá dente de serra).
- Normais da malha da pista calculadas pelo relevo exato (gradiente de skHM), não por computeVertexNormals: some o "dentinho" de sombra no topo das transições.
- Muro leste com 20 cm de inclinação.

## Pista — os andares de verdade (26/12, 14h) — MUDANÇA GRANDE
O pai contornou na prancheta o que está "no mesmo andar". Entendimento novo (substitui o anterior):
- TÉRREO (0): todo o sul, o canal dentro da ilha, o fundo da miniramp.
- SEGUNDO ANDAR (SKP.H2 = 0,7 m): TODO o norte (dos quarters norte até a ilha), o corredor oeste até v ≈ -3.8, e a faixa leste até a miniramp. Função skPiso(u,v).
- PLATAFORMA DA COBRA (SKP.HP = 1,4 m): entre o coping da cobra e o muro leste. O muro (0,7 m) separa a plataforma da faixa leste.
- Rampas segundo andar -> térreo: (a) corredor oeste, v -3.8..-2.2: duas rampas lado a lado (≤ 30 graus) com o ÚNICO corrimão amarelo entre elas; (b) saída norte pelo vão entre os dois quarters: o piso desce suave para fora da pista (a calçada em volta acompanha o nível, caindo a zero em 3,5 m).
- Coping da ilha: braço oeste no nível do segundo andar (flush com o piso do corredor ao norte), sobe na curva até 1,4 m na cobra (skHq).
- Calombo (0,45 m, raio 2,3) em (5.2, -15.4), ligando o banco de 45, a ponta do quarter NE e o banco norte da plataforma.
- Quarter oeste (sudoeste): a ponta norte do coping faz curva para a borda oeste e a rampa acompanha (sem ponta em rampa suave).
- Quarters norte ficam em cima do segundo andar (q.b = 0.7).
- Descida ondulada da plataforma: 1,8 m, alinhada ao pé do quarter da borda (r 1,8); perfil meio reto meio S para não passar de 49 graus (senão vira "vertical" e lança).
- Muro leste: fita lisa desenhada na frente do relevo (o relevo serrilha na diagonal).

## Pista — defeitos visuais das fotos do pai (26/12, 15h)
O pai joga no site (GitHub Pages) e manda prints. Defeitos e correções:
- Borda serrilhada/ondulada onde a linha é curva ou diagonal (ponta do quarter oeste, pé do muro leste): a malha agora é COSTURADA nas linhas (cada vértice perto de um coping/muro é puxado para cima da linha, com UV corrigido). Lista de linhas em buildSkatepark (LN). Toda peça nova com borda diagonal deve entrar em LN.
- Muro leste: 15 cm de inclinação, vértices no pé e no topo, normal fixa para fora, faixa de concreto liso riscada no canvas ao longo do muro (não por blocos). A fita separada foi removida.
- Lateral da miniramp: voltou a ser parede reta (a ponta "suave" ficava torta); a entrada do fundo da miniramp continua livre.
- Grafites dos quarters desceram para a parte menos em pé da transição (esticavam perto do coping).

## Pista — marcações em vermelho/azul nos prints (26/12, 16h)
Método que funciona: o pai manda print do jogo com VERMELHO no defeito e AZUL em como deve ficar. Meta dele: "tudo liso, integrado e coeso", sem textura estriando.
- Plataforma: o azul mostrou que a beirada é um MURO CONTÍNUO que contorna a ponta norte da ilha (não existe banco norte). SKP.muro = contorno pela curva da ilha (deck de 1,2 m alargando até 2,4 m, SKP.wq) + SKP.leste. Para subir na plataforma: descida ondulada do sul ou transfer; para sair pelo norte/leste: cai do muro.
- Paredes em FITA LISA (função fita em buildSkatepark): malha própria na frente do relevo, com tampa estreita. Usada no muro e na lateral oeste da miniramp. Parede nova que não seja reta nos eixos deve ganhar fita.
- Ponta do quarter oeste: arco liso de 9 pontos (antes 4 pontos, dava vinco).
- Colisão com o muro: bloqueio a 30 cm do pé para quem vem de fora + DESLIZE ao longo do muro (skDesliza) em vez de travar.

## Pista — ponta do quarter oeste, de novo (26/12, 17h)
O azul do pai na foto 1 era o PERFIL de um quarter terminando reto: a transição NÃO acompanha a curva do coping. Ficou assim: o coping e o deck fazem a curva (arco de 1,1 m até a borda oeste) com PAREDE vertical embaixo (fita lisa), e a transição termina reta em v = 17.7 (q.la = comprimento do trecho em arco sem transição).
Consequência: a ponta é uma parede virada para o norte entre u -7.3 e -6.2; quem desce o lado oeste encostado na borda bate nela. A linha oeste passa por u > -6.
Também: tolerância da costura da malha 0.75 (somem os dentinhos sob o coping nas curvas); grafite da ilha mais baixo (esticava); pintura lisa só em degrau > 0,6 m.
Lição: reproduzir SEMPRE o ângulo exato da foto do pai antes de dizer que consertou.

## Pista — correção do lugar errado (26/12, 18h)
ERRO MEU: a foto 937 do pai era a ponta do quarter NORDESTE (perna leste do quarter norte, F3-F4), vista do norte olhando para o sul — não a ponta do quarter oeste. Guarda-corpo amarelo à esquerda + coping acabando = pode ser qualquer um dos dois; perguntar ou conferir no minimapa do print (o ponto do jogador aparece nele).
- Quarter oeste (sudoeste): REVERTIDO para o arco liso em que a rampa acompanha a curva do coping (o pai disse que estava perfeito).
- Quarter nordeste: a ponta termina reta, só com o perfil do quarter. O banco de 45 voltou a ficar só atrás do coping (u > 7.5); eu tinha alargado para 6.9 por conta própria e era isso que aparecia como triângulo na frente da rampa.

## Pista — dois níveis só (26/12, 19h)
O pai marcou: canal = térreo; corredor oeste/norte = andar 1; plataforma da cobra = andar 2. Pediu: andar 2 na MESMA altura do andar 1, tudo nivelado, e a rampa B (cobra) do mesmo tamanho da rampa A (braço oeste).
- SKP.HP = SKP.H2 = 0,7 m. Coping da ilha inteiro a 0,7 m, raio 1,3. Sem muro leste (plataforma, faixa leste e norte são um piso só).
- O código do muro (SKP.muro, fita, costura ML) continua lá mas só liga se HP > H2 + 0,05.
- Miniramp: quarter norte nasce do andar (0,7) em toda a largura. Descida ondulada: 0,7 m em 1,3 m.
Agora a pista tem: térreo (sul + canal) e um andar elevado (norte + corredor oeste até as rampas + tudo a leste da cobra).

## Pista — combinado em 26/12, 19h
- O "muro preto" do vídeo (3:00) é o PAREDÃO visto de trás/de lado, segundo o pai. Não existe muro leste. Não recriar.
- Ordem: (1) o pai manda mais marcações com fotos; (2) adicionar elementos que faltam; (3) acertar o skate (transfer entre os quarters do norte, subida no deck do paredão). Acabamento fino depois dos elementos.
- Escala/alturas: o pai acha boas por enquanto. Não mexer.

## Pista — canto alto na ponta norte da ilha (26/12, 20h)
O pai mandou um quadro do vídeo (canto curvo alto, tipo bowl, com deck e gente sentada; a pintura é de outro artista, NÃO copiar) e um esboço azul por cima do jogo: a ponta norte da ilha (C3-E5) sobe.
- Coping da ilha: 0,7 m nos braços, sobe até SKP.HA = 1,9 m na curva norte (skAlto: sobe de s=9 a 14.5, cheio até 23.5, desce até 29). Raio da transição 1,3 → 2,2.
- Por fora: deck de 1,2 m e banco de 30 graus até o andar, com ombro e pé arredondados (sem quina = sem serrilhado).
- Sombra das transições na textura: blocos de 4 px, sem corte seco.
- Alturas e largura do deck são estimativa a partir do quadro (gente sentada no deck).

## Pista — fotos de referência do pai e falha do coping (26/12, 21h)
- O pai mandou prints de fotos de terceiros (Instagram) da pista real: usadas só como referência de FORMA. Não copiar as pinturas (o mural de rostos azuis é de um artista identificado na legenda) nem as pessoas.
- O que as fotos mostram: o canto alto é um ARCO (o coping sobe em curva contínua até um pico e desce, tipo pálpebra), fundo (mais alto que um adulto no pico), com guarda-corpo amarelo atrás; há uma caixa/borda baixa no plano em frente; um morro arredondado perto.
- skAlto virou um sino (cos²) centrado no ápice da curva (s = 18.9, meia-largura 8.5): pico 1,9 m.
- Falha do coping marcada pelo pai: o tubo do coping da ilha tinha poucos pontos no braço reto e ficava fora da superfície onde a altura varia. Agora o tubo é amostrado a cada 0,5 m. Regra: coping com altura variável precisa de pontos a cada 0,5 m.

## Pista — reels com ângulos novos e câmeras marcadas pelo pai (26/12, 22h)
- O pai mandou um reels do Instagram (DYqUj5bPcJP, 68 s); vi inteiro no navegador (35 quadros), só como referência de forma. Na prancheta, a seção "Câmeras do reels" usa RASCUNHOS MEUS (SVG) de cada peça, nunca quadros do vídeo (é de terceiros e mostra pessoas/crianças).
- Câmeras marcadas por ele (aproximadas): A/B no vão entre os dois quarters do norte olhando sul; C/E a oeste (u≈-10, v≈5) olhando nordeste; D a oeste olhando o caixote oeste; F a oeste olhando leste; G no plano sul olhando norte; H/I do lado de fora a LESTE olhando oeste/norte; J a leste da cobra olhando sudoeste.
- Conclusões aplicadas: (1) fora do retângulo da pista o chão é o térreo (0) e o piso elevado termina em MURINHO vertical (antes eu tinha inventado uma rampa suave de 3,5 m) — skHM devolve 0 fora de iu/iv, com fitas lisas nas três beiradas; (2) RAMPA DE ENTRADA no vão norte (u -4.75..-2.6, v -23.3..-21), pintada de escuro, subindo do chão de fora até o andar; (3) segundo CAIXOTE comprido (5 m) na plataforma leste, lista SKP.cx = [u, v, meia-largura, meio-comprimento, altura]; (4) o corrimão amarelo entre as duas rampas oeste virou ARCO; (5) cantoneira de ferro no pé das rampas oeste.
- Estimado/não garantido: posição e direção do caixote leste (na foto ele é diagonal e a plataforma real é mais larga; aqui ficou reto norte-sul em u=5.7 para não fechar a faixa leste); orientação do arco; comprimento da rampa de entrada. Não feito: meio-fio pintado em volta, cunha pontuda (J), pintura escura do banco da cobra.
- Quem vem de fora a pé só entra pelo térreo (oeste, v -2.2..16.6; leste, v 17.2..20) ou pela rampa norte.
- Tour: 75 pernas; as pernas "contorna por fora/entra na faixa leste" foram trocadas (agora há murinho).

## Pista — curb no coping, junção nordeste, coping arredondado (26/12, 23h)
- O pai mandou REMOVER o caixote leste: o que o vídeo mostra é uma ELEVAÇÃO NO PRÓPRIO COPING da cobra, e o lado de trás dessa elevação (oposto à rampa) forma um curb. Feito: skCurb(s) sobe o coping 0,4 m num trecho de 5 m do braço leste (v -5.4..-0.4), deck de 0,9 m e queda reta atrás (fita lisa + borda para grind em u=5.75). Lição: caixote solto em cima de plataforma = suspeitar; perguntar antes.
- Junção nordeste (print dele): a ponta do quarter do nordeste terminava em parede com recuo ao lado do banco de 45°. Agora a transição continua e é cortada pelo plano de 45° (min dos dois), fechando a quina sem parede.
- "Junção dos copings meio dura": os caminhos da ilha e do quarter norte/nordeste passam por skArred() (cada vértice vira uma curva de Bézier curta). Regra: nenhum caminho de coping com quina viva.

## Pista — corredor oeste: caixote, descida, funbox (26/12, 23h30)
- Notas do pai na prancheta + quadro do vídeo. De norte a sul no corredor oeste: andar (0,7) -> CAIXOTE (v -15,1..-12,1, encostado na borda) -> DESCIDA (SKP.ds, v -11,9..-9,3) -> plano no térreo -> FUNBOX (SKP.fb: sobe -5,8..-3,5, reta até -0,9, desce até 1,4; uns 17 graus) com o corrimão amarelo na RETA.
- Corrimão: barra reta com dois pés curvos para dentro (o "arco" de antes era leitura errada minha).
- Curb da cobra: agora é peça sólida (ExtrudeGeometry) de quina viva, definida por SKP.cb [v0, v1, altura]. As fitas dos murinhos também têm quina viva (vértices duplicados entre face e tampa).
- Tirei a cantoneira de ferro que eu tinha posto no pé das rampas antigas. No reels ela corre ao longo da BORDA oeste, ao sul da funbox (não feita).
- Grind testado com /tmp/real/gr.py: caixote->descida, corrimão nos dois sentidos, curb da cobra.

- A cópia caneta.html do repositório ficou VAZIA de 26/12 06h até as 21h (a troca por regex gravou arquivo vazio). Agora é só copiar /home/claude/caneta/index.html por cima; não usar regex.

## Pista — FORMA CONGELADA + polimento (27/12, 0h)
- O pai aprovou: "A pista agora está perfeita". A FORMA NÃO MUDA MAIS sem ele pedir. Teste: node /tmp/real/hash.mjs (compara 346 mil alturas e os corrimãos com a referência; cópia em ferramentas/testes/forma_da_pista.mjs). Tem de dar "pontos diferentes 0".
- Lista dele daqui em diante: polir texturas e módulos; mecânicas e otimização do skate; personalizar grafites/cores/estilo; outras pelúcias andando na pista.
- Otimização: skPD com segmentos pré-calculados e sem hypot; skHM descarta peças longe (skCaixa). 4,2 -> 0,9 microssegundo por consulta, resultado idêntico.
- Pintura: concreto numa tela guardada (pistaBase) e arte por cima (pistaPinta), 2048x4096 (1536x3072 no toque). ARTE = {est, pal, piso, metal, seed}, guardado em localStorage 'koala-pista-arte'. Estilos em DESENHO/CARIMBO (tudo inventado), PALETAS, PISOS, METAIS. Murinhos leste/oeste têm textura própria (ARTE.muro). Material pistaMat: granulado projetado pelos três lados e textura suavizada onde a rampa é em pé.
- Ateliê: patch_66_atelie.py, tecla G ou botão "Pintar a pista", só aparece perto da pista. Só vale no aparelho de quem mudou (não vai para o outro jogador online).
- Outras pelúcias: SKBOT.R (4 circuitos) e SKBOT.J (jeito de cada uma). Usam a mesma física e as mesmas manobras, sem som nem pontos; desviam, recuam quando ficam presas e, longe do circuito, trocam para o mais perto. Teste: /tmp/real/bots_run.py (90 s simulados).
- Falta em mecânica: transfer entre os dois quarters do norte; subir de skate no deck do paredão.

## Pista — acabamento refeito e grind por escolha (27/12, 1h)
- 13 prints do pai com texturas clipando. Causa única: a pista era um relevo só (paredes = triângulos esticados, fitas brancas tapando). Agora: pistaMalha() = superfície lisa, vértices encostados nas linhas, cada triângulo mede a altura pelo seu lado e se divide onde curva; `parede()` = muros exatos; caixote, paredão e curb = sólidos; sweep() = canos com ponta fechada. skHM(u,v,vis=1) = superfície sem os sólidos. Arte recortada por peça; rabiscos só em chão plano. Câmeras dos prints: /tmp/real/pv.py.
- Forma: única mudança = acertos de acabamento (deck preenchido nos cantos NE e SO, onde o guarda-corpo já passava mas o chão faltava; pontas de 10 cm; subida do coping do curb em curva; guarda-corpo sudeste acompanha o deck mais alto). Referência do teste de forma regravada depois disso.
- Mecânica (pedido dele: "poder escolher se vai dar grind ou não"): NADA automático. No ar, o botão do SKATE (R / K / Y no controle / Skate no toque) desliza; sem apertar, não desliza.
- Aéreo (skDecola/skFolha): sem pular, sobe e volta para a mesma rampa com o embalo; pulo na borda sobe mais (soltar até ~2,4 m antes vale: skGuarda); pulo + frente rápido = passa para a rampa do outro lado; pulo + frente devagar = sobe no deck. No ar a pelúcia anda numa folha em pé que acompanha a curva do coping.
- Inspiração: só ideias públicas (guias e a descrição de um projeto aberto de estudo). Nenhum código de jogo copiado; não usar código vazado.
- Testes: /tmp/real/mec.py (13 cenários), gr.py, tour.py (transfer agora pede pulo).
- Falta: transfer entre os dois quarters do norte ainda não é confiável.

## Skate — rolamento, paredão de verdade e uma animação por manobra (27/12, 3h)
- Tecla decidida pelo pai: grind fica no R (botão do skate no ar). NÃO usar setas para manobra.
- Velocidade no bairro: teto 14,5 -> 19,5, arranque o dobro, atrito 0,28 -> 0,13, curva mais fechada (patch_69_rolamento.py). Aéreo = k*0,6+5 (até 15).
- Paredão (SKP.pd): a transição do quarter continua quase em pé (76 graus) até 3,8 m, coping no topo com grind. skCola() mantém as rodas na parede. O impulso artificial de antes saiu. Pele própria (ARTE.pared): escorridos, marcas de roda, emendas e mural inventado que segue o ateliê.
- Coping sudeste: agora amostrado a cada 12 cm onde a altura muda (antes afundava ao lado do paredão).
- Manobras: skate.js, objeto MANOBRA, uma função por nome (flips, grabs, deslizes e especiais dos 3 jeitos de andar). Direção vale como aparece na tela; sem direção, alterna. Patins presos a cada pé. Folha de conferência: /tmp/real/man.py.
- Transfer: voo travado (S.voo) para cair na outra rampa; pulo + frente até 11 de velocidade sobe no deck.
- Falta: transfer entre os dois quarters do norte; Penguim ainda se enrola às vezes; mural nas costas do paredão.

## Velocidade, skates personalizados, linhas e descanso, Angolano (27/12, 5h)
- **Velocidade**: 14,5 foi "lento", 19,5 foi "rápido demais". Agora a remada para em 15,5–16 (≈30 km/h na escala da pista) e perde força conforme acelera; `skRola` faz o rolamento (atrito constante + vento ao quadrado) e o bombeio (segurar/agachar na transição). Tetos: 26/27 embalado, pouso 18, paredão 15,5–20, grind 20.
- **Skates**: `skateRefaz(c)` monta tudo (shape com bico/rabo, lixa, desenho embaixo, eixos, rodas que giram; patins com bota e 4 rodas ou em linha). Escolhas em `RODA`, salvas em `koala-skates`. Painel G com abas (Pista / skate de cada jogador). Ouro das missões vira opção de cor se a pessoa já personalizou.
- **Pelúcias**: 15 linhas em `SKBOT.R` (sorteadas, sem repetir as 3 últimas nem a de outra), descanso em `SKBOT.P` (no máximo 2 por vez) ou no isopor do Angolano.
- **Angolano**: `ANG`/`angMonta`, na grama a oeste (u −13,35, v −2,1), voltado para a pista. Pessoa que existiu e a família quer lembrar com carinho: pele muito escura, simpático, sem copiar a foto do ambulante. Só água, suco, refrigerante e biscoito, sem marca. Roupa descrita pelo pai (27/12, 6h): short, chinelo, camisa e boné, pessoa humilde; cores e rosto ainda são invenção. Sem avental, boné liso sem marca.

## Fakie e Penguim em pé (27/12, 7h)
- `S.fk` = andando de costas (só visual e pontos; a física segue a velocidade). No ar, segurar Q/E, vírgula/ponto ou LT/RT gira; um **toque** encaixa meia volta exata (`S.spT`) e na rampa isso anula a virada automática → desce de fakie. Quem não toca continua virando sozinho. Subir pouco e soltar o direcional também devolve de fakie. De costas, a próxima rampa devolve de frente; ollie 180 troca; desvira sozinho após 5 s no plano. `S.fs`/`S.fo` suavizam a troca.
- Penguim agora é `ride: 'skate'` (azul com peixinhos), usa as manobras de skate. As de barriga ficaram no código sem uso; o especial Nevasca Total continua.

## Embalo, passar direto e slides no coping (27/12, 8h)
- **Freio depois do aéreo**: era a direção ainda apertada para a rampa virando freio. `S.tr` ignora essa direção até a pessoa mexer nela (máx. 4 s). Pouso do aéreo devolve um pouco mais do que levou (teto 21), menos arrasto acima de 15,5, bombeio vale com direção a favor OU pulo segurado.
- **Passar direto** (`skPassa`): pulo segurado/solto na borda + direção para a frente = cruza para a rampa ou o chão do outro lado, mantendo velocidade (`S.voF`). Pulo até 0,4 s depois de sair também vale e aceita o deck. Soltar a direção na borda = aéreo alto. Quarter com deck curto: sem o segundo pulo continua vertical.
- **Vão do norte** (`skVao`): quem sai pela lateral de um quarter voa até o outro.
- **Slides** (só skate): direção para a rampa = Noseslide, para a pista = Tailslide; apertar R de novo troca para Nosebluntslide/Bluntslide (`SLT`; 50-50 e Nosegrind também trocam).

## Esc no menu de controles (27/12, 9h)
- Esc fecha o "Como jogar"; abrir com H solta o mouse para o primeiro Esc já funcionar.

## Fakie é o padrão e blunts corrigidos (27/12, 10h)
- Sem girar, a rampa devolve de fakie; quem sobe de fakie volta de frente. Q/E, vírgula/ponto, LT/RT só giram: toque = 180 (desce de frente), segurar = 360, 540... Não há mais virada automática no aéreo. (Substitui a regra do toque das 7h.)
- Bluntslide/Nosebluntslide: rodas em cima da borda, ponta (rabo ou bico) travada no lado da pista, a outra ponta para o alto por cima do deck; o corpo fica do lado da pista. Ao trocar, a pelúcia vira 180.

## Pereirão (27/12, 11h)
- `pereirao.js` (via `patch_70_pereirao.py`) e missão em `pereirao_missao.js`. Casas = prefeitura; traçado dos 14 caminhos = OpenStreetMap, empurrado para fora das paredes quando os dois mapas não batem (`desvia`).
- `TRI`/`triH`: piso nivelado por cima do morro (somado em `cityH`). Trecho com mais de 20% de subida vira escada, com corrimão se couber.
- Morrinho: maquete de uns 350 m² (tamanho citado pelo projeto), com vielas onde se anda; casinhas geradas, não copiam a obra. Não usamos nomes de pessoas.
- Inventado: cores dos degraus, corrimãos, postes, plaquinhas, vendinha, mirante, coisas nas lajes, moradores.
- Missão nova `morrinho` (11 no álbum). Teste: `/tmp/real/pwalk_run.py` anda por todos os caminhos ida e volta.
- Pendente: fim do caminho principal lá em cima acaba numa casa; uma esquina perto de (-668,-408) prende na volta.

## Fim da General Glicério: Cidade-Jardim Laranjeiras (27/12, 12h)
- Dez torres (fichas `CJ …` em `arq_dados.py`) + `OM prédio das faixas de barro` (Ortiz Monteiro), a partir das fotos de rua de março/2026. Tipo de andar novo `faixa` (arq.js), térreo com `frisos` e `mar`quise.
- `glicerio.js` (patch_71): canteiros com gradil baixo, cerca viva, touceiras, vasos e travessias listradas; posição automática onde há calçada livre, não medida um a um. Carros no meio-fio em `arq_dados.py`.
- As torres viraram retângulos (sem o recorte em H). Lojas sem nome. Anel de prédios em volta e o fundo da rua continuam genéricos.
- Fatos: rua com 97 árvores de 37 espécies (inventário de 2022, UFRRJ); prédios com nomes de cidades de Pernambuco. Não usados no jogo ainda.

## Liceu por dentro, pendências do Pereirão e costas do paredão (27/12, 13h)
- `liceu_quadra.js` (patch_72): quadra verde entre o casarão e o prédio de salas, toldo, placas solares, telhado curvo do ginásio. Posições e cores tiradas da vista aérea; linhas da quadra, bancos, bolas e crianças inventados. Fachadas com andar `cores` (painéis) e `ginasio`.
- O prédio de salas tinha dois contornos na base da prefeitura; ficou um, com 17,1 m. Portão verde corre para o lado quando alguém chega (`liceuUpd`); porta azul do pátio aberta. "Quadra do Liceu" entrou na viagem rápida.
- Pereirão: o caminho principal agora termina antes da casa e todos os caminhos passam ida e volta em `pwalk_run.py`.
- Costas do paredão: `ARTE.costas`, muda junto com a pintura da pista. Forma da pista intacta.
- `patch_74_guia.py`: o guia das missões prefere rua e escadaria dentro do Pereirão.
- Continuam esperando o pai: fotos do condomínio; perguntas abertas (caixote, borda de ferro oeste, prédio da vó, bustos do Guinle, nome da pracinha, acesso à plataforma do trem).

## Revisão da cidade (27/12, 14h)
- Ladeiras (`city_b.js`): quando o chão da rua fica bem abaixo do piso do prédio, a parede de pedra virou térreo na altura da calçada (portas, lojas, toldos) e o que sobra ganha janelas. Só paredes a menos de ~9 da rua; pedra continua no desnível restante.
- Palácios do Catete, Guanabara e Laranjeiras têm fichas próprias em `arq_dados.py` (`topo='balaustre'|'mansarda'`, `aves`, `portico`, `frente`, `semcal`). Contornos = base da prefeitura. Laranjeiras: vista aérea. Catete: foto pequena. Guanabara: vista aérea parcial; colunas, frontão e cor não foram conferidos. Número de janelas e aves simplificado.
- +430 carros parados (sorteio próprio, sem mexer nos outros sorteios), fora de Alice, Pereira da Silva, Glicério, esquinas e missões. Posições inventadas.
- Guia no Pereirão: `flowPen`/`flowCt` (patch_74) não mandam mais subir escadaria pela lateral; pipas e Morrinho antes travavam em (-727,-540).
- Pracinha renomeada: Praça Maria Portugal (Google Maps; no OpenStreetMap, Largo Maria Portugal).
- Encerrado pelo pai: a pista fica como está (caixote e borda de ferro).

## Museu da República e jardim (27/12, 15h)
- `museu.js`, `museu_missao.js`, `patch_75_museu.py`; caminhos, lago único e árvores do jardim em `arq_dados.py` (aplicar). Fachada do palácio refeita pela vista da rua (substitui a das 14h) e o anexo/Galeria do Lago tem ficha.
- Fontes: mapa oficial do jardim (publicação do museu, 2019), OpenStreetMap, foto aérea da prefeitura e vistas de rua de 2021 a 2026. Nenhuma foto está no jogo.
- Do mapa: chafariz grande no centro da alameda, chafariz dos leões, lago e rio com três pontes, gruta com cascata, coreto, cinco esculturas dos continentes, parquinho, viveiro.
- Simplificado/inventado: as esculturas (crianças de túnica, bichos arredondados), o conteúdo do "viveiro" (mudas), cascata, busto da frente sem nome, piqueniques, bancos, postes, quantidade e lugar exato das palmeiras e árvores. Fora: interior do museu, cinema, bistrô, usina, esculturas de terracota.
- `lat0`/`corP` em arq.js: térreo com janela e cor próprias. `flowMu` no patch_74: o guia usa os portões em vez de atravessar a grade.
- Missão nova `museu` (12 no álbum). Testes: `/tmp/real/muwalk.py` (pontes, gruta, portões, ida e volta).

## Museu da República por dentro (27/12, 16h)
- `museu_dentro.js` + `museu_missao2.js` + `patch_76_museu_dentro.py`. Continua em MODE 'city', mas com `MUS.on`: altura (`musH`), OCC, colisores e grupo próprios em x=6000; `updateCity` vira `musUpd`. Construído na primeira visita. Entrada: círculo na porta da Rua do Catete; saída: círculo no hall ou botão "Sair do museu".
- Seis salões: Nobre, Pompeano, Amarelo, Azul, Mourisco e de Banquetes, mais hall e escadaria. Cores, pisos e móveis seguem as vistas internas de 2022 e os textos do museu; o Mourisco não foi visto com segurança (só o texto: inspirado em Alhambra).
- Inventado/simplificado: a planta (na vida real os salões ficam em cima do térreo; aqui ficam em volta da escada, para nada ficar um em cima do outro), pinturas e quadros (natureza, nenhum copia obra do museu), vitral, piano no Salão Nobre (visto de relance no Amarelo), visitantes, carimbos. Fora: Capela, Salão Ministerial, salas de exposição do térreo e o 3º andar (quarto do presidente), triste demais para o jogo.
- Missão `salao` (13 no álbum). Sem skate lá dentro. Testes em /tmp/real: `musrun.py` com `mu_anda.txt` (passeio completo), `mu_mis.txt` (missão), `musrun2.py mu_dois.txt` (dois jogadores).

## Controle nos menus e ladeiras (27/12, 17h)
- `controle_menu.js` + `patch_77_controle.py`: direcional/analógico escolhe, A confirma, B volta, Start (ou tecla P) abre a Pausa (Álbum, Mapa, Pintar, Como jogar, Opções, Voltar). Vale da abertura ao fim. `PADM.mudo` impede que o botão usado no menu vire pulo ou abraço ao fechar. No painel de pintar, só quem abriu fica preso ao menu.
- Opções > Controle: escolhe se o primeiro controle é do Jogador 1 ou do 2 (guardado no navegador). Sozinho, é sempre o primeiro. As dicas falam o botão do controle (X/Y/LB ou □/△/L1) quando a pessoa usa o controle.
- Teclado: Jogador 2 troca de pelúcia com J. Antes era M, que também abria o mapa.
- `city_b.js`: parede em ladeira vira degraus (até 1,5 de desnível por pedaço), cada um com o térreo na calçada; laterais longe da rua ganham janelas no lugar da pedra. Prédios `fv` e `s 10` ficaram como eram.
- Saída do condomínio: quina dos fundos do 660 aparada (2,6) e guia com `flowMu` nessa área. Em `pinch.py` o robô ainda enrosca saindo de dois pontos bem encostados na parede.
- Testado com controle simulado (`padtest.py`, `padtest2.py`), não com controle de verdade.

## Revisão de ruas e prédios, Rua das Laranjeiras (27/12, 18h)
- Auditoria: `/tmp/real/audit.py` (prédio, árvore, poste e carro em cima da rua), `audg.py` (o que barra cada rua e passagem do mapa, e degraus no asfalto), `aer.py` (mapa por cima da foto aérea). Traçado conferido com a foto aérea em 12 recortes.
- `gerar.py`: abre nos prédios baixos as vilas, becos e escadinhas do mapa aberto que o contorno da prefeitura tapava (111 prédios); retângulo de ficha que avançava no asfalto é recortado pela rua (`aparado na rua`); quiosques e guaritas soltos com altura de prédio viram térreos; árvores no asfalto ou no meio da passagem saem. As galerias comerciais continuam fechadas.
- Fichas novas pelo Street View de 2018 a 2026: fim da General Glicério (8) e Rua das Laranjeiras da Rua Alice à Soares Cabral (36), com o palácio amarelo do Instituto dos Surdos (`engole` = contorno de terreno que vinha como prédio). Lojas sem marca; cores das vitrines e letreiros aproximadas ou inventadas. Desenhos dos murais da escola municipal não copiados.
- Lugar novo na lista: Instituto dos Surdos. Fora: interior, grade inteira do jardim, cúpula.
- Condomínio: quina dos fundos do 660 aparada mais (11,5 x 5). `pinch.py` agora passa dos 12 pontos.
- Leveza: varandas e aparelhos de ar sem as faces escondidas, carro simplificado além de 170, montanhas sem a parte enterrada. Triângulos por quadro com dois jogadores: 11% a 38% menos.

## Laranjeiras até o Largo e Rua do Catete (27/12, 19h)
- Fichas novas (Street View de 2018 a 2026): Rua das Laranjeiras da Soares Cabral ao Largo do Machado (24, com o castelinho de torre azul, o mercado antigo do arco, o casarão amarelo) e Rua do Catete em frente ao museu (14 sobrados). Total: 215 fichas.
- `arq.js`: `topo='ameias'` (torre redonda e ameias) e andar `t='xadrez'`.
- Não vistos de frente (a vista da rua não abriu): lado sul da Laranjeiras entre 380 e 500 e alguns prédios soltos; continuam no estilo automático.
- `/tmp/real/macaco.py`: botões ao acaso nos dois jogadores em 21 lugares, 31.500 passos, sem erro, sem pelúcia fora do mapa e sem memória crescendo.
- Conhecido: no parquinho do museu, em linha reta, o robô de teste esbarra num brinquedo (já era assim).

## Rua Alice e paredes repetidas (27/12, 20h)
- 14 fichas novas na Rua Alice, da pracinha para cima (Street View de março de 2026). Bares e lojas sem nome; murais dos muros não copiados. Total: 229 fichas.
- `gerar.py`: prédio genérico que entrava num prédio com ficha perde o pedaço repetido (39 casos; as paredes piscavam uma por cima da outra).
- Atenção em `arq_dados.py`: `AL` é a Rua Sebastião de Lacerda; a Rua Alice é `RA`.

## Ruas Ipiranga, Gago Coutinho e Marquês de Abrantes (27/12, 21h)
- 29 fichas novas (Street View de 2019 a 2026): Ipiranga 18 (casas geminadas vermelhas e amarelas, sobrado dos cinco arcos, prédio azul arredondado), Gago Coutinho 7, Marquês de Abrantes 4. Total: 258. Sem nome de loja ou de hotel.
- Palácio do Instituto dos Surdos com torreão e cúpula (`cupula=1`); proporção da cúpula estimada pela foto.
- Não vistos (a vista da rua não abriu): pontas da Ipiranga e metade sul da Marquês de Abrantes; seguem no estilo automático.

## Conde de Baependi, São Salvador e Cosme Velho (27/12, 22h)
- 23 fichas novas (Street View de 2010 a 2026): Conde de Baependi 10, São Salvador 3, Cosme Velho 10. Total: 281.
- Cosme Velho, trecho da Austregésilo: a foto é de 2010, pode ter mudado.
- A casa de tijolos da praça da estação do trenzinho não foi casada com um prédio do mapa.

## Praia do Flamengo, Dois de Dezembro e Senador Vergueiro (27/12, 23h)
- 48 fichas novas (Street View de 2024 a 2026): Praia do Flamengo 21 (com o castelinho de torre pontuda, `cone=1`), Dois de Dezembro 13, Senador Vergueiro 14. Total: 329. Lojas sem marca.
- Número de andares vem da base da prefeitura; divisão das fachadas é aproximada.

## Paissandu, Silveira Martins, Buarque de Macedo e Bento Lisboa (28/12, 0h)
- 26 fichas novas (Street View de 2024 a 2026). Total: 355. Nomes de lojas e hotéis fora.
- Rua Paissandu com 111 palmeiras-imperiais em duas fileiras (`J.imperiais`; altura e distância estimadas). Lugares novos: Rua Paissandu e Castelinho do Flamengo.
- `err.py` não acusa erro ao montar a cidade; para isso usar `gwalk.py` ou `macaco.py`.

## Catete, Flamengo e Laranjeiras: mais quatorze ruas (28/12, 1h)
- 66 fichas novas (Street View de 2024 a 2026): Barão do Flamengo, Pinheiro Machado, Soares Cabral, Mário Portela, Esteves Júnior, Almirante Tamandaré, Machado de Assis, Coelho Neto, Corrêa Dutra, Andrade Pertence, Ferreira Viana, Leite Leal e trechos do Catete. Total: 421. Nomes de lojas, hotéis e instituições fora.
- Cada rua foi vista em um ou dois pontos; os prédios entre um ponto e outro continuam genéricos.
- Cuidado: `base2` é `[cor, altura]`; `xadrez` é o quadriculado do clube e precisa de `cor` e `c2`.
- `/tmp/real/rh.py saida.jpg x,z,rumo …` fotografa o jogo no mesmo rumo do Street View.

## Mais doze ruas (28/12, 2h)
- 40 fichas novas (Street View de 2021 a 2026): Marquesa de Santos, Gago Coutinho, Moura Brasil, Ribeiro de Almeida, Luiz Cantanhede, Barão de Icaraí, Cruz Lima, Marquês de Paraná, Fernando Osório, Belisário Távora, Cardoso Júnior e Almirante Salgado. Total: 461.
- As pichações reais não foram copiadas. Na Cardoso Júnior os muros ficam mais baixos do que na rua.

## Segunda leva de fachadas, vitrines e sacadas redondas (28/12, 3h)
- 72 fichas novas (Street View de 2024 a 2026) nos trechos que faltavam da Paissandu, Conde de Baependi, Marquês de Abrantes, Laranjeiras, Bento Lisboa, Dois de Dezembro, Silveira Martins, Coelho Neto e vizinhas. Total: 533.
- `vitrine` em arq.js: seis tipos de loja sem marca (roupa, quitanda, padaria, farmácia, livraria, porta de aço meio fechada), sorteados pela posição. O tipo de cada loja é inventado.
- Varanda com `curva=1` fica redonda.
- `/tmp/real/plano.py` escolhe os pontos do Street View que mostram mais prédios ainda sem ficha.

## Terceira leva: Laranjeiras alta, Paulo VI, Itambi e vizinhas (28/12, 4h)
- 46 fichas novas (Street View de 2024 a 2026). Total: 579. Na Rua Paulo VI aparecem os fundos dos prédios da Marquês de Abrantes atrás de um muro; os grafites do muro não foram copiados.

## Quarta leva: Flamengo e Catete (28/12, 5h)
- 44 fichas novas (Street View de 2024 a 2026): Senador Vergueiro, Praia do Flamengo, Barão do Flamengo, Corrêa Dutra, Andrade Pertence, Buarque de Macedo, Dois de Dezembro, Pedro Américo, Princesa Januária, Barão de Icaraí e sobrados do Catete. Total: 623.

## Quinta leva: Laranjeiras e Paissandu; casas baixas na altura certa (28/12, 6h)
- 40 fichas novas (Street View de 2024 a 2026). Total: 663.
- Casas de 1, 2 e 3 andares tinham herdado a altura do prédio de trás; agora `cap=1` limita a 5,6 / 9,2 / 12,8 m (valores estimados pela foto).
- Varetas das grades passaram de caixas para chapinhas de duas faces. Com 294 fichas a mais, os triângulos por quadro ficaram iguais aos da versão das 23h (medido em três pontos).

## Sexta leva: Laranjeiras alta e Cosme Velho (28/12, 7h)
- 26 fichas novas. Total: 689. A pracinha Múcio Leão só tinha foto de 2013, à noite: as janelas brancas e a cor creme dos três blocos são aproximadas.

## Gradil do Instituto dos Surdos (28/12, 8h)
- Mureta de pedra com gradil de ferro em toda a frente, portão entre pilares e saída de carros (Street View de 2024). Falta o pórtico branco da entrada e as janelas em arco do meio.

## Entrada do Instituto dos Surdos e sétima leva (28/12, 9h)
- `nobre=1` na ficha: térreo em arcos com galeria de colunas brancas e terraço de balaústres em todas as paredes viradas para a rua. Usado no Instituto dos Surdos, com escadinha e guarita (Street View de 2024). As janelas de cima continuam retas; na foto as do meio têm frontão curvo.
- Fichas novas na Leite Leal (casarões de tijolo rosado), Cantanhede, Marquês de Pinedo e Cardoso Júnior. Total: 700. O "casario laranja" antigo estava no prédio errado e foi trocado.

## Viadutos da Pinheiro Machado e Túnel Santa Bárbara (28/12, 10h e 11h)
- `v2/viaduto.js` + `patch_80_viaduto.py`. Viaduto Engenheiro Noronha (duas pistas, mureta no meio, postes duplos) sobe perto do Jardel Filho, passa por cima da Rua das Laranjeiras e desce até o Túnel Santa Bárbara. Viaduto Jardel Filho cruza por cima dele.
- Traçado: OpenStreetMap. Alturas: altitudes das panorâmicas do Street View, arredondadas em metros; perto do Jardel Filho foram ajustadas para caber a passagem de um sob o outro.
- Duas alturas no mesmo lugar: `VIA.y` (altura da pelúcia) decide se vale o chão ou a laje, em `cityH` e `cityBlocked`. Fora do `updateChar` vale sempre o chão.
- Inventado ou simplificado: pintura colorida dos pilares (os grafites reais não foram copiados), número e posição dos pilares, desenho dos postes, lajes sem juntas. O túnel é só a boca: não dá para entrar.
- Teste: `viawalk.py` percorre as pistas nos dois sentidos, a pé e de skate, por cima e por baixo, e um macaco em cima da laje.
- Também: frontões curvos no Instituto dos Surdos, escadas e empenas na Leite Leal, janelas nos porões da Cardoso Júnior.
- Às 10h o caminho guiado de seis missões tentava atravessar o paredão do túnel; às 11h o bloqueio ficou mais grosso e as 13 missões voltaram a ser alcançadas.

## Rampas dos viadutos retas (28/12, 12h)
- As rampas subiam 20 a 30% no pé e 5 a 7% no resto, e pareciam inchadas. Agora cada lado tem uma inclinação só (Noronha 4,5% e 6,5%; Jardel Filho 6% e 7,7%), com curva suave no alto e nos pés. O morro sob o Jardel Filho foi rebaixado onde empurrava a pista.
- Frestas estreitas entre duas pistas viram asfalto (`buildRoadField`).

## Clube Fluminense (28/12, 13h e 14h)
- `fluminense.js` (fora), `flu_dentro.js` (dentro), `flu_missao.js` (três missões), `patch_85_fluminense.py`. Antes só havia um bloco genérico e um campo com árvores no meio.
- Fora, pelo Street View de 2024 e a foto aérea: sede branca com varanda em curva, ala com janelão e marquise, gradil, muro de três cores, arquibancada coberta e arquibancada em curva. Dá para subir nas duas. O terreno do campo foi aplainado.
- Inventado ou simplificado: alas e janelas de fundos, número de degraus, bancos, mastros, placa com o nome. O escudo do clube não foi usado.
- Dentro (usa o mesmo sistema do museu, com `MUS.flu`): hall, sala de troféus, salão nobre, memória do estádio e vestiário. Só vi fotos de duas salas; planta, vitrais, taças, fotos antigas e móveis são inventados.
- Bola com física própria (`fluBola`): anda, quica e conta gol. No jogo em dois aparelhos a bola não é sincronizada.
- Missões: Gol das Laranjeiras, Ninho no gramado, Taças brilhando. O álbum passou de 13 para 16 figurinhas.
- Testes: `fluwalk.py` (bola até o gol, portões, arquibancadas, macaco) e `flurun.py` (salas, taças, saída).

## Revisão geral: chão, térreos, lojas e Palácio Guanabara (28/12, 15h)
- Chão: o recuo dos prédios era pintado de grama porque a copa das árvores na foto aérea parece gramado. Agora é piso; parques, jardins do mapa e mato do morro continuam verdes. O gramado tem borda nítida com guia de concreto; no morro a borda é irregular.
- Prédios genéricos: quatro térreos diferentes (garagem, gradil com jardim, pilotis, mármore com porta de madeira) e grão de reboco nas paredes.
- Lojas: miolo pintado (quitanda, padaria, farmácia, livraria, roupas) e letreiro com nome comum. Nenhuma marca; o tipo de cada loja é sorteado, não é o que existe na rua.
- `guanabara.js`: palácio amarelo com torreões de cúpula, escadaria dupla que dá para subir, mastros, gramados e palmeiras, pelo Street View de 2024. Antes estava branco e sem cúpulas. Lados, fundos e número de janelas são inventados; não dá para entrar.

## Castelinho do Flamengo e sacadas (28/12, 16h)
- `castelinho.js`: torre oitavada com telhado em ponta, varandas de arco, galeria no alto, muro baixo de pedra com gradil, pelo Street View de 2024. As pichações não foram copiadas. Fundos e números de janelas são aproximados; não dá para entrar.
- Sacadas dos prédios genéricos: quatro modelos (gradil escuro, gradil claro, alvenaria, vidro) no lugar da caixa lisa. Num dos três pontos medidos os triângulos por quadro subiram de 1,21 para 1,56 milhão antes de encurtar a distância de desenho; os outros dois não mudaram.

## Oitava e nona levas de fachadas e empenas (28/12, 17h)
- 58 fichas novas pelo Street View de 2024 a 2026: Praia do Flamengo, Paissandu, Praça José de Alencar, Ministro Tavares de Lira, Senador Vergueiro, Marquês de Abrantes, Machado de Assis, Dois de Dezembro, Buarque de Macedo, Senador Corrêa, Cardoso Júnior alta e Campo Belo. Total: 758. O casarão ao lado do terracota, na Cardoso Júnior, é amarelo e estava com a cor trocada.
- Vários prédios da Paissandu estavam atrás das árvores na foto: só as cores e o térreo são seguros.
- Empenas lisas (`t='liso'`) ganharam basculantes, ar-condicionado e cano de descida em posições inventadas.
- Cinco fichas não acham prédio (duas são o mesmo prédio repetido no mapa).

## Lotes que viraram blocos maciços e mais fachadas (28/12, 18h)
- Achado: a planta da prefeitura grava o contorno do lote inteiro (embasamento, pátio, piscina) com a altura da torre. Em 35 lotes o jogo erguia um bloco maciço do tamanho do terreno. Conferidos um a um na foto aérea, agora têm 2 andares e as torres de dentro ficam de pé sozinhas. O maior é o condomínio da Bento Lisboa (oito torres sobre uma galeria de lojas). A altura de 2 andares é estimada, não medida.
- Os pátios e piscinas desses lotes aparecem como laje lisa.
- Mais 49 fichas pelo Street View de 2021 a 2026 (total 807): Bento Lisboa, Ferreira Viana, Catete, Corrêa Dutra, Dois de Dezembro, Marquês de Paraná, Marquês de Abrantes, Senador Vergueiro, Largo do Machado, Pinheiro, Paulo VI.
- gerar.py voltou a levar 1 minuto (a conferência de árvores dentro de prédio levava 5).
- Fluminense: a linha-guia cortava a quina do muro ao lado do portão quando se vinha pelo leste; agora contorna pelo portão. O robô de teste passou a seguir o próximo ponto da linha ali, e não o seguinte.

## Paredes que piscavam, lojas e mais fachadas (28/12, 19h)
- A planta da prefeitura desenha o mesmo prédio em camadas (contorno geral, corpo, caixa d'água) e o jogo erguia todas, cada uma de uma cor, com paredes no mesmo plano. 2.122 camadas escondidas saíram e 935 que passam da altura da de fora foram recuadas 18 cm e pintadas da mesma cor. De 10.890 para 8.769 volumes.
- 44 casos de duas fichas no mesmo lugar: a mais baixa perde o pedaço comum; quando uma cabia inteira na outra, ficou a maior (umas quinze fichas saíram).
- Lojas: 14 tipos (eram 6), com quatro miolos novos (café/restaurante, brinquedos, salão, flores). Loja vizinha a menos de 40 m não repete o tipo. O tipo segue sorteado, menos onde a ficha diz qual é (quinto campo de `loja`).
- Os embasamentos de condomínio têm janelas e térreo comum em vez de parede cega.
- 25 fichas novas do Street View (Buarque de Macedo, Ferreira Viana, Corrêa Dutra, Artur Bernardes, Pinheiro, Dois de Dezembro, Silveira Martins, Marquês de Abrantes). O bar da Artur Bernardes entrou só como sobrado azul, sem os personagens pintados.

## Portões na cor da foto, lojas sem repetir de verdade e mais fachadas (28/12, 20h)
- As garagens das fichas tinham cor de portão anotada desde o começo, mas o desenho ignorava e abria um vão cinza vazio. Agora são três portões (ripas deitadas, barras em pé, chapa de enrolar) na cor da ficha. `'aberta'` no quarto campo mantém o vão (oficina da Bento Lisboa).
- Correção da 19h: a memória das lojas valia só dentro de cada prédio. Agora vale para a cidade, e as lojas de tipo conhecido contam primeiro.
- Prédios genéricos de rua comercial: três térreos de lojas (era um só, repetido).
- 27 fichas novas: Gabriela Mistral, Oswaldo Cruz, Senador Euzébio, Senador Vergueiro, Bento Lisboa, Machado de Assis. O mural da Machado de Assis não foi copiado.

## Fachadas viradas para o lado certo (28/12, 21h)
- Em prédio atravessado na rua, o retângulo era cortado pela calçada e a frente desenhada caía na quina de 5 a 7 m; o lado comprido ficava com cara de lateral. Nove fichas foram refeitas com o contorno medido e a parede comprida virada para a rua ("frente refeita" no gerar.py).
- A pintura de base (`base2`) cobria os portões de garagem; agora para no batente.
- 25 fichas novas: Paulo VI, Senador Vergueiro, Marquês de Abrantes (começo), Machado de Assis, Silveira Martins, Corrêa Dutra.

## Varandas de vidro e bases que tampavam arcos (28/12, 22h)
- `vid=1` na varanda: guarda-corpo de vidro transparente (malha própria por quadra, `C.G`), com corrimão e montantes. Ligado em seis prédios vistos com vidro na foto.
- A pintura de base cobria arcos, vitrines e pilotis de 18 fichas (arco emparedado). Agora só pinta os pilares e o que é parede.
- 22 fichas novas: Barão de Icaraí, Honório de Barros, Marquês de Paraná, Buarque de Macedo, Artur Bernardes, Ferreira Viana.

## Janelas com vida e mais fachadas (28/12, 23h)
- As janelas dos prédios desenhados eram todas o mesmo desenho. Entraram cinco variações sorteadas pela posição (camadas 43 a 47): cortina, persiana pela metade, folha aberta com o cômodo atrás; e a janela em fita com cortinas ou persianas. O que aparece em cada janela é inventado.
- 22 fichas novas em Laranjeiras (91 e vizinhos, Eugênio Hussek), Conde de Baependi (torres amarelas de faixas vermelhas), Almirante Tamandaré, São Salvador, Fernando Osório e Senador Vergueiro.
- Rua Alice 452 (muro de pedra) e Cardoso Júnior 365 (muro de hera): só mato e muro na foto, sem ficha. Grafite da Almirante Tamandaré não copiado.

## Laranjeiras em volta do Fluminense (28/12, nº 24)
- A partir daqui a versão do dia leva número, e não hora (as horas tinham passado do relógio).
- 23 fichas novas: Soares Cabral, Moura Brasil, Álvaro Chaves, Benjamin Sodré, Sebastião de Lacerda, Pereira da Silva, Engenheiro Alfredo Modrach e trechos da Rua das Laranjeiras. Uma (Moura Brasil, portões de madeira) não achou prédio.
- Mais dez fachadas voltaram para a parede comprida que dá para a rua (limite passou de 9 para 14 m) e cinco que tinham ficado num pedaço curto depois dos recortes.
- Muros de pedra e de hera (Ribeiro de Almeida, Alfredo Modrach) vistos e não desenhados. Murais não copiados.

## Muros de pedra e de hera (28/12, nº 25)
- `muros.js`: seis muros vistos no Street View, seguindo a calçada: arrimo de pedra com trepadeira (Ribeiro de Almeida; Alice, perto do 452), muro coberto de hera (Cardoso Júnior 365; Alice 691, com três portões), mureta chapiscada com mato (Almirante Salgado) e muro branco alto (Alfredo Modrach). Comprimento e altura são estimados pela foto. Param quando encontram prédio ou outra rua; são sólidos.
- `hera=[y0,y1]` na ficha cobre a frente do prédio de hera (Conde de Avelar 30).
- 18 fichas novas: Estelita Lins, Conde de Avelar, Almirante Salgado, Alegrete, Praça David Ben Gurion, Mário Portela, Cardoso Júnior, Sebastião de Lacerda, Pires de Almeida. A pintura do muro da creche da Estelita Lins não foi copiada.
- Arbustos dos jardinzinhos de frente não atravessam mais o muro.

## Laranjeiras alta e General Glicério (28/12, nº 26)
- 24 fichas novas: Estelita Lins, Luiz Cantanhede, Cristóvão Barcelos, Almirante Salgado, Cardoso Júnior, Stefan Zweig e Ortiz Monteiro.
- Muros: tijolo velho com trepadeira (Alice, perto do 767) e chapisco (Almirante Salgado 195).
- Prédio desenhado em ladeira: o embasamento que aparece embaixo (mais de 2,9 m) é de pedra, e não uma parede lisa da cor do prédio. A pedra é escolha minha.
- Marquês de Pinedo: não sobrou prédio sem ficha à vista da rua.

## Rua Pires de Almeida, alto da Alice e Cosme Velho (28/12, nº 27)
- 25 fichas novas: os dois lados da Rua Pires de Almeida (fotos de 2018, de um visitante; cor e venezianas conferidas, a posição exata das casas do meio é aproximada), Cosme Velho, Efigênio de Sales e Smith de Vasconcelos.
- 12 muros novos: Alice 828, 1344 e 1538; Júlio Otoni 220 e 579 (seixo com portão verde); Efigênio de Sales 198 e 325; Cosme Velho 447; Ascurra 14; Filinto de Almeida 22 e 177; Smith de Vasconcelos 54. Pichações e murais não foram copiados.
- Portão de muro só aparece onde há muro dos dois lados.

## Molduras da Pires de Almeida, Júlio Otoni, Almirante Alexandrino e Ascurra (28/12, nº 28)
- `pn` nas janelas: painel branco em relevo entre uma janela e a de cima (Pires de Almeida). O desenho em cruz é simplificado.
- 11 fichas novas: Júlio Otoni (5), Almirante Alexandrino (3), Ascurra (1), Smith de Vasconcelos (2).
- 11 muros novos; opções `flor` (buganvília), `pil` (pilaretes coloridos) e portão em arco (4º valor do vão).
- Muro: árvore não impede mais o muro, só prédio; toco com menos de 6 u sai; a textura não estica na curva.
- Grafites e murais da Alexandrino e da Alice não foram copiados.

## Marechal Pires Ferreira, Cosme Velho e Cerro-Corá (28/12, nº 29)
- 25 fichas novas: Marechal Pires Ferreira (11), Ascurra (2), Efigênio de Sales (3), Rua Cosme Velho (4), Cerro-Corá (5, fotos de 2014).
- 8 muros novos: Cerro-Corá 538 e 618, Cosme Velho 538, 792 e 831, Marechal Pires Ferreira 77, Efigênio de Sales 175, Ascurra 46.
- Júlio Otoni: o prédio creme e amarelo ganhou o terraço de colunas, no 4º andar.
- Casa térrea com ficha: altura máxima baixou de 5,6 para 4,8 u por não ter parede lisa sobrando em cima.
- Tobias do Amaral não tem fotos no Street View: ficou com casas comuns. Pinturas de muro e comida das placas do restaurante não foram copiadas.

## Tijolo aparente, Efigênio de Sales e Senador Pedro Velho (28/12, nº 30)
- Camada 48 das fachadas: tijolo aparente sem janela; ficha com `tij=1` usa essa parede no lugar da cor.
- Tijolo das casas de comunidade (camada 8) redesenhado: era grande demais, agora tem perto da metade do tamanho e massa mais escura.
- Casas comuns da Cerro-Corá passaram ao estilo de comunidade (tijolo e pintadas), por sorteio, não casa por casa.
- Embasamento de quem tem `base2` ou `tij` segue a mesma cor/tijolo até o chão.
- 15 fichas novas e 4 muros. Senador Pedro Velho só tem uma foto (2018), então o casarão azul-cinza e o vizinho são aproximados.

## Consertos e entorno da General Glicério (28/12, nº 31)
- Efigênio de Sales: o conjunto de tijolinho tem 7 andares (base, vazio com colunas e cinco andares); a medida do mapa dizia 1. O prédio pêssego vizinho também subiu para 4. Chave nova `piso=1`: vale o número de andares da foto.
- Filinto de Almeida: a casa creme estava no contorno errado; passou para o contorno grande, com a frente para a rua. O pedaço pequeno virou anexo amarelo.
- 22 fichas novas: Belisário Távora (4), Teixeira Mendes (3), Cardoso Júnior (4), Laranjeiras (3), Estelita Lins (2), Almirante Salgado (3), Luiz Cantanhede (2), Filinto (anexo).
- 7 muros novos: Teixeira Mendes 71 e 139, Estelita Lins 88, Almirante Salgado 79, 146 e 369, Luiz Cantanhede 129. Farmácia sem marca.

## Tijolinho da base, três pontas de telha e Cardoso Júnior (28/12, nº 32)
- `base2=['tijolo',h]`: base de tijolinho (conjunto da Efigênio de Sales e casa da Cardoso Júnior).
- `topo='gemeos',pontas=3`: três pontas de telha (Teixeira Mendes 71). Sem `pontas` continua igual ao casarão da Leite Leal.
- Muros: opção `bal` (balaustrada em cima, em um desenho só) e cor `salmao`.
- 28 fichas novas: Cardoso Júnior (13), Alegrete (3), Belisário Távora (2), Teixeira Mendes (2), Sebastião de Lacerda (2), Laranjeiras (2), Almirante Salgado, Luiz Cantanhede, General Glicério e Ortiz Monteiro (1 cada).
- 9 muros novos (o da Cardoso Júnior 705 em duas cores). Pichações e o cartaz da Laranjeiras não foram copiados.
- General Glicério: a torre branca atrás das árvores ficou com 12 andares por estimativa (o mapa dizia 2; a foto corta o topo).
- Cristóvão Barcelos −22.9413,−43.1911: segue sem foto.
- Teste das missões: uma parada em 1 de 80 trajetos (perto de x=190, na Laranjeiras), não repetiu em 63 tentativas. O teste agora guarda a posição completa quando alguém para.
- Triângulos por quadro nos três pontos de medida: 1,61 / 2,79 / 2,87 milhões (eram 1,18 / 2,27 / 2,32 no nº 25). Próxima versão: aliviar.

## Mais leve, e Cardoso Júnior (28/12, nº 33)
- Moitas dos muros: 1.368 bolas da cidade toda eram desenhadas em todo quadro (duas vezes, por causa da sombra). Agora vão por quarteirão, com três faixas de distância. Portões, pilaretes e balaustrada só aparecem perto.
- Fachadas: `separa()` põe os triângulos finos (altura < 0,5 e < 0,25 u) no fim da lista; quarteirão a mais de 430 u desenha sem os mais finos, a mais de 650 u sem os dois grupos (`nivel`, `setDrawRange` em cityView). Comparado lado a lado em duas vistas do alto: não se nota.
- 14 fichas novas: Cardoso Júnior (12) e Conde de Avelar (2). 6 muros novos: Cardoso Júnior 182, 369 e 406; Conde de Avelar 29 e 56; Mundo Novo 1255. O muro da Cardoso Júnior 196 não coube.

## Mundo Novo e fim da Cardoso Júnior (28/12, nº 34)
- 19 fichas novas: Mundo Novo (12) e Cardoso Júnior (7), com o armazém azul da esquina sem letreiro.
- 7 muros novos: Mundo Novo 434, 482, 825, 1125, 1352 (paredão com balaustrada) e 1377; Cardoso Júnior 400. O da Mundo Novo 980 não coube.
- Conserto: os balaústres eram escondidos pela distância até o primeiro muro; agora cada muro tem o seu grupo.

## Escada de ferro, enfeites da casa verde e resto da Mundo Novo (28/12, nº 35)
- Muros: opção `esc` (escada de ferro com patamar e porta no alto), usada na Mundo Novo 825. É só visual e sólida: não dá para subir.
- Janelas: opção `orn` (frisos brancos em leque entre as janelas), usada na casa verde da Cardoso Júnior.
- 11 fichas novas: Mundo Novo (9) e Marechal Espiridião Rosa (2). 4 muros: Espiridião Rosa 25 e 40, Mundo Novo 944 e 1380. Os da Mundo Novo 894, 901 e 1400 não couberam (casa colada na calçada no mapa).
- Rua Jaguá: sem Street View.

## Pracinha da Rua Assunção e mais seis ruas (28/12, nº 36)
- `assuncao.js` + `patch_89_assuncao.py`: parquinho entre a Rua Assunção e o caminho de dentro, visto na foto de 2026: areia, alambrado, escorrega azul e balanços amarelos (mexem). Gangorra, posição dos bancos e crianças são escolha minha. As aberturas da cerca ficam do lado de dentro.
- 20 fichas novas: Mundo Novo (1), Almirante Benjamin Sodré (2), Leite Leal (6), Soares Cabral (2), Sebastião de Lacerda (5), Assunção (2), Marquês de Olinda (2).
- 3 muros: Mundo Novo 148, 602 e 1130.

## Escorrega de verdade e área de passeio maior (29/12, nº 37)
- CORREÇÃO: na nº 36 a pracinha da Assunção ficou FORA do limite de passeio (`limite`): dava para ver, não para entrar. `gerar.py` agora soma um pedaço ao POLY (Assunção, Bambina, Marquês de Olinda até z≈1370). WIDE cortado na borda do relevo. Antes de construir um lugar novo, conferir com `L.contains`.
- `escorrega()` / `updateEscorregas()` / `slideEsc()` em assuncao.js: a pé, andando para a escadinha, o bichinho sobe e desce sentado. Três: Assunção, General Glicério/Salvador (salvador.js) e Parque Guinle (guinle.js; a prancha de lá estava inclinada ao contrário, corrigido).
- Pracinha pela foto de 2026: manilha de concreto, quadrinha pintada, lixeira laranja, parede creme comprida, árvores. Posições estimadas.
- 21 fichas: Assunção (8), Bambina (7), Marquês de Olinda (6) (leva53).
- `patch_90_caminho.py`: o guia das missões agora tem andares (chão e cada viaduto). Antes, quem estava em cima do Viaduto Noronha recebia seta para atravessar a mureta e ficava dando voltas (era o "PAROU em 190" da nº 32). Conferido com 4 destinos saindo de cima da pista.

## Balanços de verdade, Muniz Barreto e Bambina (29/12, nº 38)
- `patch_91_balancos.py`: a pé, chegando no assento (`CITY_tmp.swings`, dois na São Salvador e dois na Assunção), o bichinho senta. Direcional dá embalo, pulo desce. Um amigo que segue o jogador senta no balanço do lado e cede o lugar se o outro jogador quiser. O do Parque Guinle ainda é parado.
- 13 fichas (leva54): Muniz Barreto (4), Bambina (6), Marquês de Olinda (3). Dois muros na Muniz Barreto; os grafites de lá não foram copiados.

## Gangorras e balanço do Guinle; Marquês de Olinda até a praia (29/12, nº 39)
- `patch_92_gangorras.py`: `gangorra(par,x,y,z,ry,L,cor,corA)` cria a tábua que se mexe e registra em `CITY_tmp.gangs`. Quatro: Guinle, São Salvador, parquinho da Alice, Assunção. A pé, chegando na ponta, senta; um amigo senta na outra; se for o outro jogador, o amigo cede. Direcional empurra mais forte; pulo desce.
- Balanço do Guinle virou de verdade (escala 0,88). Capim não nasce mais na areia do Guinle e da São Salvador.
- 14 fichas (leva55): 13 na Marquês de Olinda e o canto da Muniz Barreto. As bases dos condomínios estão com altura estimada.

## Muros pintados e mais 25 fachadas (29/12, nº 40)
- `muro_pintado.js` + `patch_93_mural.py`: `muroPint(a, b, alt, k0, grade)` faz um muro com quadros desenhados por mim (sol, pipas, flores, koala, pato, árvore, peixes, casinhas). Nada copiado dos murais e grafites de verdade. Usado no muro da escola da Muniz Barreto e na esquina com a Marquês de Olinda.
- leva56: 25 fichas (Muniz Barreto 1, Coelho Neto 2, Esteves Júnior 3, Jornalista Orlando Dantas 3, Marquês de Pinedo 3, Marechal Bento Manuel 1, Oswaldo Cruz 5, Cruz Lima 3, São Salvador 4).
- Guia: `flowMur` faz a rota desviar de muretas no bairro todo, e `flowPath` segue exatamente a conta do mapa de distâncias (antes podia mandar para uma casinha vizinha errada e travar perto do Liceu). O robô de teste agora só corta caminho quando a linha está livre.

## Praça Múcio Leão e a parte alta de Laranjeiras (29/12, nº 41)
- `mucio.js` + `patch_94_mucio.py`: pracinha entre a Praça Múcio Leão e a Pires de Almeida, pela foto panorâmica de 2020: dois balanços, duas gangorras em cavalete vermelho, escorrega verde-água, coreto azul, canteiro de tijolo com a árvore grande, bancos e alambrado verdes. Tudo de brincar. Distâncias entre os brinquedos estimadas.
- leva57: 19 fichas (praça 2, Mário Portela 9, Alice 8). Atenção: em arq_dados `AL` = Sebastião de Lacerda; Rua Alice é `RA`.
- 8 muros na Alice, Almirante Salgado e Mário Portela.

## Gago Coutinho, Catete e Bento Lisboa (29/12, nº 42)
- arq.js: `["arco",1,"cor"]` no térreo põe uma porta colorida em arco (sem cor continua o vão recuado).
- leva58: 30 fichas (Gago Coutinho 4, Machado de Assis 2, Martins Ribeiro 2, Senador Vergueiro 2, Esteves Júnior 2, Barão do Flamengo 4, Paissandu 2, Dois de Dezembro 4, Bento Lisboa 5, Catete 3). Lojas com nomes genéricos.

## Catete, Corrêa Dutra e Ferreira Viana (29/12, nº 43)
- leva59: fichas do Catete, Corrêa Dutra, Ferreira Viana, Buarque de Macedo e Artur Bernardes. O portão de ferro entre os sobrados do Catete entrou no lugar da casinha amarela inventada. `frente=(x,z)` resolve frente calculada para a rua errada.
- `portao.js` + `patch_95_portao.py`: o portão com toldinho do Catete, posto na frente da ficha lisa.

## Museu das Comunicações, o antigo Oi Futuro (29/12, nº 44)
- `tel_dentro.js` + `patch_96_tel.py`: Rua Dois de Dezembro, 63. Fachada verde de 1918 na ficha (`altx` = altura em decímetros); por dentro (TLX=9000) entrada com claraboia, gabinete de telefones, estação telefônica, telefone gigante (12 teclas no chão, visor, luzinhas) e espelho de pixels. Entrada pelo círculo na passagem lateral. A planta interna é inventada a partir de descrições; nada de logotipo nem do mural da passagem.
- Missão nova `alo` (17 no total): atender seis telefones. Dentro do museu, `telUpd` conclui a missão na hora.
- Cúpula do palacete da Artur Bernardes dentro de `buildTel`.
- leva60/61: museu + 19 fichas (Buarque de Macedo 14, Dois de Dezembro 5).

## Praia do Flamengo, Corrêa Dutra, Pinheiro e Largo do Machado (29/12, nº 45)
- leva62 (28 fichas): Praia do Flamengo, Ferreira Viana, Corrêa Dutra, Almirante Tamandaré, Rua do Pinheiro. leva63 (27): Laranjeiras no Largo, Marquesa de Santos, Gago Coutinho, Bento Lisboa, Andrade Pertence.
- `jardim_pinheiro.js` + `patch_97_jardim.py`: garagem de ripas com hera na Rua do Pinheiro (posição do muro tirada da distância à rua na foto; desenho das ripas genérico).

## Catete alto, Pedro Américo e a igreja de pedra (29/12, nº 46)
- `igreja_catete.js` + `patch_98_igreja.py`: igreja da Rua do Catete, ao lado do colégio (rosácea, galeria, três portas, muro com portão verde aberto do lado esquerdo). Nome oficial não confirmado: no jogo é "Igreja de pedra do Catete". O corpo de trás é o prédio do mapa rebaixado (`altx=84`) mais a nave.
- leva64: 44 fichas (Catete, Pedro Américo, Andrade Pertence, Carlos de Sá, Silveira Martins).

## Barão de Guaratiba, Ladeira da Glória e Tavares Bastos (29/12, nº 47)
- leva65: 38 fichas nas ladeiras e a escola de janelões arredondados do Catete.
- 10 muros novos em `muros.js` (hera, pedra e chapisco) e o muro pintado da escola na Barão de Guaratiba (`patch_99_guaratiba.py`, com os desenhos próprios do `muroPint`, sem copiar grafites).
- Nas vistas do `vv.py` a altura da câmera é relativa ao chão.

## Ladeiras abertas ao passeio e o Outeiro da Glória (29/12, nº 48)
- Descoberta: Pedro Américo, Mendes Campos, alto da Bento Lisboa, Ladeira da Glória e pedaços da Barão de Guaratiba e da Tavares Bastos estavam fora de `J.limite` (só dava para ver de longe). `POLY` em `gerar.py` foi ampliado; sempre conferir o limite antes de enfeitar rua nova.
- `outeiro.js` + `patch_99b_outeiro.py`: igreja do Outeiro (nave e sacristia octogonais, torre, adro de lajes deitado no terreno, mureta). Os dois prédios do mapa foram retirados em `arq_dados.py` (`fora`). Árvores do adro retiradas em `gerar.py`. Entrou na viagem rápida.
- leva66: 34 fichas nas ladeiras e na Bento Lisboa.
- `/tmp/real/js_run.py` roda um .js dentro do jogo; o teste de descida (`desc.js`) desce cada ladeira de skate.
- Ao ampliar `POLY`: (1) árvores e carros da área antiga vêm de `osm/base_47.json`, senão o sorteio muda a cidade toda; (2) o canto novo do limite precisa cair num múltiplo inteiro do antigo (x,5), senão a grade do guia das missões desalinha e trava em passagem estreita.

## Adro plano, muro e escadarias do Outeiro (29/12, nº 50)
- `outeiro.js`: `outH` soma ao terreno a altura do adro (T=41,2) e das três escadas (`OUT.E`); o terreno de baixo não muda. Muro caiado com pilastras, nicho, portões abertos, bancos; saída dos fundos para a Ladeira da Glória. Desenho simplificado das fotos: a largura e a inclinação das escadas são estimadas.
- 3 muros novos na Ladeira da Glória. leva67: 32 fichas (Ladeira da Glória, Mendes Campos, começo da Rua do Catete, Pedro Américo).
- `/tmp/real/sobe.js` anda pelas três escadas.

## 29/12 · nº 51: o bondinho do Outeiro da Glória anda
- `bonde.js` + `patch_99c_bonde.py`: plano inclinado com duas cabines (azul e amarela) que se revezam. Quem fica 1,4 s dentro da cabine parada viaja 9 s até a outra estação, com os amigos que estiverem perto. `FUN` tem as medidas, `funH` o chão das plataformas, `funCava` abre o barranco para a rampa, `funBarra` segura quem chega na beira com a cabine longe.
- Entrada pela Rua do Russel, entre o prédio 344 e o palacete rosa (conferido no Street View). Limite do mapa aberto até lá (`base_50.json` guarda árvores e carros da cidade de antes).
- Estimado: comprimento e inclinação da rampa, a forma e as cores das cabines, as estações por dentro e o tempo da viagem.
- Fachadas: Rua do Russel (10) e Barão de Guaratiba (14).

## 29/12 · nº 52: vovó no bondinho
- Missão `bondinho` (18ª): em `bonde.js`, `bvUpd` leva a vovó em 4 fases (rua, plataforma, cabine, caminho até a igreja pela escada dos fundos). Ela só anda com um jogador a menos de 7 unidades. Teto da cabine e das estações subiu 1,2 para caber gente.
- Corrigido um degrau falso de 3,7 no portão dos fundos do Outeiro (`outH`, v >= -0,9).
- leva70: 23 fachadas (Barão de Guaratiba, Orlando Rangel, Constantino Coelho, Ladeira da Glória). Janelas j=2, 3 e 5 são folhas de "prédio de longe": não usar em casas (trocadas nas levas 68 e 69).

## 29/12 · nº 53: muros de pedra do morro da Glória
- `muros.js`: 8 muros novos (3 na Rua Goitacazes, 4 na Ladeira da Glória, 1 de hera na Barão de Guaratiba). O da Barão, 142, saiu porque agora há uma casa ali.
- leva71: 10 fachadas (Goitacazes, Barão de Guaratiba, Orlando Rangel, Constantino Coelho).

## 29/12 · nº 54: Rua do Russel, praça arborizada e o gramado de volta
- Defeito corrigido (nº 51 a 53): a calçada larga da frente das fichas usa a distância até a rua (`g`), e fichas cuja rua não tem nome no mapa caíam numa rua a 1,6 km. Saíam "caminhos" de 1.600 de largura que cobriam de pedra os parques. Agora: ficha sem `rua` usa a rua mais próxima, `g` é limitado a 42 na calçada e `gerar.py` para se algum caminho passar de 60.
- Praça em frente à Rua do Russel: gramado (`_RUS`), centro de pedra (`_RUP`) e 31 árvores novas.
- leva72: 18 fachadas (Rua do Russel, começo da Praia do Flamengo, Silveira Martins, Ladeira da Glória, Ladeira de Nossa Senhora).

## 30/12 · nº 55: Aterro conferido pela foto aérea
- `aterro2.js` + `patch_99d_aterro2.py`: alambrados com vãos em volta dos 8 campos (5 cercas), traves, refletores, tabelas nas quadras de cimento, Tanque dos barquinhos (`TQ`, `updateBarcos`) e Parque das Crianças (muro do buraco redondo, pórtico, gaiola, balanço, gangorra e escorrega que funcionam). Dois lugares novos na viagem rápida.
- `gerar.py`: tira as árvores de dentro dos campos (149), troca por coqueiros perto da areia (322), quadras do Aterro viram `cinza_basketball`, sai o campo de grama que estava na areia, e 13 manchas de terra batida (caminhos k=5 largos).

## 30/12 · nº 56: regata e ponta sul do Aterro
- Missão `regata` (19ª): 6 bandeirinhas no gramado do tanque; no fim `TQ.reg` dispara a corrida dos seis barcos.
- `buildPontaSul`: pavilhão de concreto com arcos e abóbadas (o prédio do mapa saiu em `gerar.py`), Monumento a Estácio de Sá com muretas e bandeiras, parquinho da Praça Cuauhtémoc (`parquinho()`, mesma função do Parque das Crianças).
- Árvores dentro d'água: filtro por distância do mar em `gerar.py` e por altura (< 1,7) no jogo.
- Seguindo a seta de uma missão, passar perto de outra não a começa mais na hora: precisa ficar 2,4 s ao lado.

## 30/12 · nº 57: Avenida Rui Barbosa
- leva73: 47 fachadas na curva do Morro da Viúva (Rui Barbosa e pontas da Oswaldo Cruz). No mapa oficial vários prédios têm corpo e embasamento separados, ou dois contornos sobrepostos: cada um tem a sua ficha, com o mesmo desenho.

## 30/12 · nº 58: Avenida Oswaldo Cruz e ponta da Rui Barbosa
- leva74: 32 fachadas, com os dois casarões amarelos da ponta. Ficaram de fora os prédios do lado da Praça Nicarágua virados para dentro (1145..1190, 975..1075), sem foto boa.

## nº 59 (30/12)
- Praia de Botafogo (Praça Nicarágua → Marquês de Olinda) e prédios atrás da Praça Nicarágua: 30 fichas (leva75), a partir de 14 panoramas.
- `casarao.js`: varanda de colunas, terraço com balaustrada e torreão no casarão amarelo da Rui Barbosa; sacada no vizinho. Colunas colidem; a árvore que caía dentro da varanda saiu (gerar.py).
- Altura de telhado no mundo: FLOOR + (altura−3)·1,42 (não altura·1,15).
- Simplificado: auditório branco vira caixa baixa; torres sem escadarias de entrada; número exato de colunas estimado pela foto.

## nº 60 (30/12)
- Ruas Farani, Barão de Itambi, Marquês de Abrantes, Senador Vergueiro e Clarice Índio do Brasil: 37 fichas (leva76), 18 panoramas.
- `escadas.js`: duas esplanadas (laje exata `espH` somada em cityH; o relevo oficial já subia ~1,9 u), degraus, 4 corrimãos deslizáveis, auditório de teto curvo, fachada gótica da capela.

## nº 61 (30/12)
- Jornalista Orlando Dantas, Marechal Bento Manuel, Paulo VI, Honório de Barros, Sady de Gusmão e Barão de Icaraí: 40 fichas (leva77), 21 panoramas (alguns da Bento Manuel são de 2011–2022).
- Muros da Bento Manuel (barranco de hera, garagem, muros de chapisco) e da Paulo VI; grade de ferro com portão aberto e duas palmeiras na capela gótica.

## nº 62 (30/12)
- `basilica.js`: basílica neogótica da Praia de Botafogo (o prédio genérico do mapa é retirado em basTira; medidas estimadas pelo ângulo das fotos, alturas ×1,35). Exterior só; agulha a ~69 u.
- 36 fichas (leva78): colégio, Fernando Ferrari, Muniz Barreto, Chaim Weizmann e varredura em Laranjeiras (General Mariante, Paissandu, Pinheiro Machado, Carlos de Campos, Ipiranga, Alice). 7 muros; o da Muniz Barreto tem quadros coloridos sem desenho nem letreiro.

## nº 63 (30/12)
- Rua Alice (parte baixa e alta), Júlio Otoni, Pereira da Silva alta e Engenheiro Alfredo Modrach: 35 fichas (leva79) e 12 muros, 19 panoramas úteis (fotos de 2014 a 2026).
- O muro pintado da Júlio Otoni virou um painel liso cor de barro (a pintura real não é copiada).

## nº 64 (30/12)
- Mapa do bairro (tecla M): o canvas era esticado pela altura da lista (align-items: stretch) e ficava deformado. Agora mantém a proporção, corta no limite do bairro e afasta ícones que se sobrepõem.
- 32 fichas (leva80) e 9 muros: Júlio Otoni, Campo Belo, João Coqueiro, General Mariante, Moura Brasil, Eugênio Hussek, Moacir Reis, Pinto da Rocha e arredores.

## nº 65 (30/12)
- Ciclovia Mané Garrincha: 3,4 → 6,3 u (na imagem de satélite tem ~5 m), asfalto cinza com bordas claras e tracejado amarelo no parque inteiro.
- Aterro: ~1.000 moitas sem tronco (tipo 'm') trocadas por árvores; novo tipo 'a' (amendoeira). Entorno da pista de skate refeito pelo satélite: bosque ao norte e ao sul, figueira a leste, coqueiros maiores e terra batida. A pista em si não mudou.

## nº 66 (30/12)
- Moitas sem tronco (tipo 'm') a menos de 26 u de rua ou caminho viram amendoeira/árvore/figueira na cidade toda (~1.600 trocadas, ~450 tiradas). O fundo da mata continua 'm'.
- 29 fichas (leva81) e 5 muros: Viaduto Engenheiro Noronha, Rua das Laranjeiras, Umari, Coelho Neto, Marquês de Pinedo, Paulo César de Andrade, General Mariante.

## nº 67 (30/12)
- 34 fichas (leva82) e 9 muros: Cerro-Corá, Belisário Távora, Marechal Espiridião Rosa, Luiz Cantanhede, Alice (fim), Alcias Athayde, Stefan Zweig, Smith de Vasconcelos, Olinto de Oliveira.
- Árvores a menos de 2,4 u da parede (atravessavam varandas): 1.272 afastadas, 195 tiradas por falta de espaço.

## 30/12 · nº 68 — Cardoso Júnior, Paissandu e arredores
- 41 fachadas novas a partir do Street View (leva83): Cardoso Júnior (9), Paissandu (16), Senador Euzébio (4), São Salvador (3), Visconde do Cruzeiro (3), Esteves Júnior (2), Conde de Baependi (2), Martins Ribeiro (2).
- 6 muros: Cardoso Júnior 412, 223, 280, 334, paredão de pedra em frente ao 120, e Conde de Avelar 15.
- Pracinha da Cardoso Júnior (`pracinha_cj.js`, `patch_99g_pracinha.py`): escorregador, balanço, arco de trepar, bancos, 6 aparelhos de ginástica, amendoeiras. Referência: uma foto de visitante de 2020; posição exata de cada brinquedo é aproximada. Placa com bolinhas coloridas é inventada.
- Inclinações com giro: usar Euler 'YXZ' reordenado para 'XYZ' (senão a peça tomba para o lado errado).
- Não reproduzido: mural pintado perto do 438 (arte de terceiros). O paredão real é mais alto e tem casas em cima.

## 30/12 · nº 69 — Catete, Santo Amaro e o que faltava no Flamengo
- 47 fachadas (leva84): Santo Amaro (8), Tavares Bastos (6), Pedro Américo, Corrêa Dutra, Travessa dos Tamoios (4) etc.; 5 muros (Tavares Bastos 100, 116 e 202, Goitacazes 112, Coelho Neto 31).
- `igreja_baependi.js` + `patch_99h_igreja.py`: igreja de pedra da Conde de Baependi (o contorno medido sai de J.predios em `ibTira`), torrinha do palacete da Oswaldo Cruz, muro azul de cobogó da Paulo VI.
- A frente da igreja (lado da praça) só aparece em parte nas fotos: o janelão triplo e o tamanho do nártex são deduzidos. Santo Amaro: foto de 2014, cores das casas aproximadas.
- `arq_dados.aplicar`: `buffer(0)` antes da interseção (contorno inválido derrubava o gerar.py).

## 30/12 · nº 70 — fachadas antigas refeitas e 14 novas
- `pobres.py`: dá nota de riqueza a cada ficha (2.060) e lista as mais simples, com ponto de vista para o Street View. Eram 128 com nota até 2; agora 100.
- `leva85.py`: função `muda()` refaz uma ficha antiga no lugar (mantém nome, rua, posição e muro). 28 refeitas.
- 14 fichas novas: Cruzeiro do Sul (5), Muniz Barreto (3), Oswaldo Cruz (3), Viaduto Engenheiro Noronha (3).
- Cruzeiro do Sul: parte das fotos é de 2011. O muro com desenho do Cristo não foi copiado.
- Correção: não eram os últimos genéricos. O número do `plano.py` é o limite pedido, não a contagem; o total sai na linha "sem ficha visíveis".

## 31/12 · nº 71 — sobrados da Rua Ipiranga, Paissandu e Catete
- 48 fichas (leva86): Ipiranga (24), Paissandu (14), Catete (9), Laranjeiras (1).
- `plano2.py` (em /tmp/real): igual ao plano.py, mas filtra por rua (RUAS) e distância (DMAX) e mostra a contagem de verdade.
- `aplicar`: se o contorno muda até 2,5 u na montagem, a ficha pega o prédio livre mais próximo que não seja de outra ficha (recuperou fichas antigas perdidas).

## 31/12 · nº 72 — palacete da esquina redonda, Laranjeiras e Catete
- `palacete_catete.js` + `patch_99i_palacete.py`: palacete na esquina do Catete com Pedro Américo (sai de J.predios em `pcTira`). Fundos e lado leste são deduzidos (árvores tapam). Sem placa nem viatura.
- 26 fichas (leva87): Laranjeiras (15), Catete (11).
- 14 sobrados da Ipiranga passaram a ter 2 andares (`l=2` + `altx`).

## 31/12 · nº 73 — Pedro Américo, Bento Lisboa, Silveira Martins e Barão de Guaratiba
- 52 fichas (leva88): Pedro Américo (28), Bento Lisboa (9), Silveira Martins (8), Barão de Guaratiba (7); 3 muros (Barão de Guaratiba 241, Pedro Américo 507, Bento Lisboa 133).
- `arq.js`: a frente de casa com até 2 andares sempre desenha as janelas (`op = fr || …`); antes um poste ou jardineira perto da parede apagava o andar de cima.
- Fotos da Pedro Américo são de 2021 e 2022; pinturas de parede (paisagem da Bento Lisboa) e grafites não copiados.

## 31/12 · nº 74 — Tavares Bastos, alto da Pedro Américo e Bento Lisboa
- 61 fichas (leva89): Tavares Bastos (43), Pedro Américo (11), Bento Lisboa (7).
- 4 muros comuns (Tavares Bastos 115, 301, 303 e Pedro Américo 550). O da Pedro Américo 507 (nº 73) saiu: sem lugar no mapa.
- `muro_flores.js` + `patch_99j_flores.py`: muro florido da Tavares Bastos com desenho nosso (o real tem flores pintadas por outra pessoa).
- Murais e grafites não copiados; a casa do mural virou parede verde-água lisa.

## 31/12 · nº 75 — Rua Mundo Novo, alto da Tavares Bastos e Cruzeiro do Sul
- 44 fichas (leva90): Mundo Novo (31), Tavares Bastos (10), Cruzeiro do Sul (3).
- 10 muros da Mundo Novo (785, 1261, 714, 1070, 1090, 1440, 934, 1016, 1130, 1200), vários de hera. Os do 1376 e do 1195 saíram: sem lugar ou por cima de fachada.
- `frente=(x,z)` escolhida a dedo em 5 casas de curva que tinham virado a fachada para o lado errado.
- Muitas casas da Mundo Novo só aparecem por cima do muro: térreo e portas atrás do muro são inventados.
- Beco do Pereirão que sobe para o morrinho: o vão tinha pouco mais de 1 m e o boneco enganchava em parte das subidas; duas casinhas aparadas (gerar.py), agora ~4 m.

## 31/12 · nº 76 — Rua Alice, Mário Portela, Marechal Bento Manuel e Gago Coutinho
- 58 fichas (leva91): Alice (24), Mário Portela (9), Bento Manuel (14), Gago Coutinho (11); 8 muros (Alice 1290, 741, 742, 1225, 1072; Mário Portela 521; Gago Coutinho 19 e 81). Saiu o muro antigo de Bento Manuel, 30 (sem lugar).
- `muro_bichos.js` + `patch_99k_bichos.py`: muro pintado da Alice, 316 (o real tem desenhos de outra pessoa; o nosso tem coala, pato, ursa rosa e árvore) e dois vitrais do templo da Gago Coutinho (mosaico abstrato nosso, sem copiar o real).
- Casas escondidas atrás de mata ou muro (parte da Alice, Mário Portela 521, Bento Manuel 63) são inventadas.

## 31/12 · nº 77 — Coelho Neto, São Salvador, Presidente Carlos de Campos, Campo Belo e resto da Tavares Bastos
- 65 fichas (leva92): Tavares Bastos (18), Presidente Carlos de Campos (17), Coelho Neto (12), São Salvador (9), Campo Belo (6), Doutor João Coqueiro (3); 9 muros.
- Portão em arco do galpão da Gago Coutinho agora é azul (`["arco",w,cor]`).
- `frente` à mão + `altx` em 3 casas da Campo Belo e na amarela da Tavares Bastos, 180.
- Escondidas ou só em parte visíveis: Tavares Bastos 96, 197 e 320, Campo Belo 112; miolo inventado.

## 31/12 · nº 78 — abertura do balão e pelúcias remodeladas
- `pelucias.js` + `patch_99l_pelucias.py`: as cinco refeitas a partir das fotos (função `giro`: perfil girado + deformação + cor pintada por vértice; `costura`, `olhoP`). Juntas, alturas e sola dos pés iguais às de antes. Lily continua desenho original (não copia a pelúcia de marca); a estrela com o nome do país do Penguim ficou de fora.
- Consertos antigos: (1) `fuse(hard)` recebia o tamanho do pelo como deslocamento X, e olhos/costuras saíam até 0,1 para o lado; (2) os olhos usavam o HARDM, que no bairro ganha o recorte da câmera, e sumiam: agora têm material próprio (OLHOM).
- Pelinho: 5 camadas, desligado a mais de 30 unidades da câmera.
- `abertura.js` + `patch_99m_abertura.py`: balão com a turma sobre o bairro de verdade em versão leve (relevo, ruas e prédios do bairro.json, árvores instanciadas). Fora do mapa é preenchimento inventado; Pão de Açúcar e Corcovado são silhuetas (sem o Cristo). Desmontado em `IN.fim()` quando o jogo começa. Aberto como arquivo local (sem servidor), fica só o balão nas nuvens.
- Em espera (panoramas já vistos): leva93 de fachadas (Conde de Baependi, Ipiranga, Couto Fernandes, Sebastião de Lacerda).
- `mapa.html` voltou a abrir (era gerado antes de alguns patches e faltava `HERAF`): agora sai no fim, em `patch_zz_mapa.py`.

## 31/12 · nº 79 — Conde de Baependi, Ipiranga, Couto Fernandes, Sebastião de Lacerda e sobras
- 53 fichas (leva93) e 7 muros. Casa sem face que dê para a rua agora é pulada com aviso, em vez de derrubar o gerador.
- `arq.js`: `topo2=['pedra',h]` (último andar revestido) e `quad='cor'` (rejunte do azulejo na base2).
- Miolo inventado: fundos da vila da Ipiranga 96, casas atrás de muro/mata da Couto Fernandes, Conde de Baependi 143.

## 31/12 · nº 80 — travessas e ruas pequenas (Euricles Mattos, Pinto da Rocha, Assunção, Senador Corrêa, Esteves Júnior…)
- 55 fichas (leva94), 7 muros. `buildMuroFlores(x, z, rumo, k0, k1)` agora serve para outro lugar: segundo muro florido na Esteves Júnior, 33 (o real tem folhagem pintada por outra pessoa; o nosso é o desenho do jogo).
- Pinto da Rocha: fotos de 2014. Vila da Assunção, 200, e sótão da Mundo Novo, 1440: quase tudo inventado.
- Sem foto de rua útil: Jaguá, travessa Almirante Protógenes, quintais da Assunção, 100.

## 01/01 · nº 81 — luz e nuvens da abertura
- Sol fixo no mesmo ponto do céu do jogo (`ISOL`), luz mais quente e de lado; névoa azulada da cor do horizonte (céu próprio `ISKY`).
- Sombras dos prédios e das árvores pintadas no chão (canvas), base das paredes escurecida, sombra de nuvens correndo sobre a cidade (`comSombra`, via onBeforeCompile).
- Nuvens 3D de algodão que andam com o balão (perto só abaixo da cesta; no meio, abaixo ou acima) e banco de nuvens no horizonte. Câmera olha menos para baixo: o terço de cima é céu.
- Fachadas das comunidades (Bibiano, Cruzeiro do Sul, alto da Cardoso Júnior) ficam para a próxima.

## 01/01 · nº 82 — comunidades (leva 95)
- 60 fichas: Bibiano Pereira da Rocha 24, Cruzeiro do Sul 29, Cardoso Júnior 7. Tijolo aparente com térreo pintado = cor tijolo + tij=1 + base2 na cor do térreo.
- Fotos da Bibiano e de parte da Cruzeiro do Sul são de 2011 e 2014. Grafites e murais reais não foram copiados.
- 2 muros na Cardoso Júnior (412 e 420); os muros de pedra da Cardoso Júnior 120 e da Cruzeiro do Sul 363 não acharam lugar.

## 02/01 · nº 83 — saída na portaria, cesta redonda, nuvens acima dos prédios, leva 96
- Sair do apartamento agora põe a turma na rua, em frente à portaria (CITY_tmp.rua, patch_99n_saida.py). O círculo de voltar para casa continua dentro do condomínio.
- Abertura: cesta redonda (ret() virou círculo, BW=BD=4.1), turma reposicionada; nuvens 3D nunca ficam abaixo de relevo+128.
- Leva 96: 25 fichas (Cardoso Júnior 9, Tavares Bastos 5, Petúnia 4, Cruzeiro do Sul 4, Bibiano 3) e 2 muros. A Travessa Petúnia quase não tem foto de rua.

## 02/01 · nº 84 — Alice e Marechal Bento Manuel (leva 97)
- 19 fichas (Alice 11, Marechal Bento Manuel 8) e 4 muros. Rua Juçanã não tem Street View (só foto de usuário): ficou como estava.
- Terraço do Palácio Guanabara: o aviso do teste ao acaso era passageiro; o personagem sai andando em qualquer direção e, parado, sobe para o piso.
- plano2 não lista nada para Mário Portela, Via Martins da Mota, Villa Aymoré e Travessa do Russel com DMAX=20: conferir a contagem antiga.

## 02/01 · nº 85 — Pedro Américo, Barão de Guaratiba e alto da Pereira da Silva (leva 98)
- 36 fichas (Pedro Américo 15, Barão de Guaratiba 15, Pereira da Silva 6) e 3 muros.
- Contagem de verdade (plano2, stderr "sem ficha visíveis"): 1117 antes desta leva. Por rua: script inline com exec de plano2 até "RS=". 304 genéricos estão em vielas sem nome.
- vistos.json esconde pontos já visitados (raio 14): por isso algumas ruas voltam vazias.

## 02/01 · nº 86 — luz da abertura, câmera que segue, leva 99
- Abertura: sol da manhã baixo e de lado (ISOL novo, só da abertura), luz de preenchimento vinda da câmera, névoa baixa e espalhamento quente no sentido do sol (gancho em fog_fragment dentro de comSombra), dois sprites de raios no sol e 9 fachos de luz atrás do balão (IN.fachos). Sem pós-processamento (bloom) ainda.
- Câmera: andando a pé, a câmera vai para trás do rumo do personagem (0.011/quadro, não vira se ele anda de frente para a câmera); mouse, Z/X e analógico direito seguram 0,9 s. patch_99o_camera.py. A linha fica em camWant (não tem dt).
- Leva 99: 27 fichas (Alfredo Modrach 8, General Mariante 10, Belisário Távora 8, Stefan Zweig 1) e 4 muros. tij=1 força cor de tijolo vermelho: não usar em tijolinho amarelo. Stefan Zweig quase sem Street View.

## 02/01 · nº 87 — tela inicial nova (logo, botões, etiqueta), brilho e telhados
- Fonte Grandstander (SIL OFL) 900 e 700 embutida em base64 (v2/fontes/, patch_99p_titulo.py): não depende do Google Fonts. Logo creme com contorno azul-marinho, fita coral, botões de placa com ícone, etiqueta costurada "Feito por pai ♥ filha" no canto de baixo à direita.
- Brilho (bloom) próprio só na abertura e fora do toque: IN.render (cena em HalfFloat MSAA → parte clara → 2 níveis de borrão → soma + vinheta + tone mapping). IN.fimBrilho solta tudo ao começar o jogo. Com brilho a exposição é 0.93.
- Telhados da abertura: telhado de quatro águas nas casas (q.red ou baixas e pequenas), caixas-d'água e casas de máquinas nas lajes (instanciado, até 2600).
- Não feito: reflexo do sol na baía e sombra do balão.

## 02/01 · nº 88 — brilho do sol na água, leva 100
- Abertura: brilho do sol na baía (onBeforeCompile no material do mar: reflexo + cintilação). Sombra do balão não feita: com o sol da manhã ela cai atrás da câmera.
- Leva 100: 27 fichas (Marquês de Abrantes 10, Pinheiro Machado 9, Paissandu 8). Centros tirados direto da lista do plano2.
- CUIDADO: quad= exige base2= (senão arqBuild quebra e a cidade não monta; nan_run não acusa, ct.py/vv acusam). par= escuro em varanda vira caixa preta: usar a cor da parede + grade=1.

## 02/01 · nº 89 — sacadas de ferro, leva 101
- arq.js: varanda aceita ferro=1 (ou cor) → laje + grade de ferro com varetas; usar com rasa=1. (grade=1 em varanda nunca existiu: era ignorado.)
- Leva 101: 31 fichas (Mundo Novo 9, Corrêa Dutra 8, Marquês de Pinedo 7, Ladeira da Glória 5, Jaguá 2) e 2 muros. Mundo Novo e Jaguá: só muro e mato nas fotos, casas inventadas.

## nº 90 — 02/01
- Marquês de Abrantes 210–214: as fichas estavam um polígono fora do lugar (conferido com o raio). Sobrado amarelo de sacada de ferro reposicionado, sobrado de tijolo vermelho novo (210); a ficha "pastilha bege 214" duplicava o "sobrado de azulejo" antigo e foi removida.
- leva103: 23 fachadas — Catete 1, Bento Lisboa 4, Laranjeiras 2, Almirante Salgado 7, Paulo VI 5, Clarice Índio do Brasil 4 (+1 da leva102 = 24).
- 3 muros (Paulo VI 450/452, Almirante Salgado 246).
- Não visto: Catete 190 (árvores), Catete 280 (feira na frente), Laranjeiras 223 (ônibus), dois pontos só com fotos de usuários.
