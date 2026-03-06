from pytubefix import YouTube
from sys import argv

link = argv[1]
output_path = argv[2]

yt = YouTube(link)

print("Title:", yt.title)
print("Views:", yt.views)
print("Duration:", yt.length, "seconds")

yd = yt.streams.get_highest_resolution()
yd.download(output_path)

print("Download completed!")