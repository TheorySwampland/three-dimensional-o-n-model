# 逆温度变化的单点积分公式

取有限二分图 $V=U\sqcup W$，每条边强度为 $\beta J_{xy}$，$J_{xy}\ge0$，单位球面自旋有 $N\ge2$ 个分量。在 $W$ 上施加任意固定场，$U$ 上无场。以下给出比较不同逆温度时的一个局部替代量。它不需要假设点积协方差非负。[Lees 的相关不等式预印本](https://arxiv.org/abs/2205.12928)已撤回，所述双射不能作为本页的依据。

## 改动一颗星

固定 $i\in U$，写 $H_i=\sum_{j\in W}J_{ij}s_j$。把该点全部邻边的共同参数从 $\beta$ 改为 $r\in[0,\beta]$，即相关指数为 $r s_i\cdot H_i$。场不变。用 $Z_h(r),Z_0(r)$ 记有场、无场时的配分。定义
$$
 B_i(r)=\langle |H_i|^2\rangle_{h,r}-\langle |H_i|^2\rangle_{0,r}.
$$
则
$$
 \boxed{\quad
 \partial_{\beta}\log\frac{Z_h}{Z_0}
 =\sum_{i\in U}\int_0^\beta
   \left(\frac r\beta\right)^{N-1}
   \frac{Z_h(r)Z_0(r)}{Z_h(\beta)Z_0(\beta)} B_i(r)\,dr .
 \quad}                                                             \tag{1}
$$
每个求和项中的 $Z(r)$ 只改动当前点。固定 $\beta$ 的邻域内，若各点 $\sum_j J_{ij}\le D$，积分中的配分比在 $[e^{-2D(\beta-r)},1]$ 内，场的强度不影响常数。

只要条件于 $i$ 外的自旋，球面积分就是径向函数 $F(r)=\int e^{r s_i\cdot H_i}\,d\sigma(s_i)$，满足 $F''+(N-1)F'/r=|H_i|^2 F$。这是在长度为 $r$ 的向量变量上取 Laplace 算子再读径向部分。因而
$$
 \partial_r\left[r^{N-1}(Z_h' Z_0-Z_h Z_0')\right]
 =r^{N-1}Z_h Z_0 B_i(r).
$$
在零点括号连同前因子为零。在 $\beta$ 处除以 $\beta^{N-1} Z_h Z_0$ 就是该星的对数比导数。对 $i\in U$ 求和每条边恰出现一次。配分比的下界用逐构形比较，上界用 $F$ 随 $r$ 递增。

更一般地，取不使用 $s_i$ 的有界函数 $A$。将 $Z_h$ 换成 $A$ 的无场未归一化积分，在同一图上得到
$$
 \partial_r\langle A\rangle_{0,r}\big|_{r=\beta}
 =\int_0^\beta\left(\frac r\beta\right)^{N-1}
 \left(\frac{Z_0(r)}{Z_0(\beta)}\right)^2
 \operatorname{Cov}_{0,r}(A,|H_i|^2)\,dr.                              \tag{2}
$$
不要求 $A$ 正。只要 $A$ 支撑在 $W$，就可对 $U$ 求和换成普通温度导数。此时 $|H_i|^2$ 的非常数部分只含同在 $W$ 的两步邻居之间的点积。

## 无场下的局部条件均值

无需引入 $r$ 也可直接读一次原图上的条件均值。令
$$
 M_N(t)=\int_{S^{N-1}}e^{t s^1}\,d\sigma(s),\qquad
 L_{\beta}(t)=\sqrt t\,\frac{M_N'(\beta\sqrt t)}{M_N(\beta\sqrt t)} .
$$
则 (1) 中每颗星的积分等于两模型在原图上的 $\Delta\langle L_\beta(|H_i|^2)\rangle$，(2) 中每颗星的积分是 $\operatorname{Cov}_0(A,L_\beta(|H_i|^2))$。这由给定 $W$ 后各 $U$ 点彼此独立即得。在两点自旋测试中，改用 (2) 的好处是只涉及四个自旋分量，且权为正。

## 有序区间的检验

在三维偶周期立方体以奇偶和二染色，$J_{ij}=1$ 于最近邻边。$W$ 上共同取第一分量场 $h>0$。写 $p_W(\beta,h)$ 为相对于零场的单位体积增压。在固定温度有
$$
 \lim_{h\downarrow0} h^{-1}p_W(\beta,h)=m_*(\beta)/2 .
$$
下界在最大磁化态用 Jensen，切开盒时的对数代价为边界阶。上界先用有场周期盒磁化，再取热力学极限和 $h\downarrow0$ 的聚点。这些聚点为零场 Gibbs 态，且在保持奇偶的子格平移下不变，由[有限指标周期消失](../../continuity/glue.md)也在全部平移下不变。故 $W$ 点的磁化上极限至多为 $m_*$，其体积份额是 $1/2$。这里只用固定 $h$ 先取体积极限。

若存在 $0<a<b$，$m_*(a)>0=m_*(b)$，在所有充分小的固定 $h$ 及随后充分大的偶周期盒中，任选固定 $i\in U$，必有
$$
 \boxed{\quad
 \int_a^b\!d\beta\int_0^\beta\!dr\,
   \left(\frac r\beta\right)^{N-1}
   \frac{Z_h(r)Z_0(r)}{Z_h(\beta)Z_0(\beta)}\,
   B_i(r)
 \le -\frac12 h\, m_*(a).
 \quad}                                                             \tag{3}
$$
由 (1) 积分并用所有黑点等价，左边是两温度的有限周期单位体积增压差乘二。其先送体积再除以 $h$ 的极限在 $h\downarrow0$ 时为 $-m_*(a)$。此判据没有交换极限与温度导数。与[长测试键的必要条件](../../continuity/radius.md#若有重入)相比，(3) 的读数只用一颗星的六个邻居，但引入了白点齐次场。

当 $N=3,4$ 时，取纵轴 $X$ 和任一横轴 $Y$，置 $H_i^X,H_i^Y$ 为相应投影。由[两块幅度和正场单调性](../../ising-ii/vector.md#两端相对角)，在每个 $r$ 都有
$$
 A_i(r)=\Delta\langle (H_i^X)^2\rangle\ge0,\qquad
 T_i(r)=-\Delta\langle (H_i^Y)^2\rangle\ge0,\qquad
 B_i(r)=A_i(r)-(N-1)T_i(r).
$$
纵轴的第二矩比较可给场接共同固定端，分出纵轴所在的至多二维块，条件随场、振幅的比较用 Ising 或 XY 的 Ginibre，再用振幅 FKG。横轴则放在另一块。因此临界区间若重入，横向损失在同一正权下必须超过纵向增量至少线性于 $h$。这里两个分量各自的符号并未控制它们相减的结果。
