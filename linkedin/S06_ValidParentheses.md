# Q13 — Is valid parentheses

> Core Algorithm · Topic: **Stacks Queues** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S06_ValidParentheses](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S06_ValidParentheses.gif)

## 2. How it works (diagram)

![Q13_isValidParentheses](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q13_isValidParentheses.png)

## 3. The function

```java
public static boolean isValidParentheses(String s) {
        var stack = new ArrayDeque<Character>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') stack.push(c);
            else if (stack.isEmpty() || !matches(stack.pop(), c)) return false;
        }
        return stack.isEmpty();
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertTrue(Algorithms.isValidParentheses("()[]{}"));
 assertFalse(Algorithms.isValidParentheses("(]"));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | stack depth is worst-case the whole input |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s06_valid_parentheses` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s06_valid_parentheses` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Is valid parentheses — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `isValidParentheses`.

The animation above walks the input through is valid parentheses frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(n)` auxiliary space. Stack depth is worst-case the whole input.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #StacksQueues #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Is valid parentheses — `O(n)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Stack depth is worst-case the whole input.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #StacksQueues #CodingInterview
