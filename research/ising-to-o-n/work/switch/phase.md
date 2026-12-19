# 有符号高通场的淬火热响应和首个虚极点

在[随机四阶检验](vector.md)的基础上，以下给出真实 Gibbs 倾斜以及复参数配分函数的高斯候选极限。任意固定有限分量均适用。二点平方尾紧是本页的实质输入。结论在由单层协方差决定的**整个开圆盘**内成立。对于实参数，随机场使极限协方差的逆增加正常数，同时热均值的整个格点向量在普通二次范数下趋零。对于虚参数出现相反方向的变化。有限图的配分函数均为整函数，本页没有证明在首个虚极点附近有一致的局部有界性。

## 设定

设 $Y_i=b_i s_i$ 是有限窗口的加权铁磁球面自旋，$|s_i|=1$，$b_i>0$，$1\le N<\infty$ 固定，零场单分量协方差为 $A$。$N=1$ 取 Ising。将空间坐标等距嵌入固定有界区域的 $L^2$，在本页省略格距指标。设

* $A\to A_\infty$ 于 Hilbert–Schmidt 范数，$\lambda=\|A_\infty\|_{\rm op}>0$。
* 对固定有限组 $L^2$ 线性测试，$Y$ 趋于中心高斯场 $\Phi$，各颜色独立，协方差为 $A_\infty$。
* 每个固定有界 $L^2$ 线性测试有所有固定实参数的统一指数矩。对以下选用的网格基及其有限组合有同一性质。

最后一条由[磁窗次高斯界](../continuity/endpoint.md)和协方差算子范数上界得到，因为把线性测试逐点换成模不改变 $L^2$ 范数。采用格胞嵌入时，固定测试在格点上取相应系数。取 $P=P_k$ 为固定精度的小块常数正交投影，$D_0=I-P$。只需每个固定 $k$ 时投影秩有界，有正交基逐个收敛到连续空间的对应正交基，且连续端投影在 $k\to\infty$ 时强趋恒等。对各个颜色使用同一空间投影。以下先取格距极限，再送 $k\to\infty$。记
$$
\tau=\|Y\|^2=\sum_i b_i^2=N\operatorname{tr}A,\qquad
v=N\operatorname{tr}(D_0 A),\qquad
Q_P(Y)=\|PY\|^2-N\operatorname{tr}(PA).
$$
关键等式为 $\|D_0Y\|^2-v=-Q_P(Y)$。

取标准实高斯向量 $\eta$，在空间位置和颜色间全独立。对复数 $z$ 与固定有限个线性测试的复组合 $u$，定义
$$
Z_j(z,u)=\mathbb E_Y\left[
Y^{\otimes j}\exp\left(z\eta\cdot D_0 Y-z^2v/2+u\cdot Y\right)\right],
\qquad j=0,1,\ldots .
$$
$j=0$ 时张量因子是一。测试与自旋的配对按双线性延拓，张量的范数为复 Hilbert 空间范数，即格点上各有序标签的平方模之和再开根号。每个 $Z_j$ 只对热变量平均，外部噪声仍随机。

## 结论

定义
$$
C_z=A_\infty(I+z^2 A_\infty)^{-1},\qquad
Z_*(z,u)=\det{}_2(I+z^2 A_\infty)^{-N/2}
\exp\!\left(\tfrac12\sum_a u^a\cdot C_z u^a\right).
$$
若 $\lambda_l$ 是 $A_\infty$ 的特征值，$\det{}_2$ 在此表示 $\prod_l(1+z^2\lambda_l)e^{-z^2\lambda_l}$，分支从 $z=0$ 选取。令 $T_j(z,u)$ 为均值 $C_z u$、协方差 $C_z\otimes I_N$ 按 Wick 公式给出的 $j$ 阶矩张量。因 $C_z$ 是 Hilbert–Schmidt 算子，$T_j$ 属于对应 Hilbert 张量积。则对 $|z|<1/\sqrt\lambda$ 中任意紧集及任意固定有限维的 $u$ 紧集 $K$，
$$
\boxed{
\lim_{k\to\infty}\limsup_{\rm lattice}
\mathbb E_\eta\sup_{(z,u)\in K}
\|Z_j(z,u)- Z_*(z,u)T_j(z,u)\|^2=0.
}\tag{1}
$$
同样结论对任意固定阶参数导数成立。这里 $K$ 表示上述参数紧集的乘积。若取适当缓慢增长的网格精度，可以同时实现可数个这样的估计。

特别地，实 $z$ 下令 $\langle\cdot\rangle_{z,\eta}$ 为只加 $z\eta\cdot D_0Y$ 的热律。则在同一两步极限中
$$
\|\langle Y\rangle_{z,\eta}\|\longrightarrow0,\qquad
\|\operatorname{Cov}_{z,\eta}(Y)-C_z\otimes I_N\|_{\rm HS}\longrightarrow0
\tag{2}
$$
均依概率，且在闭子区间上一致。证明只需除以极限非零的 $Z_0$，再减均值外积。这里的协方差收敛不包含迹收敛。实际热方差的总迹与原值之差等于 $-\|\langle Y\rangle_{z,\eta}\|^2$，而 $C_z-A_\infty$ 对实 $z\ne0$ 有严格负的有限迹。因此该变化在有限个低频方向上可见，并须由更多格点方向补偿。

## 一个差场积分界

设 $Y'$ 为独立副本，令 $W=Y\cdot Y'$，$n_t(h)=\mathbb E e^{tW+h\cdot(Y-Y')}$，其中 $h$ 为任意实向量。由[双层压力](overlap.md)可知 $n_t(0)$ 在 $0\le t<1/\lambda$ 内局部一致有界。Ising 用[双层 Wick 比较](../loop/overlap.md#极点以内)。下面证明对任意固定有限秩的上述投影 $P$，
$$
\sup_{\rm lattice}\mathbb E
 \exp\!\left(t W+\tfrac t2\|P(Y-Y')\|^2\right)<\infty,
\qquad 0\le t<1/\lambda .
\tag{3}
$$
秩固定时常数可依赖投影。若需要沿参数紧区间一致，只要取略大的 $t$ 再用凸性。

首先对 $s>0$，
$$
n_s(h)\le n_s(0)\exp(\|h\|^2/(2s)).
$$
这是因为 $sW=s\tau-s\|Y-Y'\|^2/2$，配方后出现高斯函数在 $Y-Y'$ 减某个平移上的平均。这个平均在零平移最大。事实上 $Y-Y'$ 的特征函数是模平方，高斯的 Fourier 密度非负，用 Fourier 反演即可。

该上界正好处于不可直接积分的端点。给定 $0<t<s<1/\lambda$，取 $\theta=t/s$。零场线性次高斯界给 $n_0(h)\le e^{C\|h\|^2}$，常数一致。取 $0<\delta<1$，用 Hölder 得
$$
\begin{aligned}
n_t(h)&\le n_s((1-\delta)h/\theta)^\theta
          n_0(\delta h/(1-\theta))^{1-\theta}\\
&\le n_s(0)^\theta
\exp\left[\left(\frac{(1-\delta)^2}{2t}
 +\frac{C\delta^2}{1-\theta}\right)\|h\|^2\right].
\end{aligned}
$$
固定充分小的 $\delta$ 使括号严格小于 $1/(2t)$。以 $h=\sqrt t\,P Z$、$Z$ 标准高斯积分就得到 (3)。这里的 $C$ 可由将每个格点的向量测试换成其长度后使用 $\sup\|A\|_{\rm op}<\infty$ 取得，无需有符号高斯支配到实际协方差。

## 二阶噪声矩

先对 $\eta$ 积分，精确得到
$$
\mathbb E_\eta Z_j(z,u)=
\mathbb E_Y Y^{\otimes j} e^{-z^2 Q_P(Y)/2+u\cdot Y},
\tag{4}
$$
$$
\begin{aligned}
\mathbb E_\eta\|Z_j(z,u)\|^2
=\mathbb E_{Y,Y'} W^j\exp\Big(
&-z^2 Q_P(Y)/2-\bar z^2 Q_P(Y')/2\\
&+|z|^2 Y\cdot D_0Y'+u\cdot Y+\bar u\cdot Y'\Big).
\end{aligned}\tag{5}
$$
写 $z=x+\mathrm i y$，$t=|z|^2$。除线性项及固定投影下的有界常数外，(5) 指数的实部恰为
$$
t W-\tfrac{x^2}2\|P(Y+Y')\|^2+\tfrac{y^2}2\|P(Y-Y')\|^2 .
$$
故 (3) 在稍大参数上的结论，加上 Hölder、固定测试的次高斯界与 $W$ 的固定阶矩界，给 (5) 的一致可积性。对 (4) 的固定张量坐标，可直接用 (5) 的 $j=0$ 版本控制 $Z_0$，再通过有限个 $u$ 方向的 Cauchy 导数取矩。也可用 $\mathbb E e^{t\|P Y\|^2/2}$ 的固定秩界，后者在此需要相应测试的锐次高斯常数，故通常以导数方式为便。

更具体地，(4) 在 $j=0$ 时的绝对值被积项为 $\exp(-\operatorname{Re}(z^2)Q_P/2+\operatorname{Re}u\cdot Y)$。取实数 $r$ 满足 $\max(0,-\operatorname{Re}z^2)<r<1/\lambda$，先在 (5) 的 $j=0,z=\mathrm i\sqrt r,u=0$ 得二阶上界，再对 $\eta$ 用 Jensen，即知 $\mathbb E e^{r Q_P/2}$ 一致有界。因 $Q_P$ 的下界在固定投影时一致，配合 Hölder 即得 (4) 的所需一致可积性。

## 两步极限

固定 $P$ 后，由[层间重叠的联合收敛](overlap.md#高斯候选下到首个极点)，(4) 的各固定坐标与 (5) 均传入连续高斯场。再送 $k\to\infty$。在高斯端，$Q_P$ 在二次均值下趋于 $\sum_{a,l}\lambda_l((Z_l^a)^2-1)$，因为 $A_P=A_\infty^{1/2} P A_\infty^{1/2}$ 趋于 $A_\infty$ 的 Hilbert–Schmidt 范数差为零。$Y\cdot D_0Y'$ 亦在二次均值下趋零。下述估计保证这里没有因 $P$ 的秩增加而失控。记 $A_D=A_\infty-A_P$，则 (5) 实部的中心化高斯二次式在和、差模式上的算子分别是
$$
-\operatorname{Re}(z^2)A_P\pm |z|^2 A_D .
$$
二者的最大本征值均不超过 $|z|^2\lambda<1$，Hilbert–Schmidt 范数也一致有界。故稍大倍数下的指数矩一致有界。这由对角化后中心化平方指数的乘积公式直接得到。线性测试与 $W^j$ 仍只需 Hölder。各界在参数紧集上成立。

于是 (4) 的弱极限为 $Z_* T_j$，因为高斯的中心化二次倾斜给协方差 $C_z$，配分函数为 $Z_*$。该计算可先在有限特征方向上做，再由上述指数矩控制传极限；复参数也可从实参数解析延拓。(5) 的极限恰是 $\|Z_* T_j\|^2$，因两份在极限权下分开，$W^j$ 的平均为相应的张量内积。对无限秩 $W$ 可先作有限秩截断再取极限。弱极限和二次范数极限合并，给出每个参数点的均方收敛。

为取得 (1) 的紧集一致性，在稍大复多圆盘中对 Hilbert 空间值解析差使用平方范数的平均值上界。固定投影时以上各参数点的二次矩有共同界，因此可将格距极限移入该体积积分。高斯端再用独立于投影的共同界，将 $k$ 极限移入。有限覆盖得到 (1)，导数版本由 Cauchy 公式得到。

## 虚极点

记 $m\ge1$ 为 $\lambda$ 的重数。沿 $z=\mathrm i q$，$u=0$，有
$$
Z_*(\mathrm i q,0)\asymp (1-q^2\lambda)^{-Nm/2}
\qquad(q\uparrow1/\sqrt\lambda).
$$
因此只要证明在该虚点某个邻域上正则化格点配分函数的上确界在概率下一致有界，就不可能有本页的高斯候选。有限格点的整性不提供这个邻域界。单用未正则化的特征函数模不超过一，也不能补上 $e^{q^2 v/2}$ 的代价。
