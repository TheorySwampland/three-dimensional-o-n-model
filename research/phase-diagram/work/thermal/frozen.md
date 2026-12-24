# 有序相的横向冻结临界场指数等于五

三维最近邻单位球面，任意有限 $N\ge2$，固定有序逆温度 $\beta$。$T$ 是原磁化轴，$X$ 是任一横轴。原模型沿 $T$ 加非负场 $H$，$H=0$ 取沿 $T$ 选向的零场纯态。分别以 $\nu_H,M(H),p(H)$ 记此态、磁化和每点压强，$m=M(0)>0$。沿用[纵向系数与 Wick 平方 (1)–(2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)的体刚度 $\rho$ 及常数
$$
              A=m^2/\rho,\quad \lambda=m/\rho,\quad
                     d=\frac{N-1}{16\pi}\lambda^{3/2}.
$$
以下为研究推导，待复核。

## 哪些记录可以冻结

选定横向空间中含 $X$ 的任意 $k$ 维子空间 $E$，$1\le k\le N-1$。先按 $\nu_H$ 抽一份自旋，写 $r_i=|P_Es_i|$。固定整张 $r$，取新的单位方向 $n_i\in S^{k-1}$，在盒 $Q$ 内用自由边界与指数
$$
          \beta\sum_{ij\subset Q} r_i r_j n_i\cdot n_j
                           +h\sum_{i\in Q}r_i n_i^X .
$$
边仍是最近邻。记配分为 $Z_{Q,r}(h)$，定义
$$
      P_{k,H}(h)=\lim_{Q\uparrow\mathbb Z^3}
             |Q|^{-1}\log\frac{Z_{Q,r}(h)}{Z_{Q,r}(0)}.
$$
$Q$ 为同心增长立方盒。这是先在每张表上算对数再取极限的压强增量，不增加改变记录律的指数权。$k=1$ 是冻结真实横向绝对值的符号 Ising，$k=2$ 是冻结平面半径的 XY。$H$ 只改变环境的抽样律，不在条件方向图中再加场 $H$。

## 结论

极限几乎处处存在，非随机，不受任意外方向影响。存在绝对常数 $c>0$ 使
$$
 \boxed{\quad
   c\le\liminf_{h\downarrow0}\frac{P_{k,0}(h)}{A^{3/5}h^{6/5}}
    \le\limsup_{h\downarrow0}\frac{P_{k,0}(h)}{A^{3/5}h^{6/5}}
    \le \frac56\left(\frac{N-1}{4\pi}\right)^{2/5}.
       \quad}                                                       \tag{1}
$$
特别地，任一左右导数意义的条件方向图体磁化均有
$$
                    \partial_h^\pm P_{k,0}(h)
                              \asymp_N A^{3/5}h^{1/5}.               \tag{2}
$$
常数可只依赖 $N$，小场范围可依赖 $\beta$。这里没有断言除去幂次以后的极限存在。该指数属于固定记录的方向模型。原模型本身在这个逆温度有磁化 $m>0$。

还可同时令 $H,h\downarrow0$，其中 $h>0$ 而 $H$ 允许为零。沿任意这样的参数列，最终有
$$
 \boxed{\qquad
      P_{k,H}(h)\asymp_N
          \min\left\{A^{3/5}h^{6/5},\frac{m h^2}H\right\}.
          \qquad}                                                   \tag{3}
$$
当 $H>0$ 且 $h\sqrt A\,(\lambda H)^{-5/4}\to0$ 时，有精确的
$$
               P_{k,H}(h)\sim \frac{m h^2}{2H},\qquad
                  \partial_h^\pm P_{k,H}(h)\sim \frac{m h}H .        \tag{4}
$$
第二式由固定倍数割线再令倍数趋一。$k=1$、$N\ge3$ 时，[横向绝对值的临界点](../../../ising-to-o-n/work/phase-diagram/trim.md)已说明在 $H=0$ 的环境中条件临界逆温恰为 $\beta$。[典型记录的盒涨落](../../../ising-to-o-n/work/phase-diagram/fluctuation.md)已给出同一情形盒二阶矩的幂次五。这里给出在整格加场后的幂次及两场的分界。

## 压强极限和条件表示

固定 $H$。先把大盒铺成边长 $l$ 的小立方盒。删掉跨盒键及边缘未铺满的部分，每点对数误差至多 $C/l+O_l(|\partial Q|/|Q|)$，场在紧集上时一致。平均铺砌的 $l^3$ 份余类，小盒对数的逐点空间平均趋于环境均值，因为 $\nu_H$ 平移遍历。固定 $l$ 后上下极限之差至多 $2C/l$，送 $l$ 增大。对可数场及盒长同时取满测集，按每点对场的一次 Lipschitz 性推广到所有实场。改外方向只动边界键。此论证也允许在条件图单独改变逆温度，先取可数值再用 Lipschitz 性。

令 $\mathcal U$ 记录所有 $E^\perp$ 投影，$S_B=\sum_{i\in B}X_i$。给定整份 $\mathcal U$，方向的条件律满足所列 $h=0$ 规格。因为切去边界总代价至多为常数乘面积，故
$$
     P_{k,H}(h)=\lim_{Q}|Q|^{-1}\,
          \mathbb E_{\nu_H}\log\nu_H(e^{hS_Q}\mid\mathcal U).
                                                                    \tag{5}
$$
条件方向在无限格中是否另有其它 Gibbs 态，不影响此式。由于 $\mathcal U$ 包含在 $X^\perp$ 的全表信息内，条件 Jensen 给
$$
                    P_{k,H}(h)\ge P_{1,H}(h).
$$

## 下界只需一根符号

令 $B_R$ 为边长 $R$ 的格立方体。对每个正整数 $R$ 都有
$$
            P_{1,H}(h)\ge R^{-3}\nu_H\log\cosh(h S_{B_R}).
                                                                    \tag{6}
$$
事实上给定 $X^\perp$，$X$ 的符号为零场铁磁 Ising，几乎处处唯一，见[横向符号唯一性](../../../ising-to-o-n/work/continuity/resample.md#每根横轴的符号唯一)。可用更大自由盒的极限。在互不相交的 $R$ 盒上，$\exp(hS_B)$ 展成符号单项式时系数非负，用 Griffiths 得乘积期望至少为期望的乘积。以这些盒铺满 $Q$，取对数、平均并取体极限，得右边先取条件指数矩再取对数的下界。按反号对称将条件指数矩换成条件双曲余弦矩，最后用对数的 Jensen 不等式即得 (6)。

记 $D=[0,1]^3$，
$$
     c(b)=\iint_{D\times D}
                 \frac{e^{-\sqrt b|x-y|}}{4\pi|x-y|}\,dx\,dy,
                        \qquad b\ge0 .
$$
若 $R\to\infty$ 且 $\lambda H R^2\to b<\infty$，由[横向高斯极限](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)，
$$
          \frac{S_{B_R}}{\sqrt A R^{5/2}}
                         \Longrightarrow \mathcal N(0,c(b)).
                                                                    \tag{7}
$$
指标函数可在稍大固定立方体内光滑逼近。其差在上述归一化下的二阶矩由高斯支配和格点 Green 核的 $C/(1+|x-y|)$ 上界控制，见[零场遍历高斯支配](../../../ising-to-o-n/work/continuity/ergodic.md)及[正场周期高斯支配](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)。固定 $H>0$ 先送周期盒趋于无穷，横向均值为零。相同支配给出每个固定阶矩的一致可积性，这里固定 $\beta$。

在 $H=0$，取 $R\sim(h\sqrt A)^{-2/5}$，由 (6)–(7)，(1) 左端可取 $c=\mathbb E\log\cosh Z$，$Z\sim\mathcal N(0,c(0))$。若 $\lambda H\le (h\sqrt A)^{4/5}$，同一选择令 $b$ 的所有聚点在 $[0,1]$，相同下界只需把 $c(0)$ 换成 $c(1)$。

在 $\lambda H\ge(h\sqrt A)^{4/5}$，取 $R\sim(\lambda H)^{-1/2}$，令 $t=h\sqrt A R^{5/2}$。$t$ 有界，$b=1$。在 $t$ 的正聚点用 (7)，趋零时用 $|\log\cosh u-u^2/2|\le C u^4$ 和矩收敛，均得 $\nu_H\log\cosh(h S_{B_R})\ge c' t^2$。代入 (6) 得 $c' m h^2/H$ 阶下界。若 $h\sqrt A(\lambda H)^{-5/4}\to0$，改取 $R\sim K(\lambda H)^{-1/2}$，$K>0$ 固定，则
$$
        \liminf\frac{2H}{m h^2} P_{k,H}(h)\ge K^2 c(K^2).
$$
因为 $K^2e^{-K|x|}/(4\pi|x|)$ 是质量为一的逼近恒等核，送 $K\to\infty$ 得右边趋一。

## 纵场补偿给同阶上界

对每个 $U\ge H$，有
$$
 \boxed{\qquad
     P_{k,H}(h)\le p(\sqrt{U^2+h^2})-p(H)-(U-H)M(H).
          \qquad}                                                   \tag{8}
$$
在 (5) 的指数中补进 $(U-H)\sum_{i\in Q} T_i$。它对 $\mathcal U$ 可测，故对数外精确扣掉 $(U-H)|Q|M(H)$。其余部分用 Jensen 去条件，完整自旋的指数矩按边界面积误差换成自由配分之比。由全局转动，合场长度恰为 $\sqrt{U^2+h^2}$。

$H=0$ 时取 $U=(m/(4d))^{2/5} h^{4/5}$。按[原压强系数 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)，
$$
    p(s)-p(0)=m s+\tfrac43 d s^{3/2}+o(s^{3/2}).
$$
故 (8) 的右侧为
$$
       \frac{m h^2}{2U}+\frac43 d U^{3/2}+o(h^{6/5})
           =\frac56\left(\frac{N-1}{4\pi}\right)^{2/5}
                     A^{3/5}h^{6/5}+o(h^{6/5}).
$$
这给出 (1)。若 $0<H\le U$，用 $p(H)\ge p(0)+mH$、$M(H)\ge m$ 仍得相同上界。若 $H\ge U$，(8) 中改取 $U=H$，由 $M(s)\to m$ 得上界 $(1+o(1))m h^2/(2H)$。这两个区域的分界与 $\lambda H=(h\sqrt A)^{4/5}$ 只差依赖 $N$ 的常数，故得到 (3)、(4)。最后由 $P(h)/h\le\partial_h^-P(h)\le\partial_h^+P(h)\le P(2h)/h$ 得 (2)。
