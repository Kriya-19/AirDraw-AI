# import streamlit as st
# import cv2
# import numpy as np
# from drawing import AirDraw
# from hand_tracking import HandTracker

# st.set_page_config(layout="wide")
# st.title("🖐️ AirDraw - Draw in the Air!")

# airdraw = AirDraw()
# tracker = HandTracker()

# run = st.checkbox("Start Drawing")
# clear_btn = st.button("Clear Canvas")

# col1, col2 = st.columns(2)
# video_feed = col1.empty()
# drawing_board = col2.empty()

# cap = cv2.VideoCapture(1)

# brush_color = st.sidebar.color_picker("Brush Color", "#FF0000")
# brush_size = st.sidebar.slider("Brush Size", 1, 20, 4)

# rgb_color = tuple(int(brush_color.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
# brush_bgr = (rgb_color[2], rgb_color[1], rgb_color[0])

# airdraw.brush_color = tuple(int(brush_color.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
# airdraw.brush_size = brush_size
# # last_drawing = False
# is_drawing = False

# while run:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame = cv2.flip(frame, 1)
#     landmarks = tracker.find_hand_landmarks(frame)

#     # drawing = False

#     # if landmarks:
#     #     if not tracker.is_fist(landmarks):
#     #         _, x, y = landmarks[8]  # Index fingertip
#     #         airdraw.draw((x, y), drawing=True)
#     #         drawing = True

#     #     else:
#     #         # if last_drawing:
#     #         #     airdraw.fit_shape()
#     #         airdraw.draw((0, 0), drawing=False)
#     #         # last_drawing = False
#     #         # stop drawing if fist
  
    
#     if landmarks:
#         # Toggle drawing mode with pinch gesture without clearing the canvas
#         if tracker.is_pinch(landmarks):
#             is_drawing = not is_drawing
#             # (No clearing of airdraw.points here so the canvas content stays.)
            
#         # If not a fist and we're in drawing mode, draw using the index finger tip
#         elif not tracker.is_fist(landmarks) and is_drawing:
#             _, x, y = landmarks[8]
#             airdraw.draw((x, y), drawing=True)
#         else:
#             # When not drawing, call draw with drawing=False to finalize the stroke
#             airdraw.draw((0, 0), drawing=False)
#     else:
#         airdraw.draw((0, 0), drawing=False)

#     if clear_btn:
#         airdraw.clear()

#     canvas = airdraw.get_canvas()
#     if canvas.shape[:2] != frame.shape[:2]:
#         canvas_resized = cv2.resize(canvas, (frame.shape[1], frame.shape[0]))
#     else:
#         canvas_resized = canvas.copy()

#     guide_overlay = cv2.addWeighted(frame, 0.8, canvas_resized, 0.2, 0)
#     video_feed.image(guide_overlay[:, :, ::-1], channels="RGB")
#     drawing_board.image(canvas, channels="RGB")

# cap.release()














import streamlit as st
import cv2
import numpy as np
from drawing import AirDraw
from hand_tracking import HandTracker

st.set_page_config(layout="wide")
st.title("🖐️ AirDraw - Draw in the Air!")

airdraw = AirDraw()
tracker = HandTracker()

run = st.checkbox("Start Drawing")
clear_btn = st.button("Clear Canvas")

col1, col2 = st.columns(2)
video_feed = col1.empty()
drawing_board = col2.empty()

cap = cv2.VideoCapture(1)  # Use 1 for external webcam

# Sidebar: Brush settings
brush_color = st.sidebar.color_picker("Brush Color", "#FF0000")
brush_size = st.sidebar.slider("Brush Size", 1, 20, 4)

# Convert HEX to BGR
rgb_color = tuple(int(brush_color.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
brush_bgr = (rgb_color[2], rgb_color[1], rgb_color[0])
airdraw.brush_color = brush_bgr
airdraw.brush_size = brush_size

# Gesture State
drawing_enabled = True
mode = 'draw'  # or 'erase'
ok_cooldown = 0

# Show current mode
st.sidebar.markdown(f"### ✏️ Mode: {'🖌️ Drawing' if mode == 'draw' else '🧽 Erasing'}")

while run:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    landmarks = tracker.find_hand_landmarks(frame)

    if landmarks:
        # 👌 Toggle between draw and erase mode
        if tracker.is_ok_sign(landmarks):
            if ok_cooldown == 0:
                mode = 'erase' if mode == 'draw' else 'draw'
                ok_cooldown = 30
        else:
            if ok_cooldown > 0:
                ok_cooldown -= 1

        if tracker.is_fist(landmarks):
            airdraw.draw((0, 0), drawing=False)
        else:
            if len(landmarks) > 8 and landmarks[8] is not None:
                _, x, y = landmarks[8]
                is_erasing = (mode == 'erase')
                airdraw.draw((x, y), drawing=True, erasing=is_erasing)
            else:
                airdraw.draw((0, 0), drawing=False)
    else:
        airdraw.draw((0, 0), drawing=False)

    if clear_btn:
        airdraw.clear()

    canvas = airdraw.get_canvas()
    if canvas.shape[:2] != frame.shape[:2]:
        canvas_resized = cv2.resize(canvas, (frame.shape[1], frame.shape[0]))
    else:
        canvas_resized = canvas.copy()

    overlay = cv2.addWeighted(frame, 0.8, canvas_resized, 0.2, 0)
    video_feed.image(overlay[:, :, ::-1], channels="RGB")
    drawing_board.image(canvas, channels="BGR")

cap.release()










# import streamlit as st
# import cv2
# import numpy as np
# import streamlit.components.v1 as components
# from drawing import AirDraw
# from hand_tracking import HandTracker

# st.set_page_config(layout="wide")
# st.title("🖐️ AirDraw - Draw in the Air!")

# airdraw = AirDraw()
# tracker = HandTracker()

# # Inject JavaScript to listen for keypresses
# components.html("""
#     <script>
#     const streamlitDoc = window.parent.document;
#     streamlitDoc.addEventListener("keydown", function(e) {
#         const key = e.key.toLowerCase();
#         if (e.ctrlKey && key === 'z') {
#             window.parent.postMessage({ type: 'UNDO' }, '*');
#         }
#         if (e.ctrlKey && key === 'y') {
#             window.parent.postMessage({ type: 'REDO' }, '*');
#         }
#     });
#     </script>
# """, height=0)

# # Listen for those postMessages
# undo_flag = False
# redo_flag = False

# # This JS->Python bridge uses hidden Streamlit components
# msg = st.experimental_get_query_params()
# if "_streamlit_messages" in msg:
#     if "UNDO" in msg["_streamlit_messages"]:
#         undo_flag = True
#     if "REDO" in msg["_streamlit_messages"]:
#         redo_flag = True

# # Control Panel
# run = st.checkbox("Start Drawing")
# col_btn1, col_btn2, col_btn3 = st.columns(3)
# with col_btn1:
#     clear_btn = st.button("🗑️ Clear Canvas")
# with col_btn2:
#     undo_btn = st.button("↩️ Undo")
# with col_btn3:
#     redo_btn = st.button("↪️ Redo")

# # Live feed + canvas
# col1, col2 = st.columns(2)
# video_feed = col1.empty()
# drawing_board = col2.empty()

# cap = cv2.VideoCapture(1)  # Change if needed

# # Sidebar: Brush
# brush_color = st.sidebar.color_picker("Brush Color", "#FF0000")
# brush_size = st.sidebar.slider("Brush Size", 1, 20, 4)

# rgb_color = tuple(int(brush_color.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
# brush_bgr = (rgb_color[2], rgb_color[1], rgb_color[0])
# airdraw.brush_color = brush_bgr
# airdraw.brush_size = brush_size

# # Gesture and Mode State
# drawing_enabled = True
# mode = 'draw'  # or 'erase'
# ok_cooldown = 0

# st.sidebar.markdown(f"### ✏️ Mode: {'🖌️ Drawing' if mode == 'draw' else '🧽 Erasing'}")

# while run:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame = cv2.flip(frame, 1)
#     landmarks = tracker.find_hand_landmarks(frame)

#     if landmarks:
#         # 👌 OK toggles draw/erase
#         if tracker.is_ok_sign(landmarks):
#             if ok_cooldown == 0:
#                 mode = 'erase' if mode == 'draw' else 'draw'
#                 ok_cooldown = 30
#         else:
#             if ok_cooldown > 0:
#                 ok_cooldown -= 1

#         if tracker.is_fist(landmarks):
#             airdraw.draw((0, 0), drawing=False)
#         else:
#             if len(landmarks) > 8 and landmarks[8] is not None:
#                 _, x, y = landmarks[8]
#                 is_erasing = (mode == 'erase')
#                 airdraw.draw((x, y), drawing=True, erasing=is_erasing)
#             else:
#                 airdraw.draw((0, 0), drawing=False)
#     else:
#         airdraw.draw((0, 0), drawing=False)

#     # Actions
#     if clear_btn:
#         airdraw.clear()
#     if undo_btn or undo_flag:
#         airdraw.undo()
#     if redo_btn or redo_flag:
#         airdraw.redo()

#     canvas = airdraw.get_canvas()
#     if canvas.shape[:2] != frame.shape[:2]:
#         canvas_resized = cv2.resize(canvas, (frame.shape[1], frame.shape[0]))
#     else:
#         canvas_resized = canvas.copy()

#     overlay = cv2.addWeighted(frame, 0.8, canvas_resized, 0.2, 0)
#     video_feed.image(overlay[:, :, ::-1], channels="RGB")
#     drawing_board.image(canvas, channels="BGR")

# cap.release()














