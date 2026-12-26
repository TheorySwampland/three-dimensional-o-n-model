# 固定中心异常要求原自由立方体自身有慢模

**研究推导，待复核。** 取 $m_*=0$，固定有限 $N\ge2$。设沿一列 $L\to\infty$，原点固定的普通自由立方体 $\Lambda_L=[-L,L]^3$ 有局部极限 $\eta$，异于[唯一平移不变态](../../../ising-to-o-n/work/continuity/face.md)。以下生成元一律取**原自由立方体**的球面热流，首两个非常数谱值 $\lambda_1,\lambda_2$ 取在整体 $O(N)$ 不变函数中，按重数计。

则沿原列每个充分大的 $L$，有
$$
 \boxed{\qquad
     \lambda_2\le C\frac{\log^4 L}{L^2}
          \quad\text{或}\quad
     \lambda_1\le \frac C{L^2}\exp(-a L\sqrt{\lambda_2}) .
       \qquad}                                                       \tag{1}
$$
还有一份固定光滑局部测试 $F$ 和距它至少 $L/8$ 的单层测试 $G_L$，均为整体 $O(N)$ 不变函数，满足
$$
    \|F\|_\infty+\|G_L\|_\infty\le C,\qquad
    \|\nabla G_L\|_\infty\le C L,\qquad
    \operatorname{Cov}_{\Lambda_L}(F,G_L)\ge e^{-C\log^2 L}.         \tag{2}
$$
单层测试允许依赖于整层。相比[波估计 (6)、(8)](wave.md#同一张最近邻图上的两谱限制)，(1) 多付两次对数，得到的图完全固定。

## 半格反射与删层

$\eta$ 在所有过原点的坐标面反射下不变。若每个相应的正半格面也给反射不变，则由两次反射得到各坐标平移不变，矛盾。因此重命名坐标后可设 $\eta$ 不在 $z=-1/2$ 的反射 $\vartheta$ 下不变。由连续柱测试的光滑逼近、反射作差及对整体正交群平均，存在固定光滑不变柱测试 $F_0$ 满足
$$
        F_0\circ\vartheta=-F_0,\qquad
          \|F_0\|_\infty\le1,\qquad \eta F_0>0 .
$$
在同一横截面 $[-L,L]^2$ 上，记 $P$ 为原立方体律，$Q$ 为删除最上面一整层后的自由柱律，纵向范围 $[-L,L-1]$。由反射，充分大时 $Q F_0=0$，而 $P F_0\ge\delta>0$。

对 $U_j=\{z\le j\}$，可在 $L/5\le j\le L/3$ 选到确定层号，使
$$
                  D(Q_{U_j}\Vert P_{U_j})\le C\log^2 L .           \tag{3}
$$
验证如下。用[真实路径作用](../../../ising-to-o-n/work/center-kernel/action.md#二固定边缘后的精确极小)中的正转移 $T$，已除以首值，写 $Z_n=\langle b,T^n b\rangle$，$p_j$ 为 $Q$ 的第 $j$ 层边缘。$Q$ 的总步数为 $n=2L-1$。取 $r=\lfloor L/2\rfloor$，第 $-1-r$ 层与第 $r$ 层的边缘因反射相同。把它们之间的 $2r+1$ 步在边缘表中删除，首尾合并。由该文 (7) 的极小值公式，删去的段所节约的非负作用至多为
$$
       \log Z_{n-2r-1}-\log Z_n\le C L\log^2 L ,
$$
其中用[普通自由柱的端部上界 (1)](../../../ising-to-o-n/work/ising-ii/center.md#结论)。该段内各中间层的 $V(p_j)$ 之和至多为所节约的作用，故可按要求选到 $V(p_j)\le C\log^2 L$。

在同一层重复一次 $p_j$，插入[最优一步自耦合](../../../ising-to-o-n/work/center-kernel/action.md#一配平和单层代价)的条件核。其前后仍用 $Q$ 的真实转移，形成长度 $n+1$ 的试验律，在 $U_j$ 上恰好是 $Q$。其相对 $P$ 的熵由路径作用公式恰为
$$
             V(p_j)+\log(Z_{n+1}/Z_n)\le V(p_j).
$$
最后用 $T$ 半正定、首值一。限制到 $U_j$ 得到 (3)。

## 在原立方体作测试

两份边缘的密度比 $R=dQ_{U_j}/dP_{U_j}$ 只读第 $j$ 层，因为下方所有作用相同。各点切向梯度 $|\nabla_i\log R|\le2\beta$，从上方的唯一邻点作用求导即可。由 (3) 及 $-x\log x\le1/e$ 在 $0\le x\le1$ 上，有
$$
        Q(\log^+ R)\le C\log^2 L,\qquad
        Q(R>M)\le\delta/8,\qquad
                    M=\exp(C_1\log^2 L)
$$
其中 $C_1$ 充分大。取光滑函数 $g$ 在 $[0,1]$ 上为恒等，$0\le g'\le1$，在 $[2,\infty)$ 上为常数。置 $G_L=g(R/M)$，于是
$$
    0\le R-M G_L\le R\mathbf1_{R>M},\qquad
      |\nabla_i G_L|\le4\beta .
$$
因此 $\operatorname{Cov}_P(-F_0,M G_L)\ge\delta-2Q(R>M)\ge3\delta/4$。取 $F=-F_0$ 得 (2)。

使用[端支撑波估计 (2)、(4)、(5)](wave.md#向量场的波方程)，把所有含 $F$ 的层及下方视为左端，把第 $j$ 层及以上视为右端。距离至少 $L/8$，误差至多为 $C L^4 e^{-a_0 L}$，比 (2) 的下界小。两个读数的标准差乘积有界，且由两条固定边的试函数有 $\lambda_2\le C$。故只要 $L\sqrt{\lambda_2}> C_2\log^2 L$，取 $C_2$ 充分大，按[单图论证](wave.md#同一张最近邻图上的两谱限制)即可把高谱项吸收，得到 (1) 第二个分支。反之得到第一个分支。

这里未排除原立方体以这些速率出现慢模。特别是临界点本身可能已有慢谱，(1) 只给必要条件。
