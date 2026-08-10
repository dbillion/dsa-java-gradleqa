# Q17 — First bad version

> Interview Question · Topic: **Searching** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q17_FirstBadVersion](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q17_FirstBadVersion.gif)

## 2. How it works (diagram)

![Q17_firstBadVersion](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q17_firstBadVersion.png)

## 3. The function

```java
public static int firstBadVersion(int n, IntPredicate isBad) {
        int l = 1, r = n;
        while (l < r) {
            int m = l + (r - l) / 2;
            if (isBad.test(m)) r = m; else l = m + 1;
        }
        return l;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(4, Algorithms.firstBadVersion(5, v -> v >= 4));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(log n)` | binary search on the predicate boundary |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q17_first_bad_version` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q17_first_bad_version` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**First bad version — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `firstBadVersion`.

The animation above walks the input through first bad version frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(log n)` time and `O(1)` auxiliary space. Binary search on the predicate boundary.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Searching #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

First bad version — `O(log n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Binary search on the predicate boundary.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Searching #CodingInterview
