# 逐径首达给出的高于二维的分散表

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)、[标准柱曲率界 H](../../os/vector/twist.md)。在[内部覆盖](content.md)的同一几何下，用实际桥的命中率还能强化分散指数，且可逐径指定所用表。这里额外采用 W 以统一记号。

## 任一分隔层

在 $3l<|x|_\infty<6l$ 只有强度至多 $\beta_\chi$ 的格边，允许删弱。内外分别接任意零场铁磁图，外端 $u,v$ 分别在内外两侧，所有 $u\to v$ 路径都须穿过各层。振幅已吸入各边，两端用单位角。记当前图为 $P$，$\Pi$ 为 $u\to v$ 的实际普通桥，质量 $G^P(u,v)$。任取 $4l<t<5l$ 整数。令 $X_t$ 为桥上首个最大模半径为 $t$ 的点，$\nu_t$ 为 $\Pi$ 在 $X_t$ 下的推前，暂不归一。用[小硬端的二荷指数](../smoothing/ladder.md) $\lambda_2>1$。对任意 $0<\sigma<\lambda_2$、
$1\le a\le l$、任意 $y$，
$$
 \boxed{\begin{aligned}
        \nu_t(Q_a(y))&\le C_\sigma(a/l)^\sigma,\\
        \nu_t(\{y\})&\le C b_l .
       \end{aligned}}                                                \tag{1}
$$
可改取该层的最后一点，或按全桥任意可测方式从该层选一点。

只需证明命中 $Q_a(y)$ 的质量有相同上界。只看与第 $t$ 层相交的盒，且可设 $a<l/100$。把这座盒内尚留的角各加同样大小的正场再送到无穷，[实际触及](../winding/replace.md#实际触及)给出
$$
              \Pi\{\gamma\cap Q_a(y)\ne\varnothing\}
                      \le C^P_{Q_a(y)}(u+v).
$$
这一步只用有限图正场比较和真路逐点消耗，未用[正场检验 U](../winding/replace.md)或盒内完整性。右边等于把盒中所有角锁成同一自由角 $b$ 后的 $C^P(u+v-2b)$。取 $R=\lfloor l/4\rfloor$，给定以 $y$ 为心的 $R$ 盒外沿及以外的自旋。用[共同转角 (2)](../wire.md#两张角表的共同转角)的任意角表比较，先全对齐，再由 Ginibre 补满原格，条件下 $b$ 的二荷绝对均值至多是 $W_2(a,R)$，即完整 $R$ 盒中小盒锁成一角，外沿全钉正时的二荷。外端乘积模为一，故得第一式。第二式对单点同样操作，最后改用[中心二荷上界 (1)](../crown.md)，以 $b_l$ 的正规变化比较固定倍率。这里 $b_l$ 为全格轴向二荷二点平方根。

## 整带及任意半径覆盖

记 $A=\{4l<|x|_\infty<5l\}$，$\nu=(l-1)^{-1}\sum_t\nu_t$，则
$$
         \nu(A\cap P)=G^P(u,v),\qquad
         \nu(Q_a(y))\le C_\sigma(a/l)^{1+\sigma},\qquad
         \nu(\{y\})\le C b_l/l .                                   \tag{2}
$$
确实一座 $a$ 盒至多碰 $2a+1$ 层。若 $G^P(u,v)\ge c_0>0$，归一后得到支在 $A\cap P$ 上的一张概率，满足任意预定 $\alpha<1+\lambda_2$ 的[分散条件 (2)](content.md#任意混合半径的覆盖)。特别地
$$
        |A\cap P|\ \ge\ c\,l/b_l,\qquad
        \sum_i(r_i/l)^{1+\sigma}\ge c_\sigma
        \quad\text{只要}\quad
        A\cap P\subseteq\bigcup_i Q_{r_i}(x_i),\quad r_i\ge1 .
                                                                    \tag{3}
$$
若只知两端相对角曲率有正下界，同样结论由[相对角比较 (2)](../../lee/phase/angle.md#定理)给出。逐层有 $|P\cap\partial Q_t|\ge c/b_l$，不需选层。$b_l=l^{-D_2+o(1)}$，故最小格距的点数幂为 $1+D_2$。混合半径式中目前未把 $\lambda_2$ 换成 $D_2$。

回到[两枚幽灵的稀疏环](../pruning/dilute.md#留住两枚幽灵)，取[干净点](content.md#在干净点上试任意分散表) $D_0$。$A\setminus D_0$ 可由 $C N^d$ 座半径 $Cs/N$ 的格盒覆盖。取 $1<\sigma<\lambda_2$，则 (2) 中在 $D_0$ 以外的质量至多 $C N^{d-1-\sigma}$。对 $\nu$ 限于 $D_0$ 再归一，常数只依赖预定几何、$c_0,\sigma$。更具体地，对每个 $0<h<1+\sigma-d$，除去至多 $C N^{d-1-\sigma+h}$ 比例的层，每层在 $D_0$ 外的质量至多 $N^{-h}$，直接对各层用 Markov 即可。[预定表再作分区 (3)–(4)](content.md#分区的次序)适用于这张整带概率，因该处只需某个介于 $d$ 和二之间的指数。

(2) 从每条桥每层选一个点。它没有给出一条桥命中同层其余点的概率下界，也不能用一张图中的首达表代替另一张保留同样端响应的诱导图中的首达表。
