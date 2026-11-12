# Primeiro artigo do blog — decisões editoriais

Skill aplicada: `C:/Users/User/Documents/SKILL GERAIS/Skills-SEO/artigo-seo-geo-aeo.md`, versão consolidada encontrada na pasta do usuário. O conjunto antigo de subskills também foi localizado; as decisões seguiram a versão consolidada, que prioriza naturalidade e não exige densidade artificial de palavras-chave.

O texto publicável está em `dist/content/artigos/roupa-sob-medida-como-funciona.md`; não mistura este painel editorial ao conteúdo do leitor.

## Metadados e intenção

| Campo | Escolha |
| --- | --- |
| Title / H1 | Roupa sob medida: como funciona do croqui às provas |
| Meta description | Entenda como funciona a roupa sob medida, do croqui às provas. Veja como escolher tecidos, preparar o atendimento e combinar os detalhes da sua criação. |
| URL canônica | https://urbanojunior.com/roupa-sob-medida-como-funciona |
| Palavra-chave principal | roupa sob medida |
| Intenção | Informacional: entender o processo antes de encomendar |
| Público | Pessoas considerando uma criação, com atendimento local em Goiânia |
| Recorte | Etapas, decisões e perguntas práticas; complementa a página comercial sem replicá-la |

Title: 51 caracteres. Description: 152 caracteres. Corpo renderizado: 1.883 palavras, incluindo títulos, tabela, FAQ e fontes; exclui navegação, capa e metadados.

| Termo secundário | Uso editorial |
| --- | --- |
| criação de roupas sob medida | Desenvolvimento de uma peça nova |
| croqui de moda | Comunicação da proposta |
| escolha de tecidos | Relação entre material, construção e uso |
| modelagem de roupas | Transformação da proposta em construção |
| provas de roupa | Avaliação de caimento, movimento e conforto |
| quanto custa roupa sob medida | Fatores do orçamento, sem tabela de valores inventada |
| roupa sob medida em Goiânia | Contexto local e encaminhamento para o atendimento |

Volume, KD, CPC e posições: **não consultados**. A seleção é qualitativa, pela aderência ao negócio. As perguntas do FAQ são sugestões editoriais apoiadas nas dúvidas já presentes na página do serviço, não dados alegadamente extraídos de People Also Ask.

## Fontes

- Páginas locais reais do site: criação sob medida, Sobre, portfólio, noivas, festas e atendimento. A consulta pública ao domínio falhou pela ferramenta web; dados do negócio foram conferidos nos arquivos atuais do projeto.
- https://www.fitnyc.edu/academics/academic-divisions/ccps/credit/design-practices.php — fonte primária para a relação entre materiais, corte e construção de protótipos.
- https://fit.cit.cornell.edu/textiles/index.html — fonte primária para modelagem no manequim e ajuste de peça de teste ao corpo.

Fontes acadêmicas consultadas em 12/11/2026. Sem atribuição de autoria pessoal ou revisão técnica a Urbano Junior, sem depoimentos ou preços e prazos não fornecidos pelo studio.

## Linkagem

| Âncora no artigo | Destino real |
| --- | --- |
| criação de roupas sob medida | roupas-sob-medida-em-goiania.html |
| croquis e o trabalho de Urbano Junior | sobre.html |
| vestidos de festa e ocasiões especiais | vestidos-de-festa-sob-medida-em-goiania.html |
| vestido de noiva desenvolvido sob medida | vestidos-de-noiva-sob-medida-em-goiania.html |
| portfólio de criações do studio | index.html#portfolio |
| formulário de atendimento | formulario.html |

O CTA também usa o WhatsApp já informado no projeto, com mensagem relacionada ao artigo.

## Imagens

Usadas quatro imagens reais já presentes no site, inspecionadas visualmente, sem geração sintética, novos serviços ou alteração dos arquivos originais. Por haver acervo adequado, prompts para substituir essas imagens não são necessários nesta implementação.

| Posição | Arquivo em dist/assets | Dimensões | Alt |
| --- | --- | --- | --- |
| Capa, card e OG | festas/modelagem-para-marcas-urbano-junior.webp | 1024 × 1536 | Desenvolvimento de vestido azul no manequim com consulta ao croqui, no acervo de Urbano Junior |
| Após introdução | croquis/croqui-de-roupa-sob-medida.webp | 828 × 1409 | Croqui de vestido longo rosa com drapeados, do acervo de Urbano Junior |
| Modelagem e provas | sob-medida/roupa-sob-medida-goiania.webp | 647 × 852 | Conjunto preto com volumes estruturados e detalhes claros em manequim, do acervo de Urbano Junior |
| Antes do FAQ | novas-imagens/vestido-sob-medida-em-goiania.webp | 1086 × 1448 | Vestido longo vermelho com mangas compridas e corpete bordado sobre manequim, do acervo de Urbano Junior |

As três imagens do corpo mantêm proporção original, dimensões explícitas e carregamento adiado. A capa recebe prioridade alta e usa o recorte definido apenas no novo CSS do artigo.

## Implementação e manutenção

- Registro editorial: `dist/content/blog.json`.
- Conteúdo: Markdown em `dist/content/artigos/`.
- Renderização: `research/render_articles.py` usa os mesmos cabeçalho, rodapé, fontes e cores do site.
- Dados estruturados: `BlogPosting`, `WebPage` e `BreadcrumbList`; FAQ está visível, sem marcação extra desnecessária ou promessa de rich result.
- `research/update-schema.py` regenera também os artigos registrados e os inclui no sitemap, inclusive com `--base-url`.
- Regeneração: instalar `research/requirements-articles.txt`, rodar `python research/render_articles.py`, `python research/render-blog.py` e `python research/update-schema.py`.
- Validação: com `dist/` servido na porta 4173, `node research/check-article.cjs`. Passou em 320, 390, 768 e 1440 px; imagens, âncoras, menu, filtro, card e navegação para o artigo conferidos.
- Capturas de desktop e mobile inspecionadas. JSON-LD validado por parser local; não foi alegada validação pelo Rich Results Test nem resultado de indexação.
