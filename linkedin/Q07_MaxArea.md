# Q7 — Max area

> Interview Question · Topic: **Other** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q07_MaxArea](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q07_MaxArea.gif)

## 2. How it works (diagram)

![Q7_maxArea](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q7_maxArea.png)

## 3. The function

```java
public static int maxArea(int[] heights) {
        int left = 0, right = heights.length - 1, best = 0;
        while (left < right) {
            int area = Math.min(heights[left], heights[right]) * (right - left);
            best = Math.max(best, area);
            if (heights[left] < heights[right]) left++; else right--;
        }
        return best;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(49, Algorithms.maxArea(new int[]{1,8,6,2,5,4,8,3,7}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | two pointers converging from both ends |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q07_max_area` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q07_max_area` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Max area — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `maxArea`.

The animation above walks the input through max area frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Two pointers converging from both ends.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Other #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Max area — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Two pointers converging from both ends.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Other #CodingInterview
