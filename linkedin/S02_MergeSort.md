# A2 — Merge sort

> Core Algorithm · Topic: **Sorting** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S02_MergeSort](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S02_MergeSort.gif)

## 2. How it works (diagram)

![A2_mergeSort](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A2_mergeSort.png)

## 3. The function

```java
public static int[] mergeSort(int[] a) {
        if (a.length < 2) return a;
        int mid = a.length / 2;
        int[] left = mergeSort(Arrays.copyOfRange(a, 0, mid));
        int[] right = mergeSort(Arrays.copyOfRange(a, mid, a.length));
        return mergeSorted(left, right);
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertArrayEquals(new int[]{1,2,5,8,9}, Algorithms.mergeSort(new int[]{5,2,8,1,9}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n log n)` | stable; needs the auxiliary merge buffer |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s02_merge_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s02_merge_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Merge sort — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `mergeSort`.

The animation above walks the input through merge sort frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n log n)` time and `O(n)` auxiliary space. Stable; needs the auxiliary merge buffer.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Sorting #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Merge sort — `O(n log n)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Stable; needs the auxiliary merge buffer.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Sorting #CodingInterview
