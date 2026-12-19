# 正磁化纯态的纵向红外振幅为零

采用[单点偶多项式定理](harmonic.md)的假设。即 $N=3,4$，固定 $\beta>0$，三维最近邻铁磁球面自旋的平移遍历零场 Gibbs 态 $\nu$，磁化为 $m e$，$m>0$，由外场同向 $e$ 且逐点非负的有限铁磁图逼近。内窗场强趋零，局部图和耦合趋于给定最近邻模型。令 $X_i=e\cdot s_i$。

**定理。** 纵向红外振幅为零。具体地，
$$
 \lim_{R\to\infty}R^{-5}\operatorname{Var}_\nu
       \left(\sum_{x\in Q_R}X_x\right)=0,\qquad
 Q_R=[-R,R]^3\cap\mathbb Z^3 .                                      \tag{1}
$$
因此[任意遍历分量的联合高斯极限](../../continuity/ergodic.md)在此类态只含横向自旋。证明不需温度正则点假设。中间还证明任意固定两点的纵向块点积没有与纵向自旋的长波协方差。

取包含 $e$ 的正交投影 $P$，维数 $k$ 在 $N=3$ 时取一，$N=4$ 时取二，$Q=I-P$。置
$$
 r_i=|Ps_i|^2,\qquad C_{ij}=Ps_i\cdot Ps_j,\qquad B_{ij}=Qs_i\cdot Qs_j .
$$
[球谐比较 (1)](harmonic.md)给出 $[r]=0$，因为 $\nu(D_j r)=0$。以下说明如何把这一单点结论转移到纵向自旋。

## 两个窗口的协方差

记
$$
 \mathcal C_R(U,V)=R^{-5}\sum_{x,y\in Q_R}
             \operatorname{Cov}_\nu(U_x,V_y),
$$
$U_x,V_y$ 为固定局部读数的平移。对支在半径 $l_U,l_V$ 的任意读数，由[最大相关界](../../continuity/maximal.md)的块方差推论和 Cauchy–Schwarz，
$$
 |\mathcal C_R(U,V)|\le C\sqrt{(1+l_U)(1+l_V)}\|U\|_2\|V\|_2
 \quad(R>\max(l_U,l_V)).                                             \tag{2}
$$
所以可以对固定窗中的读数作 $L^2$ 逼近。且 $\mathcal C_R(r,X)\to0$，由 $[r]=0$、Cauchy–Schwarz 和 (2) 得出。适用于任意固定平移的 $r$。

以下局部比较先在逼近的有限图上证明。给定 $r$，两方向系独立，纵向块为非负同轴场的 Ising 或 XY，横向块为零场 XY。令 $F=X_a$，$f(r)=\mathbb E(F\mid r)$。$f$ 在各坐标递增，值域在 $[0,1]$。同样 $c_{ij}=\mathbb E(C_{ij}\mid r)$ 递增，$b_{ij}=\mathbb E(B_{ij}\mid r)$ 递减，均在 $[0,1]$。此外
$$
 \operatorname{Cov}(C_{ij},F\mid r)\ge0,\qquad
 \operatorname{Cov}(B_{ij},F\mid r)=0 .
$$
这是因为实际点积是非负幅度乘两方向点积，条件场可以用公共鬼点表示，方向关联及其耦合导数非负。对振幅再用 [FKG 格条件](rank.md#适用范围)，得到 $\operatorname{Cov}(C_{ij},F)\ge0$，$\operatorname{Cov}(r_i,F)\ge0$。这些结论允许 $a$ 为任意点。

## 一次径向分部积分

取 $i\ne a$，把 $r_i(1-r_i)$ 乘 Gibbs 权后对 $r_i$ 分部积分，分别带和不带 $F$。参考律为参数 $k/2,(N-k)/2$ 的 Beta 分布，故端点项消失，余弦作用求导的根号奇性可积。记 $h_i$ 为同向场、$J_{ij}$ 为键强，得
$$
 N\operatorname{Cov}(r_i,F)
 =\sum_{j\sim i}J_{ij}\operatorname{Cov}((1-r_i)C_{ij}-r_i B_{ij},F)
       +h_i\operatorname{Cov}((1-r_i)X_i,F).
$$
送局部极限，场项消失且 $J_{ij}\to\beta$。为分开两项，记
$$
 D_{ij}^+=r_i+(1-r_i) C_{ij},\qquad D_{ij}^-=r_i-r_i B_{ij}.
$$
两者与 $F$ 的协方差非负，因为条件协方差非负，条件均值 $r_i+(1-r_i)c_{ij}$ 和 $r_i(1-b_{ij})$ 均递增。因此在 $\nu$ 下有
$$
 0\le\operatorname{Cov}(D_{ij}^+,F)
 \le (N/\beta+12)\operatorname{Cov}(r_i,F)
 \qquad(j\sim i,\ i\ne a).                                            \tag{3}
$$

令 $0<\epsilon<1$、$U_\epsilon=\min(1,(1-r_i)/\epsilon)C_{ij}$。两个读数
$$
 D_{ij}^+-\epsilon U_\epsilon=r_i+(1-r_i-\epsilon)_+ C_{ij},
 \qquad r_i+\epsilon U_\epsilon=r_i+\min(\epsilon,1-r_i) C_{ij}
$$
同样与 $F$ 协方差非负。这里对条件均值只需 $c_{ij}\le1$ 和坐标单调。用 (3)，把 $i,a$ 各随自己的窗口独立平移求和。$i=a$ 的项共 $O(R^3)$，无须 (3)。因 $\mathcal C_R(r,X)\to0$，得到 $\mathcal C_R(U_\epsilon,X)\to0$。由单点边缘绝对连续，$r_i<1$ 几乎处处，(2) 允许再送 $\epsilon\downarrow0$，故
$$
 \mathcal C_R(C_{ij},X)\to0 \qquad(j\sim i).                           \tag{4}
$$

## 降低纵向块的有限组键

给定固定有限组格边 $E$，$0\le d_b\le\beta/2$，写 $W=\exp(-\sum_{b\in E}d_b C_b)$。有
$$
 |\operatorname{Cov}(W,F)|\le C_E\sum_{b\in E} d_b
                       \operatorname{Cov}(C_b,F).                     \tag{5}
$$
这里仍然 $F=X_a$，常数与 $a$ 的位置无关。关键是条件方向模型的比较还需传到随机振幅平均。

在有限图上固定振幅，记 $p_{ij}=\sqrt{r_i r_j}$，$E_{ij}$ 是纵向块的单位方向点积，所以 $C_{ij}=p_{ij} E_{ij}$。在 $0\le s\le1$ 把条件方向耦合 $J_b p_b$ 降至 $(J_b-s d_b)p_b$，$d_b=0$ 于 $E$ 外，取足够大的逼近图使各强度非负。鬼边保持 $h_i\sqrt{r_i}$。记所得期望为 $\langle\cdot\rangle_s$。对任意方向边 $b,l$，包括鬼边，有
$$
 0\le\operatorname{Cov}_s(E_b,E_l)
 \le e^{2\sum_E d_b}\operatorname{Cov}_0(E_b,E_l).                     \tag{6}
$$
XY 用[双角展开的非负系数](../../infrared/sharpness/extension.md#有限降耦合下的相等传递)，即协方差乘配分函数平方后是关于所有方向耦合的非负系数级数。Ising 由两副本切换后保留四源与真空叠加中两对未分别接通的项，同样有此性质。降低耦合时分子不增，配分函数比至少为 $e^{-\sum_E d_b}$。沿 $s$ 积分 (6)，用 $0<W\le e^{\sum_E d_b}$ 和 $F=\sqrt{r_a} E_{a,\mathrm{ghost}}$，得
$$
 |\operatorname{Cov}(W,F\mid r)|
 =\mathbb E(W\mid r)|\langle F\rangle_1-\langle F\rangle_0|
 \le C_E\sum_{b\in E}d_b\operatorname{Cov}(C_b,F\mid r).
$$

再看 $w(r)=\mathbb E(W\mid r)$，有
$$
 -\log w(r)=\int_0^1\sum_{b\in E}d_b c_b^s(r)\,ds,
 \qquad c_b^s=p_b\langle E_b\rangle_s .
$$
在开立方体，逐坐标有 $0\le\partial_i c_b^s\le C_E\partial_i c_b^0$。确实，微分 $p_b$ 的项只需方向二点单调。其余各项是 $p_b$ 乘 (6) 左边再乘相应方向耦合的 $r_i$ 导数，导数本身非负且不超过 $s=0$ 时的值。故对 $r\le r'$，
$$
 0\le w(r)-w(r')\le C_E\sum_{b\in E}d_b(c_b^0(r')-c_b^0(r)).
$$
边界由连续性处理。于是 $C_E\sum d_b c_b^0\pm w$ 都递增，分别与 $f$ 用 FKG。结合前一条件协方差估计及全协方差公式即得 (5)。固定测试过局部极限即可，未在无限图上假定条件方向期望可微。

## 从路径到任意两点

由 (4)–(5) 得 $\mathcal C_R(W,X)\to0$。对于固定简单路径 $\gamma$，用 $\prod_{b\in\gamma}[(1-e^{-\delta C_b})/\delta]$ 逼近 $\prod_{b\in\gamma} C_b$，展开后是有限个 $W$ 的线性组合。由 (2) 可令 $\delta\downarrow0$，所以该路径乘积也有零交叉极限。

令路径从 $u$ 至 $v$，长度为 $l\ge1$，$T$ 为内部顶点的 $r_i$ 之积。方向余弦乘积的字符展开中，沿路径全同向或全反向的项合给 $2^{1-l}T C_{uv}$。其余各项和 $F$ 的协方差也非负，因为条件方向协方差非负，且两个条件均值均递增。Ising 可把角限制为 $0,\pi$，或直接约去内部符号平方。故
$$
 0\le 2^{1-l}\operatorname{Cov}(T C_{uv},F)
 \le \operatorname{Cov}\left(\prod_{b\in\gamma} C_b,F\right).
$$
再以 $\min(1,T/\epsilon)$ 替换 $T$，协方差非负且至多放大 $1/\epsilon$ 倍，因为 $T-\epsilon\min(1,T/\epsilon)$ 非负递增。$T>0$ 几乎处处，仍由 (2) 去截断。加上同点由 $C_{uu}=r_u$，得
$$
 \mathcal C_R(C_{uv},X)\to0
 \quad\text{对任意固定的 }u,v.                                        \tag{7}
$$

## 块磁化

固定 $b$，写 $U_b=|Q_b|^{-1}\sum_{x\in Q_b}P s_x$。按 (7)，$\mathcal C_R(|U_b|^2,X)\to0$。又有
$$
 |U_b|^2=m^2+2m(e\cdot U_b-m)+|U_b-me|^2.
$$
由[纯态高斯支配](../../continuity/ergodic.md)，$\||U_b-me|^2\|_2\le C/b$，所以 (2) 给
$$
 \limsup_R |\mathcal C_R(|U_b-me|^2,X)|\le C b^{-1/2}.
$$
固定 $b$ 时，$e\cdot U_b$ 代替 $X$ 在归一化大盒和中只产生 $O_b(R^2)$ 个有界边界项乘 $R^{-5/2}$。先送 $R$、再令 $b\to\infty$，由 $m>0$ 得 (1)。这一收尾也见[圆周纵向长波](../../continuity/long-wave.md#块磁化的平方)，此处以振幅的径向分部积分替代温度可和性假设。
