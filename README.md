# Python Learning with Chai

A hands-on collection of Python examples built around a chai shop theme. The repository progresses from basic syntax and data types to functions, object-oriented programming, concurrency, async I/O, and Pydantic models.

## Learning Path

| Chapter | Topic | Examples |
| --- | --- | --- |
| [00_python](./00_python/) | Python and non-Python code | Chai functions and a simple `Chai` class |
| [01_virtual](./01_virtual/) | Virtual environments | Project dependencies in `requirements.txt` |
| [02_datatypes](./02_datatypes/) | Core data types | Object IDs, integers, booleans, floats, strings, tuples, lists, sets, dictionaries, `arrow`, and `namedtuple` |
| [03_conditionals](./03_conditionals/) | Conditional logic | Chai pricing, delivery fees, thermostats, snack suggestions, seat selection, and a mini story |
| [04_loops](./04_loops/) | Loops and iteration | Token dispensing, batch preparation, tea orders and menus, summaries, `while`/`for`/`else`, and the walrus operator |
| [05_functions](./05_functions/) | Functions and scope | Reusable functions, parameter types, return values, local/global/nonlocal scope, tracing, and built-in functions |
| [06_chai_business](./06_chai_business/) | Modules and packages | Relative and absolute imports, recipes, utilities, and discounts |
| [07_comprehensions](./07_comprehensions/) | Comprehensions | List, set, dictionary, and generator comprehensions |
| [08_generators](./08_generators/) | Generators | Yielding values, infinite generators, `send()`, closing generators, and generator menus |
| [09_decorators](./09_decorators/) | Decorators | Basic decorators, logging, `functools.wraps`, and role-based authorization |
| [10_oop](./10_oop/) | Object-oriented programming | Classes, namespaces, shadowing, constructors, inheritance, composition, MRO, static/class methods, and properties |
| [11_exceptions](./11_exceptions/) | Exceptions and file handling | `try`/`except`/`finally`, custom exceptions, complete order validation, and files |
| [12_threads_concurrency](./12_threads_concurrency/) | Threads and processes | Threading, multiprocessing, GIL demonstrations, locks, downloads, queues, shared values, and CPU-heavy work |
| [13_async_python](./13_async_python/) | Asynchronous Python | `asyncio`, HTTP requests, thread/process executors, background and daemon threads, race conditions, and deadlocks |
| [14_pydantic](./14_pydantic/) | Pydantic models | Fields, validation, nested and recursive models, computed fields, advanced validators, and serialization |

## Repository Structure

```text
00_python/
01_virtual/
02_datatypes/
03_conditionals/
04_loops/
05_functions/
06_chai_business/
07_comprehensions/
08_generators/
09_decorators/
10_oop/
11_exceptions/
12_threads_concurrency/
13_async_python/
14_pydantic/
  01_basics/
  02_serialization/
```

## Getting Started

### Requirements

- Python 3.10 or newer is recommended.
- Example dependencies include Pydantic, `requests`, `aiohttp`, and `arrow`.
- Some chapters include their own `venv` directories and virtual environments should not be committed.

Create a virtual environment in the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies needed for the examples:

```bash
python -m pip install pydantic requests aiohttp arrow
```

## Running Examples

Run an example directly with Python:

```bash
python 02_datatypes/chapter_10.py
python 05_functions/01_duplication.py
python 10_oop/05_init_objects.py
python 14_pydantic/01_basics/first_model.py
```

Most files are self-contained demonstrations. Some examples print results, use user input, start threads or processes, or make network requests. Read the file before running it when its behavior may be non-terminating or use external resources.

## Chapter Highlights

### 02 — Data Types

The datatype chapter contains focused examples of mutability and identity, arithmetic operators, booleans, decimal and float behavior, string encoding, tuples and unpacking, lists, set operations, dictionaries, and third-party types.

### 03 — 05 — Control Flow and Functions

The next examples introduce `if`/`elif`/`else`, loops, the walrus operator, function decomposition, parameters and arguments, return values, and Python scope rules.

### 06 — 09 — Modules and Functional Python

These chapters show package imports, list/set/dictionary/generator comprehensions, lazy iteration, `yield`, `send`, generator cleanup, and decorator patterns.

### 10 — OOP

The object-oriented examples cover instance attributes and methods, constructors, inheritance, composition, method resolution order, static and class methods, and property decorators.

### 11 — Exceptions

Examples demonstrate basic exception handling, nested `try` blocks, multiple exceptions, custom exception classes, order validation, and file cleanup with `finally`.

### 12 — 13 — Concurrency

The threading examples demonstrate multiple tasks, downloads, GIL behavior, locks, and synchronization. The multiprocessing examples demonstrate processes, queues, and shared values. Async examples demonstrate coroutines, executors, background workers, race conditions, and deadlocks.

### 14 — Pydantic

The Pydantic section includes `BaseModel` models, `Field` metadata, built-in and custom validation, nested structures, recursive models, unions, computed fields, model and field validators, aliases, and JSON serialization.
