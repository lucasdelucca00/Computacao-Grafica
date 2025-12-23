import cv2
from picamera2 import Picamera2

# --- CONFIGURAÇÕES DE GEOMETRIA ---
CAM_WIDTH = 640
CAM_HEIGHT = 480
ROI_SIZE = 300  # 300x300

ROI_X_START = (CAM_WIDTH - ROI_SIZE) // 2
ROI_Y_START = (CAM_HEIGHT - ROI_SIZE) // 2
ROI_X_END = ROI_X_START + ROI_SIZE
ROI_Y_END = ROI_Y_START + ROI_SIZE
MID_ROI_X = ROI_X_START + (ROI_SIZE // 2)

print("Iniciando Teste de Visão (RaspiCam via Picamera2)...")
print("Pressione 'q' para sair.")

# --- Inicializa a câmera CSI via libcamera (Picamera2) ---
picam2 = Picamera2()

# Saída em BGR para combinar direto com OpenCV (evita conversão RGB->BGR)
config = picam2.create_video_configuration(
    main={"size": (CAM_WIDTH, CAM_HEIGHT), "format": "BGR888"}
)
picam2.configure(config)
picam2.start()

try:
    while True:
        frame = picam2.capture_array()  # já em BGR

        # 1) Retângulo ROI
        cv2.rectangle(frame, (ROI_X_START, ROI_Y_START), (ROI_X_END, ROI_Y_END), (0, 165, 255), 2)

        # 2) Linha divisória
        cv2.line(frame, (MID_ROI_X, ROI_Y_START), (MID_ROI_X, ROI_Y_END), (255, 0, 0), 2)

        # 3) Corte ROI
        roi = frame[ROI_Y_START:ROI_Y_END, ROI_X_START:ROI_X_END]
        metade_largura = ROI_SIZE // 2
        roi_esquerda = roi[:, :metade_largura]
        roi_direita = roi[:, metade_largura:]

        # 4) Textos
        cv2.putText(frame, "GRAMA CORTADA (BAIXA)", (ROI_X_START - 20, ROI_Y_START - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)
        cv2.putText(frame, "GRAMA ALTA (MATO)", (MID_ROI_X + 10, ROI_Y_START - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)

        # Janelas
        cv2.imshow("Visao Geral do Robo", frame)
        cv2.imshow("Olho Esquerdo (Espera Baixa)", roi_esquerda)
        cv2.imshow("Olho Direito (Espera Alta)", roi_direita)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    picam2.stop()
    cv2.destroyAllWindows()
