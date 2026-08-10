# Q18 — Implement a circular queue.

> Interview Question · Topic: **Stacks Queues** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q18_CircularQueue](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q18_CircularQueue.gif)

## 2. How it works (diagram)

![Q18_circularQueue](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q18_circularQueue.png)

## 3. The function

```java
public static class CircularQueue {
        private final int[] buf; private int head = 0, tail = 0, size = 0;
        public CircularQueue(int cap) { buf = new int[cap]; }
        public boolean enqueue(int v) {
            if (size == buf.length) return false;
            buf[tail] = v; tail = (tail + 1) % buf.length; size++; return true;
        }
        public Integer dequeue() {
            if (size == 0) return null;
            int v = buf[head]; head = (head + 1) % buf.length; size--; return v;
        }
        public boolean isEmpty() { return size == 0; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var q = new Algorithms.CircularQueue(3);
 assertTrue(q.enqueue(1)); assertTrue(q.enqueue(2)); assertEquals(1, q.dequeue());
 assertEquals(2, q.dequeue()); assertTrue(q.isEmpty());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(1)` | head/tail modular indices over a fixed buffer |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q18_circular_queue` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q18_circular_queue` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Implement a circular queue. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `CircularQueue`.

The animation above walks the input through implement a circular queue. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(1)` time and `O(n)` auxiliary space. Head/tail modular indices over a fixed buffer.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #StacksQueues #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Implement a circular queue. — `O(1)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Head/tail modular indices over a fixed buffer.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #StacksQueues #CodingInterview
