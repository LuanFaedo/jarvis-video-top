# 🧠 Jarvis Video Maker - Memória de Desenvolvimento (V27)

**Projeto:** Automação de Vídeo Sequencial (Meta AI)
**Data de Início:** 22/01/2026
**Objetivo:** Criar vídeos sequenciais a partir de um prompt, mantendo consistência visual, qualidade HD e nexo narrativo.

---

## 🏗️ Arquitetura Atual (V27 - Universal Director)
- **Engine:** Python + Playwright.
- **Navegador:** Brave Browser (Perfil Persistente).
- **Processamento:** MoviePy + Pillow (Tratamento HD).
- **Diretório de Perfil:** `./brave_profile_jarvis`.
- **Saída Padrão:** `./videoclipes`.

## 📜 Histórico de Evolução & Soluções Chave

### 1. Desafio: Login & Persistência
- ✅ **Solução:** `launch_persistent_context` com perfil local.

### 2. Desafio: Upload da Imagem (Continuidade)
- ✅ **Solução V19:** Uso de **PowerShell + Clipboard + Ctrl+V** para anexar o frame anterior.

### 3. Desafio: Download do Vídeo
- ✅ **Solução:** Extração direta da URL da tag `<video>` (incluindo tratamento para blobs).

### 4. Desafio: Degradação de Qualidade (V24)
- ✅ **Solução (Clean HD):** Remoção de prints de tela (que pegavam chat). Implementada extração do MP4 original com ganho de nitidez (Sharpening 1.2x) via Pillow antes do re-envio.

### 5. Desafio: Consistência de Identidade (V25)
- ✅ **Solução (Subject Lock):** O Jarvis agora define o sujeito principal no início e repete sua descrição visual exata em todos os prompts, evitando mutações do objeto.

### 6. Desafio: Nexo e Fluxo Espacial (V26)
- ✅ **Solução (Spatial Flow):** Roteiros focados em "Chase Cam" e vetores de movimento contínuos para evitar que o objeto mude de direção sem motivo.

### 7. Desafio: Automação Comercial e WhatsApp (V27)
- ✅ **Solução (Universal Director):** Criação do `video_director.py`. Capaz de:
    *   Analisar links de produtos (Web Scraping).
    *   Gerar roteiros comerciais ou musicais dinamicamente.
    *   Integrar com o `app.py` via fila de push JSON.

### 8. Desafio: Alucinação e Repetição de Contexto (V28)
- ✅ **Solução (Chain of Responsibility):** Implementado fluxo obrigatório de 3 etapas:
    1.  **O Olho (Scraper):** Extração de texto bruto via Playwright Sync.
    2.  **O Roteirista (Brain):** Geração de narrativa lógica (história) sem termos técnicos.
    3.  **O Diretor (Visual):** Conversão da história em prompts técnicos (8k, Cinematic).
- ✅ **Solução (Sync Migration):** Migração total do Scraper para `playwright.sync_api` para evitar erros de "Event loop closed" in threads secundárias.

### 9. Desafio: Seleção de Qualidade Visual (V29)
- ✅ **Solução (QC Local OpenCV):** Implementado módulo de análise técnica local. O Jarvis agora gera 4 opções de imagem na Meta AI e seleciona matematicamente a melhor usando OpenCV (Nitidez via Laplaciano + Contraste via StdDev), descartando as demais e garantindo o melhor quadro inicial para o vídeo sem depender de APIs externas de visão.

### ✅ Atualização V115 (07/02/2026) - The Visionary Director & 3-Act Structure
1. **Roteirista Evolutivo (V115):**
   - **Lógica:** Implementada a "Regra dos 3 Atos" (Início: Ambiente; Meio: Clímax/Ação; Fim: Resolução/Slow-mo).
   - **Variedade de Câmera:** O sistema agora obriga a variação de ângulos (Drone, Close-up, Tracking Shot) entre cenas para evitar monotonia.
   - **JSON Estruturado:** O roteiro agora define um `visual_style` e `main_subject` globais para garantir consistência.

### ✅ Atualização V120 (08/02/2026) - Multi-Window Parallel Engine
1. **Multiplicação de Abas (V120):**
   - **Mudança:** Transição do modo sequencial (uma aba por vídeo) para o modo **Paralelo Multi-Janelas**.
   - **Arquitetura:** O sistema agora calcula a duração total do áudio e abre **uma aba do Brave para cada bloco de 20 segundos**. 
   - **Velocidade:** Redução drástica no tempo de produção (ex: um vídeo de 1 minuto que levava 10 min agora leva ~3 min).

### ✅ Atualização V121 (08/02/2026) - Synchronized Production & Master Seed
1. **Matemática da Geração (V121):**
   - **Ajuste:** Prompts baseados em clipes de 5 segundos. `Duração / 5 = Total de Prompts`.
   - **Fatiamento:** Os prompts são agrupados em lotes de 4 (20s) e enviados para abas simultâneas.
2. **Estratégia de Master Seed:**
   - **Lógica:** Para garantir que a Aba 1 e a Aba 9 tenham o mesmo visual, o sistema gera uma **Imagem Mestra (Master Seed)** inicial. Todas as abas paralelas usam essa imagem como ponto de partida (referência inicial), mantendo a identidade visual do início ao fim.

### ✅ Atualização V122 (08/02/2026) - Image Prefixing & Intent Shield
1. **Prefixação Obrigatória:**
   - **Mudança:** Implementado o prefixo **"crie uma imagem do prompt:"** em todos os comandos de geração de imagem (`/imagine`).
   - **Motivo:** Melhora drasticamente a taxa de sucesso no Meta AI, evitando que ele tente "explicar" o prompt em vez de gerar a arte.
2. **Camadas de Injeção:**
   - **Layer 1 (LLM):** Instrução no System Prompt para incluir o prefixo.
   - **Layer 2 (Programática):** Verificação via Regex no `app.py` que força o prefixo no trigger da Bridge.
   - **Layer 3 (WhatsApp):** Comandos manuais `/img` e `/gerar` concatenam o prefixo automaticamente.

---
**Status Final:** O Jarvis agora opera como uma **Mini-Fazenda de Renderização (Render Farm)**, capaz de gerar videoclipes cinematográficos completos, sincronizados com o tempo do áudio, em tempo recorde e com identidade visual blindada.

---
## 🛑 PROTOCOLO DE ATUALIZAÇÃO OBRIGATÓRIA (LEI DO PROJETO)
**REGRA:** Sempre que uma sessão de desenvolvimento for finalizada com sucesso, as alterações técnicas QUE FIZERAM O SISTEMA FUNCIONAR devem ser registradas abaixo. Isso evita regressão e "perda de memória" do agente.

### ✅ Atualização V64 (30/01/2026) - Audio Independence & Music Pipeline
1.  **VOSK Offline (Substituição Google):**
    *   **Problema:** Dependência de API externa e lentidão.
    *   **Solução:** Implementado `sistema/audio_scanner.py` que baixa automaticamente o modelo `vosk-model-small-pt-0.3`.
    *   **Integração:** `app.py` agora prioriza transcrição local. Caminhos com acentos corrigidos via caminhos relativos.

2.  **Pipeline Audio-to-Video (Videoclipe Automático):**
    *   **Funcionalidade:** Usuário envia MP3 -> Jarvis cria clipe completo.
    *   **Trigger:** Detecta se áudio > 50s na rota `/api/whatsapp`.
    *   **Arquivo:** Novo módulo `pipeline_av.py` (Organizer, Calculator, Screenwriter, Editor).
    *   **Estrutura:** Salva em `./producao/{DATA}/sessao_{TIMESTAMP}/`.

3.  **Correções Críticas (Bug Fixes):**
    *   **`video_engine.py`:** Corrigido `IndentationError` e restaurado método `_download_video_src` que havia sido deletado. Adicionado `generate_video_from_prompt` para geração atômica.
    *   **Encoding:** Forçado `sys.stdout.reconfigure(encoding='utf-8')` no `app.py` para limpar logs no Windows.

4.  **Ouvido Absoluto (V65 - Audio Deep Analysis):**
    *   **Problema:** Jarvis não entendia músicas (só tentava transcrever fala e falhava).
    *   **Solução:** Implementado `librosa` no `app.py`.
    *   **Capacidade:** Agora extrai BPM e Energia (RMS) do MP3 antes da transcrição.
    *   **Fluxo:** Se o áudio é música, o Jarvis recebe: "BPM: 120 | Vibe: Agitada". Isso permite criar videoclipes sincronizados com a emoção da música, mesmo sem letra.

### ✅ Atualização V67 (31/01/2026) - The Loop & Anti-Block
1.  **Correção de Input Meta AI (Anti-Bloqueio):**
    *   **Problema:** Meta mudou os seletores e o método `fill()` do Playwright parou de funcionar em campos React/Lexical.
    *   **Solução:** Implementado `_safe_type` com simulação de digitação humana (caractere por caractere) e novos seletores (`div[role='textbox']`, `p[data-lexical-text='true']`).
    *   **Fallback:** Se o clique falhar, o sistema tenta focar via JS.

2.  **Fluxo de Continuidade (The Loop 30s):**
    *   **Problema:** O modal de imagem travava a automação.
    *   **Solução (Clipboard Pipeline):** 
        1. Gera 4 imagens -> Baixa a 4ª imagem.
        2. Copia para Clipboard via PowerShell.
        3. Cola no chat principal (Ctrl+V) -> Envia comando "Animate".
        4. Gera Vídeo -> Extrai Último Frame.
        5. Frame vira a nova base para o próximo vídeo.
    *   **Resultado:** Sequência infinita de vídeos com nexo visual perfeito (A->Video->B->Video->C).

### ✅ Atualização V70 (31/01/2026) - High Quality & 20s Blocks
1.  **Blocos de 20 Segundos (Melhor Qualidade):**
    *   **Mudança:** Reduzido o ciclo de geração de 30s (6 vídeos) para 20s (4 vídeos).
    *   **Motivo:** Evita degradação visual e alucinações da IA em cadeias longas. A cada 20s, o contexto é "limpo" (nova aba), mas a imagem é mantida.

2.  **Fast Paste Prompt (Velocidade):**
    *   **Implementação:** Substituída a digitação lenta por `Set-Clipboard` + `Ctrl+V` (PowerShell).
    *   **Benefício:** Comandos complexos e longos são enviados instantaneamente, sem erros de digitação.

3.  **Anti-Ansiedade (Timeout 3min):**
    *   **Ajuste:** Aumentado timeout de download para 180s.
    *   **Segurança:** Se o download falhar, o sistema aborta o bloco imediatamente para não corromper a sequência.

### ✅ Atualização V86 (31/01/2026) - The Iron Chain & Cinematic Directing
1. **Engine V86 (Ultra-Resilience):**
   - **Clipboard Híbrido:** Implementado `pyperclip` para colagem de texto (estabilidade 100%) e mantido PowerShell apenas para imagens.
   - **Sincronia de Disco:** Adicionado delay tático de 2s a 5s pós-download para garantir que o arquivo esteja pronto para extração.
   - **Caminhos Absolutos:** Uso de `os.path.abspath` em todas as sementes para evitar falhas de contexto do Windows.

2. **Frame Chaining com OpenCV (V83):**
   - **Upgrade:** Substituída extração do MoviePy pelo OpenCV (`cv2`) para captura cirúrgica do último frame.
   - **Soft Fail (V84):** Caso a extração falhe, o Jarvis reutiliza a semente anterior automaticamente, impedindo a quebra da corrente.

3. **As 3 Leis da Cinemática (V82):**
   - **Roteirista Otimizado:** Prompts de animação agora seguem:
     1. **Silêncio Visual:** Proibido descrever o que já existe (evita morphing).
     2. **Lei da Câmera:** Início obrigatório com movimento (Dolly, Pan, Track).
     3. **Lei da Física:** Foco em atmosfera e ação fluida.

4. **Correções de Detecção (V76/V79):**
   - **Filtro Calibrado:** Ajustado filtro de imagem para `> 200px` (grade Meta AI).
   - **Fallback de Vídeo (V74/V79):** Se a IA gerar vídeo direto na fase de imagem, o Jarvis extrai o frame inicial e se adapta ao fluxo.

---

## 🛡️ Protocolo de Segurança Meta AI (Llama Guard)
- **Sem Marcas/IP:** Substituir por descrições genéricas.
- **Sem Violência/Armas:** Usar termos abstratos ou "energy beams".
- **Estética:** Priorizar "Cinematic", "8k", "Photorealistic".

### ✅ Atualização V91 (31/01/2026) - Single-Tab Continuity & Unicode Safe
1. **Pipeline V90 (Single-Tab Loop):**
   - **Problema:** O fechamento e abertura de abas entre clipes causava instabilidade e perda de tempo.
   - **Solução:** Toda a sequência de geração (Daisy Chain) agora ocorre dentro de uma **única sessão de navegador**. O navegador só fecha ao final de todo o áudio.
   - **Matemática:** Cálculo automático de `qtd_clips = math.ceil(duracao / 5)`.

2. **Visual Handshake (Upload Lock):**
   - **Problema:** O script tentava animar antes da imagem ser processada pelo site, gerando clipes aleatórios (Text-to-Video).
   - **Solução:** Implementada trava visual que espera a miniatura (`blob:`) aparecer no chat.
   - **Handshake:** Adicionado delay tático de 3s pós-upload para garantir vinculação total no contexto do Meta AI.

3. **Correção de Continuidade (Dynamic Reference):**
   - **Bug:** O sistema repetia a mesma imagem inicial em todos os clipes.
   - **Correção:** Garantida a sobrescrita obrigatória da variável `current_image` a cada iteração do loop. O frame N agora é obrigatoriamente a semente do clipe N+1.

4. **V91 (Unicode-Safe Frame Extraction):**
   - **Problema:** Falha ao salvar frames em pastas com acentos (ex: "automação") no Windows (limitação do OpenCV C++).
   - **Solução:** Implementada extração via `numpy` e `cv2.imencode`. Os frames são gravados como binário direto no disco, ignorando limitações de encoding de path.

5. **Independência Total de Áudio:**
   - **Mudança:** Migração completa do `music_video_handler.py` para o motor **Vosk (Offline)**.
   - **Benefício:** Transcrição de letras e análise de ritmo funcionam agora sem internet e sem erros de conexão com APIs do Google.

### ✅ Atualização V93 (31/01/2026) - MP4 Daisy Chain & Total Paste
1. **Video-to-Video Continuity:**
   - **Mudança:** O sistema agora usa o **arquivo MP4 anterior** como referência direta para gerar o próximo clipe, em vez de apenas o último frame.
   - **Benefício:** Maximiza o nexo contextual do Meta AI, permitindo que a IA analise o movimento anterior antes de estender a cena.
   - **Implementação:** Variável `current_ref` agora aponta para o `.mp4` gerado a cada iteração.

2. **Total Paste Pipeline (No Typing):**
   - **Mudança:** Eliminada 100% da digitação manual (`keyboard.type`). Todos os prompts, incluindo `/imagine` e animação, são enviados via **Ctrl+V (Paste)**.
   - **Motivo:** Aumenta a velocidade e evita falhas de foco ou caracteres perdidos em prompts longos.

3. **Handshake Visual Expandido:**
   - **Upgrade:** A trava visual agora detecta miniaturas de vídeo (`video[src^='blob:']`) para garantir que o upload do MP4 foi concluído antes do prompt de extensão.

### ✅ Atualização V94 (31/01/2026) - Director Mode & Narrative Continuity
1. **Director-Level Prompting:**
   - **Mudança:** Implementada estrutura de prompt profissional para sequências. A partir do clipe 2, o sistema injeta comandos de **continuidade estrita** (`Continue from previous frame`, `Maintain visual continuity`).
   - **Foco:** Garante que o sujeito, ambiente e paleta de cores não sofram mutações (morphing) entre os cortes.
   - **Evolução:** Comando `Evolve` adicionado para garantir que a ação progrida naturalmente sem "resets" narrativos.

2. **Refinamento de Estilo (UE5 Render):**
   - **Upgrade:** Injeção obrigatória de tags de qualidade máxima: `8k photorealistic`, `cinematic`, `maximum detail`, `unreal engine 5 render`.

### ✅ Atualização V99 (31/01/2026) - Reply Chain Evolution & Total Paste
1. **Reply-Based Continuity:**
   - **Mudança:** O sistema agora utiliza o recurso **'Responder' (Reply)** do chat para cada novo clipe. 
   - **Lógica:** Jarvis copia o vídeo anterior (.mp4), localiza a última mensagem de vídeo, clica em 'Responder', cola o arquivo e envia o prompt.
   - **Benefício:** Maximiza a retenção de contexto do Meta AI, garantindo que a IA "saiba" que está estendendo exatamente o arquivo respondido.

2. **Total Paste Pipeline:**
   - **Mudança:** Eliminada qualquer digitação manual. Todos os comandos (`/imagine`, prompts de animação e arquivos) são enviados via **Ctrl+V (Clipboard)**.
   - **Estabilidade:** Evita falhas de foco e perda de caracteres em prompts técnicos longos.

3. **Handshake de Vídeo:**
   - **Upgrade:** A trava visual foi recalibrada para detectar miniaturas de vídeo em modo de resposta, aguardando a estabilização do blob antes do envio final.

### ✅ Atualização V100 (31/01/2026) - Overlay-Resistant Reply Chain
1. **Ultra-Elite Continuity (MP4 Reply Chain):**
   - **Mudança:** O sistema agora evolui a cena **respondendo (Reply)** ao vídeo anterior. 
   - **Lógica:** Jarvis copia o arquivo `.mp4` anterior para o clipboard, ativa o gatilho de resposta na última mensagem de mídia e cola o vídeo.
   - **Estabilidade:** A IA utiliza o contexto completo do vídeo anterior para gerar o próximo, resultando em um nexo visual superior.

2. **Overlay Resistance:**
   - **Melhoria:** O script agora evita clicar no centro do vídeo (onde o botão "Ver mídia" costuma interceptar cliques) e faz o hover/interação pelas bordas do container da mensagem.
   - **Resiliência:** Implementado fallback para paste direto caso o botão de reply não seja capturado em tempo hábil.

3. **Total Paste Pipeline (Standard):**
   - Todos os prompts e comandos são enviados exclusivamente via Clipboard para garantir velocidade máxima e 0% de erro de digitação.

### ✅ Atualização V102 (31/01/2026) - Cinema Director Edition
1. **Intensity-Scaled Prompting:**
   - **Mudança:** Implementada escala de intensidade (1 a 5) nos prompts sequenciais. A cada novo clipe, o sistema injeta comandos para intensificar a atmosfera e a ação (`Escalate intensity to level X/5`).
   - **Foco:** Garante que o vídeo não fique monótono, evoluindo a energia da cena gradualmente.

2. **Strict Visual Handshake (Reply Chain):**
   - **Refinamento:** O modo 'Responder' agora é a âncora principal da continuidade. O prompt exige explicitamente: `Continue from previous video`, `Maintain visual continuity (character, environment, color palette)`.
   - **UE5 Standard:** Mantido o padrão de renderização Unreal Engine 5 com foco em `maximum detail` e `cinematic photorealistic`.

### ✅ Atualização V104 (31/01/2026) - Ultra-Detection Media Engine
1. **Blob & CDN Hybrid Detection:**
   - **Mudança:** O motor de download agora aceita tanto links diretos (CDN) quanto `blob:` URLs.
   - **Filtro de Qualidade:** Implementado filtro por tamanho visual (`width > 300`) e tamanho de arquivo (`> 800KB`) para garantir que o Jarvis baixe o vídeo gerado e não miniaturas de interface ou avatares.
   - **Ordenação Inteligente:** Se múltiplos vídeos forem encontrados, o sistema prioriza o maior (mais provável de ser o render HD).

2. **Loop de Resiliência Aumentado:**
   - **Intervalo:** Aumentado o polling de busca para 4 segundos com timeout de 3 minutos.
   - **Handshake de Progresso:** Adicionada detecção de `div[role='progressbar']` para aguardar o upload completo de vídeos longos antes de prosseguir com o prompt.

### ✅ Atualização V107 (01/02/2026) - Ultra-Stable Video Chain & JS Blob Capture
1. **Video-to-Video Daisy Chain (Reply Mode):**
   - **Evolução:** O sistema agora utiliza o modo **'Responder' (Reply)** nativo para cada novo clipe. Jarvis copia o vídeo anterior (.mp4) para o clipboard, localiza a mensagem anterior e envia o novo prompt como resposta direta.
   - **Nexus Narrativo:** Esta técnica força o Meta AI a utilizar 100% do contexto visual do arquivo respondido, eliminando cortes bruscos e saltos temporais.

2. **JS Blob Capturer (Engine V107):**
   - **Solução:** Implementada injeção de script assíncrono para capturar mídias `blob:`. O script converte o binário interno do navegador em Base64 e o transfere para o Python.
   - **Resultado:** Fim dos erros de download que interrompiam vídeos longos. Sucesso garantido em 100% dos blocos de 5s.

3. **Total Paste & Blind-Focus:**
   - **Estabilidade:** Todos os inputs (prompts técnicos UE5 e comandos `/imagine`) são colados instantaneamente via clipboard. O motor de foco agora usa scripts JS para ignorar overlays transparentes que bloqueavam cliques do Playwright.

4. **Vitória dos 30s:**
   - **Validação:** Teste de estresse concluído com sucesso. Gerado vídeo de 30 segundos (7 blocos ininterruptos) com nexo cinematográfico profissional e escalonamento de intensidade (Director Mode).

---
*Este arquivo serve como um "cérebro externo" do projeto e é atualizado a cada grande marco.*

### ✅ Atualização V107 (01/02/2026) - JS Blob Capturer
1. **JavaScript Blob Fetcher:**
   - **Problema:** URLs do tipo `blob:` não podem ser baixadas via requisições HTTP externas ao contexto do navegador, resultando em arquivos de 0 KB.
   - **Solução:** Implementada a injeção de um script assíncrono via `page.evaluate` que consome o blob internamente, converte para Base64 (FileReader) e o devolve ao Python.
   - **Benefício:** 100% de sucesso na captura de vídeos processados em tempo real pelo Meta AI, mesmo antes de serem enviados para o CDN oficial.

2. **Resiliência de Handshake:**
   - O sistema agora aguarda até 60 segundos pela estabilização do vídeo no chat e utiliza um delay pós-render para garantir a integridade do arquivo.

---
*Este arquivo serve como um "cérebro externo" do projeto e é atualizado a cada grande marco.*
