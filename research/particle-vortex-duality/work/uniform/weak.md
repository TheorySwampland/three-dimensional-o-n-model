# 消角整窗比较允许更弱的四次势

**研究推导，待复核。** 在[积掉小角后的整窗比较](projected.md)中，去掉 $\lambda\ge a_0/R$ 的限制。原参数条件可降为
$$
     \boxed{\qquad
         M=M(c)\asymp 1/R,\quad c\ge c_0>0,\quad
         \lambda v^2\ge L_0,\quad
               v/(R(\log R)^{3/4})\to\infty .
       \qquad}                                                     \tag{1}
$$
该页结论 (2)、(6)、(7) 仍成立，典型集按本页略改。特别任意给定次的普通磁窗，含全部重合，真实舍入流与同一 $c$ 的冻结整数流在整块 $Q_{CR}$ 上总变差趋零。方法是在已关紧角的参考律中对径向一次项作分部积分，保留其符号。

## 集合和展开

沿用[关角密度 (3)](projected.md#关掉的角重新积分)。令 $\ell=\log(2+R)$，$L=\lceil A\ell/M\rceil$，$J$ 为接触 $Q_L$ 的全部面周界链，$I$ 为接触 $J$ 的面。$S$ 表接触 $J$ 的站，$S^\circ$ 为所有邻接链都在 $J$ 的站，$|S\setminus S^\circ|\le C L^2$，因该差集位于有界格宽的立方盒边界附近。置
$$
        y_i=r_i^2-v^2,\qquad
        d^2=L^3/(M v^4),\quad \eta=1/(M^2v^2).
$$
取典型集 $\Gamma$ 为
$$
       \max_{i\in S}|y_i|\le v\ell^2,\qquad
       \max_{e\in I}|Y_e|\le \ell^2,\qquad
       \sum_{e\in I}Y_e^2\le K L^3 .
$$
后两项记为 $\Gamma_Y$。在原格、撇号以及 $s=O(v^{-2})$ 的[旋度平方倾斜](variance.md)下，$\Gamma^c$ 的带荷质量至多 $C e^{-a\ell^4}$，包括按任一固定阶磁权求和。半径用[整块指数矩](radial.md#结论)，面表用高斯支配与[平方和的高斯辅助源](projected.md#关掉的角重新积分)，在原格再用 $|Y_e-X_e|\le2$。若乘任何固定阶统计量所需的多项式损失，仍为超幂小量。

写 $s_l=(T_l,Y)/(2\pi c)$，
$$
      A_l=\tfrac12 s_l^2-\|T_l\|^2/(8\pi^2 c),\qquad
      b_i=-\frac1{2v^4}\sum_{l\ni i,\ l\in J} A_l,\qquad
      W=\sum_{i\in S} b_i y_i .
$$
$b_i$ 只用于此处表示实系数，链角仍以链下标区别。在 $\Gamma$ 及半径上限放大为两倍时，[单链积角展开](projected.md#典型集上的对数权)给
$$
     \log\mathcal R=-C_J+\gamma B(Y)+W
                                    +O(L^3\ell^8/v^4).
                                                               \tag{2}
$$
确实 $\rho_l^{-1}=v^{-2}-(y_i+y_j)/(2v^4)+O(\ell^4/v^4)$，先乘 $A_l$ 再求和。单链在 $\max|s_l|\le C\ell^2$ 下的其余项由 $\sum(1+s_l^4)/v^4$ 上控。$C_J,\gamma$ 与原页相同。$L^3\ell^8/v^4=o(d^2)$。在放大集上另有
$$
       \|b\|_\infty\le C\ell^4/v^4,\quad
          \|b\|_1\le C L^3/v^4,\quad
          |W|\le C L^3\ell^2/v^3=O(\ell^{11/4}) .
                                                               \tag{3}
$$
最后一项不一定趋零，但它小于坏集指数 $\ell^4$ 的阶。

## 参考律中的径向分部积分

撇号下积分掉 $b_J$，每条链只留 $I_0(r_i r_j)$。$Y$ 与 $r$ 是不同积分变量，$Y$ 只读 $n,b_{J^c}$。对于 $i\in S^\circ$，径向负对数密度 $\mathcal H$ 满足
$$
  \begin{split}
    \partial_{y_i}\mathcal H
         &= 2\lambda y_i+\tfrac12\sum_{j\sim i}
                   \left(1-\frac{r_j}{r_i}
                          \frac{I_1(r_i r_j)}{I_0(r_i r_j)}\right)\\
         &= 2\lambda y_i+\frac1{4v^2}
                       \sum_{j\sim i}(y_i-y_j)+O(\ell^4/v^2).
  \end{split}                                                     \tag{4}
$$
第二行在放大集上用 $1-I_1(\rho)/I_0(\rho)\le C/\rho$。改变 $Y$ 的权，包括 $B$ 的倾斜和外荷，不影响 (4)。

令 $P$ 为 $S^\circ$ 上的矩阵 $2\lambda I+(-\Delta_{\rm D})/(4v^2)$，用六邻接 Dirichlet 拉普拉斯。取 $f=P^{-1}b|_{S^\circ}$。矩阵正逆的最大原理给
$$
        \|f\|_\infty\le (2\lambda)^{-1}\|b\|_\infty
                                         \le C\ell^4/v^2 .
$$
因 $b$ 与 $f$ 不读半径，在放大集上有
$$
 \begin{gathered}
     W=\sum_{i\in S^\circ} f_i\,\partial_{y_i}\mathcal H+E,\qquad
     |E|\le C\left(L^3\ell^8/v^4+L^2\ell^6/v^3\right)=:\epsilon,\\
     0\le \sum_{i\in S^\circ} f_i b_i\le C L^3\ell^8/v^6=:\rho .
 \end{gathered}                                                     \tag{5}
$$
第一行第二项同时支付 $S\setminus S^\circ$ 上原来的 $b_i y_i$ 和 (4) 跨过 Dirichlet 边界所少的项。由 (1) 有
$$
                 \epsilon=o(d),\qquad \rho=o(d^2).
                                                               \tag{6}
$$
例如第二个边界项除以 $d$ 至多 $C\sqrt{LM}\,\ell^6/v$。这里只需 $\epsilon=o(d)$，不必对边界项要求 $O(d^2)$。

## 控制指数余项的平方

令 $\xi$ 是各站截断之积，在 $|y_i|\le v\ell^2$ 为一、$|y_i|\ge2v\ell^2$ 为零，导数至多 $C/(v\ell^2)$。令
$$
     \mathcal L(F)=\sum w\,[q;\mathbf1_{\Gamma_Y}\xi
                                e^{2\gamma(B-m)}F]' ,\qquad m=E'_0 B .
$$
$w$ 为普通磁窗，允许纯真空。定义 $F(t)=\mathcal L(e^{tW})$，$|t|\le2$。由[倾斜平方界 (2)](variance.md#插值)，$F(0)\le C_j$。所有撇号估计可先在有限周期积分再取上极限。

用 (5) 对 $\mathcal L(W e^{tW})$ 分部积分，
$$
       |F'(t)|\le(\epsilon+2\rho)F(t)+O_N(R^{-N}).
$$
注意 $\partial_{y_i} W=b_i$。截断导数项位于坏集，按 $2\gamma$ 倾斜后的带荷质量乘该倾斜的真空归一因子估计。此因子一致有界，[径向指数矩](radial.md#结论)给坏集上界 $C e^{-a\ell^4}$，故 (3) 的指数放大仍支付得起。于是 $F(t)\le C'_j$。再对 $\mathcal L(W^2 e^{tW})$ 作同一次分部积分，
$$
      F''(t)\le
         \rho F(t)+(\epsilon+2\rho)\sqrt{F(t) F''(t)}
                                      + O_N(R^{-N}).
$$
解此二次不等式，用 (6)，得 $\sup_{|t|\le2} F''(t)=o(d^2)+O_N(R^{-N})$。沿 $[0,2]$ 二次积分，得到
$$
    \sum w\,[q;\mathbf1_\Gamma e^{2\gamma(B-m)}
                              |e^W-1|^2]'
                   \le o(d^2)+O_N(R^{-N}).                        \tag{7}
$$

## 配分和总变差

令 $H=\exp(-C_J+\gamma m)$。把 (7)、(2) 与[带荷旋度平方差](variance.md#带荷平方差)合用，得
$$
       \sum w\,[q;\mathbf1_\Gamma|\mathcal R/H-1|^2]'
                     \le C_j(d^2+\eta)+O_N(R^{-N}).
$$
真空可去掉 $\eta$。用真空一阶误差及两边坏集估计，$E'_0\mathcal R/H=1+O(d)+O_N(R^{-N})$。这里没有沿用原证明中更高阶的配分误差，$O(d)$ 已足以把 $\mathcal R/H$ 换成 $\mathcal R/E'_0\mathcal R$ 而维持上述平方界。剩余从撇号恢复冻结自由全格、从整数表恢复舍入表及带重叠线积分的方法均按[消角整窗的后两节](projected.md#从参考真空消去均值)，在放大后的 $\Gamma$ 上仍有各固定阶条件角矩 $C_p/v^p$。这证明所述扩展。
