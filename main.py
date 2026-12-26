from moviepy.editor import VideoFileClip, AudioFileClip

# ୧. ଭିଡିଓ ଏବଂ ଅଡିଓ ଫାଇଲ୍ ଲୋଡ୍ କରନ୍ତୁ
video = VideoFileClip("input_video.mp4")
audio = AudioFileClip("background_music.mp3")

# ୨. ଭିଡିଓକୁ ୧ ମିନିଟ୍ (୬୦ ସେକେଣ୍ଡ) ପର୍ଯ୍ୟନ୍ତ କାଟନ୍ତୁ
# (ଯଦି ମୂଳ ଭିଡିଓ ୬୦ ସେକେଣ୍ଡରୁ କମ୍ ଅଛି, ତେବେ duration ବ୍ୟବହାର କରନ୍ତୁ)
end_time = min(60, video.duration)
trimmed_video = video.subclip(0, end_time)

# ୩. ଅଡିଓର ଲମ୍ବାଇ ଭିଡିଓ ସହିତ ସମାନ କରନ୍ତୁ ଏବଂ ଯୋଡ଼ନ୍ତୁ
audio = audio.subclip(0, trimmed_video.duration)
video_with_audio = trimmed_video.set_audio(audio)

# ୪. ଫାଇନାଲ୍ ୧ ମିନିଟ୍ ଭିଡିଓ ସେଭ୍ କରନ୍ତୁ
video_with_audio.write_videofile("output_1min_video.mp4", fps=24, codec="libx264")

print("୧ ମିନିଟ୍ ଭିଡିଓ ପ୍ରସ୍ତୁତ ହୋଇଗଲା!")
