# Sampled Impossible Questions (row-group robust)


## File: `codegen__deduped_leetcode2k_2.4k.parquet`  (usable_rows=307)

- Detected question column: `query`


### Example 1

```text
You are an expert Python programmer. You will be given a question (problem specification) and will generate a correct Python program that matches the specification and passes all tests. ### Question: There are two types of persons: The good person: The person who always tells the truth. The bad person: The person who might tell the truth and might lie. You are given a 0-indexed 2D integer array statements of size n x n that represents the statements made by n people about each other. More ...
```

### Example 2

```text
You are an expert Python programmer. You will be given a question (problem specification) and will generate a correct Python program that matches the specification and passes all tests. ### Question: You are an ant tasked with adding n new rooms numbered 0 to n-1 to your colony. You are given the expansion plan as a 0-indexed integer array of length n, prevRoom, where prevRoom[i] indicates that you must build room prevRoom[i] before building room i, and these two rooms must be connected ...
```

### Example 3

```text
You are an expert Python programmer. You will be given a question (problem specification) and will generate a correct Python program that matches the specification and passes all tests. ### Question: You are given a string s and a positive integer k. Select a set of non-overlapping substrings from the string s that satisfy the following conditions: The length of each substring is at least k. Each substring is a palindrome. Return the maximum number of substrings in an optimal selection. A ...
```

### Example 4

```text
You are an expert Python programmer. You will be given a question (problem specification) and will generate a correct Python program that matches the specification and passes all tests. ### Question: You are given four integers minLength, maxLength, oneGroup and zeroGroup. A binary string is good if it satisfies the following conditions: The length of the string is in the range [minLength, maxLength]. The size of each block of consecutive 1's is a multiple of oneGroup. For example in a ...
```

### Example 5

```text
You are an expert Python programmer. You will be given a question (problem specification) and will generate a correct Python program that matches the specification and passes all tests. ### Question: Given two strings s and t, find the number of ways you can choose a non-empty substring of s and replace a single character by a different character such that the resulting substring is a substring of t. In other words, find the number of substrings in s that differ from some substring in t by ...
```

## File: `codegen__deduped_livecodebench_599.parquet`  (usable_rows=183)

- Detected question column: `problem`


### Example 1

```text
You are given a strip of paper $s$ that is $n$ cells long. Each cell is either black or white. In an operation you can take any $k$ consecutive cells and make them all white. Find the minimum number of operations needed to remove all black cells. Input The first line contains a single integer $t$ ($1 \leq t \leq 1000$) — the number of test cases. The first line of each test case contains two integers $n$ and $k$ ($1 \leq k \leq n \leq 2 \cdot 10^5$) — the length of the paper and the integer ...
```

### Example 2

```text
There are N competitive programmers numbered person 1, person 2, \ldots, and person N. There is a relation called superiority between the programmers. For all pairs of distinct programmers (person X, person Y), exactly one of the following two relations holds: "person X is stronger than person Y" or "person Y is stronger than person X." The superiority is transitive. In other words, for all triplets of distinct programmers (person X, person Y, person Z), it holds that: - if person X is ...
```

### Example 3

```text
You are given a 0-indexed integer array nums and an integer k. In one operation, you can pick any index i of nums such that 0 <= i < nums.length - 1 and replace nums[i] and nums[i + 1] with a single occurrence of nums[i] & nums[i + 1], where & represents the bitwise AND operator. Return the minimum possible value of the bitwise OR of the remaining elements of nums after applying at most k operations. Example 1: Input: nums = [3,5,3,2,7], k = 2 Output: 3 Explanation: Let's do the following ...
```

### Example 4

```text
There are H \times W cookies in H rows and W columns. The color of the cookie at the i-row from the top and j-th column from the left is represented by a lowercase English letter c_{i,j}. We will perform the following procedure. 1. For each row, perform the following operation: if there are two or more cookies remaining in the row and they all have the same color, mark them. 2. For each column, perform the following operation: if there are two or more cookies remaining in the column and they ...
```

### Example 5

```text
There are N items. Each of these is one of a pull-tab can, a regular can, or a can opener. The i-th item is described by an integer pair (T_i, X_i) as follows: - If T_i = 0, the i-th item is a pull-tab can; if you obtain it, you get a happiness of X_i. - If T_i = 1, the i-th item is a regular can; if you obtain it and use a can opener against it, you get a happiness of X_i. - If T_i = 2, the i-th item is a can opener; it can be used against at most X_i cans. Find the maximum total happiness ...
```

## File: `codegen__deduped_primeintellect_9.6k.parquet`  (usable_rows=4438)

- Detected question column: `problem`


### Example 1

```text
Solve the following coding problem using the programming language python: You are given an array a consisting of positive integers and q queries to this array. There are two types of queries: * 1 l r x — for each index i such that l ≤ i ≤ r set ai = x. * 2 l r — find the minimum among such ai that l ≤ i ≤ r. We decided that this problem is too easy. So the array a is given in a compressed form: there is an array b consisting of n elements and a number k in the input, and before all queries a ...
```

### Example 2

```text
Solve the following coding problem using the programming language python: In this Kata, you will be given a number and your task will be to rearrange the number so that it is divisible by `25`, but without leading zeros. Return the minimum number of digit moves that are needed to make this possible. If impossible, return `-1` ( `Nothing` in Haskell ). For example: More examples in test cases. Good luck! Write your solution by modifying this code: ```python def solve(n): ``` Your solution ...
```

### Example 3

```text
Solve the following coding problem using the programming language python: You are given a number k and a string s of length n, consisting of the characters '.' and '*'. You want to replace some of the '*' characters with 'x' characters so that the following conditions are met: * The first character '*' in the original string should be replaced with 'x'; * The last character '*' in the original string should be replaced with 'x'; * The distance between two neighboring replaced characters 'x' ...
```

### Example 4

```text
Solve the following coding problem using the programming language python: SmallR is an archer. SmallR is taking a match of archer with Zanoes. They try to shoot in the target in turns, and SmallR shoots first. The probability of shooting the target each time is $\frac{a}{b}$ for SmallR while $\frac{c}{d}$ for Zanoes. The one who shoots in the target first should be the winner. Output the probability that SmallR will win the match. -----Input----- A single line contains four integers $a, b, ...
```

### Example 5

```text
Solve the following coding problem using the programming language python: On a two-dimensional plane, there are N red points and N blue points. The coordinates of the i-th red point are (a_i, b_i), and the coordinates of the i-th blue point are (c_i, d_i). A red point and a blue point can form a friendly pair when, the x-coordinate of the red point is smaller than that of the blue point, and the y-coordinate of the red point is also smaller than that of the blue point. At most how many ...
```

## File: `codegen__deduped_taco_11.1k.parquet`  (usable_rows=4097)

- Detected question column: `question`


### Example 1

```text
An L-shape is a figure on gridded paper that looks like the first four pictures below. An L-shape contains exactly three shaded cells (denoted by *), which can be rotated in any way. You are given a rectangular grid. Determine if it contains L-shapes only, where L-shapes can't touch an edge or corner. More formally: Each shaded cell in the grid is part of exactly one L-shape, and no two L-shapes are adjacent by edge or corner. For example, the last two grids in the picture above do not ...
```

### Example 2

```text
Read problem statement in Mandarin chinese and Vietnamese. Suzumo is the coach of the ChefLand OI team. Physical condition is very important in any olympiad, so he wants to make the children run a bit as a warmup. The team consists of $N$ children numbered $1$ through $N$ standing at some positions on the $x$-axis. For each valid $i$, the initial $x$-coordinate of the $i$-th kid is $x_{i}$, the running velocity of the $i$-th kid is constant and equal to $v_{i}$. Suzumo wants to assign a ...
```

### Example 3

```text
------Read problems statements in Hindi, Mandarin chinese , Russian and Vietnamese as well. ------ The structure of the company ShareChat can be described by a simple graph (without multiedges and self-loops) with $N$ vertices numbered $1$ through $N$ and $M$ edges numbered $1$ through $M$. Each vertex of this graph is part of at most one simple cycle. For each edge, you should find the number of simple paths that contain this edge and only contain at most one edge which belongs to a cycle. ...
```

### Example 4

```text
Help Johnny! He can't make his code work! Easy Code Johnny is trying to make a function that adds the sum of two encoded strings, but he can't find the error in his code! Help him!
```

### Example 5

```text
Ilya plays a card game by the following rules. A player has several cards. Each card contains two non-negative integers inscribed, one at the top of the card and one at the bottom. At the beginning of the round the player chooses one of his cards to play it. If the top of the card contains number ai, and the bottom contains number bi, then when the player is playing the card, he gets ai points and also gets the opportunity to play additional bi cards. After the playing the card is discarded. ...
```

## File: `ifbench__fixed_85.6k.parquet`  (usable_rows=32304)

- Detected question column: `key`


### Example 1

```text
ai2-adapt-dev/tulu_v3.9_open_math_2_gsm8k_50k_43444
```

### Example 2

```text
ai2-adapt-dev/tulu_v3.9_open_math_2_gsm8k_50k_37825
```

### Example 3

```text
ai2-adapt-dev/tulu_v3.9_aya_100k_57546
```

### Example 4

```text
ai2-adapt-dev/tulu_v3.9_table_gpt_5k_692
```

### Example 5

```text
ai2-adapt-dev/no_robots_converted_3462
```

## File: `logic__arcagi1_297.parquet`  (usable_rows=56)

- Detected question column: `data_source`


### Example 1

```text
simulation__arcagi1
```

### Example 2

```text
simulation__arcagi1
```

### Example 3

```text
simulation__arcagi1
```

### Example 4

```text
simulation__arcagi1
```

### Example 5

```text
simulation__arcagi1
```

## File: `logic__arcagi2_653.parquet`  (usable_rows=146)

- Detected question column: `data_source`


### Example 1

```text
simulation__arcagi2
```

### Example 2

```text
simulation__arcagi2
```

### Example 3

```text
simulation__arcagi2
```

### Example 4

```text
simulation__arcagi2
```

### Example 5

```text
simulation__arcagi2
```

## File: `logic__barc_3.4k.parquet`  (usable_rows=675)

- Detected question column: `source`


### Example 1

```text
from common import * import numpy as np from typing import * # concepts: # translation, color change, reflection # description: # In the input you will see a grid with a grey object. # To make the output grid, you should translate the object upwards by 3 pixels and change its color to green. # Additionally, reflect the object horizontally across its vertical midline. def main(input_grid): # Plan: # 1. Find the grey object # 2. Change its color to green # 3. Reflect it horizontally across its ...
```

### Example 2

```text
from common import * import numpy as np from typing import * # concepts: # color transformation, reflection, grid manipulation # description: # In the input, you will see a grid where the central region contains a pattern of colors. # This pattern is surrounded by a border of black pixels. # To create the output, reflect the central pattern vertically and transform the colors based on a predetermined mapping: # - Color.RED -> Color.BLUE # - Color.GREEN -> Color.YELLOW # - Color.BLUE -> ...
```

### Example 3

```text
from common import * import numpy as np from typing import * # concepts: # symmetries, rotation, downscaling # description: # In the input you will see a grid with a few random colored pixels of patterns. # To make the output, you should rotate the pattern 180 degrees around the center pixel, # then downscale the entire pattern by half. The center pixel is the same color as the pixel in the top left corner. def main(input_grid): # Step 1: Find the center pixel and its color center_x, ...
```

### Example 4

```text
from common import * import numpy as np from typing import * # concepts: # reordering, color detection # description: # The input grid is filled with various colors. To create the output grid, reorder the colors in the grid from darkest to lightest. # Each color has a predefined "darkness" value, and the output should reflect this order. # Define darkness values for each color darkness_values = { Color.BLACK: 0, Color.BLUE: 1, Color.GREEN: 2, Color.YELLOW: 3, Color.ORANGE: 4, Color.RED: 5, ...
```

### Example 5

```text
from common import * import numpy as np from typing import * # concepts: # rotation, color inversion # description: # In the input, you will see a grid with a pattern of colored pixels. # To make the output, rotate the pattern 180 degrees and invert all the colors. def main(input_grid): # Step 1: Rotate the input grid 180 degrees rotated_grid = np.rot90(input_grid, 2) # Step 2: Invert the colors inverted_grid = np.full_like(rotated_grid, Color.BLACK) # Create a black grid of the same shape ...
```

## File: `logic__graph_logical_dataset_1.4k.parquet`  (usable_rows=2)

- Detected question column: `id`


### Example 1

```text
1429
```

### Example 2

```text
1406
```

## File: `logic__ordering_puzzle_dataset_2.9k.parquet`  (usable_rows=439)

- Detected question column: `instruction`


### Example 1

```text
Solve the following puzzle to determine the order of the people from left to right. The people are Ananya, Paulo, Ling, Luis, Layla, Amir.
```

### Example 2

```text
Solve the following puzzle to determine the order of the people from left to right. The people are Liam, Amara, Wei, Chioma, Ananya.
```

### Example 3

```text
Solve the following puzzle to determine the order of the people from left to right. The people are Chioma, Kofi, Nia.
```

### Example 4

```text
Solve the following puzzle to determine the order of the people from left to right. The people are Priya, Mateo, Miguel, Chioma, Sakura, Jamal.
```

### Example 5

```text
Solve the following puzzle to determine the order of the people from left to right. The people are Fatima, Noah, Sakura, Santiago, Omar, Ling.
```

## File: `logic__reasoning_gym_40.6k.parquet`  (usable_rows=3716)

- Detected question column: `data_source`


### Example 1

```text
reasoning_gym
```

### Example 2

```text
reasoning_gym
```

### Example 3

```text
reasoning_gym
```

### Example 4

```text
reasoning_gym
```

### Example 5

```text
reasoning_gym
```

## File: `logic__synlogic_12.1k.parquet`  (usable_rows=1234)

- Detected question column: `data_source`


### Example 1

```text
synlogic_minesweeper
```

### Example 2

```text
synlogic_time_sequence
```

### Example 3

```text
synlogic_wordscapes
```

### Example 4

```text
synlogic_dyck_language_errors
```

### Example 5

```text
synlogic_dyck_language_errors
```

## File: `logic__zebra_puzzle_dataset_5.0k.parquet`  (usable_rows=2914)

- Detected question column: `instruction`


### Example 1

```text
Solve the following puzzle where you are given 6 objects and their attributes like job, nationality etc. The list of attributes and their unique values are: Hobby: chess, collecting, reading, rock-climbing, woodworking, writing Music-Genre: ambient, classical, country, house, jazz, soul Nationality: chinese, indian, japanese, malaysian, nigerian, thai Sport: basketball, golf, sailing, volleyball, water-polo, weightlifting. The goal is to determine the correct attribute for each object based ...
```

### Example 2

```text
Solve the following puzzle where you are given 3 objects and their attributes like job, nationality etc. The list of attributes and their unique values are: Hobby: drawing, puzzles, sudoku Job: librarian, mechanic, writer Nationality: british, french, japanese Pet: goldfish, pony, turtle Transport: bike, bus, subway. The goal is to determine the correct attribute for each object based on the provided clues.
```

### Example 3

```text
Solve the following puzzle where you are given 10 objects and their attributes like job, nationality etc. The list of attributes and their unique values are: Beverage: coffee, iced-tea, juice, lemonade, milk, mirinda, soy-milk, sprite, tea, water Food: broccoli, corn, cranberry, kiwi, nectarine, papaya, peach, plum, pumpkin, zucchini Hobby: board-games, chess, collecting, dancing, drawing, gardening, magic-tricks, puzzles, rock-climbing, traveling Job: accountant, bartender, coach, ...
```

### Example 4

```text
Solve the following puzzle where you are given 7 objects and their attributes like job, nationality etc. The list of attributes and their unique values are: Beverage: 7up, almond-milk, coffee, cola, lemonade, tea, water Food: asparagus, avocado, banana, blueberry, lime, onion, plum Hobby: camping, cooking, dancing, drawing, filmmaking, magic-tricks, puzzles Job: analyst, doctor, dressmaker, engineer, freelancer, photographer, project-manager Music-Genre: blues, classical, folk, funk, pop, ...
```

### Example 5

```text
Solve the following puzzle where you are given 7 objects and their attributes like job, nationality etc. The list of attributes and their unique values are: Beverage: cola, fanta, iced-tea, lemonade, mirinda, tea, water Food: asparagus, eggplant, mango, orange, pomegranate, potato, radish Job: analyst, journalist, librarian, musician, nurse, software-developer, teacher Movie-Genre: adventure, crime, fantasy, satire, spy, superhero, time-travel Music-Genre: blues, classical, country, d&b, ...
```

## File: `math__combined_118.2k.part1.parquet`  (usable_rows=9068)

- Detected question column: `source`


### Example 1

```text
None
```

### Example 2

```text
None
```

### Example 3

```text
None
```

### Example 4

```text
None
```

### Example 5

```text
None
```

## File: `math__combined_118.2k.part2.parquet`  (usable_rows=11048)

- Detected question column: `source`


### Example 1

```text
None
```

### Example 2

```text
None
```

### Example 3

```text
None
```

### Example 4

```text
None
```

### Example 5

```text
None
```

## File: `omni_math_4.43k.parquet`  (usable_rows=435)

- Detected question column: `data_source`


### Example 1

```text
math_omni
```

### Example 2

```text
math_omni
```

### Example 3

```text
math_omni
```

### Example 4

```text
math_omni
```

### Example 5

```text
math_omni
```

## File: `simulation__codeio_fixed_12.1k.parquet`  (usable_rows=6658)

- Detected question column: `funcname`


### Example 1

```text
main_solution
```

### Example 2

```text
main_solution
```

### Example 3

```text
main_solution
```

### Example 4

```text
main_solution
```

### Example 5

```text
main_solution
```

## File: `table__hitab_7.4k.parquet`  (usable_rows=1157)

- Detected question column: `question`


### Example 1

```text
how many percentage points were the remaining r&d expenditures divided in experimental development?
```

### Example 2

```text
how many rushing yards did michael vick have in the 2006 season?
```

### Example 3

```text
in 2011, what was the census agglomerations (cas) with the largest numbers of aboriginal females were prince albert?
```

### Example 4

```text
which group of people were accused of sexual assault (levels 1, 2 and 3) far less frequently? males or females?
```

### Example 5

```text
among workers with lower literacy skills,who had a significantly greater probability of being overqualified,graduates of social science, business and law programs or their lower-skilled counterparts in stem programs.
```