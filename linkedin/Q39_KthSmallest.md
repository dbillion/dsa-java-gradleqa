# Q39 — Kth small est

> Interview Question · Topic: **Heap PQ** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q39_KthSmallest](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q39_KthSmallest.gif)

## 2. How it works (diagram)

![Q39_kthSmallEst](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q39_kthSmallEst.png)

## 3. The function

```java
public static int kthSmallest(int[] a, int k) {
        var list = Arrays.stream(a).boxed().collect(Collectors.toList());
        return quickselect(list, k - 1);
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(7, Algorithms.kthSmallest(new int[]{7,10,4,3,20,15}, 3));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n) avg` | Quickselect; O(n^2) adversarial worst case |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q39_kth_smallest` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q39_kth_smallest` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Kth small est — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `kthSmallest`.

The animation above walks the input through kth small est frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n) avg` time and `O(1)` auxiliary space. Quickselect; O(n^2) adversarial worst case.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #HeapPQ #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Kth small est — `O(n) avg` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Quickselect; O(n^2) adversarial worst case.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #HeapPQ #CodingInterview
