# 同时比较底边和全部段的接入

**有限图推导，待复核。** 给定[切开的若干段](../arrival/segment.md#未拼回的段)及其逐点时间，固定其余真实轴，留下两根轴的角度。下面把两轴振幅的格条件用到任意多份段接入试验，包括两根轴给**同一个编号**的非物理实验。关键是访问端振幅增加时，单端补开强度反而减小。可以由底边变强同时补偿所有接入标记的损失。

## 单轴比较

取有限铁磁零场 Ising 图。边 $e=vw$ 有系数 $J_e\ge0$，给定绝对值 $r_v\ge0$ 后的边强为 $K_e=J_e r_v r_w$。取底表 $\omega$ 为此耦合的 FK，允许另有一批预先禁止正重数的边，在底表中只按 $1-e^{-K_e}$ 独立开边。这一批不计入抽取其余 FK 的 Ising 图。可用平行边，忽略自边。

给定 $n$ 个非负数组 $T_v^i$，写 $D_i=\{v:T_v^i>0\}$，每个 $i$ 在本次比较中始终占据同一份 $D_i$。对 $e=vw$ 每个方向，例如从 $v$ 向 $w$，独立采用[单端补开](../arrival/union.md#同时实现各子集)。即对每个非空 $B\subset[1,n]$ 取 Poisson 数，强度

$$
      \lambda_{vw,B}= J_e r_w\int_0^\infty
        e^{-r_v^2 t}\prod_{i\in B}(1-e^{-T_v^i t})
                       \prod_{i\notin B}e^{-T_v^i t}
                           \frac{dt}{2\sqrt\pi\,t^{3/2}} .
$$
只要该数非零，就把 $B$ 的全部编号附于 $w$。再给每个点 $v$ 本身附上 $\{i:v\in D_i\}$。令 $I_v$ 为 $\omega$ 中 $v$ 所在块全部点的附号之并。则有如下随机序

$$
        \boxed{\quad
            r\le r'\quad\Longrightarrow\quad
          (\omega,(I_v)_v)_r\ \preceq\ (\omega,(I_v)_v)_{r'} .
                 \quad}                                             \tag{1}
$$
两侧次序都为逐项包含。特别对任意 $S$，接入读数
$$
       U_v(S)=\left(r_v^2+\sum_{i\in S}T_v^i\right)^{1/2}
                         \mathbf1_{\{I_v\cap S\ne\varnothing\}}
$$
可以同时比较。这里没有要求补开 Poisson 数本身也按相同方向比较。

## 闭边条件下的一份导数

取有界不减测试 $F(\omega,(I_v)_v)$。考察一条边 $e$，对其余底边给定状态 $\xi$，给定全部 Poisson 标记，记 $F_0,F_1$ 为这条边强制闭合和打开时的值。则 $F_1\ge F_0$。底边的条件开放概率 $q_e$ 满足

$$
             \partial_{K_e}q_e\ge 1-q_e .
$$
确实，若两端在其余 FK 边中已连接，则 $q_e=1-e^{-2K_e}$。否则 $q_e=\tanh K_e$。独立补边一类直接取 $q_e=1-e^{-K_e}$。改变 $K_e$ 时 $\xi$ 的边缘也随机不减，由 FK 关于边强的单调性可知。且 $\xi\mapsto (1-q_e)F_0+q_e F_1$ 不减。因此只变底边参数、保持标记强度时，
$$
       \partial_{K_e}\mathbb E F
                \ \ge\ \mathbb E[(1-q_e)(F_1-F_0)] .                \tag{2}
$$
右侧可先对标记和 $\xi$ 平均。

对从 $v$ 向 $w$ 的任意可能标记 $B$，增加一枚此标记对 $F$ 的改变量，在边已开时为零，在闭边时至多 $F_1-F_0$。因为 $B$ 中的每枚编号均已附于 $v$，直接打开边就会把它们给到 $w$ 所在的整块，且不会抹掉其它任何编号。由 Poisson 的加一公式，
$$
        0\le\partial_{\lambda_{vw,B}}\mathbb E F
              \le \mathbb E[(1-q_e)(F_1-F_0)] .                     \tag{3}
$$

现在只增加 $r_v$。先取所有振幅严格正。每条相邻边 $e=vw$ 的底边参数导数是 $J_e r_w$。从 $w$ 送至 $v$ 的标记强度不减，从 $v$ 送至 $w$ 的强度均不增，但有

$$
   -\sum_{B\ne\varnothing}\partial_{r_v}\lambda_{vw,B}
    =J_e r_w\left(1-\frac{r_v}{\sqrt{r_v^2+\sum_iT_v^i}}\right)
    \le J_e r_w .
$$
这是因为总强度等于 $J_e r_w(\sqrt{r_v^2+\sum_iT_v^i}-r_v)$。逐边合并 (2)、(3) 即得导数非负。对含零振幅的情形用连续性，标记的有无只经有限个强度决定，故得 (1)。

## 两根轴的条件比较

在任何有限分量数 $N\ge2$ 的零场铁磁球面图中指定一批普通桥，切去它们以后保留步列及真实时间。也可先在秩一增边图上固定新增重数总数，切开全部新增边。余图按剩余半径取零场球面律，后一情形所有增边只保留独立补开，均符合上节设定。再给出 $X,Y$ 以外的全部真实坐标，用 $\mathcal H$ 记上述条件。余下为逐点平方半径 $d_v$ 已知的圆周图。写 $a_v=(r_v^X)^2$，则 $(r_v^Y)^2=d_v-a_v$。

在同一批段上抽取两轴的底表和接入编号集。对每根轴 $V=X,Y$ 令 $F_V$ 为本轴振幅、底边及各点接入编号集的任意有界不减函数。则
$$
      \boxed{\qquad
         \operatorname{Cov}(F_X,F_Y\mid\mathcal H)\le0 .
                 \qquad}                                           \tag{4}
$$
若把两个读数都取在同一轴，协方差非负。

事实上 $a$ 的条件密度正比于
$$
       Z_{\rm Ising}(\sqrt a)\,Z_{\rm Ising}(\sqrt{d-a})\,
                 \prod_v\frac{1}{\sqrt{a_v(d_v-a_v)}} ,
$$
零半径位置去掉。每份对数配分的混合偏导由 Griffiths 非负，故满足振幅格条件。给定 $a$ 后，两个底边和标记实验相互独立，分别用 (1) 得其条件均值关于 $a$ 一增一减。格条件即给 (4)。同轴的条件协方差本身也非负，因为底 FK 和独立标记正关联，$I_v$ 随二者不减。

例如 $S,T$ 不必互斥。以同样的 $S,T$ 在 $X$ 轴读两份接入量，可得
$$
   \mathbb E[U_v^X(S)U_w^Y(T)\mid\mathcal H]
     \le\mathbb E[U_v^X(S)\mid\mathcal H]\,
             \mathbb E[U_w^X(T)\mid\mathcal H]
     \le\mathbb E[U_v^X(S)U_w^X(T)\mid\mathcal H].
$$
第一步对第二因子还用了对称性。即使 $S=T$ 也可用此式，但在 $v=w$ 时末项包含底表同一块的对角项，不能用[不同底块的交量](../skew/single.md#结论)直接替换。
