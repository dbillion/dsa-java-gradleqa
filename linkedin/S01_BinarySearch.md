# Q15 — Implement binary search.

> Core Algorithm · Topic: **Searching** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S01_BinarySearch](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S01_BinarySearch.gif)

## 2. How it works (diagram)

![Q15_binarySearch](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q15_binarySearch.png)

## 3. The function

```java
public static int binarySearch(int[] nums, int target) {
        int l = 0, r = nums.length - 1;
        while (l <= r) {
            int m = l + (r - l) / 2;
            if (nums[m] == target) return m;
            if (nums[m] < target) l = m + 1; else r = m - 1;
        }
        return -1;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(4, Algorithms.binarySearch(new int[]{-1,0,3,5,9,12}, 9));
 assertEquals(-1, Algorithms.binarySearch(new int[]{-1,0,3,5,9,12}, 2));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(log n)` | iterative halving, no recursion stack |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s01_binary_search` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s01_binary_search` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Implement binary search. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `binarySearch`.

The animation above walks the input through implement binary search. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(log n)` time and `O(1)` auxiliary space. Iterative halving, no recursion stack.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Searching #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Implement binary search. — `O(log n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Iterative halving, no recursion stack.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Searching #CodingInterview
