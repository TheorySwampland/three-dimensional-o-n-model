# 零场任意边界的逐点密度比低于面积阶

**研究推导，待复核。** 三维最近邻球面模型，固定有限 $N\ge2$，$\beta>0$，$m_*(\beta)=0$。记 $\pi$ 为平移不变参考态。采用[任意点集上的实场增压界 (3)](../sampling/sparse.md#在指定位置加场)，即对任意有限点集 $U$ 和 $0<h\le1$，
$$
         \log\pi e^{\pm h Y(U)}\le C |U| h^{1+\alpha},
                      \qquad Y(U)=\sum_{i\in U} Y\cdot s_i .
$$
$Y$ 为一根单位轴，$0<\alpha\le1$。按该文及[各向同性实场幂](../anisotropy/combine.md)，全部 $N$ 可用 $\alpha=3/61$，$N\ge3$ 可用任意 $\alpha<7/135$。

## 结论

在 $Q_{2r}$ 上取原零场作用和任意固定外自旋 $\tau,\tau'$，记在 $Q_r$ 的完整边缘为 $\mu^\tau_r,\mu^{\tau'}_r$。有
$$
 \boxed{\quad
    F(r):=\sup_{\tau,\tau'}
         \left\|\log\frac{d\mu^\tau_r}{d\mu^{\tau'}_r}\right\|_\infty
                \le C_\alpha r^{2-\alpha}\log^{1+\alpha}(2+r).
        \quad}                                                       \tag{1}
$$
可以在任意指定内部构形处比较，采用连续正密度。任意混合及任意全格 Gibbs 态也可两两比较。证明在隔离面附近临时加正场。这里正场只用一根轴，允许用[有空轴的整个内盒比较](revolve.md#完整内盒)及[中层交比](annulus.md#内外两面之间)，以下直接引用[局部分离面 (7)](solid.md#沿分离面比较任意内部构形)。

## 只在中间一段加场

取 $r$ 充分大，令
$$
        S=\partial Q_{\lfloor3r/2\rfloor},\qquad
        W=\{i:d_\infty(i,S)\le\lfloor r/8\rfloor\},\qquad
        h=C_1\log(2+r)/r .
$$
给 $W$ 加场 $hY$ 后，在任意两份外界下 $Q_r$ 上的对数密度比至多一，取 $C_1$ 充分大即可。原图与加场图在 $Q_r$ 上的对数密度差由两项给出，
$$
        \log\mu^\tau[e^{hY(W)}\mid s_{Q_r}=v]
                                      -\log\mu^\tau e^{hY(W)}.       \tag{2}
$$
这里 $\mu^\tau$ 是原来的整盒律，$v$ 为任意固定构形。因此只需估计四份零场律中的增压。给定 $v$ 时，剩余区域有内外两处固定边界。

取固定小常数 $\delta>0$，$l=\lfloor\delta r\rfloor$。把 $W$ 分成 $k\le C_\delta$ 份 $W_j$，每份落在一张 $l$ 盒中，其同心 $2l$ 盒既不碰 $Q_r$ 也不出 $Q_{2r}$。记 (2) 所用的任一份零场律为 $\rho$。按 Hölder，
$$
 \begin{aligned}
      \log\rho e^{\pm hY(W)}
         &\le k^{-1}\sum_j\log\rho e^{\pm khY(W_j)}\\
         &\le F(l)+C k^\alpha |W| h^{1+\alpha}.
 \end{aligned}
$$
第二步在每个 $2l$ 盒外分别给定自旋，依 $F(l)$ 把小盒内边缘与 $\pi$ 比较，所需 $kh\le1$ 在大 $r$ 时成立。负号给相同的下界费用，因为两种指数矩乘积至少为一。由 (2) 得
$$
         F(r)\le4F(\lfloor\delta r\rfloor)
                    +C_\delta r^{2-\alpha}\log^{1+\alpha}(2+r).
$$
取 $4\delta^{2-\alpha}<1/2$。每个有界半径的 $F$ 都有有限上界，由穿边作用有界即知。归纳得到 (1)。

## 不规则隔离面

设有限点集 $D$ 与待改动的外界由点集 $S$ 隔开，面内作用相同。假设 $S_{4m}$ 内有共同的普通零场格点邻域且不碰 $D$，其中 $S_j=\{i:d_\infty(i,S)\le j\}$。两种外界下的 $D$ 边缘记为 $\mu_D,\mu'_D$。则在 $m\ge C_2\log(2+|S|+m)$ 时，
$$
 \boxed{\quad
    \left\|\log\frac{d\mu_D}{d\mu'_D}\right\|_\infty
          \le C |S_{2m}|
                \left(\frac{\log(2+|S|+m)}{m}\right)^{1+\alpha}.
         \quad}                                                      \tag{3}
$$
事实上在 $W=S_m$ 用 $h=C_3\log(2+|S|+m)/m$，先取 $C_3$ 使加场图的对数密度比至多一，再取 $C_2$ 充分大。仍算 (2) 对应的四项。把格点划成边长 $l=\lfloor m/8\rfloor$ 的块，只取碰 $W$ 的块。按下标模八分色，任一同色中每块可放入一张 $l$ 盒，且这些 $2l$ 盒之间没有重合或接边。对全部颜色用一次 Hölder。在每一色中同时给定所有 $2l$ 盒的外部，各盒是独立的普通零场核。每块的对数增压只付 $F(l)+C l^3 h^{1+\alpha}$，包含负号选择。块数至多 $|S_{2m}|/l^3$，代入 (1) 得 (3)。加场后的常数项也由右边吸收。

## 传给采样

因相对熵至多为最大对数密度比，可把[低于面积阶的采样 (1)、(2)](../sampling/surface.md#结论)中的 $B_R$ 换成
$$
                        R^{2-\alpha}\log^{1+\alpha}(2+R).
$$
这一步只复用该文的带权输运。相同替换适用于[任意预选轴的长臂平均 (1)](../sampling/cluster.md#平均臂概率)。因此对数量远大于此值的任意预选中心，固定窗偏差和长臂概率仍分别平均趋零。这里的逐点指有限盒边缘的密度比对构形一致，尚未得到某个指定根的临界长臂上界。
