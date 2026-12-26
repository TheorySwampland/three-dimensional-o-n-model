# 两枚有场标记的方向差与对角线上的平方

**研究推导，待复核。** 有限连通铁磁图，$N\ge3$，$h_i T_i$ 为非负轴场，至少一处正。仍用[一阶系统](radial.md)的分组，给定一根横轴 $z$ 上所有绝对值，$r_i=|z_i|$，$t_i=1-r_i^2$。$C_{ij}$ 是给定这些绝对值后 $z_i z_j$ 的均值，$K_{ij}=\mathbb E C_{ij}$。另一组是隐藏的 $N-1$ 维球面模型，半径 $\sqrt{t_i}$，真场 $h_i T_i$，用 $\langle\cdot\rangle_t$ 表其期望，$Y$ 为一根无场轴。下面的平方公式同时读**同一个隐藏图上两枚标记**，保留两条路的相对方向。

## 标号

取确定实表 $\lambda$。令
$$
   m_i=\langle T_i\rangle_t,\qquad
   m_i^\lambda=\sum_a\langle Y_iY_a\rangle_t h_a\lambda_a,\quad
   A_i=m_i^\lambda/m_i,\qquad
   M_{ij}=\langle T_iT_j-Y_iY_j\rangle_t .
$$
在球面配对图中，从 $i$ 加的一枚 $T$ 腿必到一枚场腿，按其端点 $a$ 乘 $\lambda_a$ 后就是 $m_i^\lambda$。从 $i,j$ 各加一枚 $T$ 腿，只留两枚各自到达场腿的项，归一质量是 $M_{ij}$。确实两枚互连的部分就是 $\langle Y_iY_j\rangle_t$。这与[有场的配对表](../../uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)同理。在留下的图中，给 $i$ 所接的场腿乘 $\lambda$，记为 $P_{ij}$。取
$$
        F_{ij}=P_{ij}-P_{ji},\qquad d_{ij}=F_{ij}/M_{ij}.
$$
开立方体内 $m_i,M_{ij}$ 都严格正，可各自沿固定路接一枚场腿。于是 $d_{ii}=0$，$d_{ij}=-d_{ji}$，$|d_{ij}|\le2\|\lambda\|_\infty$。

## 由一点读完整的一行

对每个点 $i$ 有
$$
  \boxed{\qquad
    \sum_k J_{ik}F_{ik}=h_i m_i(\lambda_i-A_i).
    \qquad}                                                         \tag{1}
$$
定义非负代价
$$
      Q_{ij}=h_j m_i(d_{ij}-A_i+\lambda_j)^2+
                     \sum_k J_{jk}M_{ik}(d_{ij}-d_{ik})^2 .
$$
对每个 $i,l$，有
$$
    \boxed{\quad
     \mathbb E M_{il} d_{il}^2+\sum_j\mathbb E C_{jl} Q_{ij}
            =\sum_j h_j\mathbb E C_{jl}m_i(A_i-\lambda_j)^2 .
          \quad}                                                    \tag{2}
$$
于是对给定 $i$，可在右式用任意确定的非负点表平均 $l$。单取 $l=i$，有
$$
 \sum_{k}J_{ik}\mathbb E r_i^2 M_{ik}d_{ik}^2
      +\sum_{j\ne i}\mathbb E C_{ij}Q_{ij}
             =\sum_{j\ne i} h_j\mathbb E C_{ij} m_i(A_i-\lambda_j)^2 .
                                                                     \tag{3}
$$
右端也能取全格的直接上界
$$
  \sum_{j\ne i} h_j\mathbb E C_{ij}m_i(A_i-\lambda_j)^2
                 \le 2\sum_{a,j}h_a h_j K_{ia}K_{ij}
                                                 (\lambda_a-\lambda_j)^2 .
                                                                     \tag{4}
$$

为证 (4)，先以 $A_i$ 的凸组合对平方用 Jensen。得到系数
$$
   \mathbb E C_{ij}\langle Y_iY_a\rangle_t
         =\langle Z_i Z_j Y_i Y_a\rangle \le 2 K_{ij}K_{ia}.
$$
末步用[有场的交叉四腿比较 (5)](../../continuity/charge-mass.md#二有垂直实场的切面与四点)，其中两枚同号点均为 $i$，$Z$ 即可见横轴。这个估计没有利用两臂所到端点的相对方向。

## 径向传递

记 $Z_1(t)$ 为隐藏模型配分乘 $\prod_i t_i^{(N-3)/2}$，$Z_2(t)$ 为可见模型配分乘 $\prod_i(1-t_i)^{-1/2}$。两者的乘积归一化即为 $t$ 的密度。写 $\partial_j=\partial_{t_j}$。在开立方体中，
$$
 \begin{aligned}
      2\partial_j (Z_1 M_{ij})
          &=Z_1\left(h_j m_i+\sum_k J_{jk} M_{ik}\right),\\
      2\partial_j (Z_1 F_{ij})
          &=Z_1\left(h_j m_i(A_i-\lambda_j)
                                  +\sum_k J_{jk}F_{ik}\right),\\
     -2\partial_j(Z_2 C_{jl})
          &=Z_2\left(\delta_{jl}+\sum_k J_{jk} C_{kl}\right).
 \end{aligned}                                                       \tag{5}
$$
首式按[普通标记的径向递推](../../infrared/radius.md#逐坐标输运)直接在指定的 $j$ 腿处用一次。具体地，点 $j$ 上有 $2n$ 条半边和腿，背后的 $t_j$ 次数为 $n+(N-3)/2$。落下的系数 $2n+N-3$ 正是最后一项点分母。拿去 $j$ 腿及其配偶，若配到场腿给 $h_j$，若配到 $jk$ 边的一头则另一头成为 $k$ 上的活动腿。选择副本消去相应阶乘。两枚原插入腿不能互配。第二式在同一运算中保留端点差，配到 $j$ 上的场腿时读 $A_i-\lambda_j$。尽管 $j=i$ 时两个标号位置相同，上面仍只处理其中指定的一枚，另一枚不得动。此时第二行的左端为零，得到 (1)。可见标记递推同理，允许两枚配在一起，故多出 $\delta_{jl}$。

对前两行取平方比的导数，
$$
     2\partial_j(Z_1 M_{ij} d_{ij}^2)
        =Z_1\bigg[h_j m_i(A_i-\lambda_j)^2
                      +\sum_k J_{jk}M_{ik}d_{ik}^2-Q_{ij}\bigg] .
$$
乘 $Z_2 C_{jl}$ 后分部积分，用 (5) 第三行。$t_j=0$ 处 $Z_1 M_{ij}$ 额外带一因子 $t_j$，$t_j=1$ 处 $Z_2 C_{jl}$ 至少按 $\sqrt{1-t_j}$ 消失。各导数忽略有界的比后由 (5) 的有限项正积分控制。故可先在内区分部，再送端点。对 $j$ 求和，$J$ 的对称性消去移动项，即得 (2)。

## 固定第一枚标记的振幅

式 (2) 可**先给定 $r_i$**，等式仍成立。事实上 $j=i$ 的平方比 $Z_1 M_{ii}d_{ii}^2$ 恒为零，根本不必对这个变量分部。源项和 $Q_{ii}$ 相消以外的 $\sum_k J_{ik}M_{ik}d_{ik}^2$ 只用移项。其余位置的分部均与 $r_i$ 无关。因此可在 (3) 两边同时乘 $r_i^{-2}$ 再取期望，给出
$
  \boxed{\quad
    \sum_k J_{ik}\mathbb E M_{ik} d_{ik}^2+
       \sum_{j\ne i}\mathbb E\frac{C_{ij}}{r_i^2}Q_{ij}
     =\sum_{j\ne i}h_j\mathbb E
             \frac{C_{ij}}{r_i^2}m_i(A_i-\lambda_j)^2 .
        \quad}                                                      \tag{6}
$
给定 $r$ 后再给定 $i$ 以外的全部可见符号，$z_i$ 的均值为
$r_i\tanh(r_i\sum J_{ik}z_k)$，故 $0\le C_{ij}/r_i^2\le\sum J_{ik}$ 于 $j\ne i$。没有逆矩条件。

对 $\sum J_{ik}+h_i$ 一致有界且每点度数有界的图，(6) 右侧仍至多是 (4) 右侧的固定倍数。只须证
$
   \mathbb E\frac{C_{ij}}{r_i^2}\langle Y_iY_a\rangle_t
        \lesssim\mathbb E C_{ij}\langle Y_iY_a\rangle_t .
$
给定全图所有轴的绝对值，按各轴符号求和，右侧分子是 $Z_i Z_jY_i Y_a$ 的非负展开。左侧相同，仅另除以 $|Z_i|^2$。对每轴每条边和场把指数写成双曲余弦乘 $1+$ 符号单项式乘双曲正切，再展开 $1+$ 的部分。每个留下的项在 $i$ 上至少有两份 $|Z_i|$，一份来自插入，另一份来自所选一条邻边。后者按 $|Z_i|$ 计与实际因子可比，因 $v\in[0,1]$、$0\le b\le C$ 时 $\tanh(vb)\asymp v\tanh b$。在这个点上各分量总幂次一致有界，双曲余弦积也一致有界。于是逐项积分该点的球面先验，约掉两份 $|Z_i|$ 至多付固定倍数。这里是先按符号求和后再除，未先取 $Z_i Z_jY_i Y_a$ 的绝对值。

## 和端角曲率的关系

取任意确定表 $f$，由 (1) 得
$$
     \frac12\sum_{i,j}h_i h_j K_{ij}
                (\lambda_i-\lambda_j)(f_i-f_j)
           =\sum_{i<j} J_{ij}(f_i-f_j)\mathbb E F_{ij}.
$$
右侧平方至多为
$$
   \left[\sum_{i<j}J_{ij}(f_i-f_j)^2\,\mathbb E M_{ij}\right]
        \left[\sum_{i<j}J_{ij}\,\mathbb E M_{ij}d_{ij}^2\right] .
$$
第二个方括号若可由 $C\Gamma(\lambda)$ 控制，则取 $f=\lambda$ 即得只按 $\mathbb E M_{ij}$ 付费的局部上界。式 (6) 已有这个方括号的原权。但仅取 (4) 型上界，对 $i$ 求和时仍可能多付磁化率。式 (6) 中对角线以外的非负平方还未用出相应的节省。
