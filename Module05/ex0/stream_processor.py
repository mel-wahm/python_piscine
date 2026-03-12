#!/usr/bin/python3

from abc import ABC, abstractmethod
from typing import Any, List


def strlen(string: str) -> int:
    length = 0
    for _ in string:
        length += 1
    return length


def words(string: str) -> int:
    words = 0
    in_word = 0
    for c in string:
        if in_word == 0 and (c != ' ' and c != '\t' and c != '\n'):
            words += 1
            in_word = 1
        elif c == ' ' or c == '\t' or c == '\n':
            in_word = 0

    return words


def summing(list1: List) -> int:
    number = 0
    for elem in list1:
        number += elem
    return number


def list_len(list1: List) -> int:
    count = 0
    for _ in list1:
        count += 1
    return count


def get_prefix(string: str) -> str:
    i = 0
    if ":" not in string:
        return ("String is not a valid log")
    while i < strlen(string) and string[i] != ':':
        i += 1
    return string[:i]


def get_body(string: str) -> str:
    i = 0
    if ":" not in string:
        return ("String is not a valid log")
    while i < strlen(string) and string[i] != ':':
        i += 1
    return string[i + 1:]


def average(list1: List) -> float:
    summed = summing(list1)
    length = 0
    for _ in list1:
        length += 1
    return summed / length


class DataProcessor(ABC):

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    def format_output(self, result: str) -> str:
        return (f"Output: {result}")


class NumericProcessor(DataProcessor):

    suppress_message = False

    def validate(self, data: Any) -> bool:
        if (data.__class__.__name__ == "int"
           or data.__class__.__name__ == "float"):
            return True

        elif (data.__class__.__name__ == "str"
              or data.__class__.__name__ == "dict"
              or not data):
            return False
        else:
            dataa = list(data)
            try:
                for nums in dataa:
                    if nums.__class__.__name__ != "int":
                        raise TypeError
            except TypeError:
                return False
            return True

    def process(self, data: Any) -> str:
        if not self.suppress_message:
            print(f"Processing data: {data}")
        if not self.validate(data):
            if not self.suppress_message:
                print("Unsupported data type")
            return ("An error occured while "
                    "validating numbers")
        elif (data.__class__.__name__ == "int"
              or data.__class__.__name__ == "float"):
            if not self.suppress_message:
                print("Validation: Numeric data verified")
            return (f"Only one number was provided: {data}")
        else:
            if not self.suppress_message:
                print("Validation: Numeric data verified")
            dataa = list(data)
            lista_len = list_len(dataa)
            sum_len = summing(dataa)
            average_list = average(dataa)
            return (f"Processed {lista_len} numeric values"
                    f", sum={sum_len}, avg={average_list:.1f}")


class TextProcessor(DataProcessor):

    suppress_message = False

    def validate(self, data: str) -> bool:
        if data.__class__.__name__ == "str":
            return True
        else:
            return False

    def process(self, data: str) -> str:
        if not self.suppress_message:
            print(f"Processing data: \"{data}\"")
        if not self.validate(data):
            if not self.suppress_message:
                print("The given data is not a text")
            return ("An error occured while "
                    "validating data")
        if not self.suppress_message:
            print("Validation: Text data verified")
        return (f"Processed text: {strlen(data)} characters, "
                f"{words(data)} words")


class LogProcessor(DataProcessor):

    suppress_message = False

    def validate(self, data: str) -> bool:
        if data.__class__.__name__ != "str" or ":" not in data:
            return False
        else:
            return True

    def process(self, data: str) -> str:
        if not self.suppress_message:
            print(f"Processing data: \"{data}\"")
        if not self.validate(data):
            if not self.suppress_message:
                print("The given text is not a valid log")
            return ("An error occured while validating data")
        else:
            if not self.suppress_message:
                print("Validation: Log entry verified")
            prefix = get_prefix(data)
            body = get_body(data)
            if prefix == "ERROR":
                mode = "ALERT"
            elif prefix == "INFO":
                mode = "INFO"
            elif prefix == "WARNING":
                mode = "ALERT"
            else:
                mode = "OTHER MODE"
            return (f"[{mode}] {prefix} level detected:{body}")


print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===")
print()

"=================================="
carl = NumericProcessor()
lista = [1, 2, 3, 4, 5]
print("Initializing Numeric Processor...")
print(carl.format_output(carl.process(lista)))
print()
"=================================="


"=================================="
maddy = TextProcessor()
stringa = "Hello Nexus World"

print("Initializing Text Processor...")
print(maddy.format_output(maddy.process(stringa)))
print()
"=================================="


"=================================="
lip = LogProcessor()
log = "ERROR: Connection timeout"

print("Initializing Log Processor...")
print(lip.format_output(lip.process(log)))
print()
"=================================="


"=================================="
print("=== Polymorphic Processing Demo ===")
print("Processing multiple data types through same interface...")

tasks = [
    (carl, (1, 2, 3)),
    (maddy, ("Hello world ")),
    (lip, ("INFO: System ready"))
]

carl.suppress_message = True
maddy.suppress_message = True
lip.suppress_message = True

count = 1
for processor, data in tasks:
    print(f"Result {count}: " +
          processor.process(data))
    count += 1

print()
print("Foundation systems online. Nexus ready for advanced streams.")
