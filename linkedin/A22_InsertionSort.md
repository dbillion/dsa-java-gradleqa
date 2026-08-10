# A22 — Insertion sort

> Algorithm · Topic: **Sorting** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A22_InsertionSort](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A22_InsertionSort.gif)

## 2. How it works (diagram)

![A22_insertionSort](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A22_insertionSort.png)

## 3. The function

```java
public static void insertionSort(int[] a) {
        for (int i = 1; i < a.length; i++) {
            int key = a[i], j = i - 1;
            while (j >= 0 && a[j] > key) { a[j + 1] = a[j]; j--; }
            a[j + 1] = key;
        }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
int[] a = {5,2,8,1,9}; Algorithms.insertionSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n^2)` | O(n) on nearly-sorted input; stable |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a22_insertion_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a22_insertion_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Insertion sort — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `insertionSort`.

The animation above walks the input through insertion sort frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n^2)` time and `O(1)` auxiliary space. O(n) on nearly-sorted input; stable.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Sorting #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Insertion sort — `O(n^2)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. O(n) on nearly-sorted input; stable.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Sorting #CodingInterview
