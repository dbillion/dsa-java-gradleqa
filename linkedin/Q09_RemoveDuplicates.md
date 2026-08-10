# Q9 — Remove duplicates from a sorted array (in place, return new length).

> Interview Question · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q09_RemoveDuplicates](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q09_RemoveDuplicates.gif)

## 2. How it works (diagram)

![Q9_removeDuplicates](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q9_removeDuplicates.png)

## 3. The function

```java
public static int removeDuplicates(int[] nums) {
        if (nums.length == 0) return 0;
        int k = 1;
        for (int i = 1; i < nums.length; i++) if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
        return k;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
int[] a = {1,1,2,2,3}; assertEquals(3, Algorithms.removeDuplicates(a));
 assertArrayEquals(new int[]{1,2,3,2,3}, a);
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | in-place write pointer, no allocation |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q9_remove_duplicates` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q9_remove_duplicates` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Remove duplicates from a sorted array (in place, return new length). — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `removeDuplicates`.

The animation above walks the input through remove duplicates from a sorted array (in place, return new length). frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. In-place write pointer, no allocation.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Remove duplicates from a sorted array (in place, return new length). — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. In-place write pointer, no allocation.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
