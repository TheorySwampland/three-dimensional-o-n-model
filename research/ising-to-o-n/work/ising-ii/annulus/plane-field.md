# 任意平面分区与弱外端

## 定理

取方格 $\mathbb Z^2$ 中的任意有限子图，全部顶点任意分为 $X,M$。半图指数的面内边强在 $[0,0.235]$，按此分区写成
$$
\mathcal J=\begin{pmatrix}J&C\\ C^{\mathsf T}&W\end{pmatrix}.
$$
半图还有同一个外端 $z$，以 $0\le K_i\le0.004$ 连向各 $i\in X$。共同记录 $M$ 不直接接外端。没有其他未观测点。记
$$
D=(I-J/2)^{-1},\qquad v=C^{\mathsf T}D K,\qquad d=1-z\cdot z'.
$$
对全部角度，按[平面接缝](../seam.md)的记号有
$$
\boxed{\quad
\mathcal A:=\frac{\int A_z A_{z'}\,dm}{\int A_0^2\,dm}
\le \mathcal B\exp(-0.002d\|v\|^2),
\qquad
\mathcal B:=\frac{\int B_z B_{z'}\,dm}{\int B_0^2\,dm}.\quad}\tag{1}
$$

这里记录区可以有任意宽度，跨边无需匹配，所有面内强度按合并图可到 $0.47$。与[一层记录](strip.md)相比，外端强度上限降低了。它是明确的充分条件，并未对三维半空间积分后的多端相互作用作此假设。

## 反向的局部传播

考虑一般有限 $XY$ 图，写边强为 $2L_{ij}$，纵向有符号外场为 $2h_i$，记横向核 $T_{ij}=\langle Y_iY_j\rangle$。若
$$
|h_i|+\sum_l L_{il}\le0.95,
$$
则对 $j\ne i$，
$$
T_{ij}\ge a\sum_l L_{il}T_{lj},\qquad a=0.555.\tag{2}
$$
上界方向由[共同横向比较](transverse.md)给出，系数为一。(2) 的证明需要在给定其余点的分布中保留被积分点的归一化因子。

删去 $i$，令
$$
u=h_i+\sum_l L_{il}X_l,\qquad
t=\sum_l L_{il}Y_l,\qquad r=\sqrt{u^2+t^2}.
$$
积分掉 $i$ 后，(2) 两侧之差的分子是删点图中
$$
\mathbb E^{(i)}[Y_j f_u(t)],\qquad
f_u(t)=t\left[\frac{I_1(2r)}r-a I_0(2r)\right].
$$
分母为 $\mathbb E^{(i)} I_0(2r)$。固定除 $i$ 外的纵向分量，剩余符号为零场铁磁 Ising。$f_u$ 是奇函数，并在允许取值间递增。确实，
$$
f_u'(t)\ge 1-a+\sum_{n\ge1}\left(\frac1{n+1}-a\right)
\frac{(2n+1)\,0.95^{2n}}{(n!)^2}>0.022.
$$
对 $n\ge1$ 的系数为负，故导数中的 $r^{2n}+2nt^2r^{2n-2}$ 可用其上界。最后数值取至 $n=8$，余项绝对值用首个略去项乘 $1.02$ 即可。因此两奇函数的乘积期望由 FKG 非负，证得 (2)。

## 两个图中的同一测试

合并图面内边为 $2\mathcal J$，在 $X$ 上施加同向场 $2K$，令 $p$ 为 $M$ 上的纵向磁化。用 $T_A$ 表示整图横向核，$T_A^{MM}$ 为它在共同记录上的限制。由 (2)，
$$
T_A^{XM}\ge a J T_A^{XM}+a C T_A^{MM}
\ge0.
$$
因 $a>1/2$，逐项迭代并用整体旋转恒等式 $p=2 T_A^{MX}K$，得到
$$
p\ge 2a T_A^{MM} v.
$$
如[一层记录的线性测试](strip.md)，对 $m$ 使用测试向量 $a v_i(z-z')$ 的 Cauchy–Schwarz 及[单方向中心化压强界](../../walsh/finite/pencil.md)，得到
$$
-\log\mathcal A\ge d(a v^{\mathsf T}p-a^2 v^{\mathsf T}T_A^{MM} v)
\ge d a^2 v^{\mathsf T}T_A^{MM}v.\tag{3}
$$

拆点图有两份 $X$，其各自内部强度为 $J$，分别以 $C$ 接到 $M$，$M$ 的内部强度仍为 $2W$。在 $X^+,X^-$ 上分别加相反场 $K,-K$，记横向核为 $T_B$。由[两外端角压强比较](transverse.md)式 (5)，
$$
-\log\mathcal B\le d K^{\mathsf T}T_B^{+-}K.
$$
再由该页 (1)，先对 $X^+$ 迭代，再对 $X^-$ 迭代，
$$
T_B^{+-}\le D(C/2) T_B^{M-}\le D(C/2)T_B^{MM}(C^{\mathsf T}/2)D.
$$
于是
$$
-\log\mathcal B\le\tfrac d4 v^{\mathsf T}T_B^{MM}v.\tag{4}
$$

## 两种记录核的差

设 $T_{A,0},T_{B,0}$ 为相应零场核。零场时横向核等于点积核的一半。加回两份 $X$ 间的无限强边，由 Ginibre 逐项有
$$
T_{B,0}^{MM}\le T_{A,0}^{MM}.
$$
下文量化两个核取不同场时的误差。只对非负向量作二次型比较。

### 每对点的误差

若一图外场均为非负，令 $m_i$ 为其纵向磁化，$T$ 为横向核，$T_0$ 为零场核。纵向中心化协方差 $L$ 逐项满足 $L\le T\le T_0$，见[正场响应](../../lee/response.md#正场与分离源)。由 Ginibre，
$$
2T_0(i,j)\le\langle\cos(\theta_i-\theta_j)\rangle
=m_i m_j+L_{ij}+T_{ij}\le m_i m_j+2T_{ij}.
$$
所以 $T\ge T_0-mm^{\mathsf T}/2$。若外场任意换号，记新核为 $T_\pm$。分别用[双角公式](twist.md)比较角差与角和的谐波，
$$
2T_\pm(i,j)\le
\langle\cos(\theta_i-\theta_j)\rangle+
\langle\cos(\theta_i+\theta_j)\rangle
=2(m_i m_j+L_{ij}).
$$
右边均取非负场，因此 $T_\pm\le T_0+mm^{\mathsf T}$。

取 $\varepsilon=0.004$。在合并图，按[零场简单路上界](separation.md)以 $b=0.229> I_1(0.47)/I_0(0.47)$ 计步。再用正场磁化 $m=T(2K)$ 和 $T\le T_0$，得
$$
\|m_A\|_\infty\le \left(1+\frac{4b}{1-3b}\right)\varepsilon<4\varepsilon .
$$
在拆点图，将两个场均取正。由[横向上界](transverse.md)，半耦合矩阵在 $X^\pm$ 的行和至多 $0.47$，在 $M$ 至多 $0.94$。磁化等于横向核乘场。若磁化最大值为正，必在 $X^\pm$ 取得，因为 $M$ 上没有场。故
$$
\|m_{B,+}\|_\infty\le\frac{\varepsilon}{2(1-0.47)}<\varepsilon.
$$
综上，$T_{A,0}-T_A$ 逐项至多 $8\varepsilon^2$，$T_B-T_{B,0}$ 逐项至多 $\varepsilon^2$。特别地 $T_A(i,i)\ge1/2-8\varepsilon^2$。

### 远点行和

在合并图，从给定点至方格 $\ell^1$ 距离至少 $16$ 的零场核行和至多
$$
\frac{2b(3b)^{15}}{1-3b}<0.0053.
$$
在拆点图，取 $R$ 为全图半耦合矩阵。由 (2) 的上界方向，$T_B\le\tfrac12(I-R)^{-1}$ 逐项。将两份点都投影到相应方格位置。每个点往指定相邻方格点的半耦合之和至多 $w=0.235$，包括从 $M$ 同时接到两份 $X$ 的情形。故对每组符号 $\sigma\in\{\pm1\}^2$，长度 $n$ 的游走按最终位移 $y$ 再加权 $e^{0.3\sigma\cdot y}$ 时，总权至多 $(4w\cosh0.3)^n$。对四个方向求和，方格 $\ell^1$ 距离至少 $32$ 的横向核行和至多
$$
\frac{2e^{-0.3\cdot32}}{1-4w\cosh0.3}<0.0078.
$$

### 闭合

$M$ 没有复制，故近点数按方格距离严格小于 $16$ 和 $32$ 计分别至多 $481,1985$。对非负 $v$，以近点的逐项误差和远点的行和控制二次型，得到
$$
v^{\mathsf T}(T_B^{MM}-T_A^{MM})v
\le \big((481\cdot8+1985)\varepsilon^2+0.0053+0.0078\big)\|v\|^2
<0.107\|v\|^2.
$$
由 $T_A$ 逐项非负及其对角下界，
$$
v^{\mathsf T}(4a^2 T_A^{MM}-T_B^{MM})v
\ge\big[(4a^2-1)(1/2-8\varepsilon^2)-0.107\big]\|v\|^2
>0.008\|v\|^2 .
$$
代回 (3)、(4) 即得 (1)。
