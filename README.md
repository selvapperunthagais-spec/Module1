# Module 1 - Python Basics & Data Types

All 5 completed Python programs are combined in [`Module1.py`](./Module1.py), with full record solutions and output screenshots below.

---

## 1. Conditional Statements in Python: Even or Odd Checker

### Aim
To write a Python program to check whether the given number is even or odd using `if...else` statements.

### Algorithm
- Get an input from the user.
- Convert the input to an integer and store it in a variable `a`.
- Use the modulo operator `%` to check if `a % 2 == 0`.
- If true, print `"EVEN"`; else print `"ODD"`.

### Program
```python
a = int(input("Enter an integer: "))
if a % 2 == 0:
    print("EVEN")
else:
    print("ODD")
```

### Output
![1. Conditional Statements in Python: Even or Odd Checker Output](./M1_output1.png)

### Result
The Python program to check whether a given number is even or odd was executed and verified successfully.

---

## 2. Datatypes - Boolean Expression Evaluation

### Aim
To write a Python program that evaluates and prints the results of boolean and arithmetic expressions involving `True` and `False`.

### Algorithm
- Set `a = 0 == True`, `b = False == False`, `c = True + True`, and `d = False + 9`.
- Print the values of `a`, `b`, `c`, and `d` with labels.

### Program
```python
a = 0 == True
b = False == False
c = True + True
d = False + 9
print("a is", a)
print("b is", b)
print("c:", c)
print("d:", d)
```

### Output
![2. Datatypes - Boolean Expression Evaluation Output](./M1_output2.png)

### Result
The boolean and arithmetic expressions were evaluated and printed successfully.

---

## 3. Datatypes - Character Literals

### Aim
To write a Python program that prints the characters `'T'` and `'a'` using character literals.

### Algorithm
- Assign `'T'` and `'a'` to variables.
- Print both characters.

### Program
```python
ch1 = 'T'
ch2 = 'a'
print(ch1)
print(ch2)
```

### Output
![3. Datatypes - Character Literals Output](./M1_output3.png)

### Result
The character literals `'T'` and `'a'` were printed successfully.

---

## 4. Datatypes - Complex Number

### Aim
To write a Python program that reads two integers, creates a complex number using them, and prints the complex number along with its real and imaginary parts.

### Algorithm
- Read two integers `a` (real part) and `b` (imaginary part) from the user.
- Create `x = complex(a, b)`.
- Print `x`, `x.real`, and `x.imag`.

### Program
```python
a = int(input("Enter real part (integer): "))
b = int(input("Enter imaginary part (integer): "))
x = complex(a, b)
print("Complex number:", x)
print("Real part:", x.real)
print("Imaginary part:", x.imag)
```

### Output
![4. Datatypes - Complex Number Output](./M1_output4.png)

### Result
The complex number and its real and imaginary parts were created and displayed successfully.

---

## 5. Datatypes - String Literals

### Aim
To write a Python program to read a string from the user and print it.

### Algorithm
- Use `input()` to read a string into `men_stepped_on_the_moon`.
- Print the value stored in the variable.

### Program
```python
men_stepped_on_the_moon = input("Enter a string: ")
print(men_stepped_on_the_moon)
```

### Output
![5. Datatypes - String Literals Output](./M1_output5.png)

### Result
The string was read from the user and printed successfully.

---
