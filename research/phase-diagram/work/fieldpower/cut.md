# 大角响应点对可见旋转流的贡献

研究推导，待复核。沿用原单元[可见旋转流](../../../ising-to-o-n/work/non-gaussianity/fock/current.md)的三维最近邻零场偶周期，取磁化率端点 $\beta_*$，固定整数 $N\ge3$。以下先取热力学极限的上极限，再让 $R$ 增大。记 $z_i=s_i^1+\mathrm i s_i^2$，$X_i=s_i^3$，$G(i,j)=\langle z_i\bar z_j\rangle$，$X_r$ 仍表示以 $G$ 求的盒和。假设
$$
   X_r\le r^{9/8+o(1)},\qquad
   a_r=X_r/r^3,\qquad M=\sqrt{a_R}=R^{-15/16+o(1)}.                \tag{1}
$$
第一式在全尺度，最后一式在所取列上。取非负窗 $w$，支在 $Q_{CR}$ 且逐点至多 $C/(R^3 M)$。给定整张平方半径 $q_i=|z_i|^2$，以帽号表示条件圆周图期望，写
$$
      L_i=\widehat{z_i\bar z_w},\qquad
      B_{kl}=\mathbb E[X_k X_l\mid q].
$$
这里 $L_i$ 是所引旋转流中单实轴读数的两倍。取任意 $Q_{CR}$ 内的有向近邻对 $ki$，令 $|d_{ki}|\le C/R$，允许按 $q$ 选择。对 $\tau>0$ 定义
$$
      U_\tau=\sum_{ki}d_{ki}X_k L_i\mathbf1_{L_i\ge\tau}.
$$

## 高水平截断

用 $\lesssim_*$ 表示可损任给小幂 $R^\epsilon$。对 $0<t<5/16$，有
$$
 \boxed{\begin{aligned}
 \mathbb E U_{R^{-t}}^2
     &\lesssim_* R^{-7/8+(18/5)t},\\
 R^{-2}\sum_{ki,lj}
      \mathbb E [B_{kl} L_i L_j\mathbf1_{L_i\ge R^{-t}}]
     &\lesssim_* R^{-11/16+3t}.
 \end{aligned}}                                                     \tag{2}
$$
因此在原单元的旋转流 $F_\psi$ 中，格差至多 $C/R$ 时可去掉所有 $L_i\ge R^{-t}$ 的项，若 $t<35/144$，误差的二阶范数按正幂消失。若只要求在平方展开时去掉**至少一端**达到阈值的项，并对各项条件于 $q$ 后取绝对值，$t<11/48$ 即可。对照[饱和所需的角磁化](../../../ising-to-o-n/work/non-gaussianity/fock/level.md#饱和条件)为 $R^{-3/16+o(1)}$，这个级别的点对流本身的直接贡献很小。该观察还没有消去分部后在这些点的大响应。

## 混合的二次与一次角荷

对 $ki,lj$ 两对，置 $r=1\vee|i-j|_\infty$。对 $n\ge m\ge1$ 两个固定整数，
$$
 \boxed{\quad
     \mathbb E B_{kl} L_i^{n^2} L_j^{m^2}
       \lesssim_* r^{-(15/8)(1+m/2)} M^n .
       \quad}                                                       \tag{3}
$$
所有因子都非负。写 $P_i=z_i\bar z_w$。由[同一张角图上的递推 (3)](../../../ising-to-o-n/work/non-gaussianity/continuation/budget/response.md#同一张角图上的递推)，
$$
 L_i^{n^2}\le C_n\widehat{P_i^n|z_w|^{n(n-1)}} .
$$
将这一式与 $j$ 处的同类界相乘，再用同处的双角和差式。令 $d=n(n-1)+m(m-1)$，得
$$
  L_i^{n^2} L_j^{m^2}\lesssim
       \Big(\widehat{P_i^n P_j^m |z_w|^d}\,
            \widehat{P_i^n \bar P_j^m |z_w|^d}\Big)^{1/2}.
$$
两端乘上 $B_{kl}$ 再对记录平均，用 Cauchy。两个期望是各添 $X_k X_l$ 的真实矩，因为给定 $q$ 后两块独立。用[指定配对的逐边上界](../../../ising-to-o-n/work/non-gaussianity/returnpath/pair.md#结论)，可见两腿互接，费用 $\lesssim_* r^{-15/8}$。每根从 $i,j$ 通向磁窗的腿付 $O_*(M)$，每对在窗内配对的腿付 $O_*(1)$，由盒和与点值上界求和。每一条 $i,j$ 间的连线付 $O_*(r^{-15/8})$。第一份里两点同号，没有这样的连线，费用至多 $O_*(M^{n+m})$。第二份至多 $m$ 条，费用至多 $O_*(M^{n-m}r^{-15m/8})$，因为 $M^2\lesssim_* r^{-15/8}$。保留重合处的标号，距离有界时相应边只付常数。相乘开根得 (3)。此处只需指定配对上界的普通二点乘积部分。

## 按距离取两种上界

在 (3) 取 $(n,m)=(2,1)$，在高点把 $L_i$ 换为 $\tau^{-3}L_i^4$，即得 (2) 次行，因每档至多 $C R^3 r^3$ 对，且 $3-45/16=3/16$。给定 $q$ 展开 $U_\tau^2$，两端都可作高点处理。于是还可取 $(2,2)$，得到
$$
 \mathbb E U_\tau^2
    \lesssim_* R M^2\sum_{r\le C' R,\ r\ {\rm 二进}}
             \min\{\tau^{-3} r^{3/16},\,\tau^{-6} r^{-3/4}\}.
$$
按 $r=\tau^{-16/5}$ 分开两段几何和即得首行。

## 对截断的一端再分部

说明为什么还不能由 (2) 排除[远距饱和](../../../ising-to-o-n/work/non-gaussianity/fock/level.md)。现用 $L_i/2$ 作单轴读数，记为 $l_i$。采用[旋转流恒等式 (2)](../../../ising-to-o-n/work/non-gaussianity/fock/current.md#有限图恒等式)的记号，$D_i$ 为可见变量 $X_i$ 上的普通偏导，$D_i^*$ 是关于可见坐标边缘的伴随，$\partial_i$ 表 $q_i$ 偏导，$\mathcal Z$ 为条件角配分。对任意光滑 $g_i(q)$ 且 $g_i|_{q_i=0}=0$，置
$$
  B_i(g)=\sum_k J_{ik}(X_i g_k-X_k g_i),\qquad
  W_i(g)=2\partial_i g_i+2g_i\partial_i\log\mathcal Z-\sum_k J_{ik}g_k .
$$
直接按可见密度微分给 $D_i^* g_i=B_i(g)+X_i W_i(g)$，且 $W_i(l)=w_i$。记 $G_j=D_j^*l_j$。对非邻的相异两点，
$$
 \begin{aligned}
    \mathbb E[B_i(g)G_j]
      &=-4\mathbb E B_{ij}\left[
          g_i l_j\partial_i\partial_j\log\mathcal Z
                      -(\partial_j g_i)(\partial_i l_j)\right]\\
      &\quad +2\mathbb E B_{ij}\,l_j\partial_j W_i(g).
 \end{aligned}                                                      \tag{4}
$$
第一项对两处各用一次伴随，第二项对 $X_iW_i(g)$ 只在 $j$ 用一次。若取 $g_i=\phi(l_i)$，$0\le\phi'\le1$，则
$$
 W_i(g)=\phi'(l_i)w_i+
       2(\phi(l_i)-l_i\phi'(l_i))\partial_i\log\mathcal Z
       +\sum_k J_{ik}\big(\phi'(l_i)l_k-\phi(l_k)\big).
$$
即使 $\phi$ 在低水平为零、在高水平斜率为一，(4) 的末项仍含过渡区域对远点的导数。估计 (2) 用到了格差并且未微分权，不能直接付这一项。
