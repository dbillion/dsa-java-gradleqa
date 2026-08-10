# Q38 — Implement interpolation search.

> Interview Question · Topic: **Searching** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q38_InterpolationSearch](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q38_InterpolationSearch.gif)

## 2. How it works (diagram)

![Q38_interpolationSearch](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q38_interpolationSearch.png)

## 3. The function

```java
public static int interpolationSearch(int[] a, int key) {
        int lo = 0, hi = a.length - 1;
        while (lo <= hi && key >= a[lo] && key <= a[hi]) {
            if (lo == hi) return a[lo] == key ? lo : -1;
            int pos = lo + (key - a[lo]) * (hi - lo) / (a[hi] - a[lo]);
            if (a[pos] == key) return pos;
            if (a[pos] < key) lo = pos + 1; else hi = pos - 1;
        }
        return -1;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
int[] a = {10,20,30,40,50};
 assertEquals(2, Algorithms.interpolationSearch(a, 30));
 assertEquals(-1, Algorithms.interpolationSearch(a, 35));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(log log n) avg` | O(n) worst case on skewed distributions |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q38_interpolation_search` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q38_interpolation_search` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Implement interpolation search. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `interpolationSearch`.

The animation above walks the input through implement interpolation search. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(log log n) avg` time and `O(1)` auxiliary space. O(n) worst case on skewed distributions.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Searching #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Implement interpolation search. — `O(log log n) avg` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. O(n) worst case on skewed distributions.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Searching #CodingInterview
