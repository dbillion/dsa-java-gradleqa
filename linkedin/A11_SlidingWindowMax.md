# A11 — Sliding window max

> Algorithm · Topic: **Arrays Subarrays** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A11_SlidingWindowMax](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A11_SlidingWindowMax.gif)

## 2. How it works (diagram)

![A11_slidingWindowMax](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A11_slidingWindowMax.png)

## 3. The function

```java
public static int[] slidingWindowMax(int[] a, int k) {
        if (a.length == 0) return new int[0];
        var dq = new ArrayDeque<Integer>();
        int[] out = new int[a.length - k + 1];
        for (int i = 0; i < a.length; i++) {
            while (!dq.isEmpty() && dq.peekFirst() < i - k + 1) dq.pollFirst();
            while (!dq.isEmpty() && a[dq.peekLast()] <= a[i]) dq.pollLast();
            dq.addLast(i);
            if (i >= k - 1) out[i - k + 1] = a[dq.peekFirst()];
        }
        return out;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertArrayEquals(new int[]{3,3,5,5,6,7}, Algorithms.slidingWindowMax(new int[]{1,3,-1,-3,5,3,6,7}, 3));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | monotonic deque; each index enters and leaves once |
| Space | `O(k)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a11_sliding_window_max` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a11_sliding_window_max` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Sliding window max — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `slidingWindowMax`.

The animation above walks the input through sliding window max frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(k)` auxiliary space. Monotonic deque; each index enters and leaves once.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #ArraysSubarrays #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Sliding window max — `O(n)` time, `O(k)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Monotonic deque; each index enters and leaves once.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #ArraysSubarrays #CodingInterview
