# 实场标记核的梯度与三条臂

**研究推导，待复核。** 当实场张满全部分量时，以下得到带真实余图的三臂上界。先在一条原桥上指定切口，另一条臂从切口时的余图发出。用到的边强、实场上界都是局部的，不要求总场小。[无空轴的主子式问题](gram.md#场张满后的检验)仍未解决。

## 一点半径改变

有限铁磁点积图，固定整数 $N\ge2$。平方半径 $0<q_i\le1$，取 $\mathbf X_i=\sqrt{2q_i}s_i$，作用为
$$
    \sum_{i<j}(J_{ij}/2)\,\mathbf X_i\cdot\mathbf X_j
              +\sum_i h_i\cdot\mathbf X_i .
$$
假定度数有界，正边的强度在固定正紧区间内。记 $m_k^q=\mathbb E_q\mathbf X_k$，$K^q(j,k)$ 为[实场标记核](../../continuity/real-wick.md#被标记的一条路)，使用 $\mathbf X$ 单位。$d\mu^q_{jk}$ 为总质量 $K^q(j,k)$ 的标记桥，只经普通边，余图仍有全部实场。

对任一点 $v$，若 $|h_v|\le H$，则有
$$
       \boxed{\qquad
       |\partial_{q_v}m_k^q|\le C_H\,\frac{K^q(v,k)}{q_v}.
       \qquad}                                                     \tag{1}
$$
常数还可依赖 $N$ 和边、度数的界。对 $k$ 及 $v$ 的邻点无需另给实场上界。

### 条件图的比较

记 $B$ 为 $v$ 的全部邻点。给出 $v$ 后再依次给出 $B$ 中各点的自旋。在读取点 $x$ 的一步，给定此前各点，令
$$
           F_x(z)=\mathbb E_q[\mathbf X_k\mid\text{此前各点},
                                                    \mathbf X_x=z].
$$
置
$$
          \delta_r=\frac{q_r}{1+|h_r|\sqrt{q_r}} .
$$
若 $x=v$ 且 $k\ne v$，或 $x\in B$ 且 $k$ 还未给出，则在半径 $\sqrt{2q_x}$ 的闭球内有
$$
            \operatorname{Lip}(F_v)\le C_H K^q(v,k)/q_v,\qquad
            \operatorname{Lip}(F_x)\le C_H K^q(v,k)/(\delta_x q_v)
                                     \quad (x\in B).                 \tag{2}
$$
先假设 $k$ 不等于当前点 $x$。按给定边界值后的条件作用定义闭球延拓。对 $z$ 求导，按实场协方差比较，其范数至多为
$$
               \sum_{l\sim x,\ l\ \text{未读}}
                  (J_{xl}/2) K_{\rm cond}(l,k).
$$
这里未读集已排除 $x$。条件图中的标记核只对未读点走路，已读点只产生边界场。任一路上，无论其停留如何，分子中的余图配分和分母中的原图配分若将已读边界的影响略去，都只损失固定倍数。确实跨边数有界，边界值有界，已读点本身的实场可在分子分母中同时消去。

将这条未读路接上 $x$，再在 $x\ne v$ 时接上 $v$。用[实际时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)，每枚新点 $r$ 加一次 $[\delta_r/4,\delta_r/2]$ 内的停留。它将该点的场作用改变至多常数，因为
$$
                 |h_r|(\sqrt{q_r}-\sqrt{q_r-\delta_r/2})
                                 \le |h_r|\delta_r/\sqrt{q_r}\le1 .
$$
新点都不在未读路上，故真空比和径向幂比至多付常数，停留积分至少给 $c\delta_r$。由 $|h_v|\le H$ 及边强下界得到 (2)。若 $k=x\in B$，$F_x(z)=z$，只需一条 $v\to x$ 直接路按上面的两次停留估计即可。此前已经给出 $k$ 时没有增量。

同一读法下还成立
$$
       \mathbb E\!\left[
         \left|\mathbf X_x-\mathbb E[\mathbf X_x\mid\text{此前各点}]\right|^2
                  \ \middle|\ \text{此前各点}\right]\le C\delta_x .
                                                                    \tag{3}
$$
实际条件边缘与只保留 $h_x$ 的单点倾斜律密度比有统一上界，因为只需去掉一颗星的边。在单点律中，若 $|h_x|\sqrt{q_x}\le1$ 用长度上界。否则以场方向乘 $\sqrt{2q_x}$ 作中心。令 $u=1-s_x\cdot h_x/|h_x|$，其密度正比于
$e^{-\sqrt{2q_x}|h_x|u}[u(2-u)]^{(N-3)/2}$ 于 $(0,2)$。在 $(0,1)$ 用 Gamma 积分、在 $(1,2)$ 用指数尾，可得 $\mathbb E u\le C/(|h_x|\sqrt{q_x})$，故平方误差至多 $C\delta_x$。

### 把半径导数换成一个局部协方差

在 $v$ 先积掉自旋，局部场为 $b=h_v+\sum_{x\sim v}(J_{vx}/2)\mathbf X_x$，给出因子 $L(q_v,b)=\int e^{\sqrt{2q_v}\,b\cdot s}d\omega(s)$。它对 $q_v$ 有整幂级数，在所需紧集内不小于一。因此
$$
      A=\partial_{q_v}\log L(q_v,b)
$$
只读 $B$，绝对值和对 $\mathbf X_x$ 的一阶导都有界。$k\ne v$ 时，
$$
             \partial_{q_v}m_k^q=\operatorname{Cov}_q(\mathbf X_k,A).
$$
按上述顺序同时对两个量的条件均值作鞅分解。读完 $B$ 后 $A$ 已知，不再贡献。任一步中 $A$ 的条件均值对当前值 $z$ 的 Lipschitz 常数至多 $C_H$。这只用显式导数及未读图的场微分，后者是两个有界量的协方差，涉及当前点的邻边数有界。在每步上取当前点的两个条件独立样本，协方差用差乘积的一半，(2)–(3) 给总和至多 $C_H K^q(v,k)/q_v$。这给 (1)。若 $k=v$，条件均值为 $\nabla_b\log L(q_v,b)$，它和对 $q_v$ 的导数都有界，再加与 $A$ 的协方差仍有界。标记核的零步路给 $K^q(v,v)\ge c_H q_v$，故也有 (1)。

## 在真实时间上切开

现在取 $\sup_v |h_v|\le H$。任意两枚非负窗 $i,j$ 和一点 $k$ 均有
$$
 \boxed{\quad
   |\nabla_{h_k} K^q(i,j)|
       \le C_H\sum_v\int
           \frac{K^p(v,k)\,K^p(v,j)}{p_v}\,d\mu^q_{iv},
         \qquad p=q-T^\gamma .
       \quad}                                                       \tag{4}
$$
还可交换 $i,j$。这里保留的是**同一条已读臂**之后余图上的两份响应。并没有要求这两份响应继续共用一份剩余时间表。

事实上，先求实场微分，只动整条路的末图配分及分母，得到
$$
      \nabla_{h_k} K^q(i,j)
          =\int(m_k^{q-T^\gamma}-m_k^q)\,d\mu^q_{ij}.
$$
沿实际时间对均值差积分，在时刻 $s$、位置 $v$、当前表 $p$ 取到 $-\partial_{p_v}m_k^p$。把该次停留拆成两份，恰好分成 $i\to v$ 的真桥和当前表上的 $v\to j$ 后段，故
$$
      \nabla_{h_k} K^q(i,j)
         =-\sum_v\int (\partial_{p_v}m_k^p)K^p(v,j)\,d\mu^q_{iv}.
                                                                    \tag{5}
$$
这一步用[时间切口 (5)](../traceaxis/active.md#普通链的绝对时间)的同一密度换元，再由 (1) 即得 (4)。固定有限图时，均值是平方半径的整幂级数之比，分母有正底。标记核在端点 $v$ 也含一份 $p_v$，可在该处停留中提出，因此交换积分有效。

## 真报告下用法

当每点的全部分量以速率 $\lambda_x$ 共同观测，采用[带有标记路的实场报告](../overlap/shield.md#有限图的上界)，单点的二次项在单位球上是常数，后验只含实场。此时每次都从全一平方半径表计算 $K=K^{\mathbf1}$。对任意实向量阵列 $z=(z_k)$，由 (4) 及沿原桥的一次积分，取
$$
    J_k(\gamma)= \int_0^{\zeta(\gamma)}
        \frac{K^{p(s)}(I_s,k)}{p_{I_s}(s)}\,ds ,
$$
其中 $I_s$ 为当前位置，$\zeta$ 是总时长。则在实场模不超过 $H$ 时，对任意非负 $i,j$ 有
$$
 \begin{aligned}
  \left|\sum_k z_k\cdot\nabla_{h_k}K(i,j)\right|
   &\le \int\sum_k |z_k|\min\{2\sqrt2,C_H J_k(\gamma)\}\,d\mu_{ij},\\
  \sum_k\lambda_k|\nabla_{h_k}K(i,j)|^2
   &\le K(i,j)\int\sum_k\lambda_k
                 \min\{8,C_H^2 J_k(\gamma)^2\}\,d\mu_{ij} .
 \end{aligned}                                                       \tag{6}
$$
第一行在原路上还用两端均值差至多 $2\sqrt2$，第二行用 Cauchy。第二个左端就是给定当前报告时标记核的二次变差率。此处没有把带真实报告的标记核换成零场普通核，也未得[空轴估计 (5)](triangle.md#只报告空轴以外的分量)中三条边的乘积。
