# BG Lab · Auditoria de pré-lançamento

**Atualização de 8 de dezembro de 2026.** Lucas confirmou o funcionamento da recompilação MSVC do DrumSampler. A DAW, sua versão e os recursos exercitados não foram informados. O pacote de release está em `distribuicao/releases/drumsampler/0.9.0/`. O binário interno confere com o SHA-256 do candidato recompilado abaixo. Os hashes dos dois ZIPs finais estão no SHA256SUMS.txt da pasta da release. O ZIP de fontes inclui as partes da revisão do JUCE usadas para compilar localmente. O par de arquivos substitui, para esta release, o candidato histórico cuja correspondência de fontes estava em aberto.

Revisão local de 7 de dezembro de 2026. Os resultados abaixo se aplicam aos ZIPs identificados pelos hashes. Uma recompilação requer novo hash e novos testes do binário.

## Site

Na etapa 8, a auditoria estática passou nas 14 páginas, incluindo as duas versões da página 404. A simulação de deploy em subdiretório gerou 12 URLs no sitemap, os endereços canônicos, o robots.txt e a base para navegação a partir das páginas 404. O workflow aguarda a primeira execução autorizada no GitHub.

Os dois ZIPs finais do DrumSampler passaram nas verificações CRC e SHA-256 e na varredura do Microsoft Defender sem detecções. Em uma extração limpa do ZIP de fontes, o CMake configurou o alvo VST3 com o JUCE incluído, compilou e testou o auxiliar juceaide e gerou o projeto de compilação. O teste musical informado pelo fundador refere-se ao binário anterior ao empacotamento, identificado pelo mesmo hash interno do VST3 final.

- [x] Geradas e verificadas as 12 páginas PT-BR/EN. Links locais, âncoras, recursos, idioma alternativo, título principal e presença de texto alternativo nas imagens passaram na verificação estática.
- [x] Catálogo sem transbordamento horizontal no navegador com larguras de 320, 768 e 1280 px. TeclaSampler em primeiro lugar.
- [x] A tecla Enter abriu o PNG original do mixer na galeria. Escape fechou o diálogo.
- [x] As 18 miniaturas WebP somam 459.370 bytes. Os 18 PNGs originais somam 2.438.471 bytes e continuam disponíveis na ampliação. O carregamento das miniaturas é sob demanda.
- [x] Sintaxe JavaScript validada. O site usa arquivos locais de estilo, scripts e ilustrações, sem fontes externas nem bibliotecas JavaScript de terceiros.
- [ ] Na primeira release pública, testar os downloads reais nos dois idiomas, comparar seus SHA-256 e percorrer a instalação usando a documentação publicada.

Para repetir os testes estáticos na raiz, execute `python tools/build_home.py`, seguido de `python tools/audit_site.py`. O segundo comando também verifica CRC, estrutura e SHA-256 dos pacotes quando a pasta distribuicao está presente.

## Pacotes verificados

| Pacote local | SHA-256 do ZIP |
|---|---|
| TeclaSampler 0.8.0 · VST3 Windows x64 | `6300f2cd47211c4a7d53204076d5c0f6086db5f40e836106e0be1139e84b6f79` |
| Ciclo 5 0.1.0 · VST3 e standalone Windows x64 | `ff2b6ef0384ed658359e838e5981cd9a22289a269b33b6f0d4f3aac237b377ad` |
| DrumSampler 0.9.0 · VST3 Windows x64 | `16a1788646fca67e043dcc802f8b46e7cae777f1de9d1aae55b707d63f2f260f` |
| Ritmo 8 1.2.0 · VST3 Windows x64 | `c360ce25967719db4b89eca89e451de32bb77ed3600e5006f98e4d56bc1aa0bd` |

- [x] Os quatro arquivos passaram na leitura integral com verificação de CRC. Cada ZIP contém o bundle VST3 x64 e um README. Ciclo 5 também inclui o executável standalone.
- [x] A varredura local do Microsoft Defender na pasta distribuicao terminou sem detecções.
- [ ] Conferir as atribuições e o nome que o usuário verá na DAW. O moduleinfo.json do TeclaSampler identifica o fabricante como “Tecla (uso pessoal)”. O do Ritmo 8 indica “Oficina Audio”. Se essas identificações forem intencionais, documentá-las na instalação.

## Licenças, conteúdo musical e atribuições

- [x] **DrumSampler, materiais localizados.** Na Área de Trabalho, DrumSampler-0.9.0-source.zip (SHA-256 `1fed5c4fee73e1bf3989c5a6c2b557c2c5d8e5b98110f4b3d186f3641cc62e81`) passou na leitura CRC. Contém o projeto 0.9.0, fontes citados pelo CMake, documentação, scripts, patch do JUCE, licenças do JUCE, VST3 SDK, libFLAC, libogg, libvorbis e LZMA, além dos avisos do overlay MinGW. O script obtém o JUCE 9.0.5 e aplica o patch. O catálogo em código dá crédito aos kits externos. Não há arquivos avulsos WAV, FLAC, OGG, MP3, SF2 ou SFZ nesse arquivo de fontes.
- [ ] **DrumSampler, correspondência da compilação.** O VST3 no pacote BG Lab coincide byte a byte por SHA-256 com o do ZIP Windows da Área de Trabalho (`3671ca73c7b8ab2ed78ba2e6bd1d5097984fccf0afc28c72d4657b422b0f5a38`). A documentação do ZIP Windows descreve um ajuste adicional de carregamento de TaskDialogIndirect no JUCE. O patch do ZIP de fontes não menciona esse ajuste. Os inventários também divergem sobre a inclusão do ASIO no standalone. A BG Lab distribui aqui apenas VST3. Não foi feita recompilação nem identificada a revisão exata que gerou esse VST3. Recuperar a revisão final ou gerar um novo VST3 a partir de fontes completos identificados. Disponibilizar esses fontes (incluindo acesso às dependências correspondentes e modificações), preservar avisos aplicáveis no material distribuído e indicar o acesso ao lado do download, conforme a AGPLv3, seções 1 e 6(d).
- [ ] **TeclaSampler, Ciclo 5 e Ritmo 8.** Os ZIPs incluem instruções de uso. Falta identificar, nos materiais de distribuição, as licenças das dependências e as atribuições aplicáveis a cada build.
- [x] **TeclaSampler e Ciclo 5, conteúdo musical.** O titular informa que o TeclaSampler abre os SF2/SFZ do músico e que o Ciclo 5 grava o sinal de entrada. Os ZIPs conferidos não contêm bibliotecas ou loops avulsos. As licenças do código são uma verificação independente.
- [x] **Ritmo 8 1.2.0, kit inicial.** No projeto Sampler de beats, Plugin.cpp, função makeKit, sintetiza as oito vozes com osciladores, ruído e envelopes. O processador chama essa função na preparação. O CMake não lista gravações para incorporar. O VST3 do ZIP tem o mesmo SHA-256 que as duas cópias compiladas encontradas no projeto. A importação de áudio próprio é separada. A consulta ao histórico Git não retornou commits. A evidência sobre o kit vem do código e dos artefatos locais.
- [ ] **Bibliotecas externas do DrumSampler.** Conferir os créditos exibidos no instrumento e a documentação da fonte de cada kit. O próprio inventário aponta licença de redistribuição indefinida para SM Drums.

## Estabilidade e compatibilidade

### DrumSampler · candidato recompilado para teste local

Compilado o alvo DrumSampler_VST3 em Release x64 com Visual Studio 2022 (MSVC 19.44), SDK Windows 10.0.26100.0 e os fontes da pasta DrumSampler-0.9.0-source da Área de Trabalho. O diretório JUCE usado foi deps/JUCE-mingw, revisão d60b7a78030661574a615b586d9325ba7a7fa7dd, com arquivos rastreados sem alterações segundo o Git. Há resíduos .orig e .rej de aplicação de patch. A compilação local com MSVC utilizou essa árvore diretamente, sem aplicar o patch MinGW.

O SHA-256 do binário VST3 recompilado é `76386a1862c43ceda488108eea79534a7ddb9a2dbadc974f40289060f4f132cf`. O carregamento para a leitura dos metadados funcionou e os IDs de instrumento e controlador coincidem com os do VST3 Windows anterior. O candidato está em arquivo-local/DrumSampler-0.9.0-Windows-x64-VST3-teste.zip. Validar áudio, MIDI e reabertura de sessão antes de promover a distribuição. O ZIP de teste contém somente o bundle VST3. Para a release definitiva, reunir os avisos e o fonte correspondente descritos acima.

A tentativa automatizada em instância separada do REAPER 7.86 terminou sem resultado conclusivo do script de carregamento. O cache de varredura continha uma entrada para Ritmo 8, mas não comprovou que a instância usou o binário deste ZIP. A compatibilidade das quatro versões continua a confirmar.

Registrar DAW, versão, build do Windows, driver de áudio, frequência e buffer de cada sessão. Guardar o projeto de teste e o resultado junto ao hash do pacote.

| Produto | Validação musical ainda necessária |
|---|---|
| TeclaSampler | Carregar SF2/SFZ próprios, trocar cenas ao tocar, verificar mixer e restaurar a sessão com as bibliotecas. |
| Ciclo 5 | Gravar e sobrepor cinco loops, mudar andamento, testar reverso e undo. Conferir entrada, saída e sincronização na DAW e a operação standalone. |
| DrumSampler | Importar kit autorizado, disparar articulações por MIDI, conferir roteamento e efeitos, salvar e recarregar. |
| Ritmo 8 | Alternar padrões, ajustar swing e passos, inserir item MIDI no REAPER, salvar e conferir a reprodução após reabrir. |

- [ ] Verificar áudio em tempo real e renderização, múltiplas instâncias, reabertura do projeto e uso prolongado. Anotar falhas reproduzíveis.
- [ ] Atualizar as fichas com resultados efetivamente observados, requisitos mínimos medidos e instruções correspondentes ao ZIP final.
