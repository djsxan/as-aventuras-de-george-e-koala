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
