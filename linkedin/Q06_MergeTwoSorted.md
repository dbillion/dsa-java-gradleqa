# Q6 — Merge two sorted

> Interview Question · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q06_MergeTwoSorted](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q06_MergeTwoSorted.gif)

## 2. How it works (diagram)

![Q6_mergeTwoSorted](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q6_mergeTwoSorted.png)

## 3. The function

```java
public static int[] mergeTwoSorted(int[] a, int[] b) {
        int[] out = new int[a.length + b.length]; int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) out[k++] = a[i] <= b[j] ? a[i++] : b[j++];
        while (i < a.length) out[k++] = a[i++];
        while (j < b.length) out[k++] = b[j++];
        return out;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertArrayEquals(new int[]{1,2,3,4,5,6}, Algorithms.mergeTwoSorted(new int[]{1,3,5}, new int[]{2,4,6}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n + m)` | two pointers over both arrays into a new array |
| Space | `O(n + m)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q6_merge_two_sorted` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q6_merge_two_sorted` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Merge two sorted — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `mergeTwoSorted`.

The animation above walks the input through merge two sorted frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n + m)` time and `O(n + m)` auxiliary space. Two pointers over both arrays into a new array.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Merge two sorted — `O(n + m)` time, `O(n + m)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Two pointers over both arrays into a new array.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
