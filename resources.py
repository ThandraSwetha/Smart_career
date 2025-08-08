


video_links = {
    "AI Engineer": "https://www.youtube.com/watch?v=ZbZSe6N_BXs",
    "Engineer": "https://www.youtube.com/watch?v=5qap5aO4i9A",
    "Data Scientist": "https://www.youtube.com/watch?v=2OEL4P1Rz04",
    "Teacher": "https://www.youtube.com/watch?v=ZbZSe6N_BXs",
    "Artist": "https://www.youtube.com/watch?v=5qap5aO4i9A",
    "Counselor": "https://www.youtube.com/watch?v=2OEL4P1Rz04"
}



def get_video_link(mood):
    return video_links.get(mood)