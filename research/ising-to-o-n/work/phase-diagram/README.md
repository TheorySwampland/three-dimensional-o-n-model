# 三维零场最近邻铁磁 O(N) 模型的相图

## Q1 排除重入

**状态：研究中**（云端认领）

对任意有限整数 $N\ge 3$ 和 $0<\beta_1<\beta_2$，证明

$$
m^*(\beta_1)>0\quad\Longrightarrow\quad m^*(\beta_2)>0.
$$

$m^*$ 为平移不变 Gibbs 态的最大磁化长度。连续性本身不足以排除重入。无需证明全温区单调性。

起点见 [sphere.md](../continuity/sphere.md)、[boundary.md](../continuity/boundary.md) 和 [radius.md](../continuity/radius.md) 式 (3)。

* [环带响应](annulus.md)　若重入，取磁化逐次减半所用的逆温区间，宽度记为 $\delta_j\to0$。在充分小正场、随后充分大的偶周期盒中，删去距原点 $c\delta_j^{-1/3}$ 以内以及 $Ch^{-1}\log(2/h)$ 以外的键后，磁化对数的温度响应积分仍至多为 $-(\log2)/2$。条件符号贡献非负，剩下的负响应必须来自绝对值的联合律，两份比较律的单点边缘完全相同。
* [固定原点与重入窗口](window.md)　设 $G(0)$ 为三维正格点 Laplace 算子的原点格林函数。重入对 $a<b$ 必满足 $NG(0)-C\sqrt N\le a<b\le NG(0)$ 和 $m_*(a)^2\le C/\sqrt N$，正文式 (2) 给出逐个 $N$ 的积分约束。
* [删点与自避路上界](walk.md)　所有 $N\ge3$ 的有序点满足 $\beta>N/\mu_3$，其中 $\mu_3$ 为立方格自避路增长常数。$N=3,4$ 的每步权可取单边精确相关。一般 $N$ 有严格小于 $\beta/N$ 的齐次权。
* 缺口在于控制窗口内小磁化时的净负响应。尚未排除重入。
