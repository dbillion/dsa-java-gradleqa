# A3 — Quick sort

> Algorithm · Topic: **Sorting** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A03_QuickSort](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A03_QuickSort.gif)

## 2. How it works (diagram)

![A3_quickSort](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A3_quickSort.png)

## 3. The function

```java
public static void quickSort(int[] a) { quickSort(a, 0, a.length - 1); }
```

## 4. The unit test (JUnit 5, passing)

```java
int[] a = {5,2,8,1,9}; Algorithms.quickSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n log n) avg` | O(n^2) worst case; stack is the recursion depth |
| Space | `O(log n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a3_quick_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a3_quick_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Quick sort — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `quickSort`.

The animation above walks the input through quick sort frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n log n) avg` time and `O(log n)` auxiliary space. O(n^2) worst case; stack is the recursion depth.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Sorting #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Quick sort — `O(n log n) avg` time, `O(log n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. O(n^2) worst case; stack is the recursion depth.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Sorting #CodingInterview
