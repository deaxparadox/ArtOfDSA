# LeetCode testing and setup guide

Use this guide to test **one question in one language at a time**. The examples use [LeetCode 27 — Remove Element](https://leetcode.com/problems/remove-element/) and the solution names in this repository.

## 1. Choose the testing tools

| Language | Test runner | Setup |
| --- | --- | --- |
| Python | pytest | Install from the existing development requirements |
| TypeScript | Node.js built-in test runner | Use Node.js 24.18.0 as in this workspace |
| Rust | Built-in Rust tests and Cargo | Use the existing Cargo workspace |

The workspace has Python 3.14, Node.js 24.18.0 and Rust installed. Python's requirements already include pytest. Install those requirements in your virtual environment before running Python tests.

Each language section starts from the **repository root** (`ArtOfDSA/`). Open a fresh terminal there or run `cd "$(git rev-parse --show-toplevel)"` from anywhere inside the repository before switching sections.

## 2. Recommended folder structure

Keep Python and TypeScript tests in a separate directory for each language. Put Rust unit tests in the same file as the solution so they can access private items.

```text
leetcode/
├── python/
│   ├── 27_remove_element.py
│   ├── 28_find_the_index_of_the_first_occurrence_in_a_string.py
│   ├── tests/
│   │   ├── test_27_remove_element.py
│   │   └── test_28_find_the_index_of_the_first_occurrence_in_a_string.py
│   └── requirements/
│       ├── base.txt
│       └── development.txt
├── ts/
│   ├── 27_remove_element.ts
│   ├── 28_find_the_index_of_the_first_occurrence_in_a_string.ts
│   └── tests/
│       ├── 27_remove_element.test.ts
│       └── 28_find_the_index_of_the_first_occurrence_in_a_string.test.ts
└── rust/
    ├── Cargo.toml
    └── src/
        └── bin/
            ├── 27_remove_element.rs
            └── 28_find_the_index_of_the_first_occurrence_in_a_string.rs
```

This is the suggested layout as you add tests. Each question has its own tests, and different solutions to the same question can share cases.

## 3. Python with pytest

### Step 1 — Create a virtual environment

Run these commands once from the repository root using Bash.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r leetcode/python/requirements/development.txt
python -m pytest --version
mkdir -p leetcode/python/tests
```

In a new terminal, run `source .venv/bin/activate` from the root to reuse the environment.

### Step 2 — Import a solution whose filename starts with a number

Python's import syntax requires identifiers. The following statement is invalid because the module name starts with a digit.

```python
# Invalid syntax
from 27_remove_element import Solution1
```

**Option A — Use a prefix for conventional imports.** If you rename the file to `lc_27_remove_element.py`, you can write the following import.

```python
from lc_27_remove_element import Solution1, Solution2
```

With this option, use `Solution1` and `Solution2` directly in the parameter list below.

**Option B — Keep the existing filenames.** Use `import_module` with the filename minus its `.py` extension. The rest of this guide uses this option.

```python
from importlib import import_module

problem = import_module("27_remove_element")
```

### Step 3 — Create the test file

Save the following in `leetcode/python/tests/test_27_remove_element.py`.

```python
from importlib import import_module

import pytest

problem = import_module("27_remove_element")


@pytest.mark.parametrize("solution", [
    problem.Solution1,
    problem.Solution2,
])
@pytest.mark.parametrize("nums, val, expected", [
    ([3, 2, 2, 3], 3, [2, 2]),
    ([0, 1, 2, 2, 3, 0, 4, 2], 2, [0, 0, 1, 3, 4]),
    ([], 1, []),
    ([1, 1, 1], 1, []),
    ([1, 2, 3], 4, [1, 2, 3]),
])
def test_remove_element(solution, nums, val, expected):
    nums = nums.copy()
    k = solution().removeElement(nums, val)

    assert k == len(expected)
    assert sorted(nums[:k]) == sorted(expected)
```

### Step 4 — Run one question with either pytest command

Activate your virtual environment, then run both examples from `leetcode/python/`. If you already use `venv/dsa`, activate it from the repository root with `source venv/dsa/bin/activate` instead of creating another environment.

#### Option A — Run pytest as a Python module

This works without a pytest configuration file. From the repository root, run

```bash
cd leetcode/python
python -m pytest tests/test_27_remove_element.py -v
```

Run only `Solution1` from the same directory.

```bash
python -m pytest tests/test_27_remove_element.py -v -k "Solution1"
```

Using `python -m pytest` from `leetcode/python/` puts the solution directory on Python's import path. The `-v` flag shows individual case names. The `-k` flag filters those names.

#### Option B — Run the pytest executable directly

The repository already has [python/pytest.ini](python/pytest.ini). If you are setting up a fresh copy without this file, create it at `leetcode/python/pytest.ini` with these settings.

```ini
[pytest]
pythonpath = .
testpaths = tests
```

- `pythonpath = .` adds the directory containing this configuration file to Python's module search path (`sys.path`). This makes the solution files importable from the tests.
- `testpaths = tests` tells pytest where to discover tests when you omit a path. Passing a file explicitly still runs only that question.

From `leetcode/python/`, run the same question or filter by solution.

```bash
pytest tests/test_27_remove_element.py -v
pytest tests/test_27_remove_element.py -v -k "Solution1"
```

#### Troubleshooting imports with question 20

If pytest reports `ModuleNotFoundError: No module named '20_valid_parentheses'` during collection, it failed to import the solution before any test ran. The `rootdir` shown in pytest's output does not automatically add that directory to `sys.path`.

From `leetcode/python/`, either command runs the same test file.

```bash
# Uses the current working directory for imports
python -m pytest tests/test_20_valid_parentheses.py -v

# Uses the pythonpath setting in pytest.ini
pytest tests/test_20_valid_parentheses.py -v
```

If only the first command works, check that pytest lists `pytest.ini` as its configuration file in the session header and that it contains `pythonpath = .`. If both fail with the same import error, confirm that `20_valid_parentheses.py` is in `leetcode/python/` and that its filename matches `import_module("20_valid_parentheses")`.

### How parameterization works

Each tuple in the second decorator supplies one set of values for `nums`, `val` and `expected`. The first decorator runs those cases against each solution class. Five cases across two implementations produce **ten independent tests**.

```text
Solution1
├── Basic example
├── Mixed values
├── Empty input
├── All matching
└── No matches

Solution2
├── Basic example
├── Mixed values
├── Empty input
├── All matching
└── No matches
```

The call to `nums.copy()` gives each run its own list. Without it, one implementation could change the input before the other implementation runs.

## 4. TypeScript with the Node.js test runner

The installed Node.js 24.18.0 can run the erasable TypeScript syntax used in these examples directly. You can use `node:test` and `node:assert/strict` without installing Jest, Vitest or ts-node.

### Step 1 — Export the solution functions

In `leetcode/ts/27_remove_element.ts`, add `export` before each function declaration, keeping the existing bodies. Alternatively, leave the declarations alone and add the following export at the bottom of the file. Use only one export style.

```typescript
export { removeElement, removeElement2 };
```

Replace the existing unconditional `main()` call with this guard.

```typescript
if (import.meta.main) {
    main();
}
```

This runs the demonstration when you execute the solution directly and skips it when the test file imports the functions.

### Step 2 — Create the test file

From the repository root, create the tests directory.

```bash
mkdir -p leetcode/ts/tests
```

Save the following in `leetcode/ts/tests/27_remove_element.test.ts`.

```typescript
import test from "node:test";
import assert from "node:assert/strict";

import {
    removeElement,
    removeElement2
} from "../27_remove_element.ts";

const testCases = [
    {
        nums: [3, 2, 2, 3],
        val: 3,
        expected: [2, 2]
    },
    {
        nums: [0, 1, 2, 2, 3, 0, 4, 2],
        val: 2,
        expected: [0, 0, 1, 3, 4]
    },
    {
        nums: [],
        val: 1,
        expected: []
    },
    {
        nums: [1, 1, 1],
        val: 1,
        expected: []
    },
    {
        nums: [1, 2, 3],
        val: 4,
        expected: [1, 2, 3]
    }
];

const solutions = [removeElement, removeElement2];

for (const solution of solutions) {
    for (const { nums, val, expected } of testCases) {
        test(`${solution.name} - [${nums}], val=${val}`, () => {
            const input = [...nums];
            const k = solution(input, val);

            assert.equal(k, expected.length);
            assert.deepEqual(
                input.slice(0, k).sort((a, b) => a - b),
                [...expected].sort((a, b) => a - b)
            );
        });
    }
}
```

Each call to `test()` registers an independent case. The spread expression `[...nums]` gives each implementation a fresh input array.

### Step 3 — Run only question 27

```bash
cd leetcode/ts
node --test tests/27_remove_element.test.ts
```

Run only the second implementation from the same directory.

```bash
node --test --test-name-pattern="removeElement2" tests/27_remove_element.test.ts
```

### Understanding assertions

| Assertion | Purpose |
| --- | --- |
| `assert.equal(a, b)` | Compare primitive values using strict equality |
| `assert.deepEqual(a, b)` | Compare arrays and objects by content |
| `assert.ok(value)` | Check whether a value is truthy |
| `assert.throws(fn)` | Check whether a function throws an error |

Node.js executes these tests without static type checking. Use the TypeScript compiler separately if you want type checking.

## 5. Rust with Cargo

Cargo recognizes each file in `leetcode/rust/src/bin/` as a separate binary target. The filename without `.rs` is the target name. The existing workspace already supports this layout.

### Step 1 — Add unit tests inside the solution file

Append this module after `main()` in `leetcode/rust/src/bin/27_remove_element.rs`.

```rust
#[cfg(test)]
mod tests {
    use super::Solution;

    #[test]
    fn test_basic_case() {
        let mut nums = vec![3, 2, 2, 3];
        let k = Solution::remove_element(&mut nums, 3);

        assert_eq!(k, 2);
        assert_eq!(&nums[..k as usize], &[2, 2]);
    }

    #[test]
    fn test_mixed_values() {
        let mut nums = vec![0, 1, 2, 2, 3, 0, 4, 2];
        let k = Solution::remove_element(&mut nums, 2);

        assert_eq!(k, 5);
        nums[..k as usize].sort_unstable();
        assert_eq!(&nums[..k as usize], &[0, 0, 1, 3, 4]);
    }

    #[test]
    fn test_empty_array() {
        let mut nums = vec![];
        let k = Solution::remove_element(&mut nums, 1);

        assert_eq!(k, 0);
    }

    #[test]
    fn test_remove_all_elements() {
        let mut nums = vec![1, 1, 1];
        let k = Solution::remove_element(&mut nums, 1);

        assert_eq!(k, 0);
    }

    #[test]
    fn test_no_matching_elements() {
        let mut nums = vec![1, 2, 3];
        let k = Solution::remove_element(&mut nums, 4);

        assert_eq!(k, 3);
        nums[..k as usize].sort_unstable();
        assert_eq!(&nums[..k as usize], &[1, 2, 3]);
    }
}
```

### Step 2 — Run only question 27

Run the following commands from the repository root.

```bash
cargo test --bin 27_remove_element
```

Run a specific test case.

```bash
cargo test --bin 27_remove_element test_empty_array
```

Show output from `println!()` during testing.

```bash
cargo test --bin 27_remove_element -- --nocapture
```

### Understanding Rust test attributes and assertions

| Syntax | Purpose |
| --- | --- |
| `#[cfg(test)]` | Compile the module when building tests |
| `mod tests` | Group the unit tests |
| `use super::Solution` | Access the parent module's solution |
| `#[test]` | Register an individual test function |
| `assert_eq!()` | Check equality |
| `assert_ne!()` | Check inequality |
| `assert!()` | Check a Boolean condition |

No additional dependencies or changes to `Cargo.toml` are needed.

## 6. Design test cases around the question

Use the problem statement to decide which inputs are valid and what the judge checks.

| Category | Example for Remove Element |
| --- | --- |
| LeetCode example | `[3, 2, 2, 3]`, `val = 3` |
| Empty input | `[]`, `val = 1` |
| Single element | `[1]`, `val = 1` |
| All matching | `[2, 2, 2]`, `val = 2` |
| No matching | `[1, 2, 3]`, `val = 4` |
| Consecutive duplicates | `[1, 2, 2, 2, 3]`, `val = 2` |
| Boundary values | Minimum and maximum permitted values |
| Large input | Maximum permitted input size |

### Why question 27 needs two assertions

Remove Element modifies the input in place. For this input,

```python
nums = [3, 2, 2, 3]
val = 3
```

both of the following outcomes are valid.

| Returned count | Array after the call |
| --- | --- |
| `k = 2` | `[2, 2]` |
| `k = 2` | `[2, 2, 2, 3]` |

The judge checks the returned count and the first `k` elements. The order of those elements can vary. Anything beyond that prefix is ignored.

```python
assert k == len(expected)
assert sorted(nums[:k]) == sorted(expected)
```

The Python implementation using `pop()` shrinks the list. The two-pointer implementation writes retained values into the front of the list. Both can pass the same tests. Sorting preserves duplicate counts, which a set comparison would lose. For questions that require a specific order, compare the values directly without sorting.

## 7. Everyday workflow

After setup, choose the command for the language and question you are working on. Activate the Python virtual environment before using pytest.

| Language | Working directory | Run one question |
| --- | --- | --- |
| Python (module) | `leetcode/python/` | `python -m pytest tests/test_27_remove_element.py -v` |
| Python (with `pytest.ini`) | `leetcode/python/` | `pytest tests/test_27_remove_element.py -v` |
| TypeScript | `leetcode/ts/` | `node --test tests/27_remove_element.test.ts` |
| Rust | Repository root | `cargo test --bin 27_remove_element` |

For each new question, follow these steps.

1. Keep one solution file per question per language.
2. Create a matching Python or TypeScript test file, or add a Rust test module inside the solution file.
3. Update the import, function name, inputs and assertions to match the new question.
4. Start with the provided examples and add edge cases. Give each implementation fresh input when it can modify the data.
5. Run the individual file or binary target. Filter by implementation or case name when debugging.
6. Add a regression case for each bug you fix so you can catch it if it returns.
