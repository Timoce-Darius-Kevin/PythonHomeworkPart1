from ..Homework.order_letters import find_word

def order_letters_controller() -> None:
    test_cases = [
        ["P>E","E>R","R>U"],
        ["I>N","A>I","P>A","S>P"],
        ["U>N", "G>A", "R>Y", "H>U", "N>G", "A>R"],
        ["I>F", "W>I", "S>W", "F>T"],
        ["R>T", "A>L", "P>O", "O>R", "G>A", "T>U", "U>G"],
        ["W>I", "R>L", "T>Z", "Z>E", "S>W", "E>R", "L>A", "A>N", "N>D", "I>T"]
    ]
    
    print("Testing findWord function with precedence rules:")
    print("=" * 50)
    
    for case in test_cases:
        result = find_word(case)
        print(f'findWord({case}) = "{result}"')
    
    print("=" * 50)