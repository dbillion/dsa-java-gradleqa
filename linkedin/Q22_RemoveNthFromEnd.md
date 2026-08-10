# Q22 — Remove nth from end

> Interview Question · Topic: **LinkedLists** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q22_RemoveNthFromEnd](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q22_RemoveNthFromEnd.gif)

## 2. How it works (diagram)

![Q22_removeNthFromEnd](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q22_removeNthFromEnd.png)

## 3. The function

```java
public static class ListNode {
        int val; ListNode next;
        ListNode(int v) { this.val = v; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var h = new Algorithms.ListNode(1); h.next = new Algorithms.ListNode(2); h.next.next = new Algorithms.ListNode(3);
 var r = Algorithms.removeNthFromEnd(h, 2);
 assertEquals(1, r.val); assertEquals(3, r.next.val);
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | gap of n between two pointers, one pass |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q22_remove_nth_from_end` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q22_remove_nth_from_end` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Remove nth from end — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `ListNode`.

The animation above walks the input through remove nth from end frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Gap of n between two pointers, one pass.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #LinkedLists #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Remove nth from end — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Gap of n between two pointers, one pass.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #LinkedLists #CodingInterview
