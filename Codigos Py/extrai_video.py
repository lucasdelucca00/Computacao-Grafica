import cv2
import os
import numpy as np # Necessário para a correção dos acentos

# --- CONFIGURAÇÃO BLINDADA ---
DIRETORIO_SCRIPT = os.path.dirname(os.path.abspath(__file__))
PASTA_VIDEOS = os.path.join(DIRETORIO_SCRIPT, "videos_coletados")
PASTA_SAIDA = os.path.join(DIRETORIO_SCRIPT, "frames_extraidos")
INTERVALO_FRAMES = 15

print("-" * 50)
print(f"DIRETÓRIO: {DIRETORIO_SCRIPT}")
print(f"VÍDEOS: {PASTA_VIDEOS}")
print(f"SAÍDA: {PASTA_SAIDA}")
print("-" * 50)

if not os.path.exists(PASTA_VIDEOS):
    print(f"ERRO: A pasta '{PASTA_VIDEOS}' não existe.")
    exit()

if not os.path.exists(PASTA_SAIDA):
    os.makedirs(PASTA_SAIDA)

arquivos = [f for f in os.listdir(PASTA_VIDEOS) if f.endswith(('.mp4', '.avi', '.mov'))]
print(f"Vídeos encontrados: {len(arquivos)}")

count_total = 0

for video_file in arquivos:
    caminho_video = os.path.join(PASTA_VIDEOS, video_file)
    cap = cv2.VideoCapture(caminho_video)
    
    if not cap.isOpened():
        print(f"ERRO ao abrir: {video_file}")
        continue

    frame_count = 0
    saved_count = 0
    print(f"Processando: {video_file}...")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break 
        
        if frame is None or frame.size == 0:
            continue

        if frame_count % INTERVALO_FRAMES == 0:
            nome_foto = f"{video_file[:-4]}_frame{frame_count}.jpg"
            caminho_foto = os.path.join(PASTA_SAIDA, nome_foto)
            
            # --- CORREÇÃO PARA ACENTOS (ç, ã, á) ---
            # Em vez de cv2.imwrite, usamos imencode + tofile
            try:
                is_success, im_buf_arr = cv2.imencode(".jpg", frame)
                if is_success:
                    im_buf_arr.tofile(caminho_foto)
                    saved_count += 1
                    count_total += 1
                else:
                    print(f"ERRO na codificação: {caminho_foto}")
            except Exception as e:
                print(f"ERRO ao salvar: {e}")
            # ---------------------------------------
            
        frame_count += 1
        
    cap.release()
    print(f"  -> {saved_count} imagens salvas.")

print("-" * 50)
print(f"CONCLUÍDO! Total de {count_total} imagens salvas.")
print("-" * 50)