# A28 — Subsets

> Algorithm · Topic: **Backtracking** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A28_Subsets](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A28_Subsets.gif)

## 2. How it works (diagram)

![A28_subsets](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A28_subsets.png)

## 3. The function

```java
public static List<List<Integer>> subsets(int[] nums) {
        var res = new ArrayList<List<Integer>>(); var cur = new ArrayList<Integer>();
        backtrackSubsets(nums, 0, cur, res);
        return res;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var s = Algorithms.subsets(new int[]{1,2});
 assertEquals(4, s.size());
 assertTrue(s.contains(List.of())); assertTrue(s.contains(List.of(1,2)));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n * 2^n)` | output size dominates |
| Space | `O(n * 2^n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a28_subsets` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a28_subsets` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Subsets — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `subsets`.

The animation above walks the input through subsets frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n * 2^n)` time and `O(n * 2^n)` auxiliary space. Output size dominates.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Backtracking #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Subsets — `O(n * 2^n)` time, `O(n * 2^n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Output size dominates.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Backtracking #CodingInterview
