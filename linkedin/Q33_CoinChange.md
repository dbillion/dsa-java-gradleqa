# Q33 — Coin change

> Interview Question · Topic: **DynamicProgramming** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q33_CoinChange](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q33_CoinChange.gif)

## 2. How it works (diagram)

![Q33_coinChange](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q33_coinChange.png)

## 3. The function

```java
public static int coinChange(int[] coins, int amount) {
        int[] dp = new int[amount + 1]; Arrays.fill(dp, amount + 1); dp[0] = 0;
        for (int a = 1; a <= amount; a++)
            for (int c : coins) if (c <= a) dp[a] = Math.min(dp[a], dp[a - c] + 1);
        return dp[amount] > amount ? -1 : dp[amount];
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(3, Algorithms.coinChange(new int[]{1,2,5}, 11));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n * amount)` | bottom-up unbounded knapsack table |
| Space | `O(amount)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q33_coin_change` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q33_coin_change` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Coin change — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `coinChange`.

The animation above walks the input through coin change frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n * amount)` time and `O(amount)` auxiliary space. Bottom-up unbounded knapsack table.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #DynamicProgramming #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Coin change — `O(n * amount)` time, `O(amount)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Bottom-up unbounded knapsack table.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #DynamicProgramming #CodingInterview
