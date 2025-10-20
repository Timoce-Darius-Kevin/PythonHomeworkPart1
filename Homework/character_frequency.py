"""
Exercise 3:
Get character frequency in a sentence
sentence = "This is a common interview question"
"""

def character_frequency(sentence: str) -> dict:
    '''
    Calculates the frequency of each character in the input sentence.
    params:
        sentence (str): The input sentence.
    returns:
        dict: A dictionary with characters as keys and their frequencies as values.
    '''
    frequency = {}
    for char in sentence:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    return frequency