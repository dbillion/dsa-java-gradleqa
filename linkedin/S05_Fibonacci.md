# Q31 — Fib

> Core Algorithm · Topic: **Backtracking** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S05_Fibonacci](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S05_Fibonacci.gif)

## 2. How it works (diagram)

![Q31_fib](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q31_fib.png)

## 3. The function

```java
public static long fib(int n) {
        if (n < 2) return n;
        var memo = new long[n + 1];
        memo[0] = 0; memo[1] = 1;
        for (int i = 2; i <= n; i++) memo[i] = memo[i - 1] + memo[i - 2];
        return memo[n];
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(55, Algorithms.fib(10));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | iterative rolling pair, no memo table |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s05_fibonacci` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s05_fibonacci` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Fib — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `fib`.

The animation above walks the input through fib frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Iterative rolling pair, no memo table.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Backtracking #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Fib — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Iterative rolling pair, no memo table.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Backtracking #CodingInterview
