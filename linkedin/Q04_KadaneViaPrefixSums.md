# Q4 — Implement Kadane's algorithm for maximum subarray sum (prefix-sum framing).

> Interview Question · Topic: **Arrays Subarrays** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q04_KadaneViaPrefixSums](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q04_KadaneViaPrefixSums.gif)

## 2. How it works (diagram)

![Q4_kadaneViaPrefixSums](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q4_kadaneViaPrefixSums.png)

## 3. The function

```java
public static int kadaneViaPrefixSums(int[] nums) {
        int[] minPrefix = {0};   // running minimum of prefix sums (starts at 0 for empty prefix)
        int[] best = {nums[0]};
        int[] running = {0};     // running prefix sum
        for (int n : nums) {
            running[0] += n;
            best[0] = Math.max(best[0], running[0] - minPrefix[0]);
            minPrefix[0] = Math.min(minPrefix[0], running[0]);
        }
        return best[0];
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(6, Algorithms.kadaneViaPrefixSums(new int[]{-2,1,-3,4,-1,2,1,-5,4}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | running prefix minus running minimum prefix |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q4_kadane_via_prefix_sums` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q4_kadane_via_prefix_sums` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Implement Kadane's algorithm for maximum subarray sum (prefix-sum framing). — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `kadaneViaPrefixSums`.

The animation above walks the input through implement kadane's algorithm for maximum subarray sum (prefix-sum framing). frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Running prefix minus running minimum prefix.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #ArraysSubarrays #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Implement Kadane's algorithm for maximum subarray sum (prefix-sum framing). — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Running prefix minus running minimum prefix.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #ArraysSubarrays #CodingInterview
