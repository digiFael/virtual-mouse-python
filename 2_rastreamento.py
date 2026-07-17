import cv2
import mediapipe as mp 

cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands = 1)
mp_draw = mp.solutions.drawing_utils

while True:
    ret, frame = cap.read()
    if not ret:
        print("Erro ao acessar a câmera.")
    frame = cv2.flip(frame, 1) # para deixar a imagem invertida
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
    cv2.imshow('Mouse Virtual -Rastreamento', frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break  
cap.release()
cv2.destroyAllWindows()          