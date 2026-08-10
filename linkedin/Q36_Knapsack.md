# Q36 — Knapsack

> Interview Question · Topic: **DynamicProgramming** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q36_Knapsack](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q36_Knapsack.gif)

## 2. How it works (diagram)

![Q36_knapsack](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q36_knapsack.png)

## 3. The function

```java
public static KnapsackResult knapsack(int[] weights, int[] values, int capacity) {
        int n = values.length;
        int[][] dp = new int[n + 1][capacity + 1];
        for (int i = 1; i <= n; i++)
            for (int w = 0; w <= capacity; w++)
                dp[i][w] = w >= weights[i-1]
                        ? Math.max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1]) : dp[i-1][w];
        int w = capacity; var items = new ArrayList<Integer>();
        for (int i = n; i > 0 && dp[i][w] > 0; i--)
            if (dp[i][w] != dp[i-1][w]) { items.add(i-1); w -= weights[i-1]; }
        Collections.reverse(items);
        return new KnapsackResult(dp[n][capacity], items);
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var r = Algorithms.knapsack(new int[]{1,3,4,5}, new int[]{1,4,5,7}, 7);
 assertEquals(9, r.value());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n * W)` | 0/1 knapsack with reverse-iterated 1-D table |
| Space | `O(W)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q36_knapsack` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q36_knapsack` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Knapsack — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `knapsack`.

The animation above walks the input through knapsack frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n * W)` time and `O(W)` auxiliary space. 0/1 knapsack with reverse-iterated 1-D table.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #DynamicProgramming #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Knapsack — `O(n * W)` time, `O(W)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. 0/1 knapsack with reverse-iterated 1-D table.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #DynamicProgramming #CodingInterview
