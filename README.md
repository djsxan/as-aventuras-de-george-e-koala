# Koala, George & Amigos

Jogo cooperativo em tela dividida feito por pai e filha, com cinco pelúcias de casa como personagens. A aventura acontece no nosso apartamento, em versão casa de bonecas, sempre num dia de sol. A missão é cuidar da casa: fazer as plantinhas florescerem, soprar a poeira cinza e levar os patinhos perdidos de volta ao ninho.

Roda direto no navegador, sem instalar nada.

## Como jogar

Abra o `index.html` no navegador (dois cliques no arquivo). Se quiser publicar, ative o GitHub Pages neste repositório e o jogo abre pelo link do Pages.

| | Jogador 1 | Jogador 2 |
|---|---|---|
| Andar | W A S D | Setas |
| Pular (2x no ar) | Espaço | Enter |
| Girar a cabeça | Q / E | , / . |
| Poder | F | L |
| Skate, patins ou barriga | R | K |
| Trocar de pelúcia | C | M |
| Mãos · abraço · dança · sentar | 1 2 3 4 | 7 8 9 0 |

- **Tab** (ou o botão Select/View de qualquer controle) troca as pelúcias entre os dois jogadores. Cada um continua no seu lugar, com o seu controle.
- **Câmera no bairro:** arraste com o mouse (ou com o dedo, no lado direito da tela) para girar; a rodinha aproxima e afasta; dois cliques voltam ao normal. No teclado, Z e X (Jogador 1) ou B e N (Jogador 2). No controle, o analógico direito.
- **T** troca as telas de lado e **H** mostra os controles.
- Dois controles de videogame também funcionam. LB/RB trocam de pelúcia.

## As pelúcias

| Pelúcia | Poder | Anda de |
|---|---|---|
| Koala | Folha Mágica: faz plantinhas florescerem | skate |
| George | Sopro de Asas: espanta a poeira | patins |
| Quá-quá | Quá-quá Chamador: chama os patinhos de longe | skate |
| Penguim | Sopro Gelado: espanta a poeira | barriga |
| Lily | Pétalas Mágicas: faz plantinhas florescerem | patins |

Quem não está sendo jogado vira amigo, acompanha os jogadores pela casa e entra nas brincadeiras.

## Quem vai brincar

Ao apertar **Jogar**, o jogo pergunta como vocês vão brincar:

- **1 jogador**: a tela inteira é de quem joga. Os outros amigos acompanham e fazem a parte de dois: pulam na ponta alta da gangorra e sobem no outro botão do coreto. No teclado, as duas mãos (W A S D ou setas) controlam a mesma pelúcia. No celular e no tablet aparecem botões na tela.
- **2 na mesma tela**: a tela dividida de sempre, com teclado ou dois controles.
- **2 com outro aparelho**: o jogo mostra um código de sala e um QR code. No celular, tablet ou outro computador, o Jogador 2 abre o link (`controle.html`) e escolhe entre ver o jogo na tela dele ou usar o aparelho só como controle. Os dois aparelhos precisam de internet. A conexão é feita pelo [PeerJS](https://peerjs.com), e depois os comandos e a imagem vão direto de um aparelho para o outro.

O modo também pode ser trocado durante o jogo em **Opções**.

## O bairro (mundo aberto)

O portal da sala agora leva para **Laranjeiras**, montada com o mapa de verdade do bairro: do Cosme Velho até o Largo do Machado e o Flamengo, com o Aterro e a praia. A pé, atravessar de ponta a ponta leva uns 6 minutos.

- **Lugares:** a casa (Pereira da Silva, ao lado do Liceu Molière), o Liceu, o Pereirão (a comunidade no alto da Pereira da Silva, com o morrinho de tijolinhos), a casa antiga, a casa da vó (Rua Dois de Dezembro), o Largo do Machado com a igreja e o metrô, o Parque Guinle com o lago, a Praça São Salvador com o coreto e os bombeiros, a feira da General Glicério com chorinho, a pracinha em frente à Rua Alice (onde começa a Aventura 1), o Rio Carioca, a estação do trem do Corcovado no Cosme Velho, o Palácio Guanabara, o Aterro com a pista de skate e a Praia do Flamengo.
- **Relevo:** o vale da Rua das Laranjeiras sobe até o Cosme Velho; Rua Alice, Pereira da Silva, Parque Guinle e General Glicério são ladeiras. De skate, a descida embala. A pista do Aterro segue a planta da pista real, e as rampas funcionam de verdade.
- **Mapinha:** no canto da tela, mostra onde cada jogador está.
- Os prédios na frente da câmera se abrem para não tampar as pelúcias.

De onde vêm os dados:

- **Ruas e praças:** © colaboradores do [OpenStreetMap](https://www.openstreetmap.org/copyright), licença ODbL.
- **Prédios, relevo e foto aérea:** Prefeitura do Rio / Instituto Pereira Passos, [DATA.RIO](https://www.data.rio). São o contorno e a altura medidos de cada construção (2019), o terreno medido a laser (2019) e a foto aérea de 2024 (CC BY 4.0), de onde saem a cor dos telhados, o verde e as árvores.

Nenhum prédio é inventado. As fachadas (janelas, varandas, lojas) ainda são genéricas, porque esses dados só mostram o prédio de cima. A cor da parede vai sendo anotada prédio por prédio, olhando a rua (lista `FACH` em `ferramentas/gerar_bairro.py`); por enquanto, a Rua Pereira da Silva, o trecho da feira na Rua General Glicério, o Largo do Machado, a Praça São Salvador e parte da Rua das Laranjeiras.

Em aparelhos lentos o jogo baixa sozinho a nitidez e, se preciso, a distância em que desenha os detalhes.

**Escalas:** 1 metro vale 1,15 unidade nas distâncias e uns 1,8 nas coisas (andares, carros, pessoas). Uma pelúcia tem 1,5.

`ferramentas/gerar_bairro.py` monta tudo a partir de `ferramentas/dados`: `bairro.json` (ruas, prédios, árvores, lugares), `bairro-chao.png` (grama, praças e areia), `bairro-relevo.png` (altura) e `bairro-mapa.png` (mapinha). O bairro só abre pelo site (ou um servidor local), não com o arquivo aberto direto no computador.

## Ajudas do bairro

Dez pessoas espalhadas pelos lugares reais do bairro pedem ajuda (têm um **!** em cima da cabeça): limpar a praia, regar a horta, juntar os patinhos do Guinle, soltar pipas no Pereirão, atravessar a rua com uma senhora, levar frutas para a vó, achar um cachorrinho, descer a Rua Alice de skate, plantar árvores no Aterro e dançar no chorinho. **V** abre o álbum de figurinhas; ao escolher uma ajuda, setas douradas no chão mostram o caminho pelas ruas. O álbum fica guardado no navegador.

## Skate

Com o skate, os patins ou a barriga ligados (R / K):

| Manobra | Como fazer |
|---|---|
| Pulo (ollie) | segure e solte o pulo: quanto mais segura, mais alto |
| Flip | toque no Poder no ar; com uma direção, muda a manobra |
| Grab | segure o Poder no ar |
| Giro 180, 360, 540 | botões de girar a cabeça, no ar |
| Manual | botões de girar a cabeça, no chão; alterne os dois para equilibrar |
| Corrimão | pule perto de corrimãos, bancos e bordas: encaixa sozinho |

Manobras seguidas somam e multiplicam no combo. Quando a barrinha dourada enche, o próximo flip é a manobra especial da pelúcia. No círculo amarelo da pista do Aterro começa um desafio de 2 minutos, com pontos, estrelas e as letras K O A L A. Em **Opções**, a **Ajuda nas manobras** deixa o pouso e o equilíbrio fáceis (ligada) ou exigentes (desligada).

## Mapa 3D para correções

O `mapa.html` mostra o bairro inteiro em 3D, com zoom e giro. Clique num prédio ou no chão, diga o que está errado (andares, relevo, rua, lugar) e use **Copiar para o Claude** para colar a lista na conversa. As correções ficam guardadas no navegador e também podem ser salvas em arquivo.

## Aventura 1: A Corrida da Chuva

A aventura começa na pracinha em frente à Rua Alice: quando os dois jogadores ficam juntos no círculo brilhante, a turma parte para a **Pracinha do Bairro**.

A chuva está chegando e o coreto da praça está sem telhado. A turma atravessa a pracinha até o coreto:

1. **Calçadão**: caixas para quebrar, peças de montar para juntar e um menino com a pipa presa no ipê.
2. **Praça do chafariz**: o robô aspirador brincalhão anda por aí. Se chegar perto da boca dele, ele aspira a pelúcia e solta por um dos braços, sorteado. A pelúcia sai rolando molenga.
3. **Lago dos patos**: pular nas vitórias-régias e no barquinho de papel. Quem cai na água volta para o último ponto de retorno.
4. **Parquinho**: gangorra que lança até a torre, escorregador empoeirado, canteiro do vovô e um cachorrinho perdido.
5. **Pega-pega**: o robô corre atrás da turma. De skate ou patins é mais fácil fugir.
6. **Coreto**: os dois jogadores sobem nos botões de montar ao mesmo tempo e o telhado se monta peça por peça.

O jogo conta as ajudas (4), as peças, as peças de ouro (3) e as caixas quebradas. O robô não é vilão: ele só atrasa a turma sem querer.

## Editor de planta

O `planta.html` é o editor da planta do apartamento. Com ele você desenha cômodos, portas, janelas e móveis numa grade de 0,25 m e vê o resultado em 3D.

- **▶ Jogar nesta planta** abre o jogo com o desenho.
- **Salvar arquivo** gera um `.json`. No jogo, ele abre pelo botão **Abrir outra planta**.
- O `planta-ape.json` é a planta atual do nosso apartamento. É a mesma que já vem dentro do jogo.

Para o botão de jogar funcionar, deixe o `index.html` e o `planta.html` na mesma pasta.

## Arquivos

- `index.html` — o jogo inteiro: Three.js carregado de CDN, modelos, física, missão e interface.
- `planta.html` — editor de planta, com visão 3D.
- `planta-ape.json` — planta do apartamento. Os formatos estão descritos nos comentários do início de cada HTML.

## Próximos passos

- Modelar as pelúcias no Blender e carregar no jogo.
- Escrever a história e novos capítulos.
- Criar desafios que só dão certo em dupla.
- Pôr mais móveis no catálogo e cor por móvel.
