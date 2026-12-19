# 不同端面操作之间的反射补偿

以下比较用于给两面添加真实边和辅助角的情形。将所有辅助角积分后，若面内已经留下许多新耦合，只比较放开端角时的对数代价并不能直接控制相对原图的混合压强。这里用时间反射正性消去这层差异。

## 一次比较

取有限横截面、时间两侧自由延伸至无穷的平稳柱。对任意两个相同平面上的有界严格正权函数 $f,g$，分别归一为单面期望一。定义
$$
 P_d=\log\mathbb E[f(\omega_0)f(\omega_d)],\quad
 W_d=\log\mathbb E[g(\omega_0)g(\omega_d)],\quad
 B_d=\log\mathbb E[f(\omega_0)g(\omega_d)],\quad
 F_d=P_d-2B_d+W_d.
$$
$f$ 可以将每一面中的一组标签全部固定零角，$g$ 在完全相同的图上把这些角积分掉。这样 $F_d$ 中每一项都有同样的增强图，只变标签。$P_d,W_d$ 各自用未增强的平稳柱归一。

对 $1\le k<d$，
$$
 \boxed{\quad P_d-P_{2d-k}\le F_d+W_k-W_d .\quad}                     \tag{1}
$$
实际上 $2B_d\le P_{2d-k}+W_k$ 是正的时间转移算子下的 Cauchy–Schwarz，见[端角正谱矩](finite/route/pair.md#端角的正谱矩)。两个对角读数非负，随距离不增且凸。取 $d_0\ge4$，递推
$$
 k_j=\lfloor d_j/2\rfloor,\qquad d_{j+1}=2d_j-k_j .
$$
有 $k_{j+2}\ge d_j$，分别对两个奇偶序列望远镜求和得到
$$
 P_{d_0}\le P_{d_J}+2W_{k_0}+\sum_{j<J}F_{d_j}.                         \tag{2}
$$
这些式子可除以面积再取极限，也可只在有限柱先应用。

## 从一处曲率到对角读数

设 $f$ 对应一张真实铁磁增强图上的若干固定角，所有新增顶点、边及源都只作用于该面，并使两面模型镜像相同。在 $P_d$ 中转动一面全部标签，记零角曲率除以面积的极限为 $\tau_d$，混合压强密度极限记为 $p_d$。只要求各固定距离下这些极限沿同一横向子列存在。假定
$$
 \tau_j\le X/j^2,\qquad j\ge2 .
$$
则有绝对常数 $c>0$，使对 $d\ge4$ 和 $2\le k\le d/2$，
$$
 \boxed{\qquad p_k\ge c\, d^2\tau_d^2/X .\qquad}                       \tag{3}
$$

证明是[单小块的二进迭代](finite/route/pair.md#二进迭代把十二次幂降到八次幂)的面积极限版。写 $p_j(A)$ 为一面标签共同转动纯虚角 $-\mathrm i A$ 后的对数配分比除以面积，归一常数仍为两份单面配分。考虑有限截面，以下不等式再除以面积取极限。对每个 $j$，未取对数的比值作为实角函数的 Fourier 系数是非负谱矩，关于距离对数凸。故
$$
 p_j(q A)\le (1-q)p_k(0)+q p_{2j}(A),
 \qquad q=(j-k)/(2j-k),\quad j\ge d .
$$
这是逐项谱矩比较再用 Hölder，无需求和余量。由[两端角乘积](../lee/phase/angle.md)，
$$
 p_j(0)+\tfrac12(1-C A^2)\tau_j A^2\le p_j(A)
 \le p_j(0)+\tfrac12(1+C A^2)\tau_j A^2
$$
对小实数 $A$ 成立。这里不必假设虚角的极限存在，用两边估计后再取极限即可。$p_j(0)=p_j\ge0$ 且 $p_{2j}(0)\le p_k$，故
$$
 \tau_j\le q^{-1}(1+C A^2)\tau_{2j}+C p_k/A^2.
$$
迭代 $j=2^i d$，$0\le i<J$，令 $A_i^2=c_0 2^{(i-J)/2}$。由 $\sum_i A_i^2\le C$、$\prod_{i<m}q_i^{-1}=(2^m d-k)/(d-k)\le2^{m+1}$，
$$
 \tau_d\le C 2^{-J}X/d^2+C2^J p_k .
$$
若 $\tau_d>0$，取 $2^J\asymp X/(d^2\tau_d)$，固定倍数充分大即可吸收第一项。此即 (3)。

## 用一小段的释放代价求下界

继续设 $f,g$ 分别固定及积分同组标签，$w_j$ 为 $W_j$ 的压强密度，$e_j$ 为 $F_j$ 的密度。取一个尺度 $n\to\infty$ 及 $X\to\infty$、$X\le Cn$，写 $s=X/n^2$，假定
$$
 0\le w_j\le p_j\le CX/j^2,\qquad
 \tau_j\le X/j^2,\qquad
 \tau_{\lfloor n/2\rfloor}\ge c\,s X^{-2\sigma},
 \qquad 0<\sigma<1/4.
$$
给定 $\epsilon>0$，若对每个固定 $c_1>0$、所有 $j\ge c_1 n$ 有
$$
 0\le e_j\le C_{c_1}
 \left[\frac{\tau_j}{X^{2\sigma+\epsilon}\log^2(2n)}
       +\frac{1+\log(1+X)}{n^2}\right],                                \tag{4}
$$
则对一个固定 $0<\eta<1/2$ 和 $c_2>0$，有
$$
 \boxed{\quad w_{\lfloor\eta n\rfloor}\ge c_2 s X^{-4\sigma}.\quad}     \tag{5}
$$

令 $a_i=\lfloor n/2^{i+1}\rfloor$、$U_i=\sup_{j\ge a_i}\tau_j$。在只依赖 $\sigma,\epsilon$ 的有限个起始指标中必有 $U_{i+1}\le X^\epsilon U_i$，否则不断相乘与 $U_i\le C_i s$ 矛盾。选取满足此式的 $i$。在 (3) 中取 $k=a_{i+1}$ 和某个 $d\ge a_i$ 使 $\tau_d\ge U_i/2$，得
$$
 p_{a_{i+1}}\ge c_3 U_i^2/s.
$$
在 (2) 取 $d_0=a_{i+1}$，迭代至 $d_J\ge C_4 n X^{2\sigma}$，第一次到达就停。于是 $p_{d_J}\le C C_4^{-2}s X^{-4\sigma}$，可取 $C_4$ 充分大使它不超过上一个下界的四分之一。$J\le C(1+\log X)$。第一项释放误差的和至多为
$$
 C(1+\log X)\frac{ U_i X^\epsilon}{X^{2\sigma+\epsilon}\log^2(2n)}
 =o(U_i^2/s),
$$
此处使用 $X\le C n$。第二项之和至多 $C(1+\log X)^2/n^2=o(s X^{-4\sigma})$。由 (2) 得 $w_{k_0}\ge c s X^{-4\sigma}$。令 $\eta$ 充分小，使 $\lfloor\eta n\rfloor\le k_0$ 对上述有限种 $i$ 均成立，便得 (5)。

该推导的作用是只给 (4) 中实际两张同图标签间的曲率付费。若把它改成未经增强时的全钉曲率上界 $X/j^2$，一般需要更大的释放精度。
