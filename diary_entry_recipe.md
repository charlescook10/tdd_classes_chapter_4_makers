# Diary Entry Class Design Recipe

## 1. Describe the Problem

>As a user
>So that I can store an entry and read it back at a good pace
>I want to see a well formated diary entry that can store an entry, format it, count the words of the entry, estimate how long it takes to read the content and give me chunks to read given my reading speed and time I have


## 2. Design the Class Signature

_Include the name of the function, its parameters, return value, and side effects._

```python

class DiaryEntry:
    def __init__(self, title, contents):
        # Parameters:
        #   title: string
        #   contents: string
        pass

    def format(self):
        # Returns:
        #   A formatted diary entry, for example:
        #   "My Title: These are the contents"
        pass

    def count_words(self):
        # Returns:
        #   int: the number of words in the diary entry
        pass

    def reading_time(self, wpm):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read 
        #        per minute
        # Returns:
        #   int: an estimate of the reading time in minutes for the contents at
        #        the given wpm.
        pass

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
        pass

 # Test-driving means _not_ writing any code here yet.
```

## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python
# EXAMPLE

"""
When an empty string is passed in as the title
It raises an exception
"""
with pytest.raises(Exception) as e:
    diary_entry = DiaryEntry("", "This is the Contents")
e_message = str(e.value)

assert e_message == "title cannot be empty string"

"""
When an empty string is passed in as the contents
It raises an exception
"""
with pytest.raises(Exception) as e:
    diary_entry = DiaryEntry("This is the Title", "")
e_message = str(e.value)

assert e_message == "contents cannot be empty string"

"""
When a non string is passed in as the title
It raises an exception
"""
with pytest.raises(Exception) as e:
    diary_entry = DiaryEntry(None, "This is the Contents")
e_message = str(e.value)

assert e_message == "title must be type str"

"""
When a non string is passed in as the contents
It raises an exception
"""
with pytest.raises(Exception) as e:
    diary_entry = DiaryEntry("This is the Title", None)
e_message = str(e.value)

assert e_message == "contents must be type str"

"""
When format is called
It returns a formatted string of the object title and contents attributes. Each word in the title should be capatilised.
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

assert diary_entry.format() == "This Is The Title: This is the Contents"

"""
When count_words method is called.
It returns the number of words in the entry.
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

assert diary_entry.count_words() == 4

"""
When calling the reading_time method, given a wpm arguement of type integer 
It returns an estimate of the reading time in minutes for the contents given the wpm as a int
Rounding up to the nearest int
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

assert diary_entry.reading_time(200) == 1

"""
When calling the reading_time method, given a type other than an integer
It throws an exception
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

with pytest.raises(Exception) as e:
    diary_entry.reading_time(None)
e_message = str(e.value)

assert e_message == "reading_time must have type int passed as the argument"

"""
When calling the reading_time method, given a int <= 0
It throws an exception
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

with pytest.raises(Exception) as e:
    diary_entry.reading_time(0)
e_message = str(e.value)

assert e_message == "wpm must be greater than 0"

"""
When calling the reading_chunk method with the wpm: int, minutes: int
It returns a chunk: string that represents the amount of text the user could read given the arguements provided.
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

assert diary_entry.reading_chunk(200, 1) == "This is the Contents"

"""
When calling the reading_chunk method a second time with the wpm: int, minutes: int
It returns the next chunk: string that represents the amount of text the user could read given the arguements provided.
"""
diary_entry = DiaryEntry("This is the Title", "This is the Content, and this is also content")

diary_entry.reading_chunk(8, 1)

assert diary_entry.reading_chunk(8, 1) == "and this is also content"

"""
When calling the reading_chunk method after the end of the chunk has been reached with the wpm: int, minutes: int
It returns the chunk starting from the beginning: string that represents the amount of text the user could read given the arguements provided.
"""
diary_entry = DiaryEntry("This is the Title", "This is the Content, and this is also content")

diary_entry.reading_chunk(8, 1)

assert diary_entry.reading_chunk(8, 1) == "and this is also content"

"""
When calling the reading_chunk method, given a type other than an integer for wpm
It throws an exception
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

with pytest.raises(Exception) as e:
    diary_entry.reading_chunk(None, 1)
e_message = str(e.value)

assert e_message == "wpm must be type int"

"""
When calling the reading_chunk method, given a type other than an integer for minutes
It throws an exception
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

with pytest.raises(Exception) as e:
    diary_entry.reading_chunk(200, None)
e_message = str(e.value)

assert e_message == "minutes must be type int"

"""
When calling the reading_time method, given a int <= 0 for wpm
It throws an exception
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

with pytest.raises(Exception) as e:
    diary_entry.reading_chunk(0, 1)
e_message = str(e.value)

assert e_message == "wpm must be greater than 0"

"""
When calling the reading_time method, given a int <= 0 for minutes
It throws an exception
"""
diary_entry = DiaryEntry("This is the Title", "This is the Contents")

with pytest.raises(Exception) as e:
    diary_entry.reading_chunk(200, 0)
e_message = str(e.value)

assert e_message == "minutes must be greater than 0"
```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

from lib.diary_entry import DiaryEntry

"""
When initialised with the title and contents
title is reflected in the title attribute
"""
def test_title_is_set():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    assert diary_entry._title == "This is the Title"

```

Ensure all test function names are unique, otherwise pytest will ignore them!