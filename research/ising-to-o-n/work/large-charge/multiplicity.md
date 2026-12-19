# 用整层荷的相位试探多个慢能级

取三维最近邻铁磁 XY 的有限连通自由截面，时间步为原格点一层，时间先取无穷长。给定实偏移 $v$、齐次纵场 $h>0$，用[谱二阶矩](speed.md)的真实传递 $A_{v,h}$，首值 $\lambda_{v,h}$。将其特征值按重数递减排列，从 $i=0$ 起记为 $\lambda_{v,h}e^{-m_i}$，令
$$
 m_0=0,\quad g_i=1-e^{-m_i},\quad
 W(v,h)=\log(\lambda_{v,h}/\lambda_{0,0}),\quad
 J=\partial_v W,\quad J'=\partial_v^2 W,\quad S=h\partial_h W .
$$
所有数量均按整层计，不除截面积。$m_1$ 等于[完整第二能级](visible.md)中的 $m(v,h)$。记 $V$ 为时间边中点整层荷的方差。

## 有限截面的多能级估计

有绝对常数 $c,C>0$，任意正整数 $k$ 满足
$$
 \boxed{\begin{aligned}
 k\le c\sqrt V\quad&\Longrightarrow\quad
                    g_k\le C k^2 S/V,\\
 J'g_1\min\{g_k,S\}&\le C k^2 S .
 \end{aligned}}                                                       \tag{1}
$$
第一行给出实际低能级的数目，第二行不要求先知道 $V$。更一般地，在第二行两处同时将 $S$ 换成任一 $S_*\ge S$ 仍然成立。

## 原纪录截面

取 $\beta=\beta_\chi$，题设自由横截面 $B_R$，$\mathcal T_R=T$ 为纪录且充分大。沿用[平均荷](mean.md)，令
$$
 H M(H)=T/R^3,\qquad 0<h\le H/2,\qquad \epsilon=h/H,\qquad
 I=[\alpha T,2\alpha T],\qquad J(v(p),h)=p .
$$
以下 $m_i(p)$ 均在同一截面、场 $h$ 及该偏移 $v(p)$ 上计算。常数只依赖临界模型。对所有 $k\ge1$，
$$
 \boxed{\quad
 \frac1{|I|}\int_I (R m_1(p))\min\{R m_k(p),\epsilon T\}\,dp
       \le C k^2\epsilon .
 \quad}                                                               \tag{2}
$$
还可在一个与 $k$ 无关的集合上同时读出整个结论。给定 $0<\delta,\eta\le1$，除去至多 $\eta|I|$ 长度的 $p$，只要 $R m_1(p)\ge\delta\sqrt\epsilon$，就有
$$
 \boxed{\quad
 R m_k(p)\le C_{\delta,\eta} k^2\sqrt\epsilon
 \quad\left(1\le k\le c_{\delta,\eta}
      \min\{\sqrt{T\sqrt\epsilon},\epsilon^{-1/4}\}\right).
 \quad}                                                               \tag{3}
$$
特别在 $hM(h)=R^{-3}$ 时，$1/T\le\epsilon\le1/\sqrt T$，分别由 $M$ 单调和 $M(t)/t$ 不增得到。因此在上述集合上，或者第一激发已低于 $\delta\sqrt\epsilon/R$，或者至少 $c_{\delta,\eta}T^{1/8}$ 个激发同时低于 $1/R$，并满足 (3) 的逐级上界。这里按重数计数，没有假定激发全都能被同一个局部自旋看到。

## 角相位试探

使用[时间边中点转移](growth.md)
$$
 B_{v,h}=e^{vQ/2}D^{1/2} e^{U+hX} D^{1/2} e^{vQ/2},\qquad
 P=B_{v,h}/\lambda_{v,h}.
$$
$Q$ 是总旋转荷，$D$ 为时间卷积，$U$ 为层内作用，$X$ 为层余弦和。$B_{v,h}$ 与 $A_{v,h}$ 有相同非零谱。$P$ 的单位首向量 $b$ 取 Fourier 系数为正。记 $\nu$ 为 $-\log P$ 在 $(Q-J)b$ 上的谱测度，质量 $V$。按[净荷谱 (4)](growth.md)和[精确 Ward 谱矩](speed.md)，写 $r=e^{-E}$ 有
$$
 J'=\int \frac{1+r}{1-r}\,d\nu(E),\qquad
 S=\int\frac{(1-r)(1+r)}r\,d\nu(E).
$$
因而
$$
 g_1 J'\le 2V,\qquad
 \langle Q b,(1-P)Q b\rangle=\int(1-r)\,d\nu(E)\le S/2.                \tag{4}
$$

在 $b$ 的 Fourier 坐标模方下，总荷 $q$ 满足
$$
 |\mathbb E e^{\mathrm i t q}|\le e^{-2V\sin^2(t/2)} .                  \tag{5}
$$
事实上，按[单层实根逼近](interface.md)，有限自由时间柱上的割面荷可由固定整数平移加独立 Bernoulli 和逼近。该逼近只要求有限横截面，不需周期侧壁。每一项成功概率为 $u$ 时特征函数模方为 $1-4u(1-u)\sin^2(t/2)$。相乘并用 $1-x\le e^{-x}$，再取多项式逼近及固定截面下的时间极限，方差及特征函数均收敛，得 (5)。

取 $1\le k\le\sqrt V/8$，$\theta=4/\sqrt V$，并取 $2k$ 个单位向量
$$
 f_j=e^{\mathrm i j\theta Q}b,\qquad 0\le j<2k .
$$
因 $|i-j|\theta\le1$，由 (5) 得其 Gram 矩阵 $G$ 的非对角元模至多为 $e^{-32(i-j)^2/\pi^2}$。每行非对角元模之和至多 $2\sum_{l\ge1}e^{-32l^2/\pi^2}<1/2$，故 $G\ge\tfrac12 I$。这一步不需要将荷分布换成正态分布。

$P$ 在 Fourier 基上的矩阵元非负，且 $Pb=b$。令 $q(n)$ 为坐标 $n$ 的总荷。逐项用 $1-\cos u\le u^2/2$，得到
$$
 \begin{aligned}
 \langle f_j,(1-P)f_j\rangle
 &=\sum_{n,n'} b(n)P(n,n')b(n')
             [1-\cos(j\theta(q(n)-q(n')))]\\
 &\le (j\theta)^2\langle Q b,(1-P)Q b\rangle
 \le C j^2 S/V .
 \end{aligned}
$$
设 $F$ 的列为这些 $f_j$，则 $F G^{-1/2}$ 的列正交归一，总二次型值为
$$
 \operatorname{Tr}(G^{-1} F^*(1-P)F)\le 2\sum_j\langle f_j,(1-P)f_j\rangle
      \le C k^3 S/V .
$$
由极小极大原理，左端至少为 $\sum_{j=0}^{2k-1}g_j\ge k g_k$。这证明 (1) 的第一行。在这一范围内用 (4) 第一式相乘即可得第二行。若 $k>\sqrt V/8$，直接用 $g_1J'\le2V<128k^2$，乘以 $S_*$ 即得其余情形。

## 平均荷下的同时估计

由[平均荷证明](mean.md)，$v(I)\subset[a/R,b_*/R]$，其中 $a,b_*$ 固定，且
$$
 S\le C\epsilon T/R,\qquad dp=J'\,dv .
$$
另由[弱场整幂比较 (1)](resonance.md)，$m_1\le C/R+C\epsilon T/R$，故 $T\le C R$ 给 $m_1\le C$。于是 $g_1\ge c m_1$，而 $S_*=C_1\epsilon T/R$ 对充分大固定 $C_1$ 满足 $S_*\ge S$ 且一致有界。因此 $\min(g_k,S_*)\ge c\min(m_k,\epsilon T/R)$。在 $v(I)$ 上积分 (1) 第二行，再乘 $R^2/|I|$，即得 (2)。

最后因 $\int_I v'(p)\,dp\le b_*/R$，去掉长度至多 $\eta |I|$ 的集合后，有 $J'\ge c\eta R T$。在余下且 $R m_1\ge\delta\sqrt\epsilon$ 的位置，(4) 给
$$
 V\ge c\delta\eta T\sqrt\epsilon .
$$
所以 $k\le c_{\delta,\eta}\sqrt{T\sqrt\epsilon}$ 时，(1) 第一行给 $g_k\le C_{\delta,\eta} k^2\sqrt\epsilon/R$。再取 $k\le c_{\delta,\eta}\epsilon^{-1/4}$ 且减小常数，右边至多 $1/(2R)$。此时 $m_k\le2g_k\le1/R$，证明 (3)。这些上界未排除第一激发极低的情形，也未给出临界模型在同一荷窗内的能级计数上界。
