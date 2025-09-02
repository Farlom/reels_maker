import moviepy.Clip
from moviepy import *
from moviepy.video.io.VideoFileClip import VideoFileClip
from typing import Tuple
class Video:
    def __init__(self, path: str):
        try:
            self.video = VideoFileClip(path)
            self.resolution = self.video.size
            self.width, self.height = self.resolution
            self.duration = self.video.duration
        except:
            print('Error with opening file')
        finally:
            print('Success')

    # timestamp -
    def __length_check(self, timestamp: float) -> bool:
        if timestamp > self.duration:
            return False

        return True

    def crop_by_timestamps(self, timestamps: Tuple[float, float]) -> moviepy.Clip.Clip or bool: # TODO typedef
        start, end = timestamps

        if not self.__length_check(start):
            return False # todo exception?

        if not self.__length_check(end):
            return False # todo exception?

        clip = self.video.subclipped(start, end)

        return clip

    def seconds_to_minutes(self, seconds: float) -> str:
        pass

    def minutes_to_seconds(self, minutes: str) -> float:
        pass
