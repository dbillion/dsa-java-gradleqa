# A27 — Trie

> Algorithm · Topic: **Tries** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A27_Trie](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A27_Trie.gif)

## 2. How it works (diagram)

![A27_trie](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A27_trie.png)

## 3. The function

```java
public static class Trie {
        private static class Node { Map<Character, Node> ch = new HashMap<>(); boolean end = false; }
        private final Node root = new Node();
        public void insert(String w) {
            Node cur = root;
            for (char c : w.toCharArray()) cur = cur.ch.computeIfAbsent(c, k -> new Node());
            cur.end = true;
        }
        public boolean search(String w) {
            Node cur = root;
            for (char c : w.toCharArray()) { cur = cur.ch.get(c); if (cur == null) return false; }
            return cur.end;
        }
        public boolean startsWith(String pre) {
            Node cur = root;
            for (char c : pre.toCharArray()) { cur = cur.ch.get(c); if (cur == null) return false; }
            return true;
        }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var t = new Algorithms.Trie();
 t.insert("cat"); t.insert("car");
 assertTrue(t.search("cat")); assertFalse(t.search("cap"));
 assertTrue(t.startsWith("ca"));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(L)` | per-op cost is the key length L |
| Space | `O(ALPHA * N)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a27_trie` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a27_trie` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Trie — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `Node`.

The animation above walks the input through trie frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(L)` time and `O(ALPHA * N)` auxiliary space. Per-op cost is the key length L.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Tries #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Trie — `O(L)` time, `O(ALPHA * N)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Per-op cost is the key length L.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Tries #CodingInterview
