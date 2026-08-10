# Q20 — Detect a cycle in a linked list.

> Interview Question · Topic: **LinkedLists** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q20_HasCycle](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q20_HasCycle.gif)

## 2. How it works (diagram)

![Q20_hasCycle](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q20_hasCycle.png)

## 3. The function

```java
public static class ListNode {
        int val; ListNode next;
        ListNode(int v) { this.val = v; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var a = new Algorithms.ListNode(1); a.next = new Algorithms.ListNode(2); a.next.next = a;
 assertTrue(Algorithms.hasCycle(a));
 var b = new Algorithms.ListNode(1); b.next = new Algorithms.ListNode(2);
 assertFalse(Algorithms.hasCycle(b));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | Floyd tortoise-and-hare pointers |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q20_has_cycle` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q20_has_cycle` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Detect a cycle in a linked list. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `ListNode`.

The animation above walks the input through detect a cycle in a linked list. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Floyd tortoise-and-hare pointers.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #LinkedLists #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Detect a cycle in a linked list. — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Floyd tortoise-and-hare pointers.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #LinkedLists #CodingInterview
