# BG Lab — Free Audio Software

Site estático da marca independente de Lucas Braz Gonzaga, Brasil.

## Distribuição dos plugins

Cada pasta em `distribuicao/` contém o README para o repositório do produto e o ZIP para anexar à sua release. O ZIP já inclui as instruções de instalação e preserva a estrutura interna do VST3. Os ZIPs ficam fora do histórico Git pela regra existente em `.gitignore`.

| Produto | Versão local | Anexo de release |
| --- | --- | --- |
| [CICLO 5](distribuicao/ciclo-5/README.md) | 0.1.0 | `ciclo-5-0.1.0-Windows-x64-VST3-Standalone.zip` |
| [DrumSampler](distribuicao/drumsampler/README.md) | 0.9.0 | `drumsampler-0.9.0-Windows-x64-VST3.zip` |
| [Ritmo 8](distribuicao/ritmo-8/README.md) | 1.2.0 | `ritmo-8-1.2.0-Windows-x64-VST3.zip` |
| [Tecla Sampler](distribuicao/teclasampler/README.md) | 0.8.0 | `teclasampler-0.8.0-Windows-x64-VST3.zip` |

Para o DrumSampler, a documentação original declara AGPLv3. Ao preparar a publicação, identifique o código-fonte correspondente à compilação distribuída. O README original do Tecla descreve uso pessoal e o do Ritmo 8 pede conferir as condições da licença JUCE para distribuição do binário. As bibliotecas de samples externas são fornecidas pelo usuário ou obtidas pelo gerenciador do instrumento.

Após criar as releases, preencha `releaseRepository` para cada produto e gere as páginas conforme a etapa 5 abaixo.

## Etapa 1 · Estrutura e identidade visual

Abra `dist/identidade.html` no navegador para revisar a marca. Para usar HTTP local, execute `python -m http.server 8000 --bind 127.0.0.1 --directory dist` na raiz e acesse `http://127.0.0.1:8000/`.

- `dist/identidade.html` — guia visual da etapa 1.
- `dist/assets/` — assinatura horizontal, símbolo, favicon, ilustração vetorial e estilos responsivos.
- `dist/data/plugins.json` — cadastro inicial dos quatro produtos. As categorias são as informadas no briefing. Preencher a galeria com caminhos relativos para capturas reais e releaseRepository com o futuro repositório de distribuição no formato proprietário/repositório.
- `dist/data/links.json` — destinos de apoio e redes sociais. Valores nulos representam opções sem configuração.

A família tipográfica prioriza Inter quando instalada, seguida por Segoe UI e Arial. As cores oficiais estão nas propriedades personalizadas de brand.css. O arquivo grooves.svg é uma ilustração da marca.

## Sequência aprovada no briefing

### Etapa 8 · Publicação

O site está preparado para publicação manual pelo fluxo `.github/workflows/pages.yml`. No repositório do site, selecione **Settings → Pages → Source → GitHub Actions**. Quando a publicação estiver autorizada, abra **Actions → Publicar site BG Lab → Run workflow** na branch de lançamento. O fluxo gera as páginas nos dois idiomas, roda a auditoria e usa a URL informada pelo Pages para gerar o sitemap, o robots.txt e os endereços canônicos. O artefato público do Pages contém apenas `dist/`.

A página 404 está disponível em português e inglês. Durante o deploy, ela recebe o endereço base do projeto para que o retorno ao catálogo funcione até em URLs inválidas aninhadas. Os modelos de bugs e sugestões ficam em `.github/ISSUE_TEMPLATE/`. Configure o endereço público de Issues de cada produto quando o respectivo repositório existir.

**DrumSampler 0.9.0.** Para a release Windows x64 recompilada e testada por Lucas, use os três arquivos em `distribuicao/releases/drumsampler/0.9.0/`. Anexe o ZIP VST3, o ZIP source e SHA256SUMS.txt à mesma release. O arquivo source anexado contém também os módulos e utilitários de compilação do JUCE. Na descrição, identifique explicitamente o ZIP do plugin e o ZIP do código-fonte correspondente. A pasta antiga `distribuicao/drumsampler/` guarda o pacote anterior. Depois de publicar a release autorizada, preencha `releaseRepository` em plugins.json, execute a publicação do site e confira os downloads usando os hashes fornecidos.

### Etapa 7 · Testes, auditoria e otimização

Consulte [a auditoria e o checklist de lançamento](AUDITORIA.md) para ver os hashes dos quatro pacotes, resultados e pendências. O campo opcional `preview` de cada captura aponta para sua miniatura WebP. O campo `src` continua apontando para o original ampliável. Ao substituir uma captura, atualize também a miniatura ou remova o campo `preview` para usar o original.

### Etapa 6 · Contribuições e galerias

Configure os meios de contribuição em `dist/data/links.json`. Em `support.pix`, use a chave destinada à divulgação pública. As opções `koFi`, `buyMeACoffee`, `githubSponsors` e `campaign` aceitam a URL HTTPS da página de contribuição. Mantenha em `null` os canais ainda indefinidos. Gere as páginas com `python tools/build_home.py`. Os downloads são independentes das contribuições.

Em cada produto, a primeira captura de `screenshots` é a capa do catálogo e da ficha. A galeria abre a imagem original. Os arquivos em `distribuicao/` e as capturas substituídas em `arquivo-local/` são locais e ficam fora do repositório do site.

### Primeira distribuição pelo GitHub

1. Depois da auditoria, prepare um repositório público de distribuição para cada plugin, separado do repositório do site. Inicialize-o com um README para ter uma branch de destino.
2. No repositório do plugin, abra **Releases**, crie um rascunho e escolha uma tag correspondente à versão auditada. Preencha o título e as notas e anexe o ZIP correspondente em `distribuicao/<plugin>/`.
3. Revise o rascunho e publique a release quando autorizar o lançamento. Preencha `releaseRepository` em plugins.json com a conta e o repositório, gere o site e confira a versão, data e arquivo oferecidos na ficha. O GitHub Pages hospedará a pasta `dist/` do site.

[Documentação do GitHub para criar uma release](https://docs.github.com/pt/repositories/releasing-projects-on-github/managing-releases-in-a-repository).

### Etapa 5 · Downloads pelo GitHub Releases

Em `dist/data/plugins.json`, defina `releaseRepository` com o identificador público `proprietário/repositório` de distribuição daquele plugin e execute `python tools/build_home.py`. Cada ficha consulta a release mais recente do repositório inteiro, portanto use um repositório de distribuição por produto. O código-fonte do plugin pode continuar privado.

A consulta ocorre ao abrir a ficha e usa a API pública, sem token. A tag define a versão, a data de publicação aparece no idioma da página e cada anexo enviado à release tem seu próprio link. Os pacotes de código-fonte gerados pelo GitHub ficam fora da lista. Novas releases aparecem nas próximas consultas, sem regenerar o site.

Um repositório sem configuração ou uma consulta sem release pública exibe “Em breve”. Com repositório configurado, o visitante também pode abrir a lista de releases diretamente no GitHub, inclusive quando a API está indisponível ou o JavaScript está desativado. Referência: [GitHub REST API, Get the latest release](https://docs.github.com/en/rest/releases/releases#get-the-latest-release).

### Etapa 4 · Internacionalização

O catálogo, as quatro fichas e o guia visual têm versões completas em português brasileiro e inglês. O seletor mantém a página e a âncora atual, inclusive ao alternar na seção de download. A escolha fica salva no navegador quando o armazenamento local está disponível. Na primeira visita, vale o idioma do endereço aberto.

Os textos da interface ficam em `tools/locales/pt-BR.json` e `tools/locales/en.json`. Os nomes comerciais e slogans mantêm a grafia da marca. Traduções de categorias podem ser definidas em `categoryLabels` por produto. Na ausência de tradução, o gerador usa `category`. Após editar os conteúdos, execute `python tools/build_home.py`. Para testar a persistência do idioma entre páginas, use HTTP local, pois o comportamento do armazenamento para arquivos abertos diretamente varia por navegador.

### Etapa 3 · Páginas individuais

Cada produto gera duas páginas no diretório dist. O seletor de idioma mantém o visitante no mesmo produto. No catálogo, `featuredPlugin` em plugins.json define o produto destacado e a primeira posição nas listas. O efeito visual da onda reage à entrada na tela, ponteiro, toque e foco. O CSS respeita a preferência por movimento reduzido.

Use `features` para a lista completa de funcionalidades em cada idioma. Em `technical`, cada idioma pode definir os textos `version`, `systems`, `formats`, `daws`, `minimum`, `install` e `changes`. O campo opcional `issueUrl` aceita o endereço HTTPS do canal de problemas. Campos pendentes recebem textos de disponibilidade. Execute `python tools/build_home.py` para atualizar as páginas depois de editar os dados ou modelos.

A etapa 2 entrega a página inicial em `dist/index.html` (português) e `dist/en.html` (inglês). Abra qualquer uma diretamente no navegador. O catálogo já está no HTML, inclusive com JavaScript desativado. A preferência de idioma usa armazenamento local quando disponível.

Para editar o catálogo, atualize `dist/data/plugins.json`. Descrições e destaques têm chaves `pt-BR` e `en`. Para cada captura real, adicione a `screenshots` um objeto com `src` (caminho relativo a dist) e `alt` (descrição nos dois idiomas). Execute `python tools/build_home.py` após editar o JSON, o modelo `tools/home.html` ou os textos no gerador. As duas páginas resultantes funcionam sem Python na hospedagem.

Após a validação da etapa 1: página inicial, páginas individuais, internacionalização, integração com Releases, contribuições voluntárias, testes e auditoria, preparação para publicação. Hospedar apenas o conteúdo de dist. Manter projetos originais e materiais privados fora deste repositório.
