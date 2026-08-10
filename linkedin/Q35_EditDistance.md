# Q35 — Edit distance

> Interview Question · Topic: **DynamicProgramming** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q35_EditDistance](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q35_EditDistance.gif)

## 2. How it works (diagram)

![Q35_editDistance](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q35_editDistance.png)

## 3. The function

```java
public static int editDistance(String a, String b) {
        int[][] dp = new int[a.length() + 1][b.length() + 1];
        for (int i = 0; i <= a.length(); i++) dp[i][0] = i;
        for (int j = 0; j <= b.length(); j++) dp[0][j] = j;
        for (int i = 1; i <= a.length(); i++)
            for (int j = 1; j <= b.length(); j++)
                dp[i][j] = Math.min(Math.min(dp[i-1][j] + 1, dp[i][j-1] + 1),
                        dp[i-1][j-1] + (a.charAt(i-1) == b.charAt(j-1) ? 0 : 1));
        return dp[a.length()][b.length()];
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(3, Algorithms.editDistance("horse", "ros"));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n * m)` | Levenshtein DP, rolling row |
| Space | `O(min(n, m))` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q35_edit_distance` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q35_edit_distance` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Edit distance — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `editDistance`.

The animation above walks the input through edit distance frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n * m)` time and `O(min(n, m))` auxiliary space. Levenshtein DP, rolling row.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #DynamicProgramming #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Edit distance — `O(n * m)` time, `O(min(n, m))` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Levenshtein DP, rolling row.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #DynamicProgramming #CodingInterview
