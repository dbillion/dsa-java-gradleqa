# Q19 — Reverse list

> Core Algorithm · Topic: **LinkedLists** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S07_ReverseLinkedList](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S07_ReverseLinkedList.gif)

## 2. How it works (diagram)

![Q19_reverseList](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q19_reverseList.png)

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
 var r = Algorithms.reverseList(h);
 assertEquals(3, r.val); assertEquals(2, r.next.val); assertEquals(1, r.next.next.val);
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | iterative pointer rewiring, no extra nodes |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s07_reverse_list` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s07_reverse_list` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Reverse list — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `ListNode`.

The animation above walks the input through reverse list frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Iterative pointer rewiring, no extra nodes.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #LinkedLists #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Reverse list — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Iterative pointer rewiring, no extra nodes.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #LinkedLists #CodingInterview
