# 钉住单点的传递不等式

在任意有限图零场铁磁单位球面模型中，写
$$
 g_{ab}=\langle s_a\cdot s_b\rangle,\qquad
 \mathfrak m_N(t)=
 \frac{\int_{S^{N-1}} s^1 e^{t s^1}\,ds}
      {\int_{S^{N-1}} e^{t s^1}\,ds}.
$$
$ds$ 是均匀概率。对任意有限 $N\ge2$、任意三个顶点 $a,b,i$，以及任意边 $ij$，有
$$
 \boxed{\quad g_{ai}\ge g_{ab}g_{bi},\qquad
 g_{ij}\ge\mathfrak m_N(J_{ij}) .\quad}                              \tag{1}
$$
因此每条路径给出沿途相应单边值之积的下界，常数与其它边权及顶点度无关。对有限零场铁磁图的局部极限，两式仍成立。Ising 的相同结论由 Griffiths 不等式直接给出。

## 单点条件均值和剩余项

钉住 $s_b=e_1$，用下标 $b$ 表示该条件律。它也可由 $b$ 点沿第一轴加场并将强度送至正无穷取得。由旋转不变性，
$$
 \langle s_a\rangle_b=g_{ab}e_1,\qquad
 \langle s_a\cdot s_i\rangle_b=g_{ai}.
$$
令 $K_{ai}=\langle s_a^2s_i^2\rangle_b$，这里上标 $2$ 表示第二分量。由[余维二的协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)，
$$
 |\operatorname{Cov}_b(s_a^1,s_i^1)|\le K_{ai}.
$$
$N=2$ 用[同轴有符号场的比较](../ising-ii/signed.md)。钉住的点若正是某个测试点，相应协方差和横向读数均为零。其余 $N-1$ 个分量的二点都等于 $K_{ai}$，于是
$$
 \boxed{\quad
 (N-2)K_{ai}\le g_{ai}-g_{ab}g_{bi}\le N K_{ai}.
 \quad}                                                               \tag{2}
$$
这给出 (1) 的首式。$K_{ai}$ 在删去 $b$ 的图上测量，该图带有沿第一轴的非负场 $J_{bx}$。也可用原零场的[四腿记号](../continuity/cut.md)表示。事实上给定 $s_b=u$ 时，
$$
 \mathbb E[s_a^\alpha s_i^\beta\mid s_b=u]
 =K_{ai}\delta_{\alpha\beta}+(g_{ai}-N K_{ai})u^\alpha u^\beta .
$$
对 $\alpha=\beta=1$ 乘 $(u^2)^2$ 积分可得
$$
 W_{ai|bb}=\frac{K_{ai}}N+\frac{g_{ai}-N K_{ai}}{N(N+2)}
          =\frac{g_{ai}+2 K_{ai}}{N(N+2)} .
$$
因此
$$
 K_{ai}=\frac{N(N+2)W_{ai|bb}-g_{ai}}2 .
$$

## 单边的角密度

先考虑 $N\ge3$。固定 $s_i=e_1$、$s_j=\cos\theta\,e_1+\sin\theta\,e_2$，$0<\theta<\pi$，记 $c=\cos\theta$。除去直接边后其余图的配分函数记 $F(c)$。令 $u_x=J_{ix}$、$v_x=J_{jx}$，其中 $x$ 遍历去掉两个端点后的图。现在内点场为 $(u_x+c v_x)e_1+\sin\theta\,v_x e_2$。记 $T_{xy}=\langle s_x^3 s_y^3\rangle_\theta$，条件于其余分量后第三轴的符号是零场铁磁 Ising，故 $T_{xy}\ge0$。分别在第一、三轴和第二、三轴间作整体旋转，Ward 等式给
$$
 \langle s_x^1\rangle_\theta=[T(u+c v)]_x,\qquad
 \langle s_x^2\rangle_\theta=\sin\theta\,(Tv)_x .
$$
因此
$$
 \frac{d}{d\theta}\log F(\cos\theta)
 =-\sin\theta\, v^{\mathsf T}T u,\qquad
 \frac{d}{dc}\log F(c)=v^{\mathsf T}T u\ge0 .
$$
这个证明只需一个未受场的坐标，参见[平面力矩](../ising-ii/torque.md)中的 Ward 表达。原图上 $s_i\cdot s_j$ 的分布相对于单边分布
$$
 C\, e^{J_{ij}c}(1-c^2)^{(N-3)/2}\,dc,\qquad -1<c<1,
$$
具有非减密度比 $F(c)$ 乘正常数。一维同向函数协方差非负即给 (1) 的第二式。$N=2$ 用 XY 的 Ginibre 不等式逐条添回其余边即可。另有 $\mathfrak m_N(t)\asymp_N\min(t,1)$，由零点导数 $1/N$、导数为严格正的单点方差及上界一得到。

## 切面中的用途

若一条跨割边 $ij$ 的强度至少为 $c>0$，则
$$
 g_{aj}\le g_{ai}/\mathfrak m_N(c),\qquad
 g_{bi}\le g_{bj}/\mathfrak m_N(c).
$$
代入[切面证明](../continuity/cut.md#切面)的两个交叉配对，得到
$$
 g_{ab}\le
 \frac{(1+1/\mathfrak m_N(c))^2}{N}
 \sum_{i\in D,\ j\notin D} J_{ij}g_{ai}g_{jb},
 \qquad a\in D,\ b\notin D ,
$$
前提仅为所有正跨割边强度至少 $c$。无需度数上界。两个因子仍在原图测量。

## 秩一割的自由子图比较

还有一个不要求跨割边强度下界的情形。给定任意 $S\subset V$，设跨割耦合矩阵满足
$$
 J_{ij}=u_i v_j,\qquad i\in S,\ j\notin S,\qquad u,v\ge0.
$$
记 $G^S_{ai}=g^S_{ai}/N$ 为只保留 $S$ 内部耦合的零场自由子图上的单分量二点。则
$$
 \boxed{\qquad
 g_{ab}\le\sum_{i\in S,\ j\notin S} G^S_{ai}\,J_{ij}\,g_{jb},
 \qquad a\in S,\quad b\notin S .
 \qquad}                                                               \tag{3}
$$
包括外侧只有一个顶点、内侧只有一个边界顶点及完整二分的同强度割等情形。$g_{jb}$ 在完整图上测量。

先在自由子图上加场 $t u_i e_1$，记 $m_a(t)=\langle s_a^1\rangle_t$，$T_t$ 为第二分量二点。由 Ward 等式与协方差支配，
$$
 m_a(t)=t(T_tu)_a,\qquad
 m'_a(t)=\sum_i u_i\operatorname{Cov}_t(s_a^1,s_i^1)
       \le (T_tu)_a .
$$
故 $k_a(t)=m_a(t)/t$ 在 $t>0$ 非负、非增，且连续延拓到 $k_a(0)=(G^S u)_a$。给定外侧全部自旋，令 $M=\sum_{j\notin S}v_j s_j$，内侧的条件磁化恰为 $k_a(|M|)M$。于是 (3) 右侧减左侧等于
$$
 \mathbb E\big[(k_a(0)-k_a(|M|))M\cdot s_b\big].
$$
每个坐标的贡献都非负。以第一坐标为例，固定全图所有自旋在 $e_1^\perp$ 上的投影后，$M$ 的其余坐标固定，$M^1$ 是第一坐标各符号的非负线性组合。函数
$$
 x\longmapsto x\left[k_a(0)-k_a\!\left(\sqrt{x^2+|M^\perp|^2}\right)\right]
$$
递增且奇。条件符号为零场铁磁 Ising，该函数作用于 $M^1$ 后与 $s_b^1$ 的均值均为零，故由 FKG 得乘积均值非负。这里条件化取整个图上的投影，虽已在被积函数中写入仅由外侧决定的条件均值，仍可使用原图的条件符号律。

若 $S$ 有若干连通分量，只需含 $a$ 的分量向外的耦合矩阵满足秩一条件。其它分量可并入外部，$G^S_{ai}$ 对其它分量为零。对一般多通道割，内点所受场方向可以不同，不能把同一径向因子同时提出。

## 共端边的微分

钉住 $b$ 后，改变 $J_{bi}$ 就是改变 $i$ 处的第一轴实场。因此对 $N\ge3$，
$$
 \left|\partial_{J_{bi}}g_{ab}\right|
 =\left|\operatorname{Cov}_b(s_a^1,s_i^1)\right|
 \le K_{ai}\le\frac{g_{ai}-g_{ab}g_{bi}}{N-2}.                         \tag{4}
$$
更一般地，对任意顶点 $b$ 的星形邻边一起作微小改动，可先乘相应绝对速度再求和。在 $N=2$ 时保留第一步的 $K_{ai}$ 界。此处两个点积有公共顶点；不含公共顶点时改变耦合并不能化为同一钉住图上的外场导数。
