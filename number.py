def print_series():
    a, b = 0, 1
    print("Term 1:", a)
    
    for term_num in range(2, 31):
        print(f"Term {term_num}: {b}")
        a, b = b, a + b

print_series()