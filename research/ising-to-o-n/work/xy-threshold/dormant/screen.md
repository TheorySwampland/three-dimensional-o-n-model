# 稀疏整星删除对一荷模板的同时控制

取[整星删除](sprinkle.md)的三维最近邻铁磁 XY、自由态和假设温带
$\beta_\chi<a_-<a<b<\beta_m$。若 $J$ 只作有限处降耦合，记
$$
                     a_P(J)=\lim_{|y|\to\infty}
                          \frac{c^J(P-y)}{G_\beta(y)}
$$
为改图的一荷系数，分母固定在原温度，$P$ 总荷一。存在性由[局部更改](../separation.md#固定局部更改下的短程项)的同一 Fourier 展开得到。对无限处削弱仍以 $a_P(J)$ 记沿有限截断所得的下确界。本文不将此量直接等同于整张改图的远端比。写 $a_P=a_P(\beta)$ 表示齐次图的值。以下为研究推导，待复核。

## 结果

设 $f:\mathbb N_0\to[0,1]$ 不增且 $\sum_{j\ge0} f(2^j)<\infty$。以下任取一种图 $J_R$。

1. 在 $|e|\ge R$ 的每条键降耦合 $C_0 f(|e|)$，其余不动，$|e|$ 取两端最大范数的较小值，$C_0$ 固定。
2. 各点以概率 $f(|x|)$ 独立标记，把 $|x|\ge R$ 的每个标记点上的六条键全部删去。

令 $\mathcal P(k,L)$ 为支撑在 $Q_L$、$\ell^1$ 范数不超过 $k$ 的所有总荷一的整数表。若 $k,L\ge1$、$R\ge C(1+L)^2$ 且 $R$ 足够大，便有
$$
  \boxed{\quad
      \int_a^b \mathbb E
              \max_{P\in\mathcal P(k,L)}
                        \left(1-\frac{a_P(J_R)}{a_P}\right)d\beta
       \le (2L)^{C k^2}
        \left[\frac1{\log R}+\sum_{j\ge c\log R} f(2^j)\right].
   \quad}                                                            \tag{1}
$$
$C,c$ 可以依赖候选温带及 $C_0$。若 $f(r)\le C_1(1+r)^{-\alpha}$，$\alpha>0$，方括号可以换为 $C_\alpha R^{-\alpha/2}$。此时存在 $c_\alpha>0$，在几乎每个温度、几乎每份固定标记上有
$$
 \boxed{\quad
     \sup_{\substack{k,L\ge1,\ k^2\log(2L)\le c_\alpha\log R\\
                     P\in\mathcal P(k,L)}}
           \left(1-\frac{a_P(J_R)}{a_P}\right)
                     =O(R^{-\alpha/4}).
 \quad}                                                             \tag{2}
$$
按 Ginibre，同一结论同时允许 $J_R\le J\le\beta$ 的任意改动。特别可由一条或多条实际开迹在标记点上决定保留多少耦合，且可按整个已实现的环境选取 $P$。例如 $P=2x-0$，得到改图的一访系数在一个增长内窗对齐次值的相对逼近。近场一荷模板的任意非负混合也有同样界。

## 改图中插入一团荷

只证明确定性版本。对随机整星，先逐标记应用[整星平均下界](sprinkle.md#一次随机删块的确定下界)于 $c(P-y)$，从有限图传到无限自由态，再送 $y$ 远去，最后对标记点穷竭。这给出 $\mathbb E a_P(J_R)$ 的下界为确定性版本中 $C_0=2b e^{12b}$ 且 $R$ 换为 $R-1$ 的 $a_P(J_{R-1})$。从单个模板到最大值，简单相加至多多付 $(C L)^{3k}$，已含在 (1) 右边。

取 $s\ge R$，先考虑只在 $Q_s$ 内降耦合且全体仍至少为 $a_-$ 的 $J$。以下 $D=P-0$，$H=(2L)^{C k^2}$ 表示可把绝对常数 $C$ 增大固定次的共同因子。由[模板下界 (4)](reach.md#两个预备估计)及其证明，
$$
    c^J(D)\ge H^{-1},\qquad H^{-1}\le a_P\le H,\qquad
    q_z:=\frac{c^J(P-z)}{a_P G_\beta(z)}\le H \quad (|z|\ge s^8/2).
$$
第一式可先将全图降至 $a_-$。在背景 $D$ 下置
$K_{ij}=c^J(D+i-j)/c^J(D)$。取[确定性包络](envelope.md#从中间壳向所有远端传递)的好壳 $H_r$，$s^8\le r\le s^{24}$，记 $m_r=\sum_{z\in H_r} G_\beta(z)$。若 $z,w$ 位于任意两个所取壳内，$|y|\ge s^{60}$，则
$$
 \begin{aligned}
   K_{zy}/G_\beta(y)&=1+O(Hs^{-5}),\\
   K_{zw}&\le G_\beta(z-w)+ C H G_\beta(z)G_\beta(w).
 \end{aligned}                                                       \tag{3}
$$
第一式先用该文 (5) 估计 $G^J(z,y)$。两式余下的误差由[两团的两次跨接 (6)](../separation.md#固定局部更改下的短程项)对 $D$ 和 $z-y$ 或 $z-w$ 应用得到。跨接二点都放大至原图，离 $D$ 远时相差 $L$ 的普通二点一致可比，由[对数平移 (2)](reach.md#两个预备估计)得到。两跨接必须各用掉后一对的一个标签，故第二式即使 $z,w$ 重合也可使用。

取背景 $D$ 从 $0$ 至 $y$ 的两流开迹，标准质量 $K_{0y}$ 再乘 $c^J(D)/(a_P G_\beta(y))$，所得测度记 $\mathcal M$。置 $I_z$ 为命中指标，$V_r=m_r^{-1}\sum_{H_r}I_z$，
$\bar q_r=m_r^{-1}\sum_{H_r}G_\beta(z) q_z$。有
$$
 \begin{aligned}
     \mathcal M(1)&=\frac{c^J(P-y)}{a_P G_\beta(y)},\\
     \mathcal M(V_r)&=\bar q_r+O(Hs^{-5}),\qquad
     \mathcal M(V_r^2)\le H,\\
     \mathcal M(V_r V_t)&\le \bar q_r+C H(\sqrt{r/t}+s^{-5})
                                      \qquad(r<t).
 \end{aligned}                                                       \tag{4}
$$
这里所有 $H$ 均可在选择 $C$ 时统一放大。为看后二式，在[保序二访界 (9)](../separation.md#保留顺序的二访界)中，$z\in H_r,w\in H_t$ 的顺序项归一后等于
$$
        q_z G_\beta(z) K_{zw} K_{wy}/G_\beta(y).
$$
同一壳上，以 (3) 求和并用 $\sum_{w\in H_r}G_\beta(z-w)\le C m_r$。对 $t\ge8r$，在顺序项用 $G_\beta(z-w)\le(1+C r/t)G_\beta(w)$，在反序项还多出 $G_\beta(w)/G_\beta(z)\le C r/t$，见[好壳比较 (6)](envelope.md#从中间壳向所有远端传递)。两项几何平均用 $\sqrt{r/t}$，因为反序项中 (3) 的背景误差也带 $G_\beta(w)/G_\beta(z)$。较近的两壳只需用同壳二阶界。

依次写所选半径为 $r_1<\cdots<r_m$，其中 $m\ge c\log s$。用 $V=m^{-1}\sum_j V_{r_j}$ 和 $\mathcal M(1)\ge 2\mathcal M(V)-\mathcal M(V^2)$ 得
$$
       \frac{c^J(P-y)}{a_P G_\beta(y)}
          \ge \frac{2}{m^2}\sum_{j=1}^m j\,\bar q_{r_j}
                        -\frac{C H}{\log s}.                         \tag{5}
$$
左边是一荷模板质量的精确归一。右边权和为 $1+1/m$，可缩为一。

## 迭代

取 $R_0=R,\ R_{n+1}\ge R_n^{16}$，$s_n=2 R_{n+1}$，
$\delta_n=C_0 f(R_n)$。只实现 $R\le |e|<R_{n+1}$ 的确定削弱得到 $J_n(\beta)$，$J_{-1}(\beta)\equiv\beta$。令 $R$ 充分大使 $\beta-2\delta_0\ge a_-$。逐边有 $J_n(\beta)\ge J_{n-1}(\beta-\delta_n)$。仿照[温度移位](envelope.md#温度移位与迭代)，对 $s_n^8/2\le |z|\le s_n^{24}$ 置
$$
    D_{n,z}(\beta)=\log c^{J_{n-1}(\beta)}(P-z)
                 -\log c^{J_{n-1}(\beta-\delta_n)}(P-z).
$$
此差非负，积分至多 $C\delta_n(\log s_n+\log H)$，因为两个图都至少有齐次 $a_-$ 的下界，应用[模板下界 (4)](reach.md#两个预备估计)即可。

在第一步，未削弱图上的 $q_z$ 下界不再恒为一。由[增长模板的秩一式 (1)](reach.md#结论)，同时对所有 $|z|\ge s_0^8/2$ 有
$$
             q_z\ge 1-H\sqrt{W(\beta)}\,s_0^{-4}.
$$
在每一步，将已有下界与 $D_{n,z}$ 合并。若上一步的下界为 $1-\mathcal E$，$\mathcal E\ge0$，则新一步不低于
$(1-\mathcal E)e^{-D_{n,z}}\ge 1-\mathcal E-D_{n,z}$，没有新的乘法常数。$n\ge1$ 时壳点均有 $|z|\ge s_{n-1}^{60}$。每次再用 (5) 将下界传到 $|y|\ge s_n^{60}$，好壳中的端点权至多 $C/r^3$，壳权至多 $C/\log s_n$，所以新增误差可以取为
$$
     \frac{C}{\log s_n}
       \left[H+\sum_{s_n^8\le r\le s_n^{24}\ {\rm 二进}}
                  r^{-3}\sum_{z\in H_r} D_{n,z}(\beta)\right].
$$
和式已放大到全部候选壳，故积分至多 $C H[(\log s_n)^{-1}+\delta_n\log s_n]$。依次令 $y$ 趋远、$n$ 趋于无穷，首步额外损失的积分至多 $C H s_0^{-4}$。取 $R_{n+1}=R_n^{16}$ 即得 (1)。负幂时改取 $R_{n+1}=\exp(R_n^{\alpha/2})$ 即得所述加强。

最后在 $k^2\log(2L)\le c_\alpha\log R$ 上同时求和，$c_\alpha$ 足够小可使损失因子连同 $(k,L)$ 的选择数至多为 $C R^{\alpha/8}$。沿二进半径应用 Markov 及 Borel–Cantelli，随后用 $J_R$ 的单调性补齐，在下一二进半径选择模板而在上一半径估计损失即可，预先留一倍的 $c_\alpha$ 余量。这证明 (2)。
