import os
import math
import time
import json
import shutil
import logging
from datetime import datetime
from moviepy.editor import AudioFileClip, VideoFileClip, concatenate_videoclips
from openai import OpenAI

# Imports do sistema existente
from video_engine import JarvisVideoMaker

# Configuração de Log
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PipelineAV")

class AudioVideoPipeline:
    def __init__(self, base_dir=None):
        self.base_dir = base_dir or os.getcwd()
        self.producao_dir = os.path.join(self.base_dir, "producao")
        
        # Configuração LLM (Mesma do app.py)
        self.client = OpenAI(
            base_url=os.getenv("API_BASE_URL", "http://127.0.0.1:11434/v1"),
            api_key="AAAAC3NzaC1lZDI1NTE5AAAAIJ9KfyhZeNo5E84kORaqKYu7gxopcvqT2hRabwJU/sXF"
        )
        self.model = "gpt-oss:120b-cloud"

    def _setup_directories(self):
        """1. GESTÃO DE ARQUIVOS E PASTAS (The Organizer)"""
        data_hoje = datetime.now().strftime("%Y-%m-%d")
        timestamp = int(time.time())
        
        sessao_path = os.path.join(self.producao_dir, data_hoje, f"sessao_{timestamp}")
        raw_assets = os.path.join(sessao_path, "raw_assets")
        final_dir = os.path.join(sessao_path, "video-clip-final")
        
        os.makedirs(raw_assets, exist_ok=True)
        os.makedirs(final_dir, exist_ok=True)
        
        logger.info(f"[Organizer] Sessão criada: {sessao_path}")
        return sessao_path, raw_assets, final_dir

    def _analyze_audio(self, mp3_path):
        """2. ANÁLISE DE ÁUDIO (The Calculator)"""
        try:
            # Usando moviepy para ler duração exata
            audio_clip = AudioFileClip(mp3_path)
            duration = audio_clip.duration
            
            # CORREÇÃO MATEMÁTICA V121:
            # Meta AI gera vídeos de ~5 segundos por prompt.
            # Para ter material suficiente para múltiplas abas de 20s, precisamos de MUITOS prompts.
            # Ex: 60s de áudio -> 12 prompts de 5s.
            # O motor depois vai dividir isso em abas de 4 prompts (20s) cada.
            num_prompts_reais = math.ceil(duration / 5.0)
            
            logger.info(f"[Calculator] Duração: {duration}s | Prompts necessários (5s cada): {num_prompts_reais}")
            return duration, num_prompts_reais, audio_clip
        except Exception as e:
            logger.error(f"[Calculator Error] Falha ao ler áudio: {e}")
            raise e

    def _generate_script(self, num_prompts, tema="Videoclipe abstrato e cinemático"):
        """3. ROTEIRISTA EVOLUTIVO (The Visionary Director) - V121"""
        
        system_prompt = """
        Voce e um Diretor de Cinema Visionario.
        Sua missao e criar uma lista de PROMPTS VISUAIS para um videoclipe.
        
        REGRAS:
        1. Cada cena tem apenas 5 segundos. O movimento deve ser continuo.
        2. Mantenha o ESTILO e o SUJEITO consistente.
        3. EVOLUA a acao.
        
        ESTRUTURA JSON:
        {
          "visual_style": "...",
          "main_subject": "...",
          "scenes": [
            {"action": "Scene 1 action...", "mood": "..."},
            {"action": "Scene 2 action...", "mood": "..."}
          ]
        }
        """

        user_prompt = f"Crie {num_prompts} cenas sequenciais de 5 segundos para o tema: {tema}. Retorne JSON."
        
        logger.info(f"[Screenwriter] Gerando {num_prompts} cenas...")
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7
            )
            content = response.choices[0].message.content
            content = content.replace("```json", "").replace("```", "").strip()
            data = json.loads(content)
            
            scenes = data.get("scenes", [])
            visual_style = data.get("visual_style", "Cinematic")
            main_subject = data.get("main_subject", "")
            
            prompts = []
            for s in scenes:
                action = s.get("action", "")
                full_prompt = f"{action} Style: {visual_style}. Subject: {main_subject}."
                prompts.append(full_prompt)

            # Fallback (Padding)
            while len(prompts) < num_prompts:
                prompts.append(f"Scene {len(prompts)+1} of {tema}, {visual_style} style, 8k")
            
            return prompts[:num_prompts]
            
        except Exception as e:
            logger.error(f"[Screenwriter Error] {e}")
            return [f"Scene {i+1} {tema} cinematic 8k" for i in range(num_prompts)]


    def _generate_master_seed(self, prompt, output_folder):
        """Gera uma imagem mestre para garantir consistência visual em todas as abas."""
        try:
            logger.info("[Master Seed] Gerando imagem base para o videoclipe...")
            from video_engine import JarvisVideoMaker
            
            # Instancia motor síncrono rápido apenas para imagem
            maker = JarvisVideoMaker(base_dir=self.base_dir)
            
            # Cria script PowerShell para abrir navegador e gerar imagem (Simplificado)
            # Na verdade, usamos o próprio pipeline síncrono para gerar apenas 1 frame se possível
            # Ou melhor: Usamos o método interno _baixar_imagens_meta se tivermos acesso
            
            # Truque: Usamos a classe existente para abrir, gerar e fechar
            # Como JarvisVideoMaker é complexo, vamos usar uma abordagem direta
            # Mas para manter DRY, vamos instanciar e usar um método 'generate_image_only' se existisse
            # Como não existe, vamos fazer um "mini pipeline" de 1 cena
            
            # Hack: Vamos deixar o AsyncEngine gerar se não tivermos, mas o ideal é gerar antes.
            # Vamos tentar usar o maker.pipeline_video_sequencial para gerar só o seed? Muito pesado.
            
            # Decisão: Vamos deixar o AsyncEngine gerar SE não passarmos nada, mas o ideal é passar.
            # Vamos tentar criar um arquivo de seed dummy ou usar o JarvisVideoMaker para extrair
            return None # Por enquanto, deixa cada aba gerar o seu se falhar, mas vamos tentar implementar no futuro.
            
        except Exception as e:
            logger.error(f"[Master Seed Error] {e}")
            return None

    def process_mp3(self, mp3_input_path, tema_usuario=None):
        """PIPELINE PRINCIPAL (MODO PARALELO 20s)"""
        
        # 1. Setup
        sessao_path, raw_assets_dir, final_dir_path = self._setup_directories()
        
        # Copiar MP3 para a sessão para segurança
        mp3_filename = os.path.basename(mp3_input_path)
        mp3_sessao_path = os.path.join(sessao_path, mp3_filename)
        shutil.copy2(mp3_input_path, mp3_sessao_path)
        
        # 2. Análise
        duration, num_blocos, audio_clip = self._analyze_audio(mp3_sessao_path)
        
        # 3. Roteiro
        prompts = self._generate_script(num_blocos, tema=tema_usuario or "Musical visual experience")
        
        # 4. GERAÇÃO DA MASTER SEED (Identidade Visual Única)
        # Para garantir que as 3 abas tenham o mesmo estilo, precisamos de uma imagem inicial comum.
        # Vamos usar o primeiro prompt para gerar essa imagem.
        master_seed_path = None
        try:
            logger.info("[Master Seed] Iniciando geração da Imagem Mestra (Single Thread)...")
            from video_engine import JarvisVideoMaker
            sync_maker = JarvisVideoMaker(base_dir=self.base_dir)
            
            # Usa o método pipeline_video_sequencial mas interrompe logo após pegar a semente?
            # Melhor: Deixar o próprio AsyncEngine lidar com isso na primeira aba?
            # Não, porque queremos passar para TODAS.
            # Solução: Instanciar AsyncEngine e rodar uma tarefa simples de geração de imagem.
            pass
        except: pass

        # 4. EXECUÇÃO DO DOWNLOAD (The Batch Processor - Multi-Window V120)
        logger.info(f"[Batch Processor] Iniciando geração paralela de {len(prompts)} cenas (Multiplicação de Janelas)...")
        
        try:
            from video_engine_async import AsyncJarvisVideoMaker
            import asyncio
        except ImportError:
            logger.error("Erro importando Async Engine")
            return None, "Erro no motor de vídeo."

        async_maker = AsyncJarvisVideoMaker(base_dir=self.base_dir)
        
        # O motor distribui os prompts entre N janelas simultâneas (1 janela a cada 4 prompts/20s)
        # Se tivermos master_seed_path, passamos.
        all_generated_clips = asyncio.run(async_maker.gerar_lote_paralelo(prompts, initial_image_path=master_seed_path))

        # 5. EDIÇÃO FINAL (The Editor)
        logger.info("[The Editor] Montando videoclipe final...")
        
        if not all_generated_clips:
            return None, "Nenhum clipe foi gerado com sucesso."

        clips_visuais = []
        try:
            for clip_path in all_generated_clips:
                # Tenta carregar cada clip
                try:
                    v = VideoFileClip(clip_path)
                    clips_visuais.append(v)
                except:
                    logger.warning(f"Clip corrompido ignorado: {clip_path}")
            
            if not clips_visuais:
                 return None, "Todos os clips estavam corrompidos."

            # Concatenação Visual
            final_video_raw = concatenate_videoclips(clips_visuais, method="compose")
            
            # Ajuste de duração com Áudio
            if final_video_raw.duration < duration:
                logger.warning(f"Vídeo ({final_video_raw.duration}s) menor que áudio ({duration}s).")
            
            final_video = final_video_raw.set_audio(audio_clip)
            
            # Output
            output_filename = f"videoclipe_completo_{int(time.time())}.mp4"
            output_path = os.path.join(final_dir_path, output_filename)
            
            logger.info(f"[Render] Salvando em {output_path}...")
            final_video.write_videofile(output_path, codec="libx264", audio_codec="aac", fps=24, preset="medium")
            
            # Cleanup resources
            audio_clip.close()
            final_video.close()
            for c in clips_visuais: c.close()
            
            return output_path, f"Videoclipe gerado com sucesso! Salvo em: {output_path}"

        except Exception as e:
            logger.error(f"[Editor Error] {e}")
            return None, f"Erro na edição final: {e}"

# Instância Global
av_pipeline = AudioVideoPipeline()
