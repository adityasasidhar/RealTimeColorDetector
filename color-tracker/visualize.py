# visualize.py
import cv2

def draw_contours_and_boxes(frame, contours, color=(0,255,0)):
    boxes = []
    for c in contours:
        x,y,w,h = cv2.boundingRect(c)
        boxes.append((x,y,w,h))
        cv2.rectangle(frame, (x,y), (x+w, y+h), color, 2)
    return frame, boxes

def draw_tracks(frame, tracked_objects):
    # tracked_objects: {id: centroid}
    for oid, c in tracked_objects.items():
        x, y = int(c[0]), int(c[1])
        cv2.circle(frame, (x,y), 4, (255,0,0), -1)
        cv2.putText(frame, f"ID:{oid}", (x+6, y-6), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,0,0), 1)
    return frame
