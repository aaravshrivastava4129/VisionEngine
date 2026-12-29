import cv2
import numpy as np
import time

from vecd import VECD


class VideoInput:

    def __init__(self):
        self.vecd = VECD()

        self.width = 1280
        self.height = 720

        self.threshold_ratio = 0.001
        self.min_distance = 20
        self.max_corners = 2000

    def process_frame(self, frame):

        frame = cv2.resize(frame, (self.width, self.height))
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        gx, gy = self.vecd.calculate_gradient(gray)

        sxx, syy, sxy = self.vecd.calculate_gradient_products(gx, gy)

        response = self.vecd.calculate_harris_response(sxx, syy, sxy)

        corner_mask = self.vecd.threshold_response(response, self.threshold_ratio)

        final_mask = self.vecd.spatial_suppression(response, corner_mask, self.min_distance, self.max_corners)

        points = np.argwhere(final_mask) + 2

        for y, x in points:
            cv2.circle(frame, (int(x), int(y)), 3, (0, 255, 0), -1)

        return frame, len(points)

    def display_video(self, video_path):

        capture = cv2.VideoCapture(video_path)

        if not capture.isOpened():
            print("Error: Could not open video.")
            return

        total_frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
        processed_frames = 0

        try:
            while True:

                start_time = time.perf_counter()

                success, frame = capture.read()

                if not success:
                    break

                frame, corners = self.process_frame(frame)

                processed_frames += 1

                fps = 1 / max(time.perf_counter() - start_time, 1e-9)

                cv2.putText(frame, f"Total Frames: {total_frames}", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.putText(frame, f"Processed Frames: {processed_frames}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.putText(frame, f"FPS: {fps:.2f}", (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.putText(frame, f"Corners Detected: {corners}", (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.imshow("VisionLab - VECD", frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

        finally:
            capture.release()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    video = VideoInput()
    video.display_video("video.mp4")
