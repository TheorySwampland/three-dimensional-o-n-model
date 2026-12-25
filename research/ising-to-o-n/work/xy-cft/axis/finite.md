# 平面增量检验只用有限个真实协方差

**研究推导，待复核。** 沿用[指定实窗](single.md)的模型和记号。以下给一套确定截断，使检验 $Q_N$ 只需零场自由态在有限多个位置的普通二点。各幂次特意留有余量。这里没有将热力学极限换成边长随 $N$ 变化的自由边界 Gibbs 盒。

## 有限构造

对整数 $N\ge2$ 取 $M=N^3$，$L=N^{16}$，$S=L^2$。用边长 $S$ 的横截面 $D$，取实际增量
$$
        D_{j,S}=\sqrt{2/|D|}\sum_{z\in D}(s^1_{j+1,z}-s^1_{j,z}),
   \qquad h_{n,S}=\mathbb E[D_{0,S}D_{n,S}] .
$$
取处处正的实偶符号
$$
        h^{[L]}(\omega)=L^{-1}+
           \max\left(0,h_{0,S}+2\sum_{n=1}^L h_{n,S}\cos(n\omega)\right).
$$
在[协方差构造](single.md#一个协方差)中以 $h^{[L]}$ 代替 $h$ 求前 $M$ 个 $u_n$ 和前 $N$ 个 $b_n$。也可将所取 $b_1,\ldots,b_N$ 先投影至 $[0,1]^N$ 再作保序回归。这里优先在计算 $u_n$ 后才做这项可选的截断。用同一公式得到 $k_0,\ldots,k_M$ 的近似值，最终配对改用 $D_{j,S}$。记所得有号协方差为 $Q_N^{\rm fin}$，则
$$
                          Q_N^{\rm fin}-Q_N=o(1).                    \tag{1}
$$
故原两种充分条件可直接用这些有限量。所有输入只在长度 $L+1$、横截面边长 $S$ 的柱内读取。有限个积分也只用上述有限表确定的符号。

## 把谱误差送进一侧因子

由[平面增量的绝对求和](determinant.md#格点上的量)，$h_{n,S}$ 和完整平面的 $h_n$ 相差至多 $C\log(2S)/S$，对 $n$ 一致。确实横截面重叠的损失在位移 $z$ 处至多 $C\min(1,|z|_\infty/S)$，乘 $C(1+|z|_\infty)^{-3}$ 求和即可。

有 $h_n\le0$ 对 $n\ge1$ 成立，且 $|h_n|$ 递减。由[高温侧平面和的正矩表示](../../infrared/scale.md#频率比较)，$-h_n$ 是 $(1-t)^2t^{n-1}$ 的正混合，再取临界极限。$2\sum_{n\ge1}|h_n|\le h_0$ 由 $h$ 的非负性在零点取 Abel 和得到，故 $|h_n|\le C/n$。在 $0<|\omega|\le\pi$ 用分部求和控制 Fourier 尾部，再计入有限截面误差及 $L^{-1}$，得
$$
 |h^{[L]}(\omega)-h(\omega)|\le
        C\left(\frac{1}{L|\omega|}+\frac{\log(2L)}L\right).
$$
正部截断不增与非负 $h$ 的距离。由 $h(\omega)\ge c|\omega|$，在 $|\omega|\ge K L^{-1/2}$ 上，两者相对误差至多一半，若 $K$ 及 $L$ 充分大。此处对数差可用两倍相对误差，而在更小频率上，两份对数的绝对值之和至多 $C+\log L+|\log|\omega||$。因此
$$
   \|\log h^{[L]}-\log h\|_{L^1}\le C L^{-1/2}\log(2L)=:\epsilon .
$$
频率积分的常数计入 $C$。

于是 $|b_n^{[L]}-b_n|\le n\epsilon$。有限维凸投影在所用的加权平方和中不扩张，故前 $N$ 个残差差值 $\delta r_n$ 满足 $\sum|\delta r_n|^2/n\le C N^2\epsilon^2$。白化后的 $g$ 权重有
$$
            \sum_{n\le 2N}|\delta g_n|
                     \le C N\epsilon\sqrt{\log(2N)} .
$$
对 $U$ 只用其前 $M$ 次幂。在截短幂级数代数上用系数绝对和范数，$\log U$ 改变量范数至多 $C M\epsilon$。由 $U^{[L]}=U\exp(\delta\log U)$，以及[逆因子系数界](single.md#删去过长的时间尾) $\sum_{n\le M}u_n\le C\sqrt M$，
$$
           \sum_{n\le M}|\delta u_n|\le C M^{3/2}\epsilon .
$$
以 $\|g\|_1\le C\log(2N)$ 卷回，有
$$
             \sum_{n\le M}|\delta k_n|
                           \le C M^{3/2}\epsilon\log(2N).
$$
未改动时 $\sum_{n\le M}|k_n|\le C\sqrt M\log(2N)$。

## 协方差的误差

把 $\delta k$ 用真实 $A=1/U$ 再白化。由[卷积误差界](prediction.md#足够多的有限差分)，$\delta k$ 的绝对和与权 $(n+1)$ 的平方和范数各至多 $C M^2\epsilon\log(2N)$，白化后的差也服从同一界。由[白化等式 (4)](prediction.md#先白化平面增量)，且未改动的截短窗在白化后的两个范数均至多 $C\log(2N)$，完整平面上的协方差改变量至多
$$
                       C M^2\epsilon\log^2(2N)=o(1).
$$
再把最后一步使用的协方差矩阵各项换成 $h_{j-i,S}$，以近似窗的绝对和控制，代价至多 $C M^2\log^2(2N)\log(2S)/S=o(1)$。这给出 (1)。
