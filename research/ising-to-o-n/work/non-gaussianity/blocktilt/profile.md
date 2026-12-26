# 任意质量谱下撤场后的单一方向

**研究推导，待复核。** 三维最近邻零场球面、固定有限 $N\ge3$，在偶周期磁化率端点 $\beta_*$ 取偶周期热力学极限。假设 W，沿[可积二荷纪录](../frequency/residual.md#等式)的共同子列取格距极限。这里将[牛顿平台的方向选择](../plateau/align.md)扩到一般正 Yukawa 混合。允许质量谱总量无限及余张量非零，另包括只留一根符号的情形。

## 条件律和结论

$X$ 有 $N$ 份独立实磁场，格点单位 $\sqrt{2/g_R}$，连续协方差 $G$ 满足
$$
      G(x)=|x|^{-1}\int e^{-m|x|}d\nu(m)
                    \lesssim |x|^{-\rho}\quad(0<|x|\le1),
             \qquad 1<\rho<3/2 .
$$
以 $\mathscr H$ 表高斯磁场的 Cameron–Martin 空间，范数和内积取[逆核能量](../rotation/energy.md)。$\mathsf X(F)$ 是 $F\in\mathscr H$ 的等距磁读数，$\mathsf X(Gf)=X(f)$。用向量时逐轴相加。

固定一组 $I$，$1\le k=|I|<N$。给出 $I$ 之外的全体真实自旋坐标。对 $I$ 内磁场的条件律 $K_I$，按[共同条件律](../plateau/gather.md#共同的条件律极限)取联合极限。资料域 $\mathcal H_I$ 除了原处的读数还保留每个 $J\supseteq I$ 的
$$
               D_{P_J-(|J|/N)\mathrm{Id}}(w)
$$
其中 $P_J$ 是色投影，$w$ 跑一套可数稠密光滑紧支测试。有限图能从 $I$ 外坐标确定这些读数，故条件分布和资料域的嵌套关系都保留。以 $\mu$ 表此极限。定义
$$
    d\mu_F=e^{t\mathsf X(F)-t^2\|F\|^2/2}d\mu,\qquad
      Q_F=\mu_F|_{\mathcal H_I},\qquad
      A_I(U)=t^{-2}\log K_I(e^{t\mathsf X(U)}).
$$
$F,U$ 支在 $I$ 上，$t\to\infty$ 在前述极限之后。若 $F=Gf$，$f$ 光滑紧支，$\mu_F$ 就是用真实磁源 $t f$ 倾斜后取限。一般 $F$ 在取完格距极限后用磁窗逼近。

设 $P=|F|$ 在每个紧集上有正的本性下界。按 $Q_F$ 抽取资料，再用**零场** $K_I$ 重抽 $I$，则
$$
 \boxed{\quad
        t^{-1}\widetilde X_I \ \Longrightarrow\ P\,\xi ,
        \qquad \xi\ \text{在 } S^{k-1}\text{ 上均匀}.
       \quad}                                                       \tag{1}
$$
任意固定表的磁测试可联合取限，条件矩依资料概率及每个固定阶平均范数收敛至相应确定值。特别当 $k=1$ 时只有全局正负号。此时且 $F=P$，对任意实能量向量 $U$，
$$
  \boxed{\qquad
       A_I(U)\longrightarrow |(P,U)| .
          \qquad}                                                   \tag{2}
$$
例如 $P=Gf$，$0\le f\in C_c^\infty$ 非零，给定原磁倾斜下的振幅，将实场换成任意 $t h$，只要 $\int h P>0$，纵磁场除以 $t$ 仍趋于 $P$。这里 $h$ 可带号，无需[条件配分的正算子条件](dose.md#一张振幅表)。(2) 控制的是 $t^2$ 主项，未给出超出正算子域的有界余项。

## 能量空间及有界熵的长度

令 $\sigma=(3-\rho)/2>3/4$。由 $\nu([0,M])\lesssim M^{\rho-1}$ 对 $M\ge1$ 成立，按质量分档得
$$
 \widehat G(\zeta)=\int\frac{4\pi}{|\zeta|^2+m^2}\,d\nu(m)
    \le C\begin{cases}|\zeta|^{-2},&|\zeta|\le1,\\
                      |\zeta|^{-2\sigma},&|\zeta|\ge1.\end{cases}
$$
于是能量有界族局部 $L^2$ 紧，且对每个紧盒 $B$，
$$
    \int_B |H(x+h)-H(x)|^2\,dx
                      \le C_B |h|^{2\sigma}\|H\|^2\quad(|h|\le1).
$$
确实低频部分由 Fourier 的 Cauchy 及 $\widehat G$ 在单位球可积得到函数及梯度的上界，高频部分用 $H^\sigma$ 即可。取模保持能量有界且 $\|P\|\le\|F\|$，按逆核的梯度、差分和杀死项逐项使用 Lipschitz 界。对齐次完备化可先以 $L^2$ 中的能量向量逼近，再用能量弱紧和局部二阶收敛，见[能量恒等式](../rotation/energy.md#能量恒等式)中的同一处理。

若一列全图律 $\eta_t$ 满足 $\mathsf D(\eta_t\mid\mu)\le C t^2$，按[有界熵下的轮廓](../plateau/gather.md#有界熵下的轮廓)的有限高斯投影，任何子列可再取极限使
$$
   t^{-1}\mathsf X(V)\Longrightarrow (V,H),\qquad
   \tfrac12\mathbb E\|H\|^2\le
                         \liminf_t t^{-2}\mathsf D(\eta_t\mid\mu),
   \qquad t^{-2}{:X_a^2:}(w)\Longrightarrow\int w H_a^2
$$
对所选定可数表同时成立。此处可把全部轴都收入 $H$。磁测试有一阶矩收敛，Wick 平方只用 $G^2$ 局部可积和能量收敛蕴含局部二阶收敛。对余张量，任意 $c>0$ 有
$$
      t^{-2}\mathbb E_{\eta_t}|E_T(w)|
       \le \frac{C}{c}+\frac{\log\mathbb E_\mu e^{c|E_T(w)|}}{ct^2}.
$$
由[球冠矩界](cap.md#结论)可先送 $t$ 再送 $c$，右侧趋零。因此令 $\lambda=k/N$，
$$
      \frac{2\alpha^{-1}D_{P_I-\lambda\mathrm{Id}}(w)
                  +\lambda\sum_{a\notin I}{:X_a^2:}(w)}
           {(1-\lambda)t^2}
                 \ \Longrightarrow\ \int w |H_I|^2 .                \tag{3}
$$
左侧为资料读数。若 $\eta_t$ 在资料上与 $\mu_F$ 一致，则右侧必为 $\int w P^2$，故 $|H_I|=P$ 几乎处处。这一步只在 $t^2$ 量级恢复半径。

## 方向与换场

撤场后全图密度为 $dQ_F/dQ_0$，其 $1+\delta$ 次矩至多 $\exp(\delta(1+\delta)t^2\|F\|^2/2)$，由条件 Jensen 即得。因此满足上述熵界，各固定磁测试除以 $t$ 后有全部固定阶矩的一致界。令 $n=H_I/P$，模长一。若 $k\ge2$，按[锚定一处方向](../plateau/align.md#锚定一处方向)有
$$
    d(x,z)=\tfrac12\mathbb E|n(x)-n(z)|^2
                    \le d(x,y)+d(y,z)
$$
对几乎所有三元组成立。直接用该处的原始三窗正性，在每个 Lebesgue 点将平滑窗除以相应点的 $P$ 值，得到锚定式。确实转到极限后每个平滑值受相应 $P$ 平滑值控制，取 $P$ 的 Lebesgue 点即可用有界收敛。条件三窗正性在给定 $\mathcal H_I$ 后逐份成立，来自只隐去第二轴符号的零场铁磁 Ising，因而适用于任意 $Q_F$。若 $k=1$，$d$ 是两处符号不同的概率，也满足同一三角不等式。

在任一较大的固定紧盒上，用 $P$ 的本性下界得
$$
 \int_B d(x,x+h)\,dx\le C_B |h|^{2\sigma}\mathbb E\|H_I\|^2.
$$
分别平滑各节点后串联 $m$ 段，再在起点积分并去平滑，如[三角不等式与能量](../plateau/align.md#三角不等式与能量)。这样上界还可乘 $m^{1-2\sigma}$，故 $n$ 恒定。逐份资料可对重抽磁窗的多项式用共同 Haar 平均，在 $P\,\xi$ 上该平均为常数。高次一致矩及条件 Jensen 即给 (1)。

一根轴时 $P$ 有局部正下界，$F/P$ 亦由同一平移论证为常数，故反号后总可取 $F=P$。以 $Q_F$ 为资料律，以 $\mu_U$ 的条件律补全，记为 $\eta_{t,U}$。由[只换条件律](../plateau/gather.md#只换条件律)的熵公式，$\mathsf D(\eta_{t,U}\mid\mu)=O_U(t^2)$。这里只用条件零场反号对称和磁场高斯性。由 (3) 及上述 $k=1$ 平移论证，任何极限都满足 $H_I=\pm P$，不要求新条件律反号对称。凸性于是给出
$$
          \limsup_t\mathbb E_{Q_F}A_I(U)
              \le\limsup_t t^{-1}\mathbb E_{\eta_{t,U}}\mathsf X(U)
              \le |(P,U)|.
$$
反向由 (1)，零场重抽的条件律以资料概率趋一给
$\mathsf X(U)/t\ge |(P,U)|-\delta$ 至少 $1/3$ 的概率，$\delta>0$ 任意。对指数只留这一事件即得下界。$A_I(U)\ge0$，根据 $dQ_F/dQ_0$ 的二阶矩和 $\mathbb E_{Q_0} e^{t^2 A_I(U)}=e^{t^2\|U\|^2/2}$ 有各阶一致矩，故 (2) 也成立于各固定阶平均范数。若 $(P,U)>0$，上界取等迫使 $\eta_{t,U}$ 的每个极限都有 $H_I=P$。

## 无场符号簇

在 $k=1$ 的有限图上按倾斜场抽绝对值，再按所给绝对值的零场 Ising 图抽 FK 簇。对光滑紧支 $w$，记每个簇的磁权
$$
       c_C(w)=\frac{\sqrt2}{t R^3\sqrt{g_R}}
                       \sum_{i\in C}|s_i^1|w(i/R).
$$
这里取 $F=Gf$，$f$ 光滑紧支，$P=F$ 满足前述正性。对任一有限表 $w_1,\ldots,w_l$ 及控制它们绝对值的非零非负光滑紧支 $w$，令 $C_*$ 最大化 $c_C(w)$。则在原极限次序下
$$
        c_{C_*}(w_j)\to\int P w_j,\qquad
                 \sum_{C\ne C_*}c_C(w)^2\to0
$$
依概率成立。确实给定簇，撤场磁窗除以 $t$ 是独立均匀符号乘各簇磁权之和。由 (1)，该和在 $w$ 的平方趋于常数 $(\int P w)^2$ 于二阶均方。其条件均值 $\sum c_C(w)^2$ 趋向同一常数，条件方差 $2\sum_{C\ne C'} c_C(w)^2c_{C'}(w)^2$ 的平均趋零。由 $\sum c_C^4\le(\max c_C^2)\sum c_C^2$ 得第二式及最大簇磁权的极限。再对 $w,w_j$ 的磁窗乘积取符号平均，由其余各簇的平方和可略得第一式。这也可读成仅需角图的条件结论。它尚未说明穿过某张割面的单簇在割面上有多少磁权。
