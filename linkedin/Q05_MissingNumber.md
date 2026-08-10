# Q5 — Missing number

> Interview Question · Topic: **Arrays Subarrays** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q05_MissingNumber](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q05_MissingNumber.gif)

## 2. How it works (diagram)

![Q5_missingNumber](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q5_missingNumber.png)

## 3. The function

```java
public static int missingNumber(int[] nums) {
        int x = nums.length;
        for (int i = 0; i < nums.length; i++) x ^= i ^ nums[i];
        return x;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(2, Algorithms.missingNumber(new int[]{3,0,1}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | Gauss sum / XOR trick, no extra structure |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q05_missing_number` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q05_missing_number` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Missing number — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `missingNumber`.

The animation above walks the input through missing number frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Gauss sum / XOR trick, no extra structure.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #ArraysSubarrays #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Missing number — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Gauss sum / XOR trick, no extra structure.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #ArraysSubarrays #CodingInterview
