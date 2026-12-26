# 保留真实条件角图而压低整块磁方差

**研究推导，待复核。** 用[两份分离的判据 (1)](split.md#判据)的三维零场模型、偶周期磁化率端点、W、可积二荷纪录和共同子列。固定有限 $N\ge3$，下文 $G$ 可为任意正 Yukawa 混合。令 $A$ 是固定的 $d$ 维实色坐标块，$1\le d\le N-2$，$B=A^\perp$。记
$$
      Q_i=\frac\alpha2{:X_i^2:},\qquad Q_A=\sum_{i\in A} Q_i .
$$
$Q_A$ 未去颜色迹。格点的 $\mathcal R_B$ 资料只保留每个格点、每根 $B$ 轴的平方振幅。特别地 $A$ 块的总平方半径已知。给定这份资料后，$A$ 的角图是按该半径表取的真实零场铁磁 $O(d)$ 图。以下先给出可由 $\mathcal R_B$ 读出的量，再用它们重新分配半径表，不改给定表后的角图。

## 磁平方的可读性

极限读数
$$
                  \boxed{\quad Q_A,\quad Q_i\ (i\in B)
                         \quad\text{均可由 }\mathcal R_B
                             \text{ 在极限中读出}.\quad}             \tag{1}
$$
具体地，对每个固定光滑紧支窗，可在其任意固定开邻域取只用该资料的格点近似。允许与原磁场、张量的固定窗共同取限，再在极限的二阶范数中改善近似。还可同时读出
$$
             D_{\Pi_A-d e_i e_i^\top},\quad
             E_{\Pi_A-d e_i e_i^\top}
                               \qquad(i\in B).
$$
$\Pi_A$ 为正交投影。这里用到[按局部密度分离](split.md#判据)，不要求余项事先为零。

先取 $B$ 内任意不同的两轴 $i,k$。$Q_i-Q_k$ 可按[平面筛选](read.md#实际平面半径的正权)用 $\mathbf1_{\{F=1\}}$ 在这两轴上读取，全部需要的资料都在 $\mathcal R_B$ 内。用局部平方又能读到
$$
   \frac1{2\alpha S_r}\int v(z)
    \left[(Q_i-Q_k)(f_{r,z})^2-\mathbb E (Q_i-Q_k)(f_{r,z})^2\right]dz
                    \ \longrightarrow\ (Q_i+Q_k)(v)                 \tag{2}
$$
于二阶范数。$f_{r,z},S_r$ 同[分离判据](split.md#判据)，$r$ 取那里内侧合格的半径。

确实按高斯 Wick 图，将两枚平方间缩并一条边所得的二次型，其空间权在两个平滑位置上的密度为
$$
        f_{r,z}(x)f_{r,z}(y)G(x-y)/S_r .
$$
这是概率，故积分 $z$ 后收敛到 (2) 右侧。二阶收敛只用紧盒上 $G$ 在二阶范数下的平移连续性，在每个二阶内积中可先按平移参数积分。余下四次型的二阶范数平方至多 $C_v r^3G(r)^2$，因为两组之间的四条边按[同号局部积](fiber.md#同号的局部积消失)的第一步估计即可。因此得到 $Q_i+Q_k$，再与差合用就有各单轴。固定 $r$ 的积分可用有限网格，在极限场中取二阶范数逼近。平方前可截断读数，在极限中用高矩放开。

再取
$$
       M=\Pi_A-d e_ie_i^\top,\qquad
       L=\Pi_A+ e_ie_i^\top-(d+1)e_ke_k^\top .
$$
两者无迹，$ML=M$，且 $D_M,D_L$ 都仅需 $\mathcal R_B$。由[局部乘法 (4)](tensor.md#多项式权)，用同一密度 $F$ 的凸组合，
$$
              \mathcal B_j(D_M,D_L)
                     \longrightarrow D^{(1)}_M(v)
                     =Q_A(v)-d Q_i(v).
$$
末步因 $F$ 只取零、一，权为 $F$ 就是选择磁平方的指标。因此 $Q_A$ 和所说的余项都可读。补空间至少两轴用于构造 $M,L$ 并恢复 $Q_i$。对 $N=3$ 此处只取 $d=1$。

## 在一块上加任意正的磁质量

令 $v\ge0$ 光滑紧支，$t\ge0$。按 (1) 可在格点用 $\mathcal R_B$ 可测的**非负有界**密度逼近极限换测度
$$
        \frac{d\mathbb P_t}{d\mathbb P}
                     =\frac{\exp(-t Q_A(v))}
                            {\mathbb E\exp(-t Q_A(v))}.
$$
每一步都只改半径律和可见资料的分配，条件 $O(d)$ 图始终不变。取限后 $E$ 保留原律，仍与全部磁场独立。$B$ 的磁场不变，$A$ 内各轴的磁核改为
$$
       G_t=G-\alpha t G\sqrt v
                     (I+\alpha t \sqrt v G\sqrt v)^{-1}\sqrt v G .
                                                                    \tag{3}
$$
确实在原律下 $Q_A(v)$ 为非负算子给出的中心化高斯二次型，Hilbert–Schmidt 性保证其负向所有实指数矩存在。先将所需密度截到固定上界，在格点用 (1) 的有界连续复合逼近，与原场共同取限。再提高截断，所有固定阶原场矩都能用 Hölder 取限。故只在极限作归一化高斯积分即可得到 (3)。这并非直接对未截断的格点指数取极限。也允许在 $B$ 各根轴分别加任意这样的非负质量。

这里的 $D_S$ 一直用原零场的单位。对于支在 $A$ 内的无迹对称矩阵 $S$ 和光滑紧支 $u$，有
$$
       D_S(u)=\frac\alpha2\int u\,{:X^\top S X:}_{G_t}+E_S(u)
                                  \qquad\text{在 }\mathbb P_t\text{ 下}.
$$
换 Wick 规范不产生常数，因块内各色的核相同、矩阵无迹。若 $u$ 支在 $\{v>0\}$ 内，则
$$
 \boxed{\qquad
       \|X_i(u)\|_{L^p(\mathbb P_t)}\to0\ (i\in A),\qquad
       \|D_S(u)-E_S(u)\|_{L^p(\mathbb P_t)}\to0
                  \qquad (t\to\infty,\ 1\le p<\infty).
       \qquad}                                                       \tag{4}
$$
事实上 $\sqrt v G_t\sqrt v$ 的特征值是
$\lambda/(1+\alpha t\lambda)$，其中 $\lambda$ 来自 $\sqrt v G\sqrt v$。故算子范数至多 $1/(\alpha t)$，Hilbert–Schmidt 范数趋零。用 $u/\sqrt v$ 控制磁场方差，用 $u/v$ 及算子平方和控制 Wick 平方的方差。固定高阶由高斯矩及中心二次型的矩界即可。于是对 $d\ge2$，若有非零余张量，则在同一块的保留角图上可以使全部固定磁窗趋零，同时在原张量单位留下非零读数。

## 真实角平均下的差异

设 $2\le d\le N-2$，$Z_i=s_i^1+\mathrm i s_i^2$ 取 $A$ 内固定两轴，记 $\widehat{\phantom M}$ 为给定 $\mathcal R_B$ 的角平均。选非负光滑紧支 $h$，支在 $\{v>0\}$ 内。对于任意固定整数 $k\ge1$，$1\le p<\infty$，
$$
 \begin{aligned}
    \left\|\sup_{|h_j|\le h}
       \left|\widehat{\prod_{j=1}^{k} P(h_j)
                   \prod_{j=k+1}^{2k}\overline{P(h_j)}}\right|
                             \right\|_{L^p}
                   &\longrightarrow 0,\\
    \mathbb E\widehat{|D(h)|^2}
                   &\longrightarrow (h,h)_{K_0}.
 \end{aligned}
$$
$P,D$ 对应 $Z/\sqrt{g_R},Z^2/b_R$。这里左边一律在上述格点换律下算，先固定截断、完成格距及资料逼近，再放开截断，最后送 $t\to\infty$，首行允许各步用上极限。确实每一位置系数在角图由正配对非负，所以上确界由共同包络达到，条件 Jensen 和 (4) 给第一行。第二行用不动条件角图的换律和 (4) 即得。$\widehat{|D(h)|^2}$ 有所有固定阶的一致矩上界，故若 $(h,h)_{K_0}>0$，则这个差异在有正概率的一批确定角图上同时存在。

两行保留的是原来互不相同的两种格点单位。普通同号四腿比较给出的上界在恢复 $D$ 单位时可能损失 $(g_R/b_R)^2$，因此这里尚未由第一行推出第二行消失。
