'''
A command-line utility in Python is a program that runs in a terminal and accepts commands, arguments, and options to perform specific tasks.

The argparse module in Python is a built-in module used to handle command-line arguments.
It allows users to pass inputs to a Python program when executing it from the terminal.

'''

# Basic example
import argparse

parser = argparse.ArgumentParser(description="My first python CLI")

# Add an argument
parser.add_argument("name", help="Enter your name")

# Parse arguments
args = parser.parse_args()

# Use the argument
print(f"Hello, {args.name}")


# Types of arguments - There are two main types of arguments in argparse.
# A. Positional arguments - These are mandatory arguments. Their values are passed based on their position.
parser = argparse.ArgumentParser()

parser.add_argument("username")
parser.add_argument("age", type=int)

args = parser.parse_args()

print("Username:", args.username)
print("Age:", args.age)

# B. Optional arguments - These arguments are specified using - or --.
parser = argparse.ArgumentParser()

parser.add_argument("--name", help="Enter your name")
parser.add_argument("--age", type=int, help="Enter your age")

args = parser.parse_args()
print(args.name)
print(args.age)

# Using default values - If the user doesn't provide an argument, Python uses the default value.
import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--language", default="Python")

args = parser.parse_args()

print("Language:", args.language)


# Using choices - You can restrict the values users are allowed to provide.
parser = argparse.ArgumentParser()

parser.add_argument(
    "--env",
    choices=["dev", "test", "prod"],
    default="dev"
)

args = parser.parse_args()

print("Environment:", args.env)


# Using action='store_true' - Useful for boolean flags.
parser = argparse.ArgumentParser()

parser.add_argument("--verbose", action="store_true")

args = parser.parse_args()

if args.verbose:
    print("Verbose mode enabled")
else:
    print("Verbose mode disabled")


# Practical example: Combining everything - Here's a more realistic example:
parser = argparse.ArgumentParser(
    description="Student Information System"
)
parser.add_argument("--name", required=True, help="Student name")
parser.add_argument("--age", type=int, required=True)
parser.add_argument("--course", default="Python")
parser.add_argument("--grade", choices=["A", "B", "C", "D"])

args = parser.parse_args()
print("Student Details")
print("----------------")
print("Name:", args.name)
print("Age:", args.age)
print("Course:", args.course)
print("Grade:", args.grade)

'''
Understanding --help
One of the best features of argparse is automatic help generation.

python app.py --help

'''

'''
Important argparse methods and parameters**

| Method / Parameter | Purpose                              |
| ------------------ | ------------------------------------ |
| `ArgumentParser()` | Creates an argument parser           |
| `add_argument()`   | Adds an argument                     |
| `parse_args()`     | Parses command-line arguments        |
| `type`             | Specifies the expected data type     |
| `help`             | Provides argument descriptions       |
| `default`          | Sets a default value                 |
| `required`         | Makes an optional argument mandatory |
| `choices`          | Restricts allowed values             |
| `action`           | Defines special argument behavior    |
| `dest`             | Specifies the attribute name         |

Remember these five concepts

1. `ArgumentParser()` – Create the parser.
2. `add_argument()` – Define command-line arguments.
3. `parse_args()` – Read the arguments.
4. `args.argument_name` – Access argument values.
5. `--help` – Display usage instructions.

'''
