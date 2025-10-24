import mediapipe as mp
import cv2


class HandTracker:
    def __init__(self,max_hands=1):
        self.hands = mp.solutions.hands.Hands(
            max_num_hands = max_hands,
            min_detection_confidence = 0.7,
            min_tracking_confidence = 0.5
        )
        
        self.mp_draw = mp.solutions.drawing_utils
        
        
    def find_hand_landmarks(self, frame):
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.hands.process(rgb)
            landmarks = []
            
            if results.multi_hand_landmarks:
                for hand in results.multi_hand_landmarks:
                    for id, lm in enumerate(hand.landmark):
                        h, w, _ = frame.shape
                        cx, cy = int(lm.x * w), int(lm.y * h)
                        landmarks.append((id, cx, cy))
            
            return landmarks
        
    def is_fist(self, landmarks):
        # Fist = index tip close to index base
        def distance(p1, p2):
            return ((p1[1] - p2[1]) ** 2 + (p1[2] - p2[2]) ** 2) ** 0.5

        if len(landmarks) < 9:
            return False  # not enough points
        index_tip = landmarks[8]
        index_base = landmarks[5]
        dist = distance(index_tip, index_base)
        return dist < 20  # You can tune this value
    
    
    def is_pinch(self, landmarks):
        if len(landmarks) < 9:
            return False
        index_tip = landmarks[8]
        thumb_tip = landmarks[4]
        dist = ((index_tip[1] - thumb_tip[1])**2 + (index_tip[2] - thumb_tip[2])**2) ** 0.5
        return dist < 30  # Tune threshold

    # def is_open_palm(self, landmarks):
    #     # All fingertips (8, 12, 16, 20) far from palm (0)
    #     if len(landmarks) < 21:
    #         return False
    #     palm = landmarks[0]
    #     extended = 0
    #     for tip_id in [8, 12, 16, 20]:
    #         tip = landmarks[tip_id]
    #         dist = ((tip[1] - palm[1])**2 + (tip[2] - palm[2])**2) ** 0.5
    #         if dist > 80:
    #             extended += 1
    #     return extended >= 3
    
    
    def is_two_finger_tap(self, landmarks):
        if len(landmarks) < 13:
            return False

        index_tip = landmarks[8]
        middle_tip = landmarks[12]
        palm = landmarks[0]

        # Distance between index and middle fingertips
        finger_dist = ((index_tip[1] - middle_tip[1])**2 + (index_tip[2] - middle_tip[2])**2)**0.5
        # Distance from fingers to palm (so they're visible)
        index_to_palm = ((index_tip[1] - palm[1])**2 + (index_tip[2] - palm[2])**2)**0.5
        middle_to_palm = ((middle_tip[1] - palm[1])**2 + (middle_tip[2] - palm[2])**2)**0.5

        return finger_dist < 30 and index_to_palm > 80 and middle_to_palm > 80
    
    
    def is_ok_sign(self, landmarks):
        if len(landmarks) < 21:
            return False

        index_tip = landmarks[8]
        thumb_tip = landmarks[4]
        middle_tip = landmarks[12]
        palm = landmarks[0]

        # Distance between index and thumb
        dist_thumb_index = ((index_tip[1] - thumb_tip[1]) ** 2 + (index_tip[2] - thumb_tip[2]) ** 2) ** 0.5

        # Distances from middle finger to palm (to ensure hand is open)
        dist_middle_palm = ((middle_tip[1] - palm[1]) ** 2 + (middle_tip[2] - palm[2]) ** 2) ** 0.5

        return dist_thumb_index < 30 and dist_middle_palm > 80

