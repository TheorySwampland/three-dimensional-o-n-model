# 横向核在正外场下的逐步削弱

在有限无向无自环图上取 $XY$ 单位圆自旋 $(X_i,Y_i)$，指数为 $\sum_{\{i,j\}}J_{ij}s_i\cdot s_j+\sum_i h_i X_i$，其中 $J_{ij}\ge0$，$0\le h_i\le1$。记 $d_*=\max_i\sum_j J_{ij}$，$c_*=\tfrac12 e^{-d_*-1}$。按[逐点磁响应](response.md)的约定，$C$ 为零场单分量二点函数，$T$ 为带场横向二点函数，$m$ 为带场第一分量的均值向量。以下是直接推导的有限图比较。

## 结果

定义 $b_i=m_i(h_i+\sum_y J_{iy}m_y)$。则逐项有

$$
0\le C-T\le c_*^{-1}\, T\operatorname{diag}(b) C. \tag{1}
$$

在最大耦合总和有界、非负齐次场 $h\le1$ 的情形，若无限体积零场自由磁化率发散，则正场热力学磁化强度满足

$$
m(h)\ \ge\ \left(\frac{c_*}{c_*^{-1}+d_*}\right)^{1/3} h^{1/3}. \tag{2}
$$

这里无限体积取 $\mathbb Z^3$ 平移不变的最近邻模型。结论 (2) 是下界，不能当作控制正边界磁化所需的上界。在临界自由磁化率发散点它推出，若 $m(h)=h^{1/\delta+o(1)}$ 且 $\delta>0$，则 $\delta\ge3$。不先验排除自发磁化。

## 有限图证明

对每个 $p=(p_i)_i\in[0,1]^V$，把耦合改成 $p_i p_jJ_{ij}$，外场改成 $p_i h_i$，自旋依然是单位圆坐标。给各量添下标 $p$，配分函数为 $Z_p(h)$。记 $p'=p^{i,u}$ 表示仅将 $p_i$ 乘 $\sqrt u$，$0\le u\le1$，并定义

$$
R_h(p,i,u)=\frac{Z_{p'}(h)}{Z_p(h)},\qquad P(p)=\log Z_p(h)-\log Z_p(0).
$$

Ginibre 圆周谐波不等式对 $\cos\theta_i$ 和 $\cos(\theta_i-\theta_j)$ 给出非负期望与非负互协方差，故 $m_p\le m$ 且 $C_p\le C$，$\partial_{p_i}P\ge0$。由[正场 Ward 公式](response.md#正场与分离源)及平行响应控制，

$$
\begin{aligned}
0\le\langle s_i\cdot s_y\rangle_{p,h}-\langle s_i\cdot s_y\rangle_{p,0}
&= m_{p,i}m_{p,y}+\operatorname{Cov}_{p,h}(X_i,X_y)+T_p(i,y)-2C_p(i,y)\\
&\le m_{p,i}m_{p,y}.
\end{aligned}
$$

所以 $0\le\partial_{p_i}P\le b_i$，也即

$$
e^{-1-d_*}\le R_h\le R_0\le1,\qquad
R_0-R_h=R_0(1-e^{P(p')-P(p)})\le R_0 p_i b_i. \tag{3}
$$

左端直接用改变的哈密顿量绝对值至多 $1+d_*$。这些估计统一于删弱的历史 $p$。

下面从闭单位圆盘上的散度定理出发。对任意光滑函数 $L$，圆上均匀概率 $d\sigma$ 满足

$$
\int Y L(X,Y)\,d\sigma
=\tfrac12\int_0^1\int (\partial_Y L)(\sqrt u X,\sqrt u Y)\,d\sigma\,du .
$$

在格点 $i$ 取 $L=Y_j$ 乘 Gibbs 权，导数中没有外场项，因为外场完全沿 $X$ 方向。得到

$$
T_p(i,j)=
\frac{\mathbf1_{i=j}}2\int_0^1 R_h\,du+
\sum_y\frac{p_i p_y J_{iy}}2
\int_0^1 R_h\,u^{\mathbf1_{i=j}/2} T_{p'}(y,j)\,du. \tag{4}
$$

这与 [零场的带标记游走](../infrared/scale.md#首次越界与临界下界) 是同一种逐步削弱，横向坐标使其在正场下保持同样形式。特别地 $T_p(i,i)\ge c_*$。

固定 $j$，把 $i,p$ 作为状态，定义正算子

$$
(\mathcal L U)(p,i)=\sum_y\frac{p_i p_y J_{iy}}2\int_0^1 R_h U(p',y)\,du.
$$

从零场 (4) 减去正场 (4)。把配分比的差乘以零场尾段，用 (3) 将其总和控制为 $p_i b_i C_p(i,j)$。其余项为带 $u^{\mathbf1_{i=j}/2}\le1$ 的正场传播，尾段 $D(p,i)=C_p(i,j)-T_p(i,j)\ge0$，于是

$$
D(p,i)\le p_i b_i C(i,j)+(\mathcal L D)(p,i). \tag{5}
$$

对任意固定 $x$，乘上 $p_x$ 的 (4) 中的额外根号恰好把 $p_x$ 变成 $p'_x$，因而 $U_x(p,i)=p_xT_p(i,x)$ 满足

$$
U_x(p,i)=\tfrac12 \mathbf1_{i=x}p_i\int_0^1R_h\,du+(\mathcal L U_x)(p,i)
\ge c_*\mathbf1_{i=x}p_i+(\mathcal L U_x)(p,i).
$$

故 $Q=c_*^{-1}\sum_x b_x C(x,j) U_x$ 满足 $Q\ge p_i b_i C(i,j)+\mathcal L Q$。由 (5) 有 $D-Q\le\mathcal L^n D$ 对一切 $n\ge1$ 成立。

余项确实趋零。对于长 $n$ 的游走，仅保留每步出发点的 $p$ 因子并用 $R_h\le1$。若从点 $x$ 出发共 $k_x$ 次，这些因子中的积分至多为 $\prod_{\ell=0}^{k_x-1}(1+\ell/2)^{-1}\le 2^{k_x}/k_x!$。总边权求和至多 $(d_*/2)^n$，并且 $\prod_x k_x!\ge n!/|V|^n$。从而 $\|\mathcal L^nD\|_\infty\le(d_*|V|)^n/n!$，此处先固定有限图再令 $n\to\infty$。在 $p=\mathbf1$ 读取即得 (1)。

## 热力学极限

取 $h_i=h>0$。自由有限盒的磁化值由铁磁耦合单调性和嵌入比较不超过全空间极限 $M=m(h)$。由 $m=T h\mathbf1$ 与 $T(i,i)\ge c_*$ 得 $h\le M/c_*$ 及 $\|T\|_{\infty\to\infty}\le M/h$，于是 $\max_i b_i\le(c_*^{-1}+d_*)M^2$。对 (1) 取最大行和得到

$$
\|C\|_{\infty\to\infty}
\le \frac{M}{h}+
 c_*^{-1}(c_*^{-1}+d_*)\frac{M^3}{h}\|C\|_{\infty\to\infty}.
$$

若自由无限体积磁化率发散，则有限盒原点行和随穷竭趋于无穷，因此得到 (2)。同理由有限支撑下的 (1) 可在无限体积逐项比较，右端发散时只作扩展实数不等式。

## 零场树图上界

在 (1) 取 $h_i=t f_i$，$f_i\ge0$，$F=\sum_i f_i X_i$，$c_i=(Cf)_i$。除以 $t^2$ 并令 $t\downarrow0$，得到

$$
0\le C(i,j)\langle F^2\rangle-\langle Y_iY_j F^2\rangle
\le 2 c_*^{-1}\sum_x C(i,x)C(x,j)c_x(f_x+\sum_y J_{xy}c_y).
$$

以 $f_i f_j$ 求和。由旋转不变性 $\langle(\sum_i f_i Y_i)^2 F^2\rangle=\langle F^4\rangle/3$，且 $f_x\le2c_x$。对 $J$ 用对称性及 $a^3 b\le(3a^4+b^4)/4$ 即得

$$
0\le -\kappa_4(F)\le 6c_*^{-1}(2+d_*)\sum_x c_x^4 . \tag{6}
$$

该不等式与[单点下界](response.md#直接下界)方向相反。特别地，若在无限体积 $\sum_x C(0,x)^4<\infty$，则可直接使用 (6)，因为各有限盒中的 $c_x$ 由无限体积的对应正量控制。在三维自由磁化率临界点，[两尺度上界](../infrared/scale.md)给出 $C(0,x)\lesssim(1+|x|_\infty)^{-1}$，所以对每个有限支撑 $f$ 此条件满足。
