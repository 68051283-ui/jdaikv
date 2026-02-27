# Solo Project #4 - `jdaikv`

## Introduction

The goal of this project is to let you understand *database management systems* by building one of them from scratch. The one you will build is a simple key/value store (K/V store), namely `jdaikv`, similar to Redis, Memcached, Dragonfly, etc. Your DBMS will be **in-process** like DuckDB.

## `jdaikv`: Overview

### Project Structure
- `main.py`: Entry point for running the database shell interface.
- `jdaikv/storage.py`: Contains the `HashTable` class with core `get` and `set` methods.
- `jdaikv/interface.py`: Command parsing and user interaction logic.

### How to run

```
python3 main.py
```

### Example usage

```
🐱~: set 42 100
Ok
🐱~: get 42
100
🐱~: get 100
None
```

## Your Task

### Part 1 - Storage Layer

The storage of `jdaikv` is a hash table. As you have learned in the lecture, a hash table is a lookup table that has a certain number of entries. Each entry can be identified

Your task is to implement 2 functions:
- `get(key)`
- `set(key, value)`

More importantly, you must not use dictionary in Python directly. You need to implement the hash table by yourself.

The provided `HashTable` class in `jdaikv/storage.py` contains three main methods:

- `__init__(self, size: int = 1000)`: Initializes the hash table with a specified size (default is 1000). It creates an internal list, `table`, with all entries set to `None`.

- `hash(self, key: int) -> int`: Computes the hash of the given key and returns a valid index for storage within the table.

You are required to implement these two methods:
- `set(self, key: int, value: int)`: Stores the given key with its value in the table. If there is a collision (another key already exists at the computed index), your implementation must handle by using a list. For example, given we want to run the following method calls:

```
set(0, 1)
```

`0` gives a hashed value of `0`. Suppose that there is no entry in index `0`, the following is the visualization of the hash table.

```
0   [(0, 1)]
1   []
2   []
...
```

Then, if there is another method call:

```
set(1000, 2)
```

`1000` also gives a hashed value of `0`. The hash table after inserted will be as follows:

```
0   [(0, 1), (1000, 2)]
1   []
2   []
...
```

If the key already exists, overwrite the value.

- `get(self, key: int) -> int | None`: Retrieves the value associated with the key. If the key does not exist in the table, return `None`.

Refer to the code comments in `jdaikv/storage.py` for more details and guidance on each method's functionality.

### Part 2 - Snapshot

You need to ensure that the storage must be always persisted on disk. One of the ways to ensure this is to take a snapshot of your hash table and store it as a file. To take a snapshot, you may want to learn and use `pickle`.

Also, `jdaikv` must also allow users to load existing databases by pointing to the snapshot file of interest.

In file `jdaikv/snapshot.py`, you are required to implement two functions to handle persistence:

- `snapshot(hash_table: HashTable, file_path: str) -> None`: This function should use Python's `pickle` module to serialize (save) the provided `HashTable` object to the specified file path. Make sure the entire contents needed to restore the state of the hash table are written to disk.

- `restore(file_path: str) -> HashTable`: This function should read from the file specified by `file_path`, deserialize the contents, and return the `HashTable` object. Again, you should use `pickle` for this operation.

See the code comments in `jdaikv/snapshot.py` for the function signatures and places to implement these features.

### Part 3 - Query Interface Layer

So far, `jdaikv` exposes an application programming interface (API), which is usable by programmers. However, for normal users, it is still hard to use it.

In this part, you will build a CLI allowing the users to use `jdaikv` as command lines. Your CLI must have the following commands:
- `GET [key]`
- `SET [key] [value]`
- `LOAD [snapshot_path]`

These must be handled in `jdaikv/interface.py`.
