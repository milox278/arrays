def word_count(t):
    return len(t.split())

def longest_to_shortest(t):
    return sorted(t.split(), key=len, reverse=True)

def alphabetically(t):
    return sorted(t.split())