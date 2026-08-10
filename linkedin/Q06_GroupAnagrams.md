# Q6 — Group anagrams

> Interview Question · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q06_GroupAnagrams](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q06_GroupAnagrams.gif)

## 2. How it works (diagram)

![Q6_groupAnagrams](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q6_groupAnagrams.png)

## 3. The function

```java
public static List<List<String>> groupAnagrams(String[] words) {
        return new ArrayList<>(Arrays.stream(words)
                .collect(Collectors.groupingBy(w -> w.chars().sorted()
                        .collect(StringBuilder::new, (sb, c) -> sb.append((char) c), StringBuilder::append).toString()))
                .values());
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var groups = Algorithms.groupAnagrams(new String[]{"eat","tea","tan","ate","nat","bat"});
 assertEquals(3, groups.size());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n * k log k)` | n words of length k, each sorted into a bucket key |
| Space | `O(n * k)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q6_group_anagrams` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q6_group_anagrams` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Group anagrams — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `groupAnagrams`.

The animation above walks the input through group anagrams frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n * k log k)` time and `O(n * k)` auxiliary space. N words of length k, each sorted into a bucket key.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Group anagrams — `O(n * k log k)` time, `O(n * k)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. N words of length k, each sorted into a bucket key.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
