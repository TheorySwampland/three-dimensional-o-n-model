# 单个固定荷的绝对首值与同荷放大

取三维最近邻零场铁磁 XY。在边长 $n$ 的周期横截面上，令 $K(n)$ 为原格点时间转移，$\lambda_q(n)$ 为整数荷 $q$ 扇区的最大本征值。用 $p_\infty$ 表示全格单位体积对数配分函数，记
$$
 a_q(n)=n\left(\log\lambda_q(n)-n^2p_\infty\right),\qquad
 E_q(n)=\log\frac{\lambda_0(n)}{\lambda_q(n)} .
$$
不同于相对谱隙 $E_q(n)$，$a_q(n)$ 使用与截面无关的同一个体压强。时间和横向各边强度为同一 $\beta>0$。以下所有单独的尺寸极限只沿 $n=2^j\ge4$ 即可。

## 一个荷足够

以下三条等价。

1. [自由侧壁固定端曲率](../../large-charge/slab.md)满足 $\sup_R\mathcal T_R<\infty$。
2. 存在**一个固定**整数 $q\ge1$，使 $\limsup_n a_q(n)<0$。
3. 存在一个固定整数 $q\ge1$，使
   $$
    \limsup_n e^{-n^3p_\infty}\operatorname{Tr}_{q,0} K(n)^n<1.
   $$
   下标 $0$ 是横向零动量。去掉动量限制仍等价。

还可在第 2、3 条要求 $q$ 为二的幂。这里临界点的界本身尚待证明。在 $\rho=0$ 时，第一条等价于平板剩余力 $\Pi_n=O(n^{-3})$，见[平板判据](../../large-charge/slab.md)。[无自发磁化端点](../../continuity/onset.md)给出所需的零刚度。

**必要性。** 第 1 条由[周期判断](../../continuity/winding.md)及[同号双盖](../../embedding/cover.md)推出
$$
 n^3(p_{n,n,n}-p_\infty)\le C,\qquad nE_1(n)\ge c>0 .
$$
第二个界也可直接从热迹有界推出。若 $nE_1(n)$ 沿某列趋于零，由 $E_{2q}\le4E_q$，每个固定的二次幂荷都有 $n E_q(n)\to0$，任意多不同首态都会对归一化热迹各贡献趋于一。用整数凸性 $E_q\ge q E_1$，以及时间长 $n/2$、横向边长 $n$ 的同一热迹界，得
$$
 e^{-n^3p_\infty}\operatorname{Tr}_q K(n)^n
 \le e^{a_0(n)-n E_q(n)/2}
       \operatorname{Tr}\big(K(n)/\lambda_0(n)\big)^{n/2}
 \le C' e^{-c q/2}.
$$
这里 $a_0(n)\le n^3(p_{n,n,n}-p_\infty)$。取充分大的固定 $q$ 即可。每个荷的首态均为零动量，因为其 Fourier 坐标严格正，本征值单重，横向平移保持正性。因此第 3 条必推出第 2 条。

**充分性。** 用[周期扇区的凸共轭比较](../../large-charge/conjugate.md)式 (1)，有
$$
 a_q(n)\ge -n^3 I(q/n^2),\qquad I(x)=\sup_{v\in\mathbb R}(vx-g_\beta(v)).
$$
若 $g_\beta(u)/u^3$ 在 $u\downarrow0$ 时无界，沿一列取 $G=g_\beta(u)$、$T=G/u^3\to\infty$。由 $g_\beta(2u)\ge4g_\beta(u)$ 和单调性，对 $v\ge u$ 有 $g_\beta(v)\ge v^2 G/(4u^2)$。结合 $0\le v\le u$ 时的非负性和负半轴的偶性，得到
$$
 n^3 I(q/n^2)\le \max\{qnu,\ q^2 u^2/(nG)\}.
$$
取 $n$ 为不超过 $1/(u\sqrt T)$ 的最大二次幂。因 $G\le \beta(\cosh u-1)=O(u^2)$，有 $n\to\infty$。故
$$
                    a_q(n)\ge-2q^2/\sqrt T
                    \qquad(q\ge1).                                      \tag{1}
$$
特别是沿同一列所有固定荷均有 $\liminf a_q(n)\ge0$，与第 2 条矛盾。因此 $g_\beta(u)=O(u^3)$，由[化学势和固定端比较](../../lee/potential.md)得到第 1 条。式 (1) 也表明 $q=o(T^{1/4})$ 的整个窗口不容许固定的负余量。

## 消去体压强

设 $\beta\ge\beta_\chi$，特别包括 $\beta=\beta_\chi$。三个条件还等价于

4. 存在固定整数 $q\ge1$ 和固定二次幂 $L\ge2$，使
   $$
    \boxed{\qquad
    \limsup_n n\log\frac{\lambda_q(n)}
                            {\lambda_q(Ln)^{1/L^2}}<0.
    \qquad}                                                              \tag{2}
   $$

第 4 条只用同一个荷的两张有限截面。必要性中 $L$ 可在 $q$ 之后选取。

事实上，左侧取极限前的读数为 $a_q(n)-L^{-3}a_q(Ln)$。若第 4 条成立，此差对充分大的 $n$ 至多为 $-\epsilon$。迭代后末项 $L^{-3j}a_q(L^j n)$ 趋于零，因为 $m^{-2}\log\lambda_q(m)\to p_\infty$。对 $q=0$ 这是通常的体压强极限。固定 $q$ 时 $E_q(m)$ 有一致上界，例如只留一条纵向时间链，利用 $q$ 荷二点的 Ginibre 单调性与轴向衰减率即可。于是 $a_q(n)\le-\epsilon/(1-L^{-3})$，得第 2 条。

反向若第 1 条成立，取固定 $q$ 使充分大时 $a_q(n)\le-\epsilon$。由[有界曲率下的一荷上界](../../continuity/scale.md)知 $m E_1(m)\le C$，故 $m E_q(m)\le4C q^2$。又 $a_0(m)\ge0$，因此
$$
 a_q(n)-L^{-3}a_q(Ln)\le -\epsilon+4C q^2/L^3 .
$$
取足够大的固定二次幂 $L$ 即证。若直接使用第 2、3 条，充分性与必要性均无需无质量前提。
