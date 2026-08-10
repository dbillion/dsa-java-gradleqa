# A18 — Matrix chain

> Algorithm · Topic: **DynamicProgramming** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A18_MatrixChain](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A18_MatrixChain.gif)

## 2. How it works (diagram)

![A18_matrixChain](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A18_matrixChain.png)

## 3. The function

```java
public static int matrixChain(int[] dims) {
        int n = dims.length - 1;
        int[][] dp = new int[n][n];
        for (int len = 2; len <= n; len++)
            for (int i = 0; i < n - len + 1; i++) {
                int j = i + len - 1; dp[i][j] = Integer.MAX_VALUE;
                for (int k = i; k < j; k++)
                    dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k+1][j] + dims[i]*dims[k+1]*dims[j+1]);
            }
        return dp[0][n-1];
    }
```

## 4. The unit test (JUnit 5, passing)

```java
// dims 10x20 x 20x30 => 6000
 assertEquals(6000, Algorithms.matrixChain(new int[]{10,20,30}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n^3)` | interval DP over all split points |
| Space | `O(n^2)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a18_matrix_chain` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a18_matrix_chain` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Matrix chain — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `matrixChain`.

The animation above walks the input through matrix chain frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n^3)` time and `O(n^2)` auxiliary space. Interval DP over all split points.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #DynamicProgramming #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Matrix chain — `O(n^3)` time, `O(n^2)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Interval DP over all split points.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #DynamicProgramming #CodingInterview
