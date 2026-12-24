# 全纯荷的温度导数与一份正的空间能量

固定三维最近邻模型的有序点，$N\ge2$，沿 $T$ 选向，记 $\nu$ 为定向纯态，$Y$ 为一根横轴，$m=\nu T_0$、$\rho$ 为零场刚度。置 $\zeta_i=T_i+\mathrm iY_i$。以下为研究推导，待复核。

## 恒等式

取任意非空有限点列 $S$，可重复，记其长度为 $q$，$\zeta_S=\prod_{j\in S}\zeta_j$，
$$
          a_S=\nu\zeta_S,\qquad
          f_i=\frac{\nu(\zeta_i\zeta_S)}{(\nu\zeta_i)a_S}.
$$
对 $f_i$ 的偏导 $\partial_i$ 采用[单点半径微分](radial.md)，在 $x_j=\sqrt{\lambda_j}s_j$ 的相互作用 $\sum_{j\sim k} x_j\cdot x_k$ 下只改 $\lambda_i$，基点全为 $\beta$。偏导时三个均值都按改动后的局部重权取。$\zeta_j$ 乘回物理半径不改变比值。则
$$
 \boxed{\qquad
    \frac{d}{d\beta}\log a_S=
        \frac q2\left(\frac1\rho-\frac1\beta\right)
          +\frac12\sum_{\{i,j\}\text{ 近邻}}
                           \frac{(f_i-f_j)^2}{f_i f_j}
          -\sum_i\partial_i\log f_i .
          \qquad}                                                   \tag{1}
$$
两个空间和均绝对收敛。$0<f_i\le1$ 且 $f_i\to1$。正的近邻项有下界
$$
       \sum_{\{i,j\}\text{ 近邻}}\frac{(f_i-f_j)^2}{f_i f_j}
                  \ge\frac{\sup_i|\log f_i|^2}{G(0)},\qquad
            G(0)=\int_{[-\pi,\pi]^3}
              \frac{d^3 k}{(2\pi)^3\,4\sum_v\sin^2(k_v/2)} .         \tag{2}
$$
特别 $S=(0)$ 时，$f_i=\nu(T_iT_0-Y_iY_0)/m^2$，是[不同无限轨迹的两点时间](return.md#结论)与两处平均时间之积的比。若在某有序点 $m'\le0$，则 (1) 强制
$$
     \sum_i\partial_i\log f_i\ge
       \frac12\left(\frac1\rho-\frac1\beta\right)
        +\frac{1}{2G(0)}
             \left(\log\frac{m^2}{\nu(T_0^2-Y_0^2)}\right)^2 .
$$
这使[线性余项](radial.md#结论)中的另一份正量显式出现，不过对最后的偏导和还没有反向估计。

## 正性与单点等式

$a_S>0$。事实上将同一处的 $q$ 枚标签分送到 $S$，按[标签搬运](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/point.md#搬运一张给定的标签表)在每条指定短路逆向使用同一加边操作即可。具体地，先把源处单点荷矩正展开限制在所用有限点集内度数有界的项，其和仍有正下界，因为完整单点荷矩严格正、各接触边在固定荷下有一致指数矩，见[固定荷的度数界](../disorder/charge.md#有限荷下的局部度数)。也可仅用不除以单点矩的粗尾界，放大有限多接触键和场的幂次并用有界的自旋指数积分即可。移出标签的同时增加传回的定向路以保持各处荷平衡，在受限集合上权比有正下界。固定所加路后可删回，取极限即得。$\nu(\zeta_i\zeta_S)>0$ 同理。

由[两个独立荷源的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)及[偏导后同号比较的证明](../../../ising-to-o-n/work/phase-diagram/repulsion.md#一同号的复自旋插入)，有 $f_i\le1$。这里后一个链接原先写三分量，在任意分量时用前一链接的多项式即可。为说明这一点，在有限正场图把 $q_j$ 源固定于正实值，把 $p_j$ 源改为正实基点加上变量。按两类总次数平衡，把所有进入上半平面的 $p_j$ 乘 $-\mathrm i$ 并同时将 $q_j$ 乘 $\mathrm i$，后一类预先减去小的正虚部。再用 Hurwitz 极限，得到单侧变量实稳定且系数非负的逼近。于是其任意非零偏导 $P$ 都满足 $P P_{ij}\le P_iP_j$ 于正实点。顺次施加 $S$ 中各标签的偏导使添加第 $i$ 枚的比率不增，即得所称比较。

写 $Z_j=\sqrt{\lambda_j}\zeta_j$，$F=\langle\prod_{j\in S} Z_j\rangle$，$u_i=\langle Z_i\rangle$。把[径向分部 (3)](radial.md#逐点恒等式)的两根轴取复线性组合。即使 $i\in S$，$\partial_{x_i^T}+\mathrm i\partial_{x_i^Y}$ 作用在全纯乘积上也为零。故用相同的带体积元配分比 $H$，
$$
     2\partial_i(H F u_i f_i)=H F\sum_{j\sim i}u_j f_j,
       \qquad 2\partial_i(H u_i)=H\sum_{j\sim i}u_j .
$$
各自除以未求导的量再相减，在齐次基点得到
$$
             2\partial_i\log F
                  =-\frac{\mathcal L f_i}{f_i}
                                 -2\partial_i\log f_i ,               \tag{3}
$$
$\mathcal L f_i=\sum_{j\sim i}(f_i-f_j)$。由[热响应绝对可和](mixed.md#结论)，左侧绝对可和且和为 $q/\beta+2(d/d\beta)\log a_S$。

## 远点余项

记 $K(i)=\nu(Y_iY_0)$。对任意 $\epsilon>0$ 和任意格轴上的零至二阶差分，
$$
       \nabla^l\left[1-f_i-\frac q{m^2}K(i)\right]
                  =O_{S,\beta,\epsilon}\big((1+|i|)^{-3/2-l+\epsilon}\big),
                         \qquad l=0,1,2 .                           \tag{4}
$$
事实上 $\operatorname{Re}\zeta_S$ 各共同旋转的一阶均值为零，$\operatorname{Im}\zeta_S$ 的一阶均值只有沿 $Y$ 的转动为 $q a_S$。因而
$$
       \operatorname{Re}\zeta_S-a_S,\qquad
             \operatorname{Im}\zeta_S-(q a_S/m)Y_0
$$
两者都是一次相消的光滑固定窗读数。右边余项用这两者与 $T_i,Y_i$ 的协方差线性表示。由[共同旋转相消 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#两阶共同旋转导数和局部涨落的大小)，对两端分别用半径 $b$ 的光滑带符号平均后，Cauchy 界为 $C b^{-1-1/2}$，因为两个平均的二阶范数分别为 $O(b^{-1})$ 和 $O(b^{-1/2})$。沿一根格轴作 $l$ 次差分可放在一份平移平均权上，另得 $O(b^{-l})$。

具体取 $R=|i|_\infty$，$b=\lfloor R^{1-\delta}\rfloor$，用[反射高阶差分和平滑](mixed.md#从谱回到局部交矩)的三根整数基方向，沿每根分别作 $I-(I-A_b)^k$，其中 $A_b$ 是光滑离散卷积。在两个端点都这样处理。合成权的 $l$ 阶格轴差分逐项为 $O_{k,l}(b^{-3-l})$。去掉平滑时，先把已经作过 $l$ 次差分的读数当成固定局部读数，再按同向 $k$ 阶差分 $O_k(R^{-k})$ 估计，误差 $O_k((b/R)^k)$。先取 $\delta$ 小，再取 $k$ 大即得 (4)。同一处理用两个未相消读数还给 $\nabla^l K=O_\epsilon((1+|i|)^{-1-l+\epsilon})$。

由[横向倒数](inverse.md#结论)和[边界项的绝对求和](radial.md#为什么边界项不能删掉)，$\mathcal L K$ 绝对可和且总和为 $m^2/\rho$。具体是该页乘子中只留横向谱，零频极限不变。由 (4) 二阶差分，余项的 $\mathcal L$ 也绝对可和，且一阶差分在立方体表面求和趋零。于是
$$
     \sum_i(-\mathcal L f_i)=q/\rho,
             \qquad\sum_{i\sim j}(f_i-f_j)^2<\infty.                \tag{5}
$$

## 正项

在 (3) 将 $1/f_i$ 拆成一和 $1/f_i-1$。后者趋零，$f_i$ 一致离零，因 (4) 且各有限点值为正。对第二项作格分部，边界误差由 $O(R^2 R^{-1+\epsilon}R^{-2+\epsilon})$ 趋零，故
$$
       -\sum_i\frac{\mathcal L f_i}{f_i}
          =\frac q\rho+\sum_{\{i,j\}\text{ 近邻}}
                               \frac{(f_i-f_j)^2}{f_i f_j}.
$$
(1) 得证。每条边的分数为 $4\sinh^2((\log f_i-\log f_j)/2)$，至少为对数差平方。对趋零的 $\log f$ 用单点 Green 不等式即得 (2)。可先乘半径 $R$ 内为一、$2R$ 外为零、梯度为 $O(1/R)$ 的截断，再用 Fourier 与 Cauchy，截断的额外能量由 (4) 为 $O(R^{-1+2\epsilon})$。
