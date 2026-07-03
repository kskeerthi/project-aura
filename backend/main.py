from ingestion.video_ingestion import VideoIngestion

video = VideoIngestion("assets/videos/sample.mp4")
metadata = video.get_metadata()

print("\n🎬 Project AURA\n")

for key, value in metadata.items():
    print(f"{key}: {value}")
video.extract_frames()

print("✅ First frames extracted")