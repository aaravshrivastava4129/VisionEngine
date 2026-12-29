import cv2
import time

from veed import VEED


class VideoInput:

    def __init__(self):
        self.veed = VEED()

        self.width = 1280
        self.height = 720

    def process_frame(self, frame):

        frame = cv2.resize(frame, (self.width, self.height))
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        gx, gy = self.veed.calculate_gradient(gray)

        ix2, iy2, ixy = self.veed.calculate_gradient_products(gx, gy)

        response = self.veed.calculate_harris_response(ix2, iy2, ixy)

        edge_mask = self.veed.threshold_edges(response)

        start = time.perf_counter()

        filtered_mask = self.veed.dfs(edge_mask, min_edge_size=50)

        end = time.perf_counter()

        print("DFS: ", end - start)

        coordinates = self.veed.extract_coordinates(filtered_mask)


        frame[coordinates[:, 1], coordinates[:, 0]] = (0, 255, 0)

        return frame, len(coordinates)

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

                frame, edge_count = self.process_frame(frame)

                processed_frames += 1

                fps = 1 / max(time.perf_counter() - start_time, 1e-9)

                cv2.putText(frame, f"Total Frames: {total_frames}", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.putText(frame, f"Processed Frames: {processed_frames}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.putText(frame, f"FPS: {fps:.2f}", (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.putText(frame, f"Edge Pixels: {edge_count}", (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.imshow("VisionEngine - VEED", frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

        finally:
            capture.release()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    video = VideoInput()
    video.display_video("video.mp4")