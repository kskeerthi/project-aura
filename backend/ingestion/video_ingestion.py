import json
import cv2
from pathlib import Path


class VideoIngestion:

    def __init__(self, video_path):
        self.video_path = Path(video_path)

        self.video_name = self.video_path.stem

        self.analysis_path = Path("analysis") / self.video_name
        

        self.analysis_path.mkdir(parents=True, exist_ok=True)
        self.frames_path = self.analysis_path / "frames"
        self.frames_path.mkdir(exist_ok=True)

    def get_metadata(self):

        video = cv2.VideoCapture(str(self.video_path))

        if not video.isOpened():
            raise Exception(f"Cannot open video: {self.video_path}")

        width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = video.get(cv2.CAP_PROP_FPS)
        frame_count = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = frame_count / fps if fps > 0 else 0

        video.release()

        metadata = {
            "width": width,
            "height": height,
            "fps": round(fps, 2),
            "frame_count": frame_count,
            "duration": round(duration, 2),
        }

        with open(self.analysis_path / "metadata.json", "w") as file:
            json.dump(metadata, file, indent=4)

        return metadata
    
    def extract_first_frame(self):

        video = cv2.VideoCapture(str(self.video_path))

        success, frame = video.read()

        if success:
            cv2.imwrite(
                str(self.frames_path / "frame_000001.jpg"),
                frame
            )

        video.release()

    
    def extract_frames(self):

        video = cv2.VideoCapture(str(self.video_path))

        frame_number = 0

        while True:

            success, frame = video.read()

            if not success:
                break

            frame_number += 1

            filename = self.frames_path / f"frame_{frame_number:06d}.jpg"

            cv2.imwrite(str(filename), frame)

        video.release()

        print(f"✅ Extracted {frame_number} frames")