# Chapter 8: Blazing Fast Lookup with Hash Tables

Condensed study notes – key concepts, examples and time complexities

## 1. What Are Hash Tables?

A hash table stores data in key-value pairs.

- Key: Identifies the data.
- Value: Information associated with the key.

Example:

ruby

```ruby
menu = {
  "fries" => 0.75,
  "hamburger" => 2.5
}

menu["hamburger"] # 2.5
```

Other names: Hashes, hash maps, maps, dictionaries (Python), associative arrays.

Lookup efficiency:

| Data structure  | Time complexity |
| --------------- | --------------- |
| Unordered array | O(N)            |
| Ordered array   | O(log N)        |
| Hash table      | O(1) average    |

## 2. Hashing and Hash Functions

A hash function converts a key (e.g. a string) into a number, which determines where its value is stored.

Example (A=1, B=2, C=3, D=4):

text

```text
BAD = 214
Multiplication: 2 × 1 × 4 = 8
```

A valid hash function must always produce the same output for the same input. Random numbers or current time cannot be used.

Different keys can produce the same number, causing a collision.

## 3. How Hash Tables Work

Hash tables store values in numbered cells. The hash function determines the cell based on the key.

Example:

ruby

```ruby
thesaurus["bad"] = "evil"
thesaurus["cab"] = "taxi"
thesaurus["ace"] = "star"
```

| Key | Hash calculation | Index | Value |
| --- | ---------------- | ----- | ----- |
| bad | 2 × 1 × 4        | 8     | evil  |
| cab | 3 × 1 × 2        | 6     | taxi  |
| ace | 1 × 3 × 5        | 15    | star  |

Key principle: The key determines the location of its associated value.

## 4. Hash Table Lookups – O(1)

To retrieve a value:

1. Hash the key.
2. Jump directly to the corresponding cell.

Example:

ruby

```ruby
thesaurus["bad"]
```

- Hash `"bad"` → 8.
- Access cell 8 → `"evil"`.

Why O(1)? No searching through every element is required. The computer calculates the location directly.

## 5. One-Directional Lookups

Hash tables work efficiently in one direction:

Key → Value (O(1) average)

Finding a key using its value requires searching through the table (O(N)).

Important rules:

- Each key can only exist once.
- Multiple keys can share the same value.
- Adding an existing key usually overwrites its previous value.

## 6. Collisions and Separate Chaining

A collision happens when two different keys produce the same index.

Example:

text

```text
BAD = 8
DAB = 8
```

Separate chaining handles collisions by storing multiple key-value pairs in an array within the same cell.

text

```text
Cell 8:
[["bad", "evil"], ["dab", "pat"]]
```

To find `"dab"`, the computer:

1. Hashes the key to cell 8.
2. Searches through the array.
3. Finds the matching key and returns its value.

Efficiency:

- Average lookup: O(1).
- Worst-case lookup: O(N), if many collisions occur.

## 7. Making an Efficient Hash Table

Efficiency depends on three factors:

1. Amount of data stored.
2. Number of available cells.
3. Quality of the hash function.

A good hash function distributes data evenly across cells, reducing collisions.

Key principle: Fewer collisions = faster lookups.

## 8. Load Factor – Speed vs Memory

The load factor measures how full a hash table is.

$$
\text{Load Factor}=\frac{\text{Elements}}{\text{Cells}}
$$

The chapter's recommended rule of thumb is 0.7.

Example: 7 elements / 10 cells = 0.7.

- Too few cells → more collisions.
- Too many cells → wasted memory.
- When the table becomes too full, the computer expands it and redistributes the data.

Most programming languages manage this automatically.

## 9. Hash Tables for Organization

Hash tables are useful for naturally paired data:

- Restaurant menus: food → price.
- Voting: candidate → votes.
- Inventory: product → quantity.
- Objects: attribute → value (e.g. name, age, breed).

They can also replace long `if/elsif` statements.

Example:

ruby

```ruby
STATUS_CODES = {
  200 => "OK",
  404 => "Not Found",
  500 => "Internal Server Error"
}

STATUS_CODES[404] # "Not Found"
```

Benefits: Less code, easier maintenance and fast lookups.

## 10. Hash Tables for Speed: Using an Index

Hash tables can speed up searches even when data is not naturally stored in pairs.

Example: Convert an array into a hash table:

javascript

```javascript
let hashTable = {
  61: true,
  30: true,
  91: true,
  72: true,
};
```

Each number becomes a key, with `true` as its value.

Checking `hashTable[72]` determines whether 72 exists.

- Key exists → returns true.
- Key missing → returns undefined in JavaScript.

This technique is called using a hash table as an index.

| Method                          | Lookup       |
| ------------------------------- | ------------ |
| Search original unordered array | O(N)         |
| Search hash table index         | O(1) average |

## 11\. Array Subset Problem

A subset means every element in one array also exists in another.

Example:

javascript

```javascript
["a", "b", "c", "d"][("b", "d")]; // true
```

javascript

```javascript
["a", "b", "c", "d"][("b", "h")]; // false
```

### Approach 1: Nested Loops

- Loop through the smaller array.
- Search the larger array for each element.
- Return false if an element is missing.

Time complexity: O(N × M)

### Approach 2: Hash Table (Optimized)

1. Identify the larger and smaller arrays.
2. Store every element of the larger array as a key in a hash table.
3. Loop through the smaller array.
4. Check whether each element exists in the hash table.
5. Return false if one is missing; otherwise return true.

javascript

```javascript
function isSubset(array1, array2) {
  let hashTable = {};

  let largerArray = array1.length > array2.length ? array1 : array2;

  let smallerArray = array1.length > array2.length ? array2 : array1;

  for (const value of largerArray) {
    hashTable[value] = true;
  }

  for (const value of smallerArray) {
    if (!hashTable[value]) return false;
  }

  return true;
}
```

Time complexity: O(N + M) = O(N), where N represents the combined number of elements.

| Approach     | Efficiency      |
| ------------ | --------------- |
| Nested loops | O(N × M)        |
| Hash table   | O(N + M) = O(N) |

Why is it faster? Each array is visited once, and hash table lookups take O(1) average time. No nested loops are needed.

## 12\. Key Concepts to Memorize

| Concept           | Meaning                                            |
| ----------------- | -------------------------------------------------- |
| Hash table        | Stores key-value pairs                             |
| Key               | Identifies data                                    |
| Value             | Information associated with a key                  |
| Hash function     | Converts a key into an index                       |
| Collision         | Two keys produce the same index                    |
| Separate chaining | Stores multiple entries in one cell using an array |
| Load factor       | Elements ÷ available cells                         |
| Hash table index  | Quickly checks whether an element exists           |

## Time Complexity Cheat Sheet

| Operation                    | Complexity      |
| ---------------------------- | --------------- |
| Unordered array lookup       | O(N)            |
| Ordered array lookup         | O(log N)        |
| Hash table lookup            | O(1) average    |
| Hash table insertion         | O(1) average    |
| Hash table worst-case lookup | O(N)            |
| Nested-loop subset           | O(N × M)        |
| Hash-table subset            | O(N + M) = O(N) |

## Exam Essentials

1. Hash tables store key-value pairs.
2. Hash functions must produce consistent outputs.
3. Hash tables provide O(1) average lookups.
4. Lookups work from key to value, not vice versa.
5. Collisions happen when different keys produce the same index.
6. Separate chaining handles collisions.
7. Good hash functions distribute data evenly.
8. The recommended load factor in this chapter is 0.7.
9. Hash tables can simplify conditional logic.
10. Using hash tables as indexes speeds up repeated searches.
11. Replacing nested loops with hash tables can improve O(N × M) to O(N).

Main takeaway: Hash tables are powerful because they replace repeated searching with direct lookups, making algorithms significantly faster.
