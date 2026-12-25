# 多个不同方向的秩一分支与矩阵加权方差

**研究推导，待复核。** [一份外侧组合](rank.md)允许分隔点数任意大，却要求共用一份外侧组合。这里允许任意多份不同的外侧组合，且不要求各组被单点分隔。限制在于外侧 Gram 矩阵的维数。证明同时处理所有预测系数，给出有符号矩阵比较。

## 设定和结论

仍用[两点稿](pair.md)中的 $N,G,K^S$，设 $2\le k=|S|\le N-1$。把 $D=V\setminus S$ 分成互不相连的若干块 $D_j$。每个有源块的跨割作用是
$$
     U_j\cdot V_j,\qquad U_j=\sum_{i\in D_j}u_{ji}s_i,\qquad
     V_j=\sum_{a\in S}v_{ja}s_a,\qquad u_j,v_j\ge0 .
$$
各 $v_j$ 可以不同，不要求正交或成比例。块内、$S$ 内可有任意铁磁边。无源块也满足同样条件，或只接到至多两个 $S$ 点，接到这两点的权可以任意。令 $f$ 为支在有源块上的实系数，则
$$
     \boxed{\qquad
     (G-K^S)(f,f)\le(Gf)_S^\top G_{SS}^{-1}(Gf)_S .
      \qquad}                                                       \tag{1}
$$
特别地，当 $D$ 内没有边时，$J_{D,S}$ 完全任意。比较使用整个 $S$ 上的线性预测，不断言系数非负。$N=3$ 时只涉及两个外点，已由[两点稿](pair.md)去掉对块的限制。

## 一个矩阵加权的方差界

在有界开凸域上，设 $Q=Q(t)$ 为正定实对称矩阵，关于欧氏坐标 $t_i$ 仿射。取光滑密度 $e^{-V(t)}$，$V$ 凸。先在光滑凸紧子域上，设 $V''\succ0$。对任意同维列向量函数 $m$，
$$
  \min_b\int (m-b)^\top Q(m-b)e^{-V}
    \le\int \sum_{i,l}(V''^{-1})_{il}
                    (\partial_i m)^\top Q(\partial_l m)e^{-V}.         \tag{2}
$$
下确界中 $b$ 是一个常列。此处给出证明以记录矩阵的次序。用 $Q e^{-V}$ 定义向量函数内积，记
$$
 \partial_i^*=-\partial_i+V_i-Q^{-1}Q_i,\quad
 \mathcal L=\sum_i\partial_i^*\partial_i,\qquad Q_i=\partial_i Q .
$$
取最优 $b$，则 $m-b$ 正交于全部常列。解 $\mathcal L g=m-b$，取零法向导数。具体地在模去常列的 $H^1$ 空间用 $\int\sum_i(\partial_i g)^\top Q(\partial_i g)e^{-V}$ 为能量，紧子域上一致椭圆，Poincaré 和变分法给弱解。主部是逐坐标的负 Laplace 算子，边界条件是逐坐标 Neumann，标量椭圆正则性逐次应用给光滑性。这里数据可假定光滑。

对 $\sum_l\langle\partial_l g,\partial_l\mathcal Lg\rangle$ 用
$$
       [\partial_l,\partial_i^*]=V_{il}+Q^{-1}Q_lQ^{-1}Q_i .
$$
逐项分部得到
$$
 \begin{split}
 \|\mathcal Lg\|^2={}&\sum_{i,l}\|\partial_i\partial_lg\|^2+
       \int\sum_{i,l}V_{il}(\partial_lg)^\top Q(\partial_i g)e^{-V}\\
   &+\int\left|\sum_i Q_i\partial_i g\right|_{Q^{-1}}^2 e^{-V}
         +\int_{\partial}\sum_{i,l}\mathrm{II}_{il}
                (\partial_l g)^\top Q(\partial_i g)e^{-V} .
 \end{split}
$$
末项中 $\mathrm{II}$ 用外法向导数在切空间上的二次型，法向延为零。其来源是 $-\sum_l(\partial_lg)^\top Q\partial_n\partial_lg$，因梯度逐分量切向，可以对 $\partial_n g=0$ 作切向微分。故此项非负。与
$\|m-b\|^2=\sum_i\langle\partial_i g,\partial_i m\rangle$ 作矩阵 Cauchy 即得 (2)。凸性本身足以在加 $\epsilon |t|^2$ 后应用下文的一致估计，最后送 $\epsilon\downarrow0$。

## 应用到全部外点

令 $Q=(s_a\cdot s_b)_{a,b\in S}$，用其严格上三角元作坐标，开域为 $Q\succ0,\ Q_{aa}=1$。均匀独立方向的 Gram 密度正比于 $(\det Q)^{(N-k-1)/2}$。例如依次暴露方向，若已有 $l$ 个方向，新点在其张成空间的投影 $p$ 的密度正比于 $(1-|p|^2)^{(N-l-2)/2}$。变为新列内积时再除以前一 Gram 行列式的平方根，由 Schur 补望远镜即得。

令 $W_j=\sum_{i\in D_j}f_i s_i$，置 $x_j=v_j^\top Qv_j$，令 $P_j(x,h)$ 是[秩一稿](rank.md#带符号的内部方向)中 $D_j$ 上的 $L(x,h)$。$Q$ 的实际密度 $e^{-V}$ 除上述 Gram 因子及 $S$ 内的仿射指数外，每个秩一块贡献 $P_j(x_j,0)$，其它无源块贡献[两端角核](../../../longitudinal-zero/terminal.md)。后者的对数凹性及 $N\ge k+1$ 使这些附加因子都对数凹。用
$$
 r_j=\partial_h\log P_j(x_j,0),\quad d_j=-\partial_h^2\log P_j(x_j,0),
       \quad a_j=-\partial_x^2\log P_j(x_j,0).
$$
[单侧荷源凹性](../../../phase-diagram/charge.md)同时给
$$
      a_j,d_j\ge0,\quad (r'_j)^2\le a_j d_j,\qquad
            V''\succeq\sum_j a_j\nabla x_j\nabla x_j^\top.
$$
这里 $x_j$ 对所取坐标仿射，$r'_j$ 指对 $x$ 的导数。$x_j=0$ 可用连续性。无源块取 $r_j=d_j=0$，不满足秩一条件的无源块不计入求和。

条件均值 $\mathbb E[\sum W_j\mid s_S]$ 的系数列为 $m=\sum_j r_jv_j$。对正则化势 $V+\epsilon|t|^2$，把 (2) 的右侧逐点写成
$$
 \left\|\sum_j Q^{1/2}v_j r'_j
          (\nabla x_j)^\top (V''+2\epsilon I)^{-1/2}\right\|_{\rm HS}^2
       \le\sum_j x_j d_j .
$$
事实上把矩阵分成两因子，列为 $Q^{1/2}v_j r'_j/\sqrt{a_j}$ 的第一因子平方范数至多为右侧，行为 $\sqrt{a_j}(\nabla x_j)^\top (V''+2\epsilon I)^{-1/2}$ 的第二因子算子范数至多一，$a_j=0$ 则略去该项。取 $-\log\det Q\le M$ 的子域，$M>0$，给出光滑凸穷竭。令 $\epsilon\downarrow0,M\uparrow\infty$。因为 $Q$ 有界，$m,d_j$ 有界，最小值由积分矩阵 $\int Qe^{-V}$ 的逆连续给出，且该矩阵极限正定，得
$$
         \min_b\mathbb E(m-b)^\top Q(m-b)\le\sum_j\mathbb E x_j d_j .
$$
给定 $S$ 后各块独立。按[纵横方差之差](rank.md#抵消方差)，补回各块条件方差，每一项右边加对应条件方差恰为该块避开 $S$ 的点积质量。块间没有避开 $S$ 的桥，故
$\min_b G(f-b,f-b)\le K^S(f,f)$，即 (1)。

这里有两个不同的延伸问题。$k>N$ 时真实 $Q$ 奇异，$k=N$ 时行列式幂为负，不能继续引用上述凸性。一般保留块同时看到多个不成比例的场时，也缺少关于所有相关内积和带号源的联合 Hessian 估计。[两点稿 (5)](pair.md#同时保留角度和一个带号源)只沿一列内积同时变化。
