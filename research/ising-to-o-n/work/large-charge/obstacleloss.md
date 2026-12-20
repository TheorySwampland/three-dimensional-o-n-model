# 秩一割的正源删除与径向方差

**研究稿，待复核。** 本文证明任意有限铁磁 XY 图的一类整体删点比较。两侧均可含回路，被删点数任意。限制在于跨割耦合矩阵的秩。三维最近邻大盒的平面割一般不满足这个条件。

## 整体删除

取有限图，单位圆自旋 $z_i=e^{\mathrm i\theta_i}=X_i+\mathrm iY_i$，Haar 概率为先验，零场，自由边界，边权为 $\exp(J_{ij}\cos(\theta_i-\theta_j))$，$J_{ij}\ge0$。顶点分成保留侧 $D$ 和删除侧 $S$，要求
$$
 J_{ia}=2u_i v_a,\qquad i\in D,\quad a\in S,\quad u,v\ge0 .
$$
省略的边视为耦合零。两侧内部的耦合没有额外限制。用 $\mathbb E$ 表示全图期望，$\mathbb E_D,\mathbb E_S$ 分别指两侧自由子图。记
$$
 U=\sum_{i\in D}u_i z_i,\qquad V=\sum_{a\in S}v_a z_a,\qquad
 W=\sum_{i\in D}w_i z_i,\qquad w\ge0 .
$$
若 $v\ne0$，则
$$
 \boxed{\quad
 \mathbb E|W|^2-\mathbb E_D|W|^2
 \le \frac{|\mathbb E W\bar V|^2}{\mathbb E|V|^2} .\quad}                 \tag{1}
$$
若 $v=0$，两侧独立。常数一与自旋数、温度及内部几何无关。令 $G_{ij}=\mathbb E z_i\bar z_j$，$G^D$ 是自由子图上的点积矩阵。于是对任意实势 $b$ 满足 $b|_S=0$，都有
$$
 2w^{\mathsf T}b_D-b^{\mathsf T}G^{-1}b\le w^{\mathsf T}G^Dw .          \tag{2}
$$
事实上只用 $V$ 作线性预测，最小平方残差就是 (1) 移项后的左侧。允许 $S$ 上任意线性预测后，最小残差继续下降，且等于 (2) 左端对 $b$ 的上确界，见[正源删除中的配方](positivefailure.md)。矩阵正定来自严格正密度。

[秩一割的跨侧二点比较](../dimer-hit/pin.md#秩一割的自由子图比较)已经应用了给定外侧合磁矩后内侧只见平行场的性质。对 (1)，条件均值虽平行于 $V$，其系数仍依赖 $|V|$。下面控制把该系数换成常数的误差。

## 径向方差引理

记 $x=|V|^2$，$M_k=\mathbb E_S x^k$，$v\ne0$。给定任意 $n\ge1$ 及 $y_1,\ldots,y_n>0$，在 $S$ 的自由律上乘
$$
 x\prod_{j=1}^n(x+y_j)
$$
并归一化，得到 $\nu$。则对任意实向量 $c$，
$$
 \boxed{\quad
 \operatorname{Var}_\nu\!\left(\sum_j\frac{c_j}{x+y_j}\right)
 \le \mathbb E_\nu\sum_j\frac{c_j^2}{(x+y_j)^2}.\quad}                 \tag{3}
$$

首先有
$$
 M_k^2\ge \frac{k}{k+1}M_{k-1}M_{k+1}\qquad(k\ge1).
$$
确实，$\mathbb E_S e^{tV+\bar V}=\sum_{k\ge0} M_k t^k/(k!)^2$ 可由实根非正、系数非负的多项式在复紧集上一致逼近。用[双荷源多项式](../lee/response.md#单点谱表示)，给 $z_a,\bar z_a$ 的系数分别取 $t v_a,v_a$。其上、下半平面稳定性来自把两组变量分别乘 $-\mathrm i,\mathrm i$ 后用右半平面稳定性，各单项式两荷总次数相等。冻结实变量或零变量用 Hurwitz，常数项正。对这些多项式用 Newton 不等式后取极限即得所写的矩界。因此 $d_k=k M_k/M_{k+1}$ 随 $k\ge0$ 不减。

置 $P(y)=\mathbb E_S x\prod_j(x+y_j)$。$\log P$ 的 Hessian 的非对角元是 $1/(x+y_i),1/(x+y_j)$ 在 $\nu$ 下的协方差，两个函数同向，故非负。接着证明每一行之和非正。展开乘积，用 $I$ 记录选取 $x$ 的因子集合，$k=|I|$，赋予 $I$ 的概率正比于
$$
 M_{k+1}\prod_{j\notin I} y_j .
$$
在这个概率下有
$$
 \sum_j\partial_j\log P=\mathbb E_I d_k,\qquad
 \partial_i\sum_j\partial_j\log P
   =\frac1{y_i}\operatorname{Cov}_I(d_k,\mathbf 1_{i\notin I}).
$$
第一式用 $\sum_j\partial_{y_j}\prod_j(x+y_j)=\partial_x\prod_j(x+y_j)$，只对乘积求导。给定 $k$，$i\notin I$ 的概率随 $k$ 不增。事实上令 $e_l$ 为除 $i$ 外各 $1/y_j$ 的 $l$ 次初等对称函数，越界项为零，这个概率是 $e_k/(e_k+e_{k-1}/y_i)$，结论由 Newton 不等式得到。因此行和非正。实对称矩阵非对角非负且行和非正则半负定，故 $\nabla^2\log P\preceq0$。沿 $c$ 求两次导数即为 (3)。

## 条件均值随半径的变化

在 $D$ 的自由图上引入
$$
 L(t,s)=\mathbb E_D e^{tU+\bar U+sW},\qquad A(x)=L(x,0),\qquad
 r(x)=\partial_s\log L(x,0),\qquad d(x)=-\partial_s^2\log L(x,0).
$$
全图相对于两侧独立律的额外权正比于 $e^{U\bar V+\bar U V}$。故全图中 $S$ 的边缘是其自由律乘 $A(x)$ 后归一化。给定 $V$，把内侧旋转到场沿第一轴的坐标，用下标 $x$ 表示场为 $2\sqrt{x}\,u$ 的期望，记
$$
 K(x)=\mathbb E_x(\operatorname{Im} W)^2,\qquad
 C(x)=\operatorname{Var}_x(\operatorname{Re} W).
$$
按两种荷的总次数配平得到
$$
 \mathbb E[W\mid S]=V r(x),\qquad K(x)-C(x)=x d(x).                 \tag{4}
$$
具体地，$L(x,0)=\mathbb E_D e^{\sqrt x(U+\bar U)}$，而在旋转后的坐标下，$\mathbb E_x W^l=x^{l/2}(\partial_s^l L)(x,0)/A(x)$，$l=1,2$。这些量为实数，且 $x=0$ 时等式由连续性成立。

令 $\nu_*$ 为 $S$ 的自由律乘 $xA(x)$ 后归一化。关键结论是
$$
              \operatorname{Var}_{\nu_*} r(x)\le\mathbb E_{\nu_*}d(x).   \tag{5}
$$
为证此式，按 (3) 证明中的双荷逼近，用 $tu_i+sw_i,u_i$ 作两组系数。得到二元实稳定、系数非负的多项式 $L_m(t,s)$，在复紧集上连同各固定阶导数收敛到 $L$。这里用到 $u,w\ge0$。由[二元实稳定多项式行列式定理及其应用](../walsh/finite/pencil.md#对称行列式与收缩)，
$$
 L_m(t,s)/L_m(0,0)=\det(I+tB+sH),\qquad B,H\succeq0 .
$$
为说明常数矩阵可取单位阵，先用该定理得到实对称铅笔 $C_0+tB_0+sH_0$，$B_0,H_0\succeq0$，矩阵阶数可取多项式总次数。最高次齐次项在 $(1,1)$ 为正，故 $B_0+H_0$ 正定。沿 $t=s\ge0$ 没有零点，大参数时铅笔正定，故 $C_0$ 也正定，作合同变换即可。常数多项式直接处理。

在 $B$ 的特征基中记正特征值为 $1/y_j$，令 $c_j=y_j H_{jj}$。相应的 $r_m,d_m$ 满足
$$
 r_m(x)=c_0+\sum_j \frac{c_j}{x+y_j},\qquad
 d_m(x)=\operatorname{tr}\big[(I+xB)^{-1}H(I+xB)^{-1}H\big]
       \ge \sum_j\frac{c_j^2}{(x+y_j)^2}.
$$
$c_0$ 是零特征空间上 $H$ 的迹。最后一步仅保留对角平方。由于 $L_m(x,0)$ 正比于 $\prod_j(x+y_j)$，(3) 给出 (5) 的多项式版本。若无正特征值则方差为零。$x$ 有界，$A(x)\ge1$，故函数、导数和归一化权同时取极限得到 (5)。

## 结论与适用范围

最优常数 $a=\mathbb E W\bar V/\mathbb E|V|^2$ 恰为 $\mathbb E_{\nu_*}r$。由 (4)–(5)，
$$
 \begin{aligned}
 \mathbb E|W-aV|^2
 &=\mathbb E[K(x)+C(x)]+\mathbb E|V|^2\,\operatorname{Var}_{\nu_*}r\!\left(x\right)\\
 &\le \mathbb E[K(x)+C(x)+x d(x)]=2\mathbb E K(x) .
 \end{aligned}
$$
最后由[横向核随非负平行场下降](../lee/response.md#正场与分离源)，逐点 $2K(x)\le2K(0)=\mathbb E_D|W|^2$，证明 (1)。这里同样需要 $w\ge0$。整个论证无须假设径向变量有密度或其密度对数凹。

三维临界格的[正源障碍](criticalcapacity.md)要求对长方体外部与内部小容量集同时作删除。即使只删外部，一个大平面上也会有多条端点互异的跨割边，条件场一般不平行。逐个删点还会在早先删去的位置出现负的预测系数，不能再用正源结论。本文没有证明一般割的 (2) 或全尺度平方泡图比较。
