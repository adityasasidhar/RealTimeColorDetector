# tracker.py
import numpy as np

class CentroidTracker:
    def __init__(self, max_distance=50):
        self.next_id = 0
        self.objects = {}  # id -> centroid
        self.max_distance = max_distance

    def update(self, centroids):
        # if no objects tracked, register all centroids
        if len(self.objects) == 0:
            for c in centroids:
                self.objects[self.next_id] = c
                self.next_id += 1
            return self.objects

        # match existing objects to new centroids by nearest distance (greedy)
        assigned = {}
        new_objects = {}
        used = set()
        for oid, prev_c in self.objects.items():
            # find nearest centroid
            dists = [np.linalg.norm(prev_c - c) for c in centroids]
            if len(dists) == 0:
                continue
            min_i = int(np.argmin(dists))
            if dists[min_i] <= self.max_distance and min_i not in used:
                new_objects[oid] = centroids[min_i]
                used.add(min_i)
            # else: lost object (we simply drop it)

        # register unassigned centroids as new objects
        for i, c in enumerate(centroids):
            if i not in used:
                new_objects[self.next_id] = c
                self.next_id += 1

        self.objects = new_objects
        return self.objects
