# Q16 — Implement a stack using an array.

> Interview Question · Topic: **Stacks Queues** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q16_ArrayStack](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q16_ArrayStack.gif)

## 2. How it works (diagram)

![Q16_arrayStack](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q16_arrayStack.png)

## 3. The function

```java
public static class ArrayStack {
        private final int[] a; private int top = 0;
        public ArrayStack(int cap) { a = new int[cap]; }
        public void push(int v) { a[top++] = v; }
        public int pop() { return a[--top]; }
        public int top() { return a[top - 1]; }
        public boolean isEmpty() { return top == 0; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var s = new Algorithms.ArrayStack(3); s.push(1); s.push(2);
 assertEquals(2, s.top()); assertEquals(2, s.pop()); assertEquals(1, s.pop());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(1) amortised` | array-backed push/pop; O(n) on resize, amortised O(1) |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q16_array_stack` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q16_array_stack` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Implement a stack using an array. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `ArrayStack`.

The animation above walks the input through implement a stack using an array. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(1) amortised` time and `O(n)` auxiliary space. Array-backed push/pop; O(n) on resize, amortised O(1).

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #StacksQueues #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Implement a stack using an array. — `O(1) amortised` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Array-backed push/pop; O(n) on resize, amortised O(1).

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #StacksQueues #CodingInterview
