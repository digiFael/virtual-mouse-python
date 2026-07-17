import cv2
import mediapipe as mp 
import pyautogui
import math

#Deliga a trava de seguranaça do canto  da tela para  codigo nao quebrar 
pyautogui.FAILSAFE = False
cap = cv2.VideoCapture(0)

largura_tela , altura_tela = pyautogui.size()

mp_maos = mp.solutions.hands
maos = mp_maos.Hands(
    max_num_hands=2, 
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5

)    
mp_desenho = mp.solutions.drawing_utils

while True:
    sucesso, frame = cap.read()

    if not sucesso:
        break
    
    frame = cv2.flip(frame, 1)
    altura_frame, largura_frame, _ = frame.shape
    frame_rgb =cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultado = maos.process(frame_rgb)

    if resultado.multi_hand_landmarks:
        for mao_landmarks, handedness in zip(
            resultado.multi_hand_landmarks,
            resultado.multi_handedness
        ):
            lado = handedness.classification[0].label 
            mp_desenho.draw_landmarks(frame, mao_landmarks, mp_maos.HAND_CONNECTIONS)



            #=====================
            #Primeira mao = mouse
            #=====================


            if lado == "Right":


                #Encontrar as coordenadas do indicadot(ponto 8 ) e polegar (ponto 4))
                x_indicador = int(mao_landmarks.landmark[8].x * largura_frame)
                y_indicador = int(mao_landmarks.landmark[8].y * altura_frame)

                x_polegar = int(mao_landmarks.landmark[4].x * largura_frame)
                y_polegar = int(mao_landmarks.landmark[4].y * altura_frame)

                #movendo o mouse junto com o indicador
                #Converten a coordenada da camera pra coordenada do momitor 

                mouse_x = int((x_indicador / largura_frame)* largura_tela)
                mouse_y = int ((y_indicador / altura_frame) * altura_tela)

                pyautogui.moveTo(mouse_x, mouse_y)

                cv2.circle(frame, (x_indicador, y_indicador), 10,(255,0,0), cv2.FILLED)
                cv2.circle(frame, (x_polegar,y_polegar), 10, (0, 255, 0),cv2.FILLED)

                # Logic do clique : Calculando a distanci entre o indicador e o polegar
                distancia = math.hypot(x_polegar - x_indicador, y_polegar - y_indicador)

                #Se as pontas dos dedos estiverem proximas (menos de 30 pixels), é um clique 

                if distancia < 30:
                    cv2.circle(frame, (x_indicador, y_indicador), 10, (0 , 0, 255), cv2.FILLED) # Fica vermelho 
                    pyautogui.click()
                    pyautogui.sleep(0.2) #pausa rapida pra nao clicar milhares de vezes


            #=====================
            # Segunda Mão = Scrool
            # ====================

            elif lado == "Left":
                indicador_levantado = (
                    mao_landmarks.landmark[8].y < mao_landmarks.landmark[6].y
                )

                medio_levantado = (
                    mao_landmarks.landmark[12].y < mao_landmarks.landmark[10].y
                )

                  

                if indicador_levantado and not medio_levantado:
                    
                    pyautogui.scroll(80)
                    pyautogui.sleep(0.1)
                    

                    cv2.putText(
                        frame,
                        "Scroll up",
                        (50,50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        2
                    )
                elif medio_levantado and not indicador_levantado:
                    
                    pyautogui.scroll(-80)
                    pyautogui.sleep(0.1)

                    cv2.putText(
                        frame,
                        "SCROOL DOWN",
                        (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0,0,255),
                        2
                    )
    cv2.imshow("mouse Virtual IA ", frame)        

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
