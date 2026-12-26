# 真角边缘两侧的白报告

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$、非零全格距磁极限 W 和标准柱曲率上界 H。以下给[两端白报告 (5)–(6)](../tilt/gaussian.md#两端分区的额外资料)去掉报告间隔。两端都可以贴到真角边缘，也可以相互重叠，且允许已有的逐点白报告贯穿两端。控制量只用真角区域的外邻域体积和普通桥的平均回避。

## 记录与结论

写 $G(i,j)=E(s_i\cdot s_j)$，$\chi_r=\sum_{Q_r}G(0,i)$，$g_r=(\chi_r/r^3)^{1/2}$。固定 $M<\infty$，$R\ge1$ 为格半径。公开独立于模型和噪声的计划 $D$。计划给出下列位置及精度。

* 在 $S$ 给出真角，并在任意位置给出 $\sqrt{t_z}s_z+N_z$，$t_z\ge0$。这批记录连同计划合记为 $\mathcal F$。
* 在 $A,B\subset Q_{MR}$ 分别另给 $Y_i=\sqrt{u_i}s_i+U_i$ 和 $Z_j=\sqrt{v_j}s_j+V_j$，其中 $0\le u_i,v_j\le T/\chi_R$。所有噪声均为相互独立的标准二维高斯。

令 $E$ 为包含 $S$ 和 $\{z:t_z>T/\chi_R\}$ 的计划指定区域。在 $E$ 内可以给任意高精度。取最大范数距离，令
$$
 \begin{aligned}
       r_i&=\max\{1,\min\{R,\operatorname{dist}(i,E)\}\},\qquad
       W_i=R/r_i,\\
       Q_s&=R^{-3}\sum_{i\in(A\cup B)\setminus S} W_i^s .
 \end{aligned}
$$
真角位置不计入邻域费用。若 $E=S$，只用到外邻域。

用[原图普通桥](aperture.md#条件比较中的桥) $\mu_{ij}$，质量为 $G(i,j)$，定义
$$
 \begin{aligned}
    L_{ij}
     &=\frac{1}{G(i,j)}\int
              \mathbf1_{\{\gamma\cap S=\varnothing\}}
              \exp\left[-c\sum_{z\in\gamma}\min(t_z,1)\right]
                                  d\mu_{ij}(\gamma),\\
     \xi&=R^{-6}E_D\sum_{i\in A,j\in B} L_{ij}.
 \end{aligned}
$$
每处只计一次，$c>0$ 取该文较小常数。碰到真角的端点令 $L_{ij}=0$，重合且未钉的端点取一。可以直接丢掉指数折扣。

取 $\Delta<\nu<3/4$ 和 $s<1$ 使 $\nu/s+\nu/3<1$。对充分大的固定 $p$，记
$$
      \theta=\frac{p-2}{p-1},\qquad b=\nu(2-\theta),\qquad
      \alpha=2\nu\theta .
$$
取 $\gamma>1$ 充分接近一，使
$$
          4\nu\gamma<3,\qquad
          \gamma(b/s+\alpha/6)<1,\qquad 1-1/\gamma<\theta .
$$
则有
$$
 \boxed{\quad
   I(Y:Z\mid\mathcal F)
      \le C T^2(1+T)^{2b/(3-2\nu)}
       \left[E_D(1+Q_s)^{2b\gamma/s}\right]^{1/\gamma}
                                      \xi^{1-1/\gamma}.
       \quad}                                                       \tag{1}
$$
常数只依赖模型、$M$ 和所取指数。$T$ 可随格距增长。若对每个计划及其所有端点对都有 $L_{ij}\le\delta$，则最后两项可换成 $E_D(1+Q_s)^{2b/s}\delta^\theta$，其中 $\theta$ 可任意接近一。

## 两个相邻根

将两端精度分别乘 $h,k\in[0,1]$，令 $C_{ij}$ 为给定 $\mathcal F$ 和这两张表后 $s_i,s_j$ 的条件协方差矩阵。下文先固定计划，范数对真实联合报告取。写
$$
      \rho_{ij}=\max\left(1,\frac R{1+|i-j|_\infty}\right),\qquad
      F_{ij}=\|C_{ij}\|_{\rm HS}/g_R^2 .
$$
按[普通桥条件比较 (2)](aperture.md#条件比较中的桥)，丢掉两张新增表的折扣，得到
$$
                     \|F_{ij}\|_1\le C \rho_{ij}^{2\nu}L_{ij}.       \tag{2}
$$
用到了 $G(i,j)\lesssim g_R^2\rho_{ij}^{2\nu}$，可先给出两根周围半径为间距四分之一的开盒以外全部真角，再用[一荷边界比较](../crown.md)、H 及正规变化。重合点直接用有界性。若端点已钉则协方差为零。

以下取 $i,j\notin S$。令 $d=3-2\nu$。对于任意固定 $p\ge2$，
$$
      \|F_{ij}\|_p\le C_p(1+T)^{2\nu/d}
                  (W_i^\nu+\rho_{ij}^\nu)(W_j^\nu+\rho_{ij}^\nu).
                                                                    \tag{3}
$$
事实上，令
$$
        l_i=\max\{1,\lfloor\min(r_i,|i-j|_\infty/4,
                                          R(1+T)^{-1/d})\rfloor\}
$$
并对 $j$ 同样取 $l_j$。若两者均大于一，先再给出两个开盒 $Q^\circ_{l_i}(i),Q^\circ_{l_j}(j)$ 以外的所有真角。两盒不相邻，内部在给定外部后独立，所用精度各点总和至多 $3T/\chi_R$。由正规变化 $\chi_l/\chi_R\lesssim(l/R)^d$，在各自半径下精度乘 $\chi_l$ 有界。对每盒应用[匹配的逐点高矩 (4)](../witten/lattice.md#模型与位置)，同处的几张白报告可合成一张。因此两根的预测在 $L^{2p}$ 中分别至多 $C_p g_{l_i},C_p g_{l_j}$，两根乘积的预测在 $L^p$ 中至多 $C_p g_{l_i}g_{l_j}$。撤去额外给出的角由条件 Jensen 即可。若某个半径为一，直接公开该根，用其有界性，另一个大盒的估计仍有效。两个半径均为一时用平凡界。对条件二点矩和两份预测的乘积相减，使用 $g_l/g_R\lesssim (R/l)^\nu$ 得到 (3)。

由 (2)、(3) 插值，
$$
       E[F_{ij}^2\mid D]\le C_p(1+T)^{2b/d} L_{ij}^\theta K_{ij},
       \quad K_{ij}=\rho_{ij}^{\alpha}
                     (W_i^b+\rho_{ij}^b)(W_j^b+\rho_{ij}^b).        \tag{4}
$$
这里把 $K_{ij}$ 在端点不属于相应集合或碰真角时取零。

## 边缘与对角线同时可积

在归一计数 $R^{-3}\sum$ 下取位置范数，断言
$$
                   \|K\|_{L^\gamma(i,j)}
                             \le C(1+Q_s)^{2b/s}.                  \tag{5}
$$
展开四项。不含 $W$ 的项用 $(\alpha+2b)\gamma=4\nu\gamma<3$。只有一枚 $W_i$ 的项先对 $j$ 求和，用 $(\alpha+b)\gamma<3$，再用 $b\gamma<s$。另一项相同。

两枚 $W$ 同时出现时，取 $1<p_0\le2$ 满足
$$
             b\gamma/s<1/p_0<1-\alpha\gamma/6,\qquad
             1/t=2-2/p_0 .
$$
令 $f(i)=W_i^{b\gamma}$ 在所计位置以外为零，$k(z)=\mathbf1_{Q_{2MR}}(z)\rho_{0z}^{\alpha\gamma}$。有 $\|f\|_{p_0}\lesssim (1+Q_s)^{b\gamma/s}$ 且 $\|k\|_t\lesssim1$，后者因为 $\alpha\gamma t<3$。Young 卷积不等式给
$$
             R^{-6}\sum_{i,j}f(i)k(i-j)f(j)
                             \le \|f\|_{p_0}^2\|k\|_t .
$$
这就证明了 (5)。两种奇性同时出现时，不能仅将 $W_i,W_j$ 分别取上确界。

在位置对与计划的乘积上对 (4) 用 Hölder。因 $0\le L_{ij}\le1$ 且 $\theta\gamma/(\gamma-1)>1$，得到
$$
       R^{-6} E_D\sum_{i\in A,j\in B} E[F_{ij}^2\mid D]
          \le C (1+T)^{2b/d}
            \left[E_D(1+Q_s)^{2b\gamma/s}\right]^{1/\gamma}
                                              \xi^{1-1/\gamma}.
$$最后用[两表的高斯微分](../pressure/covariance.md)给出的恒等式
$$
     2 I(Y:Z\mid\mathcal F)
        = \int_0^1\int_0^1 E_D\sum_{i\in A,j\in B}
                u_i v_j g_R^4 E[F_{ij}^2\mid D]\,dh\,dk .
$$
只需噪声独立，位置不必相异。由 $u_i v_j g_R^4\le T^2 R^{-6}$ 即得 (1)。逐计划的统一回避版直接在 (4) 中代入 $\delta^\theta$ 再用 (5)。可先对固定有限表证明，外部记录递增时条件矩由鞅收敛，固定 $R$ 的两端只有有限个点，可在最后的积分中取极限。

## 贴边使用

若对 $1\le l\le R$ 有
$$
        \#\{i\in(A\cup B)\setminus S:r_i\le l\}
                                  \le C_0 R^2 l ,
$$
则按二幂求和有 $Q_s\le C_s C_0$。例如 $E=S$ 是 $m$ 只格盒的并，或是 $m$ 张矩形真角面，取 $C_0=C_M(1+m)$ 即可。若真角以外有超精度报告，可以把这些报告连同其所在的整块区域并入 $E$，只要所计的未钉端点在这块区域以外。同一精度上界内的高斯前缀可以同两端处处重叠。

于是对[逐层降低精度 (3)](../tilt/iterate.md#中间各带的一次替换)所用的两张缓冲壳报告，只要 $T,C_0$ 都是 $N$ 的固定幂上界，且所用端点上的平均相对回避 $\xi$ 小于任意预定负幂，便有 $I(Y:Z\mid\mathcal F)$ 小于任意预定负幂。允许两张报告贴着已有真角。若另外有
$$
       I(P:\mathcal F,Z,Q\mid Y,D)\le e_-,
             \qquad I(Q:\mathcal F,Y,P\mid Z,D)\le e_+,
$$
由[补入两端报告 (6)](../tilt/gaussian.md#从两端已有的磁屏蔽接到全真端)即得
$$
       I(P:Q\mid\mathcal F)
                   \le e_-+e_++I(Y:Z\mid\mathcal F).
$$
这里仍须分别保证两张壳的屏蔽和中间桥的回避。去掉间距只用于估计两张壳报告之间的条件互信息，没有在给原有条件任意增添真角时断言互信息下降。

## 不计稀疏真角的外邻域

再选一批真角 $S_0$，位置按计划指定，点距满足
$$
                b_0\ge c_0 \big(\chi_R/(1+T)\big)^{1/3}
$$
其中 $c_0>0$ 固定。将 $s_{S_0}$ 并入 $\mathcal F$，$L_{ij}$ 中的桥须同时避开 $S_0$。$Q_s$ 的和也略去已钉位置，但计算 $r_i$ 时无需将 $S_0$ 加进 $E$。则 (1) 仍成立，常数可另依赖 $c_0$。这批位置数可以随格距增长。

令 $r=\max(1,\lfloor R(1+T)^{-1/d}\rfloor)$。若 $r=1$，则 $g_R^{-1}\lesssim (1+T)^{\nu/d}$，直接以有界性得 (3)。否则 $\chi_r\lesssim\chi_R/(1+T)$。用[两种资料下的预测高矩 (1)](raw-needle.md#参数和结论)代替原来只用高斯的单根界。即在 (3) 的两根各自开盒中，仍可保留满表高斯及这些真角，给出盒外全部真角作先验边界。对点 $i$，新增的代价是 $g_{\delta_i}^2$，$\delta_i=\operatorname{dist}(i,S_0)$。所以在 (3) 只须改用
$$
              (W'_i)^\nu=W_i^\nu+
                         \frac{g_{\delta_i}^2}{(1+T)^{\nu/d}g_R}.
$$
$g_r\lesssim(1+T)^{\nu/d}g_R$。按[最近点的平方和 (4)](raw-density.md#先给真角再给白报告)覆盖 $Q_{MR}$，半径取 $r$，得
$$
            R^{-3}\sum_{i\notin S_0,\ i\in Q_{MR}}
                                 (g_{\delta_i}^2/g_r)^2\le C_M .
$$
由于 $s/\nu<2$，改用 $W'$ 后的新 $Q_s$ 至多为 $C_M(1+Q_s)$。于是 (4)–(5) 原样给出所称上界。此处用于回避的 $S_0$ 仍读完整真角，不能只留一份任意私有处理。
