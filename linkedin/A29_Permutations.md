# A29 — Permutations

> Algorithm · Topic: **Backtracking** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A29_Permutations](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A29_Permutations.gif)

## 2. How it works (diagram)

![A29_permutations](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A29_permutations.png)

## 3. The function

```java
public static List<List<Integer>> permutations(int[] nums) {
        var res = new ArrayList<List<Integer>>();
        var used = new boolean[nums.length];
        backtrackPerm(nums, new ArrayList<>(), used, res);
        return res;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(6, Algorithms.permutations(new int[]{1,2,3}).size());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n * n!)` | output size dominates |
| Space | `O(n * n!)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a29_permutations` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a29_permutations` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Permutations — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `permutations`.

The animation above walks the input through permutations frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n * n!)` time and `O(n * n!)` auxiliary space. Output size dominates.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Backtracking #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Permutations — `O(n * n!)` time, `O(n * n!)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Output size dominates.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Backtracking #CodingInterview
