# 任意阶插入的正场核与全截面平方和

取[正场部分配对](fieldpair.md)的模型，沿用其 $K_a,M(a),\chi(a),B_R,P,\Pi(E)$，令 $N=|B_R|$。给任意正整数 $k$，任意复张量 $c$ 在 $B_R^k$ 上，写
$$
 A_c=\sum_{\mathbf x} c_{\mathbf x}\prod_{j=1}^k e^{\mathrm i\omega_{x_j}},
 \qquad
 V_{a,L}(x,y)=M(a)^2+4k\sum_{j\ge1\ {\rm 奇}} K_a(jL,x-y).
$$
$L$ 为正偶数，$a>0$。点允许重复，张量无需对称。则
$$
 \boxed{\begin{aligned}
 e^{-L(E+F)}\|\Pi(E) A_c \Pi(F)\|^2
 &\le \|P^{L/2} A_c P^{L/2}\|^2
 \le \langle |c|,V_{a,L}^{\otimes k}|c|\rangle\\
 &\le\left[N M(a)^2+2k\chi(a)/L\right]^k\|c\|_2^2 .
 \end{aligned}}                                                      \tag{1}
$$
与[真空张量估计](tensor.md)相比，新界使用可选正场，付出未配对腿的代价，无一荷能隙分母。特别地，$L(E+F)\le C_0 k$ 且 $a M(a)\ge k/(LN)$ 时，对两带中的单位向量 $\phi,\psi$ 有
$$
 \sum_{\mathbf x\in B_R^k}
 \left|\left\langle\phi,\left(\prod_{j=1}^k e^{\mathrm i\omega_{x_j}}\right)\psi
              \right\rangle\right|^2
 \le [3e^{C_0}N M(a)^2]^k.                                          \tag{2}
$$
所以在刚度纪录 $T\ge1$ 上，若 $E,F\le C_1 T/R$，取 $H M(H)=T/R^3$，$L$ 为不小于 $kR/T$ 的最小正偶数即可在 (2) 代入同一个 $a=H$，同时适用于一切 $k$。确实 $N\ge R^2$、$T\le C R$，故 $L(E+F)\le C' k$。这一步没有把 $k$ 次单腿估计相乘，中间也没有插入低能投影。

## 两端使用任意弱的实场

只需 $c\ge0$ 且不为零，其余取 Fourier 矩阵元绝对值。写 $D=P^{L/2} A_c P^{L/2}$，在两端用同一个
$$
 b(\omega)=\exp\bigg(\delta\sum_{x\in B_R}\cos\omega_x\bigg),\qquad
 0<\delta\le a .
$$
$b$ 的 Fourier 坐标全正。$D^*D$ 紧、正、自伴且 Fourier 矩阵元非负，取范数本征向量的 Fourier 坐标绝对值得到非负范数本征向量，故与 $b$ 的内积严格正。因此
$$
 \|D\|^2=\lim_{n\to\infty}\langle b,(D^*D)^n b\rangle^{1/n}.
$$
用同样端向量的无插入积分归一化，需乘的 $\langle b,P^{2nL} b\rangle\le\|b\|^2$，不影响上界。归一化柱的两端横边半权，端场 $\delta$，其余层无场。对原始荷矩先增场至 $a$、增边至全格自由极限，再按[实场单腿抽取 (4)](fieldpair.md)求部分匹配和。这里没有对模型本身施加热力学化学势，$b$ 只用来同时检测所有输入荷。

## 对部分匹配分开收缩

共有 $nk$ 条正腿与 $nk$ 条负腿。正负两侧的位置张量都是 $U=c^{\otimes n}$。写 $m=M(a)\mathbf1$，以及正腿 $i$ 和负腿 $j$ 对应的矩阵
$$
 W_{ij}(x,y)=2 K_a(|t_i-t_j|,x-y).
$$
每个 $W_{ij}$ 均为实对称半正定矩阵，由全格时间反射正性，$|t_i-t_j|$ 是 $L$ 的奇倍数。对每个部分匹配，若 $i$ 匹配到 $j$ 就把 $W_{ij}^{1/2}$ 放在两侧，未匹配的每条腿各以向量 $m$ 收缩。由 Cauchy–Schwarz，该项至多为两个范数乘积。正侧范数平方为
$$
 \left\langle U,\left(\bigotimes_i B_i\right)U\right\rangle,\qquad
 B_i=\begin{cases}W_{ij}&i\text{ 匹配到 }j,\\
                   mm^{\mathsf T}&i\text{ 未匹配}.
      \end{cases}
$$
负侧同理。对匹配和再用一次 Cauchy–Schwarz。在正侧平方和中，每条正腿独立选一个负腿或不匹配，丢弃负腿互异约束。原部分匹配由正腿的这些选择唯一确定，所有新增二次型非负。所得张量积的第 $i$ 个矩阵为 $mm^{\mathsf T}+\sum_j W_{ij}$，逐项至多为 $V_{a,L}$，因为给定距离至多有两层、每层 $k$ 条腿。由 $U\ge0$，正侧和至多为 $\langle c,V_{a,L}^{\otimes k}c\rangle^n$。负侧也有相同估计，取根得到 (1) 中间的不等式。最后用[正场整层行和](fieldpair.md)及算子范数的张量积公式，即得末式。(2) 对 $c$ 作复欧氏对偶。证明先固定 $R,k,L,a,\delta$，每个有限交替矩增边后才作 $n\to\infty$，常数不含有限图首向量重叠。
