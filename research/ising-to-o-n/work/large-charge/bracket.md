# 用两个固定端长度夹住零场整数荷能量

在任一有限连通自由横截面上，时间边强度 $\beta>0$，取[主文](proof.md)的零场最近邻 XY 传递。固定截面，先作谱分解。写 $t_n$ 为长度 $n$ 的固定端曲率，
$$
 F_n(A)=\log\frac{Z_n(-\mathrm i A)}{Z_n(0)},\qquad
 D_n=\log\frac{Z_n(0)}{\lambda_0^n|\psi_0(\mathbf0)|^2},\qquad
 H(v)=\sup_{j\in\mathbb Z}(vj-E_j).
$$
这里 $F_n,D_n$ 均为有限截面的总量。设 $t=t_l\ge1$，$l\ge2$，$n>k\ge2$。存在绝对常数 $c,C>0$，对所有整数荷 $q$ 有
$$
 \boxed{\quad
 \frac{c}{l}\min\{q^2/t,|q|\}
 \le E_q\le
 \frac{q^2}{2(n-k)t_n}+\frac{D_k-D_n}{n-k}.
 \quad}                                                               \tag{1}
$$
在 $|q|\le t$ 时左侧还可换为
$$
 \frac1l\left(\frac{q^2}{2t}-C\frac{q^4}{t^3}-C\right).                \tag{2}
$$
上下界允许使用不同长度。右侧中 $0\le D_k-D_n\le2\log(2)t_k$。特别在同一列截面上，若
$$
 k/n\to0,\qquad l t_l\sim n t_n,\qquad
 \sqrt{t_l}\ll |q|\ll t_l,\qquad (D_k-D_n)t_n=o(q^2),                 \tag{3}
$$
则 $E_q\sim q^2/(2l t_l)$。本页 $\ll$ 表示比值趋零。这里不需要控制中性偶谱的第一能隙。与[小荷二次窗](quadratic.md)的差别是这次夹住的可以是远离一荷的区间，主项系数直接由固定端曲率给出。

## 上界

由[整数流的二倍比较](../continuity/cumulant.md)及[主文 (3) 的逐荷求和](proof.md)有
$$
 \tfrac12 A^2 t_n\le F_n(A)\le D_k-D_n+(n-k)H(A/(n-k)).
$$
下界对任意实 $A$ 成立，在这里不能仅用大角下线性增长的下界。上界来自 $b_j(n)\le\lambda_j^{n-k}b_j(k)$，其中 $b_j$ 为角配分的 Fourier 系数。对 $A=(n-k)v$ 代入后，$H(v)$ 有一个对所有实数 $v$ 的二次下界。由[整数凸性](../lee/spectrum.md)，$E_q=\sup_v(vq-H(v))$，取相邻斜率之间的支撑线即可见等号。对该二次式取对偶即证 (1) 右侧。$D$ 递减且非负来自首态权为一的谱矩，$D_k$ 的上界见同一谱证明。

## 下界与中心常数

把 $al$ 步柱的中间整数倍层各自在层内接线，按[接线串接](quadratic.md)和 Ginibre 比较，有
$$
 b_q(al)/b_0(al)\le [b_q(l)/b_0(l)]^a.
$$
先固定 $l,q$，取 $a$ 次根再送 $a\to\infty$，得 $l E_q\ge\log(b_0(l)/b_q(l))$。以下对 $q>0$ 估计该比值。

令 $P_j=b_j(l)/Z_l(0)$，$f(\theta)=Z_l(\theta)/Z_l(0)$。由[相对角乘积](../lee/phase/angle.md)，$f$ 是 $\prod_i(1-p_i+p_i\cos\theta)$ 的复紧集极限，$0\le p_i\le1/2$，$\sum p_i\to t$。故 $f\ge0$ 在实轴成立，且
$$
 1-t(1-\cos\theta)\le f(\theta)\le e^{-t(1-\cos\theta)},\qquad
 F_l(u)\le t(\cosh u-1).
$$
因此 $c/\sqrt t\le P_0\le C/\sqrt t$。在 $|u|\le1$ 设 $P_j^u=P_j e^{uj-F_l(u)}$，则 $\sup_j P_j^u\le C/\sqrt t$。事实上每个三点分布可写成两个独立 Bernoulli 量的差，成功率相同且 $2a(1-a)=p_i$。倾斜后参数的赔率乘 $e^{\pm u}$，方差至少保留 $e^{-|u|}$ 倍。取特征函数模，得到乘积上界 $\exp[-2 e^{-1} t\sin^2(\theta/2)]$，再用反演即可。有限乘积的界藉复紧集收敛传递到极限。

由此
$$
 \log(P_0/P_q)\ge uq-t(\cosh u-1)-C
 \qquad(0\le u\le1).
$$
取 $u=q/t$ 得 (2)。取 $u=\min(q/t,1)$，用 $\cosh u-1\le(\cosh1-1)u^2$，则当 $q\ge C_0\sqrt t$ 且绝对常数 $C_0$ 充分大时，常数损失可吸收，得 (1) 左侧。

余下 $1\le q\le C_0\sqrt t$，直接计算
$$
 P_0-P_q=\frac1{2\pi}\int_{-\pi}^{\pi} f(\theta)(1-\cos(q\theta))\,d\theta
       \ge c q^2 t^{-3/2}.
$$
只取 $0\le\theta\le (2C_0\sqrt t)^{-1}$，用 $f\ge1/2$ 及 $1-\cos(q\theta)\ge c q^2\theta^2$ 即可。除以 $P_0$ 并用 $-\log y\ge1-y$，证毕。负荷由反射，零荷直接成立。

## 固定温度下的渐近应用

在题设方截面 $B_R$ 上写 $M=(8R+1)^2$，$a_j=j s_j$ 为[平板读数](slab.md)。假设有二进长度 $l\to\infty$ 和 $R/l\to\infty$，从 $l$ 到 $R$ 的每个二进长度 $j$ 都是 $x_j=j a_j$ 的纪录，且
$$
 \inf_{l\le j\le R,\ j\ {\rm 二进}}a_j/a_l\longrightarrow1,\qquad
 Y=M a_l/R\longrightarrow\infty.
$$
则同一列自由横截面上，
$$
 \boxed{\qquad
 Y\ll |q|\ll M a_l/l\quad\Longrightarrow\quad
 E_q(R)\sim \frac{q^2}{2M a_l}.
 \qquad}                                                               \tag{4}
$$
令 $u=|q|/Y\to\infty$，则 $u=o(R/l)$。取二进长度 $n\asymp R/u^{1/3}$、$k\asymp R/u^{2/3}$，于是 $l\le k<n=o(R)$。由[周长误差 (2)](rim.md)及 $a_{2j}\le a_j$，在 $r=l,k,n$ 有 $r t_r\sim M a_l$。此时 $t_l\to\infty$，但若 $R/l$ 相对 $Y$ 过大，$|q|$ 未必远大于 $\sqrt{t_l}$。在 (2) 中可以将下界所用的长度 $l$ 换成二进的 $l'\asymp R/u^{4/3}$，若小于 $l$ 则取 $l'=l$。于是 $t_{l'}\asymp Y\min(R/l,u^{4/3})$，有 $\sqrt{t_{l'}}\ll|q|\ll t_{l'}$。而 $t_kt_n/q^2=O(1/u)$，故对 $l',n,k$ 使用 (3) 即得 (4)。

这里临界性没有用于 (1)–(4)。在临界点，若 $a_{2j}/a_j\to1$ 沿二进长度成立，则 $x_j$ 最终每步至少乘 $3/2$，可取满足上述条件的增长宽度 $R/l$，只须让宽度增长足够慢。此结论的荷数同样随截面增长，不能据此交换原题的两个极限。
