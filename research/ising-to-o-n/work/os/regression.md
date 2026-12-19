# XY 的单点回归与树图上的带符号四阶界

## 删除界的精确形式

设有限零场铁磁图的 $z_x=e^{i\theta_x}$，$G_{xy}=\mathbb E z_x\bar z_y$，这是**点积**二点矩阵。它实对称，$G_{xx}=1$。对一个标记点 $v$ 记 $D=V\setminus\{v\}$，$G^{(D)}$ 为删除该点及其邻边的自由二点矩阵，$g_v=(G_{iv})_{i\in D}$。需要的矩阵不等式是

$$
 G_{DD}-g_v g_v^\mathsf T\ \preceq\ G^{(D)}.
 \tag{1}
$$

它对任意实系数 $a$ 的意义是

$$
 \min_{b\in\mathbb R}\mathbb E\left|\sum_{i\in D}a_i z_i-b z_v\right|^2
 \le \mathbb E_D\left|\sum_{i\in D}a_i z_i\right|^2.
$$

固定 $z_v=1$ 等价于对删点图加场 $h_i=J_{iv}\ge0$，因为整体旋转不改变模方。左边正是这个有场模型的 $\operatorname{Var}_h(\sum a_i z_i)$，其中方差用平方模。因此对所有图的 (1) 等价于对所有**非负平行场**和所有**有符号线性组合**的迹协方差比较

$$
 \operatorname{Var}_h(\textstyle\sum a_i z_i)
 \le\operatorname{Var}_0(\textstyle\sum a_i z_i).
 \tag{2}
$$

沿单点逐步添回即可给出格点上任意有限集的变分删除。无需把改动单条边的权重写成一次微分，这一写法是 Ising 二值性特有的。

一个充分条件是对任意 $u,v$ 满足

$$
 R_{uv}:=\frac{G_{\cdot u}G_{\cdot v}^{\mathsf T}+G_{\cdot v}G_{\cdot u}^{\mathsf T}}2
           -\partial_{J_{uv}}G\succeq0 .
 \tag{3}
$$

这里两列均含全部顶点。固定 $a$，沿 $t\in[0,1]$ 同时将 $J_{iv}$ 增至 $tJ_{iv}$，仅优化系数 $-b(t)$。最优系数 $b(t)=\sum_{i\in D}a_iG_{iv}(t)$，故延伸向量 $w(t)$ 与 $G_{\cdot v}(t)$ 正交。最小方差的导数中 $w'(t)$ 的项自动消失，余下 $-\sum_{i\in D}J_{iv}w^\mathsf T R_{iv} w$。所以只需每一步在 $G_{\cdot v}^\perp$ 上半正定。当添点从多个方向封闭回路时，下节的树图证明尚不够用。

另一个等价表述为，对任意 $w\in\mathbb R^V$ 在场 $h_x=t w_x$ 下

$$
 \left.\frac{d^2}{dt^2}
 \left(\mathbb E_h z_u\bar z_v-\mathbb E_h z_u\,\mathbb E_h\bar z_v\right)\right|_{t=0}
 =-\tfrac12 w^\mathsf T R_{uv} w.
 \tag{4}
$$

这是因整体旋转给 $\mathbb E[\cos(\theta_u-\theta_v)(\sum w_i\cos\theta_i)^2]=\frac12\mathbb E[\cos(\theta_u-\theta_v)|\sum w_i z_i|^2]$，而 $\partial_t\mathbb E_h z_u|_0=\frac12(Gw)_u$。故有符号外场下 Ding–Song–Sun 型**迹**协方差的零场局部极大性会推出 (3) 的二次型。这里只需二阶变化非正，对方程 (4) 的二阶符号未作全局等价声明。

## 一个严格成立的情形

**定理。** 若原图为森林，则对任意两个不同顶点 $u,v$，包括尚未相邻的顶点，(3) 成立。导数取原图耦合处的增边导数。这允许测试支撑在任意位置，系数可以有正有负。结论还适用于连接 $u,v$ 的路上每条边都是桥、其余子图分别只挂在一个路径顶点的情形，悬挂子图内部可有任意回路。

**证明。** 先假设 $u,v$ 由正耦合的唯一路径 $0,\ldots,m$ 相连，$u=0,v=m$。路径角差 $\theta_i-\theta_{i-1}$ 独立，密度正比于 $e^{J_i\cos\theta}$。每个悬挂子图给定路径自旋后可按挂点角度转回零，各自独立，条件配分函数与挂点角度无关。令 $F=\sum_x a_xz_x$。则

$$
 \mathbb E[F\mid z_0,\ldots,z_m]=\sum_i b_i z_i,
 \qquad
 \operatorname{Var}(F\mid z_0,\ldots,z_m)=\text{常数},
$$

其中 $b_i$ 为挂在 $i$ 处所有 $a_xG_{xi}$ 的和，包括自身。因此 $a^\mathsf TR_{uv}a$ 正好是路径上同一二次型在 $b$ 的值。若 $u,v$ 不在同一分量，独立旋转给 $\partial_{J_{uv}}G_{xy}=G_{xu}G_{vy}/2$ 对 $x$ 在 $u$ 分量、$y$ 在 $v$ 分量成立，反向对称，其他项为零，故 $R_{uv}=0$。

记 $t_i=I_1(J_i)/I_0(J_i)$，$r_i=I_2(J_i)/I_0(J_i)$，$t_{ij},r_{ij}$ 是两点间路径对应乘积，空积为一。路径上 $G_{ij}=t_{ij}$。由角差独立和积化和差，

$$
 \partial_{J_{uv}}G_{ij}
   =\frac{t_{0m}}{t_{ij}}\left(\frac{1+r_{ij}}{2}-t_{ij}^2\right),
 \qquad
 R_{uv}(i,j)=\frac{t_{0m}}2\left(3t_{ij}-\frac{r_{ij}}{t_{ij}}\right).
 \tag{5}
$$

亦可直接核验 $i=j$ 的情形。令 $K(t)_{ij}=t_{ij}$，则只需 $K(r/t)\preceq3K(t)$。

对单条边，写 $s=J>0$，$t=I_1(s)/I_0(s)$，$r=I_2(s)/I_0(s)$，$a(t)=(1-t)/(1+t)$。正的 Fourier 系数及非退化角分布给 $0<t,r<1$。积分分部和对耦合微分给

$$
 r=1-2t/s,\qquad t'=1-t^2-t/s .
$$

有以下两个界

$$
 t(1-t)<s t'<t,\qquad a(t)\le a(r/t)\le3a(t).
 \tag{6}
$$

为证明第一对，$t=s/2-s^3/16+O(s^5)$，故 $A=s(1-t^2)-2t<0$，$B=A+t^2>0$ 在原点右侧成立。若 $A=0$，则 $A'=-2t^2<0$。若 $B=0$，则 $B'=3t(1-t)^2/(2-t)>0$。首次零点不可能存在。第二对由 $r\le t^2$ 和 $r\ge t(2t-1)/(2-t)$ 直接整理得出，这两式分别等价于第一对的上、下界（取非严格形式）。

最后 $K(t)$ 是非齐次一阶自回归核。以独立标准正态 $\epsilon_i$ 构造 $Z_0=\epsilon_0$，$Z_i=t_i Z_{i-1}+\sqrt{1-t_i^2}\epsilon_i$ 即见。由联合密度

$$
 b^\mathsf T K(t)^{-1} b
 =\frac{b_0^2+b_m^2}{2}+
 \frac14\sum_{i=1}^m\left[
 a(t_i)(b_i+b_{i-1})^2+a(t_i)^{-1}(b_i-b_{i-1})^2
 \right].
$$

于是 (6) 给 $K(t)^{-1}\preceq3 K(r/t)^{-1}$，求逆即得所需矩阵序。证毕。

## 适用范围与欠缺

上式在树上还给出第一个回路闭合前的精确初始变化。对于删除一切边均为桥的顶点，(1) 本身可更直接说明。给定该点的方向，各悬挂子图相互独立，每个方向的条件均值是该点的倍数，条件协方差等于原自由子图协方差减一个秩一正矩阵。一般邻居间在删点后仍相连时，这个秩一论证失效。尤其对三维立方格不能把最后一条回路边与其尚未添入时一视同仁。

对应 [Ising I 公开源码](https://github.com/TheorySwampland/three-dimensional-ising--lean/tree/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/nonzero-qft/output/NonGaussianQFT/Deletion)中 `NonGaussianQFT/Deletion/FiniteEdge.lean` 的 `variance_insert_le` 使用单边可精确写成常数加自旋乘积的二值结构，`Deletion/Finite.lean` 的 `exists_variance_extension` 逐次调整系数，`Deletion/Surface.lean` 的 `HasEnergyBound.separated_le_energy` 把删除比较用于分离面。XY 的插值导数替换了第一步中的二值恒等式，不能替换带符号二次型的符号证明。
