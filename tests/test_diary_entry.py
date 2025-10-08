import pytest
from lib.diary_entry import DiaryEntry

"""
When an empty string is passed in as the title
It raises an exception
"""
def test_title_can_not_be_empty():
    with pytest.raises(Exception) as e:
        diary_entry = DiaryEntry("", "This is the Contents")
    e_message = str(e.value)

    assert e_message == "title cannot be empty string"

"""
When an empty string is passed in as the contents
It raises an exception
"""
def test_contents_can_not_be_empty():
    with pytest.raises(Exception) as e:
        diary_entry = DiaryEntry("This is the Title", "")
    e_message = str(e.value)

    assert e_message == "contents cannot be empty string"

"""
When a non string is passed in as the title
It raises an exception
"""
def test_title_must_be_str():
    with pytest.raises(Exception) as e:
        diary_entry = DiaryEntry(None, "This is the Contents")
    e_message = str(e.value)

    assert e_message == "title must be type str"

"""
When a non string is passed in as the contents
It raises an exception
"""
def test_contents_must_be_str():
    with pytest.raises(Exception) as e:
        diary_entry = DiaryEntry("This is the Title", None)
    e_message = str(e.value)

    assert e_message == "contents must be type str"

"""
When format is called
It returns a formatted string of the object title and contents attributes. Each word in the title should be capatilised.
"""
def test_diary_format():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    assert diary_entry.format() == "This Is The Title: This is the Contents"

"""
When count_words method is called.
It returns the number of words in the entry.
"""
def test_diary_counts_contents():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    assert diary_entry.count_words() == 8

"""
When calling the reading_time method, given a wpm arguement of type integer 
It returns an estimate of the reading time in minutes for the contents given the wpm as a int
Rounding up to the nearest int
"""
def test_diary_estimates_reading_time():
    contents = ""
    for i in range(396):
        contents= contents + "word "

    diary_entry = DiaryEntry("This is the Title", contents)

    assert diary_entry.reading_time(200) == 2

"""
When calling the reading_time method, given a type other than an integer
It throws an exception
"""
def test_diary_reading_time_not_int_as_arg():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    with pytest.raises(Exception) as e:
        diary_entry.reading_time(None)
    e_message = str(e.value)

    assert e_message == "wpm must be type int"

"""
When calling the reading_time method, given a int <= 0
It throws an exception
"""
def test_diary_wpm_less_than_one():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    with pytest.raises(Exception) as e:
        diary_entry.reading_time(0)
    e_message = str(e.value)

    assert e_message == "wpm must be greater than 0"

"""
When calling the reading_chunk method with the wpm: int, minutes: int
It returns a chunk: string that represents the amount of text the user could read given the arguements provided.
"""
def test_reading_chunk():
    contents_seven_hundred_ninety_six_words= "Lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus blandit quis suspendisse aliquet nisi sodales consequat magna ante condimentum neque at luctus nibh finibus facilisis dapibus etiam interdum tortor ligula congue sollicitudin erat viverra ac tincidunt nam porta elementum a enim euismod quam justo lectus commodo augue arcu dignissim velit aliquam imperdiet mollis nullam volutpat porttitor ullamcorper rutrum gravida cras eleifend turpis fames primis vulputate ornare sagittis vehicula praesent dui felis venenatis ultrices proin libero feugiat tristique accumsan maecenas potenti ultricies habitant morbi senectus netus suscipit auctor curabitur facilisi cubilia curae hac habitasse platea dictumst lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus blandit quis suspendisse aliquet nisi sodales consequat magna ante condimentum neque at luctus nibh finibus facilisis dapibus etiam interdum tortor ligula congue sollicitudin erat viverra ac tincidunt nam porta elementum a enim euismod quam justo lectus commodo augue arcu dignissim velit aliquam imperdiet mollis nullam volutpat porttitor ullamcorper rutrum gravida cras eleifend turpis fames primis vulputate ornare sagittis vehicula praesent dui felis venenatis ultrices proin libero feugiat tristique accumsan maecenas potenti ultricies habitant morbi senectus netus suscipit auctor curabitur facilisi cubilia curae hac habitasse platea dictumst lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus blandit quis suspendisse aliquet nisi sodales consequat magna ante condimentum neque at luctus nibh finibus facilisis dapibus etiam interdum tortor ligula congue sollicitudin erat viverra ac tincidunt nam porta elementum a enim euismod quam justo lectus commodo augue arcu dignissim velit aliquam imperdiet mollis nullam volutpat porttitor ullamcorper rutrum gravida cras eleifend turpis fames primis vulputate ornare sagittis vehicula praesent dui felis venenatis ultrices proin libero feugiat tristique accumsan maecenas potenti ultricies habitant morbi senectus netus suscipit auctor curabitur facilisi cubilia curae hac habitasse platea dictumst lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus blandit quis suspendisse aliquet nisi sodales consequat magna ante condimentum neque at luctus nibh finibus facilisis dapibus etiam interdum tortor ligula congue sollicitudin erat viverra ac tincidunt nam porta elementum a enim euismod quam justo lectus commodo augue arcu dignissim velit aliquam imperdiet mollis nullam volutpat porttitor ullamcorper rutrum gravida cras eleifend turpis fames primis vulputate ornare sagittis vehicula praesent dui felis venenatis ultrices proin libero feugiat tristique accumsan maecenas potenti ultricies habitant morbi senectus netus suscipit auctor curabitur facilisi cubilia curae hac habitasse platea dictumst lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel."
    diary_entry = DiaryEntry("This is the Title", contents_seven_hundred_ninety_six_words)

    assert diary_entry.reading_chunk(200, 1) == "This Is The Title: Lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus blandit quis suspendisse aliquet nisi sodales consequat magna ante condimentum neque at luctus nibh finibus facilisis dapibus etiam interdum tortor ligula congue sollicitudin erat viverra ac tincidunt nam porta elementum a enim euismod quam justo lectus commodo augue arcu dignissim velit aliquam imperdiet mollis nullam volutpat porttitor ullamcorper rutrum gravida cras eleifend turpis fames primis vulputate ornare sagittis vehicula praesent dui felis venenatis ultrices proin libero feugiat tristique accumsan maecenas potenti ultricies habitant morbi senectus netus suscipit auctor curabitur facilisi cubilia curae hac habitasse platea dictumst lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus"

"""
When calling the reading_chunk method a second time with the wpm: int, minutes: int
It returns the next chunk: string that represents the amount of text the user could read given the arguements provided.
"""
def test_reading_chunk_twice():
        
    diary_entry = DiaryEntry("This is the Title", "This is the Content, and this is also content")

    diary_entry.reading_chunk(8, 1)

    assert diary_entry.reading_chunk(8, 1) == "and this is also content"

"""
When calling the reading_chunk method after the end of the chunk has been reached with the wpm: int, minutes: int
It returns the chunk starting from the beginning: string that represents the amount of text the user could read given the arguements provided.
"""
def test_reading_chunk_when_end_is_reached():
    diary_entry = DiaryEntry("This is the Title", "This is the Content, and this is also content")

    diary_entry.reading_chunk(8, 1)

    diary_entry.reading_chunk(8, 1)

    assert diary_entry.reading_chunk(8, 1) == "This Is The Title: This is the Content,"


"""
When calling the reading_chunk method, given a type other than an integer for wpm
It throws an exception
"""
def test_reading_chunk_wpm_not_int():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    with pytest.raises(Exception) as e:
        diary_entry.reading_chunk(None, 1)
    e_message = str(e.value)

    assert e_message == "wpm and minutes must be type int"

"""
When calling the reading_chunk method, given a type other than an integer for minutes
It throws an exception
"""
def test_reading_chunk_minutes_not_int():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    with pytest.raises(Exception) as e:
        diary_entry.reading_chunk(200, None)
    e_message = str(e.value)

    assert e_message == "wpm and minutes must be type int"

"""
When calling the reading_time method, given a int <= 0 for wpm
It throws an exception
"""
def test_reading_chunk_wpm_less_than_one():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    with pytest.raises(Exception) as e:
        diary_entry.reading_chunk(0, 1)
    e_message = str(e.value)

    assert e_message == "wpm and minutes must but greater than 0"

"""
When calling the reading_time method, given a int <= 0 for minutes
It throws an exception
"""
def test_reading_chunk_minutes_less_than_one():
    diary_entry = DiaryEntry("This is the Title", "This is the Contents")

    with pytest.raises(Exception) as e:
        diary_entry.reading_chunk(200, 0)
    e_message = str(e.value)

    assert e_message == "wpm and minutes must but greater than 0"