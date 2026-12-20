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
* 缺口在于控制该环带上的净负响应。尚未排除重入。
