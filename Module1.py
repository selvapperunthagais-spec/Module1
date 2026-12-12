# ==============================================================================
# Module 1 - All 5 Python Programs
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. Conditional Statements in Python: Even or Odd Checker
# ------------------------------------------------------------------------------
def q1_even_or_odd():
    print("--- 1. Even or Odd Checker ---")
    a = int(input("Enter an integer: "))
    if a % 2 == 0:
        print("EVEN")
    else:
        print("ODD")


# ------------------------------------------------------------------------------
# 2. Datatypes-Boolean Expression Evaluation
# ------------------------------------------------------------------------------
def q2_boolean_evaluation():
    print("\n--- 2. Boolean Expression Evaluation ---")
    a = 0 == True
    b = False == False
    c = True + True
    d = False + 9
    print("a is", a)
    print("b is", b)
    print("c:", c)
    print("d:", d)


# ------------------------------------------------------------------------------
# 3. Datatypes-Character Literals
# ------------------------------------------------------------------------------
def q3_character_literals():
    print("\n--- 3. Character Literals ---")
    ch1 = 'T'
    ch2 = 'a'
    print(ch1)
    print(ch2)


# ------------------------------------------------------------------------------
# 4. Datatypes-Complex Number
# ------------------------------------------------------------------------------
def q4_complex_number():
    print("\n--- 4. Complex Number ---")
    a = int(input("Enter real part (integer): "))
    b = int(input("Enter imaginary part (integer): "))
    x = complex(a, b)
    print("Complex number:", x)
    print("Real part:", x.real)
    print("Imaginary part:", x.imag)


# ------------------------------------------------------------------------------
# 5. Datatypes-String Literals
# ------------------------------------------------------------------------------
def q5_string_literals():
    print("\n--- 5. String Literals ---")
    men_stepped_on_the_moon = input("Enter a string: ")
    print(men_stepped_on_the_moon)


if __name__ == "__main__":
    q1_even_or_odd()
    q2_boolean_evaluation()
    q3_character_literals()
    q4_complex_number()
    q5_string_literals()
