import math

class DiaryEntry:
    def __init__(self, title, contents):
        # Parameters:
        #   title: string
        #   contents: string
        if isinstance(title, str):
            if title == "":
                raise Exception("title cannot be empty string")
            self._title = title
        else:
            raise Exception("title must be type str")
        if isinstance(contents, str):
            if contents == "":
                raise Exception("contents cannot be empty string")
            self._contents = contents
        else:
            raise Exception("contents must be type str")
        self._chunk_list = self.format().split()

    def format(self):
        # Returns:
        #   A formatted diary entry, for example:
        #   "My Title: These are the contents"
        formated_title = self._title.title().strip()
        return_string = f"{formated_title}: {self._contents}"
        return return_string

    def count_words(self):
        # Returns:
        #   int: the number of words in the diary entry
        word_count = len(self._title.split() + self._contents.split())
        return word_count

    def reading_time(self, wpm):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read 
        #        per minute
        # Returns:
        #   int: an estimate of the reading time in minutes for the contents at
        #        the given wpm.
        if isinstance(wpm, int):
            if wpm <= 0:
                raise Exception("wpm must be greater than 0")
            return math.ceil(self.count_words()/wpm)
        else:
            raise Exception("wpm must be type int")

    def reading_chunk(self, wpm, minutes):
        # Parameters
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        #   minutes: an integer representing the number of minutes the user has
        #            to read
        # Returns:
        #   string: a chunk of the contents that the user could read in the
        #           given number of minutes
        #
        # If called again, `reading_chunk` should return the next chunk,
        # skipping what has already been read, until the contents is fully read.
        # The next call after that should restart from the beginning.
        if isinstance(wpm, int) and isinstance(minutes, int):
            if wpm <= 0 or minutes <= 0:
                raise Exception("wpm and minutes must but greater than 0")
            words = wpm*minutes
            if len(self._chunk_list) == 0:
                self._chunk_list = self.format().split()
            chunk = " ".join(self._chunk_list[:words])
            self._chunk_list = self._chunk_list[words:]
            return chunk
        else:
            raise Exception("wpm and minutes must be type int")
