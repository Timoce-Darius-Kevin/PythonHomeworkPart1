"""
Example 2:
A precedence rule is given as "P>E", which means that letter "P" is followed directly by the letter "E".
Write a function, given an array of precedence rules, that finds the word represented by the given rules.

Note: Each represented word contains a set of unique characters, i.e. the word does not contain duplicate letters.

Examples:
findWord(["P>E","E>R","R>U"]) // PERU
findWord(["I>N","A>I","P>A","S>P"]) // SPAIN


findWord(["U>N", "G>A", "R>Y", "H>U", "N>G", "A>R"]) // HUNGARY
findWord(["I>F", "W>I", "S>W", "F>T"]) // SWIFT
findWord(["R>T", "A>L", "P>O", "O>R", "G>A", "T>U", "U>G"]) // PORTUGAL
findWord(["W>I", "R>L", "T>Z", "Z>E", "S>W", "E>R", "L>A", "A>N", "N>D", "I>T"]) // SWITZERLAND
"""

def build_graph(rules: list) -> tuple[dict, dict]:
    '''
    Builds a directed graph and computes in-degrees for topological sorting.
    params:
        rules (list): List of precedence rules in "A>B" format.
    returns:
        tuple: A tuple containing the graph (dict) and in-degree (dict).
    '''
    graph = {}
    in_degree = {}
    
    for rule in rules:
        outer_node, inner_node = rule.split('>')
        if outer_node not in graph:
            graph[outer_node] = []
        if inner_node not in graph:
            graph[inner_node] = []
        graph[outer_node].append(inner_node)
        in_degree[inner_node] = in_degree.get(inner_node, 0) + 1
        in_degree.setdefault(outer_node, 0)
    return graph, in_degree

def topological_sort(graph, in_degree):
    '''
    Performs topological sorting on the directed graph.
    params:
        graph (dict): The directed graph.
        in_degree (dict): The in-degree of each node.
        returns:
        str: The sorted order of characters as a string.
    '''
    queue = [node for node in in_degree if in_degree[node] == 0]
    sorted_order = []
    while queue:
        current = queue.pop(0)
        sorted_order.append(current)
        for neighbor in graph[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return ''.join(sorted_order)

def find_word(rules: list) -> str:
    '''
    finds the word represented by the given precedence rules.
    params:
        rules (list): List of precedence rules in "A>B" format.
    returns:
        str: The word formed by the precedence rules.
    '''
    graph, in_degree = build_graph(rules)
    sorted_word = topological_sort(graph, in_degree)
    return sorted_word