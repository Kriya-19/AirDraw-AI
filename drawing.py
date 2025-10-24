# import numpy as np
# import cv2

# class AirDraw:
#     def __init__(self, width=640, height=480):
#         self.canvas = np.ones((height, width, 3), dtype=np.uint8) * 255
#         self.points = []
#         self.brush_color = (0, 0, 255)
#         self.brush_size = 4

#     def draw(self, point, drawing=True):
#         if drawing:
#             self.points.append(point)
#             if len(self.points) >= 2:
#                 # Smooth by drawing a line between last two points
#                 cv2.line(self.canvas, self.points[-2], self.points[-1],
#                          self.brush_color, self.brush_size)
#         else:
#             self.points.clear()

#     def clear(self):
#         self.canvas.fill(255)
#         self.points.clear()

#     def get_canvas(self):
#         return self.canvas

    
    
import numpy as np
import cv2

class AirDraw:
    def __init__(self, width=640, height=480):
        self.canvas = np.ones((height, width, 3), dtype=np.uint8) * 255
        self.points = []
        self.brush_color = (0, 0, 255)
        self.brush_size = 4

    def draw(self, point, drawing=True, erasing=False):
        if drawing and point != (0, 0):
            color = (255, 255, 255) if erasing else self.brush_color
            self.points.append(point)
            if len(self.points) >= 2:
                cv2.line(self.canvas, self.points[-2], self.points[-1], color, self.brush_size)
        else:
            self.points.clear()

    def clear(self):
        self.canvas.fill(255)
        self.points.clear()

    def get_canvas(self):
        return self.canvas














# import numpy as np
# import cv2

# class AirDraw:
#     def __init__(self, width=640, height=480):
#         self.canvas = np.ones((height, width, 3), dtype=np.uint8) * 255
#         self.current_stroke = []
#         self.strokes = []         # List of strokes (each is a list of points)
#         self.redo_stack = []      # For redo functionality
#         self.brush_color = (0, 0, 255)
#         self.brush_size = 4

#     def draw(self, point, drawing=True, erasing=False):
#         if drawing and point != (0, 0):
#             self.current_stroke.append((point, erasing))
#             if len(self.current_stroke) >= 2:
#                 color = (255, 255, 255) if erasing else self.brush_color
#                 cv2.line(self.canvas, self.current_stroke[-2][0], self.current_stroke[-1][0], color, self.brush_size)
#         else:
#             # Stroke ended, save it
#             if self.current_stroke:
#                 self.strokes.append((self.current_stroke.copy(), self.brush_color, self.brush_size))
#                 self.redo_stack.clear()
#                 self.current_stroke.clear()

#     def clear(self):
#         self.canvas.fill(255)
#         self.strokes.clear()
#         self.redo_stack.clear()
#         self.current_stroke.clear()

#     def undo(self):
#         if self.strokes:
#             self.redo_stack.append(self.strokes.pop())
#             self.redraw_all()

#     def redo(self):
#         if self.redo_stack:
#             self.strokes.append(self.redo_stack.pop())
#             self.redraw_all()

#     def redraw_all(self):
#         self.canvas.fill(255)
#         for stroke, color, size in self.strokes:
#             for i in range(1, len(stroke)):
#                 pt1, erase1 = stroke[i - 1]
#                 pt2, erase2 = stroke[i]
#                 c = (255, 255, 255) if erase2 else color
#                 cv2.line(self.canvas, pt1, pt2, c, size)

#     def get_canvas(self):
#         return self.canvas
