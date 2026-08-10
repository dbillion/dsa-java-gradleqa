# Q25 — Is same tree

> Interview Question · Topic: **Trees** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q25_IsSameTree](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q25_IsSameTree.gif)

## 2. How it works (diagram)

![Q25_isSameTree](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q25_isSameTree.png)

## 3. The function

```java
public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
Algorithms.TreeNode a = new Algorithms.TreeNode(1); a.left = new Algorithms.TreeNode(2);
 Algorithms.TreeNode b = new Algorithms.TreeNode(1); b.left = new Algorithms.TreeNode(2);
 assertTrue(Algorithms.isSameTree(a, b));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | lockstep recursion, stops at the first mismatch |
| Space | `O(h)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q25_is_same_tree` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q25_is_same_tree` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Is same tree — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `TreeNode`.

The animation above walks the input through is same tree frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(h)` auxiliary space. Lockstep recursion, stops at the first mismatch.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Trees #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Is same tree — `O(n)` time, `O(h)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Lockstep recursion, stops at the first mismatch.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Trees #CodingInterview
