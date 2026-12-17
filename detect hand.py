import cv2
import mediapipe as mp
import pyautogui
x1 = y1 = x2 = y2 = 0
webcam = cv2.VideoCapture(0)
bin_hand = mp.solutions.hands.Hands()
drawing_untils = mp.solutions.drawing_utils
while True:
    _, image = webcam.read()
    image = cv2.flip(image,1)
    frame_height,frame_width, _ = image.shape
    rgd_image = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
    output = bin_hand.process(rgd_image)
    hands = output.multi_hand_landmarks
    if hands:
        for hand in hands:
            drawing_untils.draw_landmarks(image,hand)
            lanmarks = hand.landmark
            for id,lanmarks in enumerate(lanmarks):
                x = int(lanmarks.x * frame_width)
                y = int(lanmarks.y * frame_height)
                if id == 8:
                    cv2.circle(img=image,center=(x,y),radius=8,color=(0,255,255),thickness=3)
                    x1 = x
                    y1 = y
                if id == 4:
                    cv2.circle(img=image,center=(x,y),radius=8,color=(0,0,255),thickness=3)
                    x2 = x
                    y2 = y
        dist = (( x2 - x1 ) ** 2 + ( y2 - y1 ) ** 2)**(0.5) // 4
        cv2.line(image,(x1,y1),(x2,y2),(0,255,0),5)
        if dist >50:
            pyautogui.press("volumeup")
        else:
            pyautogui.press('volumedown')

    cv2.imshow("Bin's system", image)
    key = cv2.waitKey(10)
    if key == 27:
        break
webcam.release()
cv2.destroyAllWindows()

