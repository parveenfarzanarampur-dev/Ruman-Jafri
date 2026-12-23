import json
from brain.brain import make_story
from gpu.gpu import get_gpu, auto_off
from voice.voice import make_voice
from edit.edit import edit_video
from caption.caption import make_caption
from thumbnail.thumbnail import make_thumbnail

with open("config.json") as f:
    config = json.load(f)

print("Spice-Archive Started -", config["project"])
print("GPU:", get_gpu())

story = make_story("Sapna")
print("Story:", story)

voice = make_voice(story)
print("Voice:", voice)

video = edit_video()
print("Video:", video)

print("Caption:", make_caption())
print("Thumbnail:", make_thumbnail())

auto_off()
print("Sab ho gaya!")
