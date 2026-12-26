# 真单层小集在一荷以外的全谐波和

**原格定理，研究推导待复核。** 采用[单层预测谱](additive.md)的三维最近邻 $\beta_\chi$ 全格零场自由 XY。令 $V$ 为时间非正的全部真自旋，$\rho$ 为关于时间零面的反射。取 $R\ge2$，$S$ 为时间 $R$ 的一层上任意 $m$ 个点，无直径要求。记
$$
 z^P=\prod_{i\in S}z_i^{p_i},\qquad q(P)=\sum_i p_i,\qquad
                        g_R=R^{-1-\eta_0},
$$
其中 $\eta_0>0$ 取自[严格磁幂 (1)](../../large-charge/magneticpower.md)。则对任意固定 $s\ge0$，
$$
 \boxed{\quad
       \sum_{\substack{P\in\mathbb Z^S\\ q(P)\ne\pm1}}
                  e^{s|q(P)|}\,\operatorname{Var}(E[z^P\mid V])
                           \le e^{C_s m}g_R^2 .
        \quad}                                                       \tag{1}
$$
方差取模平方。左边计入全部中性函数的 Fourier 基，单点次数没有截断。暂用 Haar 正交基，转为真实方差见[局部函数之和](patch.md)。不用全格距假设或硬柱曲率界。

## 保留两条跨组边的费用

先看任意零场铁磁 XY。两组标签 $A,B$ 有 $u,v$ 枚，任意重复。记 $X=\cos\theta,Y=\sin\theta$，$S_A$ 为每枚取 $X,Y$ 之一的乘积，令 $g=\max_{i\in A,j\in B}E(X_i X_j)$。当 $u,v$ 均为偶数时有
$$
                 |\operatorname{Cov}(S_A,S_B)|\le u^2 v^2 g^2 .    \tag{2}
$$
若 $u,v$ 为奇数，右端可换成 $uvg$。与[全阶截断](../../os/cluster.md)不同，这里只配到跨组数足够为止，内部不继续 Wick 计数。

先取同色 $X$。令 $F(t)=E\prod_{i\in A}\cos(\theta_i+t)\prod_{j\in B}X_j$，因原图整数 Fourier 系数非负，$F$ 的系数也非负，角权与 $u$ 同奇偶。由共同旋转不变性，对两组各作一次微分，得
$$
             -F''(0)=\sum_{i\in A,j\in B}
              E[Y_i Y_j X_{A\setminus i}X_{B\setminus j}]
                       \le g\sum_{i\in A,j\in B}
                                     E[X_{A\setminus i}X_{B\setminus j}]
$$
其中 $X_D$ 表同色积，末步用[正交分量比较](../../os/cluster.md#分量不等式)。若两组均奇，$F(0)\le-F''(0)$，直接得奇数结论。若均偶，Ginibre 及正交比较给
$$
         0\le \operatorname{Cov}(X_A,X_B)
               \le F(0)-F(\pi/2)\le -F''(0).
$$
末步对每个偶角权用 $1-\cos(k\pi/2)\le k^2$。此时两组各删一枚后均奇，再用一次奇数结论。

对于混色，两组 $Y$ 数的奇偶不同时左端为零。两组 $Y$ 数均偶时，按[余弦展开](../../os/cluster.md#正交方向与跨组配对)及 Ginibre，左端至多同色 $X$ 的协方差。两组 $Y$ 数均奇时，左端等于非负的联合矩，正交比较将其压在两种颜色各自的矩的乘积下。每色在两组均奇时各付一次跨组费用。若 $u,v$ 均奇，只对 $Y$ 付这笔费用即可。空组时协方差为零。

## 挖去两个窗口

先在有限自由图做计算，再取极限。记 $T=\rho S$，在删去 $S\cup T$ 的图上取期望 $E_o$。两个窗口没有直连边。给定各自的自旋角 $\alpha,\gamma$，联合密度相对 Haar 正比于
$$
                 e^{U(\alpha)+U'(\gamma)} E_o e^{A(\alpha)+B(\gamma)}.
                                                                    \tag{3}
$$
$U,U'$ 为窗内的边作用，$A,B$ 为连向外图的边作用，均取指数中的正号。$A$ 是外图两种自旋分量的实线性组合，绝对系数和至多 $C m$，$B$ 同。外图对应两组邻点之间的 $g\lesssim g_R$，由 Ginibre 增边及全格严格磁幂得到。

对 (3) 在各窗独立作共同的半圈翻转平均，于是最后一项成为 $E_o[\cosh A\cosh B]$。由 (2) 逐项相加有
$$
              |\operatorname{Cov}_o(\cosh A,\cosh B)|
                              \le e^{Cm}g_R^2 .                     \tag{4}
$$
因为阶数 $u,v$ 的绝对系数和至多 $(C m)^{u+v}/(u!v!)$，(2) 在其上只付多项式。将两个双曲余弦的期望拆开后，所得密度未归一时与原平均密度一致相差至多 $e^{Cm}g_R^2$。两者未归一时均处于 $[e^{-Cm},e^{Cm}]$，从而归一、取边缘及乘回边缘时误差仍有同一形式。后一个密度归一化后是直积。前者的边缘就是原边缘，因为单窗律共同旋转不变。

再对两个窗各自的共同转角平均，保留 $q=0$ 部分。于是原联合密度与其两边缘乘积之差，在取这一部分后的一致范数至多 $e^{Cm}g_R^2$。在 $\gamma_{\rho i}=\alpha_i$ 上按 $\alpha$ 积分，得
$$
        \left|\sum_{P:\,q(P)=0}
                     \operatorname{Cov}(z^P,\overline{z^{\rho P}})\right|
                                     \le e^{Cm}g_R^2 .              \tag{5}
$$
所用 Fourier 级数绝对收敛。事实上 (3) 在所有角的虚部至多任意固定宽度的带上界为 $e^{C_{\rm width}m}$，有限图一致。移积分线亦给极限所需的可和控制。

## 非零角权

记 $c_k$ 为 (3) 归一化以后，把 $S$ 内角全置为 $t$，$T$ 内角全置为零，所得周期函数的第 $k$ 个 Fourier 系数。它是第一窗角权 $k$ 的**全部**联合 Fourier 系数之和。每个系数均非负。先估计
$$
                          c_1\le e^{Cm}g_R .                        \tag{6}
$$
确实把 (3) 中外图期望换成 $E_o e^A E_o e^B$ 就与 $t$ 无关。误差按 (2) 和奇数结论展开，至多 $e^{Cm}g_R$。

把 $S,T$ 各自缩成一枚自由转角的端点，内部边只出常数，全图仍为零场铁磁。$c_k/c_0$ 正是两端 $k$ 次谐波二点，故由[同汇点次乘性 (2)](../../switch/visit/bridge.md)有 $c_k/c_0\le(c_1/c_0)^k$ 对所有 $k\ge1$ 成立。$e^{-Cm}\le c_0\le e^{Cm}$，且对固定 $s\ge0$，$\sum_k e^{s|k|}c_k\le e^{C_sm}$，后者可直接取两次虚角代入，利用系数非负。若 $e^s c_1/c_0\le1/2$，由几何级数及 (6) 得
$$
                       \sum_{|k|\ge2} e^{s|k|}c_k
                                     \le e^{C_s m} g_R^2 .          \tag{7}
$$
否则 (6) 已给 $1\le e^{C_sm}g_R^2$，调大常数仍得 (7)。

最后取全格自由极限。按[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，每个 $\operatorname{Cov}(z^P,\overline{z^{\rho P}})$ 即 $\operatorname{Var}(E[z^P\mid V])$。当 $|q(P)|\ge2$，两侧均值为零，联合系数和 (7) 中含有所需的全部对角项。结合 (5) 即得 (1)。
