# 用双插入刻画排列上的邻接和

**有限维引理。** 令 $F$ 是 $n\ge4$ 枚不同字母的排列上的实函数。选两枚不同字母 $x,y$，将其余字母写成任意一行。行两端及相邻字母间共有 $n-1$ 个空档。定义矩阵 $M$，$M_{ij}$ 是把 $x$ 放到 $i$、$y$ 放到 $j$ 后的 $F$；$i=j$ 时取 $xy$ 与 $yx$ 两种放法的**和**。

考虑以下要求。对每种 $x,y$ 及其余字母的排列，存在一个数 $C$，使所有零和列向量 $s,t$ 都满足
$$
                  s^{\mathsf T} M t=C s^{\mathsf T}t .               \tag{1}
$$
则 (1) 等价于存在有向边权 $w_{ab}$，$a\ne b$，使
$$
 \boxed{\qquad F(\pi)=\sum_{j=1}^{n-1}w_{\pi(j),\pi(j+1)} .\qquad}  \tag{2}
$$
边权唯一。此时 $C$ 恰是删去 $x,y$ 后一行的内部边权和再加 $w_{xy}+w_{yx}$。

由 (2) 推 (1) 时，在不同空档的增量各自独立相加。若两个空档相同，取两种放法之和再减去按不同空档的加法延伸过来的值，恰多出原行边权和及 $w_{xy}+w_{yx}$。这证明所说的系数。证明唯一性时，把左右端点各补一枚固定符号 $0,\infty$，所邻边权一律设为零。在 (2) 中只交换相邻的 $x,y$，左邻为 $a$、右邻为 $b$，则 $xy$ 排列减 $yx$ 排列给
$$
             w_{ax}-w_{ay}+w_{xy}-w_{yx}+w_{yb}-w_{xb}.            \tag{3}
$$
若 $F=0$，比较 $(a,b)$ 与 $(0,b)$ 给 $w_{ax}=w_{ay}$，同理同列元素均相等，故全部边权相等且为零。以下证明充分性。

## 起始的两项

$n=4,5$ 时，用 $e_i-e_0,\ i>0$ 作空档零和空间的基，空档从零编号。记 $R_{ij}=M_{ij}-M_{i0}-M_{0j}+M_{00}$，此处 $i,j>0$。方程为
$$
                 2R_{ij}-(1+\mathbf1_{i=j})R_{11}=0 .
$$
在模 $1009$ 下，两张系数阵的秩依次为 $12,100$，故实数域上的解空间维数至多 $12,20$。由必要性和唯一性，两者都已由 (2) 充满。为明确有限演算，下面是一份完整的整数消去算法。行是一张以排列为列号的稀疏表，每次选最小的非零列消去。

~~~python
from itertools import combinations, permutations

def constraint_rank(n):
    p = 1009
    basis = {}
    for x, y in combinations(range(n), 2):
        tables = {}
        for word in permutations(range(n)):
            base = tuple(u for u in word if u not in (x, y))
            i, j = word.index(x), word.index(y)
            key = (i - int(i > j), j - int(j > i))
            tables.setdefault(base, {}).setdefault(key, []).append(word)
        for table in tables.values():
            for i in range(1, n - 1):
                for j in range(1, n - 1):
                    row = {}
                    for a, b, c in ((i, j, 2), (1, 1, -1 - int(i == j))):
                        for u, v, k in ((0, 0, 1), (a, 0, -1),
                                        (0, b, -1), (a, b, 1)):
                            for w in table[u, v]:
                                row[w] = row.get(w, 0) + c * k
                    row = {w: k % p for w, k in row.items() if k % p}
                    while row:
                        lead = min(row)
                        if lead not in basis:
                            mul = pow(row[lead], -1, p)
                            basis[lead] = {w: k * mul % p for w, k in row.items()}
                            break
                        mul = row[lead]
                        for w, k in basis[lead].items():
                            h = (row.get(w, 0) - mul * k) % p
                            if h:
                                row[w] = h
                            else:
                                row.pop(w, None)
    return len(basis)

assert [constraint_rank(n) for n in (4, 5)] == [12, 100]
~~~

## 一个相邻交换只看两个邻居

设 $n\ge6$，对 $n-1$ 已知结论。记 $D_{xy}$ 为交换相邻字母 $xy$ 的前后之差，符号同 (3)。若另有字母 $z$ 不在这两个位置及它们的直接邻居中，将 $z$ 移到另一个仍不作为直接邻居的位置，$D_{xy}$ 不变。事实上用 $x,z$ 作双插入，$x$ 的两个空档是 $y$ 左右，$z$ 的两个空档与之都不重合，故 (1) 右边为零。这允许各自重排 $axyb$ 外的两段，也允许在两段间搬动字母。若有一个邻居是端点符号，则在另一段内部重排即可。所以差只依赖两邻居，记成 $D_{xy}(a,b)$。

固定最后一枚字母 $z$，在余下 $n-1$ 枚上仍有 (1)，因为可只用 $z$ 以前的空档。由归纳，在这些字母上已有一张表示本限制的边权表 $w^{[z]}$。因此对不同于 $z$ 的四枚不同字母有
$$
       D_{xy}(a,b)-D_{xy}(0,b)
                                  =w^{[z]}_{ax}-w^{[z]}_{ay}.
$$
比较两种 $b$ 时可以选出同时避开它们及 $a,x,y$ 的 $z$，所以左边与 $b$ 无关，记成 $p_{xy}(a)$。固定第一枚字母同理得
$$
        D_{xy}(a,b)-D_{xy}(a,\infty)=q_{xy}(b),
$$
与 $a$ 无关。对每对 $x,y$，$D_{xy}(a,\infty)-p_{xy}(a)$ 与 $D_{xy}(0,b)-q_{xy}(b)$ 在 $a\ne b$ 时相等，故均为常数 $\kappa_{xy}$。规定 $p_{xy}(0)=q_{xy}(\infty)=0$，即有
$$
          D_{xy}(a,b)=p_{xy}(a)+q_{xy}(b)+\kappa_{xy}.              \tag{4}
$$

## 合成整张边权表

要求同时解
$$
            w_{ax}-w_{ay}=p_{xy}(a),\qquad
            w_{yb}-w_{xb}=q_{xy}(b) .
$$
每一行的所有差先后相加相容，因对三列选公共的末字母 $z$ 后，可用 $w^{[z]}$ 计算；同理每列可选公共首字母。对四枚不同字母，另选共同末字母 $z$，有
$$
       p_{xy}(a)-p_{xy}(b)
            =D_{ab}(0,y)-D_{ab}(0,x)=q_{ab}(y)-q_{ab}(x).          \tag{5}
$$
第一个等号的两边都能用 $w^{[z]}$ 算出，展开即是同一个矩形差。

先按行选解，余下每行只缺一个加数。由 (5)，任意两行的加数之差可以从任一公共列求得，结果一致。三行总有公共列，故这些差可相加，所有加数能同时选定。这样得到所求的 $w$。

从 $F$ 中减去这张表的邻接和。余下的函数仍有 (1)，每个 $xy$ 交换之差由 (4) 变成与两邻居无关的常数 $c_{xy}=-c_{yx}$。于是余函数是常数加
$$
                       \sum_{x<y} c_{xy}\mathbf1_{\{x\text{ 在 }y\text{ 前}\}},
$$
因两边在每次相邻交换中的差相同。对这个函数作 $x,y$ 双插入，暂时去掉只涉及 $x,y$ 这一对的项。其余值是空档行函数加列函数，只有同档取和时多出一次本值。被去掉的那一项在矩阵中与转置相加为常数矩阵，在对角上也如此。故 (1) 对称部分要求上述多出的一次本值在每个空档都相同。确实一个对角矩阵限制在零和空间为标量型时，任意两个对角元的和都相同；至少三个空档便已足够。因此共同空档越过字母 $z$ 时有 $c_{xz}+c_{yz}=0$。固定 $z$，其它至少三枚字母可两两取用，故这些常数全为零。最后剩余常数平均加到每条边即得 (2)。

上述代数同样适用于有限个局部有限有号测度，按测试函数逐项使用即可。由唯一性，恢复边权是排列值表上一个固定的线性映射。
