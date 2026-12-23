from brain import make_story
from voice.voice import make_voice
from gpu.gpu import make_video
from edit.edit import edit_video
from caption.caption import make_caption
from thumbnail.thumbnail import make_thumbnail
import json

with open("config.json") as f:
    config = json.load(f)

print("Brain: story bana raha hu...")
story = make_story("Sapna")
print("Story:", story)

print("Voice: awaaz bana raha hu...")
make_voice(story)

print("GPU: video bana raha hu...")
make_video()

print("Edit: video edit kar raha hu...")
edit_video()

print("Caption: caption bana raha hu...")
make_caption()

print("Thumbnail: thumbnail bana raha hu...")
make_thumbnail()

print("Sab ho gaya!")
