# Estúdio LocalPrice

Um arquivo JSON de conteúdo entra e o post sai pronto: carrossel (1080x1350), reel (1080x1920) e Short. As regras de tom, estilo e honestidade estão na skill `localprice-conteudo`.

## Comandos

```
python3 -I estudio/carrossel.py estudio/conteudo/<arquivo>.json [--short]
python3 -I estudio/video.py estudio/conteudo/<reel>.json
python3 -I estudio/publicar.py <id>
git add midia estudio/conteudo && git commit -m "..." && git push    # branch gh-pages
```

- As peças saem em `estudio/saida/<id>/` (fora do git), com `folha.png` (carrossel) ou `quadros.png` (reel) para conferir.
- O carrossel para com erro se um texto sair da arte ou não couber. O reel avisa quando um texto pode não caber na largura.
- Sempre abra a folha ou os quadros como imagem antes de publicar.
- `publicar.py` copia para `midia/AAAA-MM/` e mostra os links públicos que vão para o Metricool.
- Requisitos do ambiente: Python com Pillow e numpy, Node com Playwright, ffmpeg com libass e as fontes Inter.

## Marcação nos textos

| Escrita | Encarte | Print nativo | Reel |
| --- | --- | --- | --- |
| `**texto**` | vermelho | marca-texto amarelo | amarelo |
| `==texto==` | marca-texto | marca-texto amarelo | (não usar) |
| `++texto++` | verde | verde | (não usar) |
| `\n` | quebra de linha | quebra de linha | (use outro texto) |

"R$ 9,99" nunca quebra a linha entre o R$ e o número.

## Carrossel: campos gerais

| Campo | Uso |
| --- | --- |
| `id` | `AAAA-MM-DD-tema` (data de publicação). Vira o nome dos arquivos e a pasta do mês |
| `estilo` | `encarte` (A) ou `print` (B) |
| `aviso` | Rodapé de todas as páginas: "Valores ilustrativos" ou "Preços da comunidade em DD/MM/AAAA". Uma página pode ter o seu próprio `aviso` |
| `paginas` | Lista de páginas (abaixo). A primeira mostra "Arrasta pro lado", as outras a numeração n/N |

## Padrão Vitrine (estilo D) — padrão de todas as publicações desde dez/2026

Definido a partir de 6 peças de referência enviadas pelo Guilherme em 04/12/2026. Use `"estilo": "vitrine"` em todo carrossel e post novo. Encarte e Print só quando o pedido for explicitamente esse formato.

**Visual**
- Paleta: verde-escuro `#0B5D3B` (títulos), verde-folha `#17834F` (fundo verde, botões), verde-limão `#CDF564` (destaques, selos, CTA, faíscas), fundo claro `#F5F6F2`. Fotos e telas trazem o resto da cor.
- Letra: Figtree 800 nos títulos (88 px, entrelinha 1.0, espaçamento -3 px) e Figtree 500 no subtítulo. Na tela do app, Nunito e Inter, como no app.
- Composição: título grande no alto (2 ou 3 linhas curtas, frase de efeito), subtítulo de uma linha, celular com a tela do app inclinado de 4 a 7 graus, cartões brancos flutuantes com fotos reais de etiquetas, selos arredondados verde e limão, três traços limão de "brilho", logo colorido no canto inferior esquerdo (sobre fundo claro ou numa pílula branca), CTA em pílula limão.
- `**texto**` fica verde-folha no fundo claro e limão no fundo verde.

**Tipos de página** (campos comuns: `titulo`, `sub`, `fonte` = nota de origem e datas dos preços)
- `lista`: título à esquerda, foto real desfocada no fundo (`fundo`), celular à direita, até 2 `cartoes`.
- `selos`: título central, celular no meio, `selos` (2: `texto`, `icone`), 1 cartão.
- `verde`: fundo verde, título branco, subtítulo limão, celular à esquerda, 1 ou 2 cartões à direita.
- `comparar`: metade de cima com duas fotos reais de etiquetas e `etiquetas` (`foto`, `foco`, `mercado`, `preco`, `nota`), metade de baixo com título, subtítulo e `cta`; celular à direita.
- `alerta`: título central com faíscas, celular com notificações, sinos limão, até 2 cartões.
- `cartoes`: página interna com título e 2 cartões grandes.
- `cta`: última página, fundo verde, chamada, pílula limão e logo.

**Cartão** (`cartoes`): `foto` (arquivo de fotos-app), `foco` (posição CSS, ex. "center 40%"), `rotulo`, `preco`, `nota`, `seta` ("baixo" = bolha limão com seta; só quando o preço de fato caiu, com as duas datas na nota).

**Tela do app** (`tela`): `{"tipo": "listas", "listas": [{nome, itens, quando}]}`, `{"tipo": "comparar", "produto", "mercados": [{nome, nota, preco}]}` (o mais barato primeiro) ou `{"tipo": "alerta", "alertas": [{titulo, texto}]}`. A tela imita o app real (listas, Onde comprar, alertas de preço existem no app); preço na tela só com dado real.

**Honestidade no novo padrão**: as referências usam pessoas e etiquetas geradas por IA e preços de exemplo ("Supermercado A R$ 24,90"). Aqui os preços são sempre reais, conferidos na foto, com data. Pessoas só se o Guilherme mandar a imagem pronta; imagem gerada por IA vai marcada como IA na rede.

**Reels** seguem a mesma paleta: destaque limão, texto verde-escuro sobre limão, Figtree ExtraBold nos títulos, cartão final verde-folha com a etiqueta branca do logo.

## Páginas do Encarte (estilo A)

Toda página aceita `faixa` (tarja vermelha), `titulo`, `linhas` (caixa branca), `selo` (selo preto girado; `selo_vermelho: true` para vermelho) e `aviso`.

| `tipo` | Campos próprios | Para quê |
| --- | --- | --- |
| `capa` / `etiquetas` | `tags`: 1 ou 2 etiquetas `{rotulo, preco, cor: branco/vermelho/verde, riscado, nota}` | Comparação de preços. Uma etiqueta só aparece grande |
| `conta` | `linhas`, `centro` | Conta passo a passo. A letra se ajusta ao tamanho da linha |
| `etiqueta` | `oferta`, `preco`, `produto`, `destaque` | Etiqueta de gôndola com um detalhe circulado |
| `lista` | `itens` | Lista com marcas de conferido |
| `cta` | `titulo`, `texto`, `selo` | Última página verde com logo branco |

## Páginas do Print nativo (estilo B)

Toda página é um cartão do perfil @localprice1 e aceita `texto` (`grande: false` para letra normal), `sub`, `meta` (`["esquerda", "direita"]`) e `foto` (arquivo em `assets/fotos/`).

| `tipo` | Campos próprios |
| --- | --- |
| `post` | nenhum |
| `lista` | `itens`, `falta` (último item tracejado) |
| `campo` | `placeholder`, `botao` (caixa de comentário desenhada) |
| `cta` | fundo verde |

## Reel em cena (padrão de todos os reels desde 04/12/2026)

Modelo: vídeo de referência enviado pelo Guilherme em 04/12/2026 (câmera passeando num hortifrúti, cartaz pendurado no teto, fundo desfocado, texto discreto no canto com efeito de digitação, ícones e trilha). Todo reel novo sai do `estudio/cena.py`, sempre em ambiente de supermercado:

    python3 -I estudio/cena.py estudio/conteudo/<id>.json      # ~13 min para 14 s; gera <id>.mp4 e quadros.png

- O ambiente é um hortifrúti em 3D montado com fotos reais dos mercados de Altamira (texturas em `estudio/assets/ambiente/`, recortadas das fotos do app, sem pessoas nem etiquetas). A lente desfoca o fundo quando a câmera chega perto da informação.
- A informação do LocalPrice aparece dentro da cena, de forma natural:
  - `"objeto": {"tipo": "cartaz"}`: cartaz pendurado no teto (campos em `cartaz`: `selo`, `titulo` em 2 linhas curtas, `itens` = 2 fotos reais com `rotulo`, `preco`, `nota`, `foco`; `nota`, `cta`, `destacar_primeiro`).
  - `"objeto": {"tipo": "celular"}`: ponto de vista de quem faz as compras, com o celular na mão e o app aberto (`celular.tela` igual à tela do padrão Vitrine: `listas`, `itens`, `comparar`, `alerta`).
- **Cenários filmados (preferidos, desde 04/12/2026):** `"cenario": "<nome>"` usa um vídeo de fundo de `estudio/assets/ambiente/cenarios/` (14,5 s, câmera andando para frente, criados com IA pelo Guilherme): `mercearia`, `padaria`, `hortifruti`, `frios-laticinios`, `limpeza`. Escolha o cenário pela seção do produto (lista e ponto de fuga em `CENARIOS`, no cena.py). O cartaz nasce no fundo do corredor, chega perto com a câmera e passa por cima no fim; o celular entra na mão. `cenario_inicio` (s) começa o vídeo mais adiante; `escala` e `pos` ajustam o cartaz. Com cenário, o `aviso` diz "Ambiente criado com IA; preços reais." e o post vai marcado como IA (isAiGenerated, isAigc, isAiGeneratedContent). Novos cenários: coloque o vídeo (9:16, sem pessoas, sem preços) em 1080x1920 e 30 fps com `setpts`/`minterpolate` como os atuais e acrescente em `CENARIOS`.
- Sem `cenario`, o fundo é o hortifrúti 3D montado com fotos reais (mais lento, ~13 min).
- `camera` (só no hortifrúti 3D): `aproxima` (chega de frente no cartaz) ou `passeio` (vem andando pelo corredor de lado). `dur` (padrão 15), `foco_desfoque` (força do desfoque no tempo), `balanco` do cartaz.
- `hud`: `titulo` (aparece digitando), `sub`, `icones` (3 pares [ícone, legenda]; ícones de vitrine.py: camera, pino, check, lista, sino, carrinho...).
- `aviso`: "Ambiente criado com IA; preços reais." (cenário filmado) ou "Ambiente ilustrativo montado com fotos reais dos mercados de Altamira." (3D), + datas dos preços.
- Varie: alterne cartaz e celular, `aproxima` e `passeio`, e os produtos das fotos. O `video.py` antigo (fotos em tela cheia) só se o Guilherme pedir.

## Reel: cenas (motor antigo, video.py)

Campos gerais: `id`, `foto` (em `assets/fotos/`), `voz` (em `assets/vozes/`), `cenas`.

| `tipo` | Campos | O que mostra |
| --- | --- | --- |
| `foto` | `dur`, `zoom [z0, z1]`, `foco [x, y]`, `circulo {t, pos, tam}` | Foto real com zoom lento e gradiente escuro |
| `fundo` | `dur` | Foto desfocada e escura, só para texto |
| `tela` | `tela`: abrir, menu, foto, leitura ou mercado; `passo {n, l1, l2}` | Trecho da gravação do app dentro de um celular |
| `resultado` | `dur`, `selo {t, pos, linha1, linha2}` | Cartão "Encontramos um preço menor" do app |
| `fim` | `dur`, `titulo` (3 linhas), `aviso` | Cartão verde com logo, URL e aviso de preços |

Nos textos dos reels, `**x**` fica amarelo e `++x++` fica verde. Toda cena aceita `textos` (lista de `{t, estilo, texto, pos [x, y], alinhar: "esq", tam, efeito: "pop" ou "fade"}`), `caixa {t, y, linhas}` (caixa amarela) e `voz [início, fim]` (trecho do arquivo de voz que começa junto com a cena).

Estilos de texto: `giga` (200 px), `grande` (116), `medio` (80), `sub` (54), `pequeno` (36). Para centralizar, use `pos [540, y]` sem `alinhar`.

Durações das telas prontas: abrir 3,05 s; menu 2,7 s; foto 1,75 s; leitura 2,75 s; mercado 1,9 s.

### Trechos da voz `narracao-tutorial.wav` (voz Mário, ElevenLabs)

| Trecho (s) | Fala |
| --- | --- |
| 0,00 a 5,10 | "Você pagaria cinco e noventa e nove num detergente que custa dois e cinquenta ali do lado?" |
| 5,10 a 8,15 | "Olha como é fácil descobrir isso com o LocalPrice." |
| 8,15 a 10,85 | "Toque no mais e em Registrar preço." |
| 10,85 a 12,60 | "Tire uma foto da etiqueta." |
| 12,60 a 15,35 | "O app lê o produto e o preço sozinho." |
| 15,35 a 17,25 | "Escolha o mercado e publique." |
| 17,25 a 24,65 | "Pronto! Ele mostra onde está mais barato: três e quarenta e nove de economia só nesse produto." |
| 24,65 a 30,35 | "Cadastre-se grátis em localprice ponto com ponto br e ajude Altamira a economizar." |

Voz nova: grave no ElevenLabs com a mesma voz, salve o .wav em `assets/vozes/` e anote os trechos aqui.

## Recursos

- `assets/fotos/detergente-limpol-599.jpg`: etiqueta real de R$ 5,99 (29/10/2026). Mande mais fotos reais de etiquetas para ampliar o banco.
- `assets/gravacoes/tela-registrar-preco.mp4`: gravação de tela do fluxo "Registrar preço".
- `assets/logos/`: as 6 versões do logo.

## Exemplos

`conteudo/2026-11-11-pacote-economico.json` (Encarte), `conteudo/2026-11-04-mercado-que-falta.json` (Print) e `conteudo/2026-11-08-reel-mesmo-mercado.json` (reel).
