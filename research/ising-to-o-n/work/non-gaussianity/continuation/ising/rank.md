# 秩一跨割时只需一份外侧线性组合

**研究推导，待复核。** 在[两点硬命中](pair.md)中，第三点以后遇到旧方向平均产生的方差。以下不限制外侧点数、内部图和外部图的回路数，假定跨割耦合秩一。此时只需吸收一个模长的方差。把 [XY 径向方差法](../../../large-charge/obstacleloss.md)改成任意 $N\ge3$、内部有符号、比较硬命中，外侧预测系数仍可显式给出。最后用分离点拼接给出割秩可任意大的特殊情形。

## 结论

沿用 [点积核及普通桥](pair.md#结论)。设 $D=V\setminus S$，跨割作用为
$$
       \bigg(\sum_{i\in D} u_i s_i\bigg)\cdot
       \bigg(\sum_{j\in S} v_j s_j\bigg)=U\cdot V_s,\qquad
       u,v\ge0,\quad v\ne0 .
$$
对任意实列 $f$ 支在 $D$ 上，有
$$
  \boxed{\qquad
       (G-K^S)(f,f)\le \frac{G(f,v)^2}{G(v,v)} .
       \qquad}                                                       \tag{1}
$$
这比允许任意 $S$ 上有符号预测的上界强。若 $f\ge0$，右侧不超过 $p_S(f)^2$。若一对非负源支在 $D$ 的不同连通分量内，可用 (1) 于它们的线性组合，得到[分隔面 (3)](pair.md#结论)，且预测只用 $v$。分隔面本身的点数可以任意大。一般三维盒的分隔面没有这个秩限制。

## 两个自由图与径向矩

记 $x=|V_s|^2,\ W=\sum_{i\in D}f_i s_i,\ \alpha=N/2$，取下标 $D,S$ 表示两张自由子图。设 $M_k=\mathbb E_S x^k$。由均匀方向的矩，取 $z_i=s_i^1+\mathrm i s_i^2$，
$$
 \mathbb E_S\exp(t z_v+\bar z_v)=
          \sum_{k\ge0}\frac{M_k}{k!(\alpha)_k}t^k .
$$
[平面荷源的系数逼近](../../../continuity/cone-source.md#平面荷的逼近系数)给出非负系数实根多项式的紧一致逼近。具体地，将正荷列乘 $-\mathrm i$、负荷列乘 $\mathrm i$ 不改各项，固定负荷列由边界特化得到上半平面稳定，实系数使根全实。故 Newton 不等式给 $M_k/(\alpha)_k$ 对数凹。特别地
$$
                 kM_k/M_{k+1}\quad(k\ge0)\quad\text{不减},             \tag{2}
$$
因为它是 $k/(\alpha+k)$ 和一个不减的正比值之积。

于是[径向方差引理](../../../large-charge/obstacleloss.md#径向方差引理)的证明逐字适用于这里的 $x$。为明确所用版本，给定任意有限列 $y_j>0$，令 $\eta$ 为 $S$ 自由律乘 $x\prod(x+y_j)$ 后归一化。任意实 $c_j$ 满足
$$
          \operatorname{Var}_\eta\sum_j c_j/(x+y_j)
             \le\mathbb E_\eta\sum_j c_j^2/(x+y_j)^2 .                 \tag{3}
$$
确实令 $P(y)=\mathbb E_S x\prod(x+y_j)$。其对数 Hessian 非对角元为两个同向函数的协方差，故非负。给选择 $x$ 的指标集 $I$ 赋权 $M_{|I|+1}\prod_{j\notin I}y_j$。一阶偏导之和 $\sum_j\partial_j\log P$ 是 (2) 在 $|I|$ 的均值。给定 $|I|=k$ 时，$i\notin I$ 的概率为 $e_k/(e_k+e_{k-1}/y_i)$，$e$ 取其它倒数的初等对称函数，按 Newton 随 $k$ 不增。对 $y_i$ 再求导得每行和非正。这样 Hessian 半负定，给出 (3)。

## 带符号的内部方向

令
$$
  L(x,h)=\mathbb E_D\exp\{(x z_u+\bar z_u)/2+h z_f\},\quad
  r=\partial_h\log L(x,0),\qquad d=-\partial_h^2\log L(x,0).
$$
以 $xL(x,0)$ 加权 $S$ 的自由律得概率 $\pi$。我们证明
$$
                  \operatorname{Var}_\pi r\le\pi(d).                  \tag{4}
$$
先设 $u$ 逐项严格正。选 $\lambda$ 足够大使 $g=f+\lambda u\ge0$。先用 $g$ 替代 $f$ 逼近 $L$，由同一荷源定理，得到二元实稳定多项式 $P_m(x,h)$，系数非负、常数项正。由[二元实稳定多项式的行列式表示](../../../walsh/finite/pencil.md#对称行列式与收缩)，除去常数项可写为 $\det(I+xB+hH)$，$B,H\succeq0$。这里可取总次数为矩阵阶数，故最高次部分在 $(1,1)$ 严格正使 $B+H\succ0$。沿正对角线没有零点，常数矩阵由大参数处的正定性也是正定，因而可合同化成 $I$。

将 $x$ 换成 $x-2\lambda h$，多项式仍紧一致逼近所需的 $L(x,h)$。铅笔中只须把 $H$ 换成实对称的 $C=H-2\lambda B$。**无需 $C$ 半正定。** 对角化 $B$，取正特征值为 $1/y_j$。对数的一阶导为常数加 $\sum_j c_j/(x+y_j)$，$c_j=y_j C_{jj}$。负二阶导为
$$
         \operatorname{tr}[(I+xB)^{-1}C(I+xB)^{-1}C]
                 \ge\sum_j c_j^2/(x+y_j)^2 .
$$
余下各项是非负平方。由 (3) 得 (4) 的多项式版本，再用 $x$ 有界、$L(x,0)\ge1$ 和各阶导数的一致收敛取极限。对 $u$ 加小正数再送零，得到一般情形。

## 抵消方差

给定 $S$，把 $V_s$ 旋至第一轴。设 $K(x)=\mathbb E[(W^2)^2\mid S]$，$W^2$ 在这里是第二坐标，$C(x)=\operatorname{Var}(W^1\mid S)$。两类总荷相等，故 $L(x,0)$ 是条件配分比，求 $h$ 的一、二阶导数再用荷平衡给出
$$
 \mathbb E[W\mid S]=r(x)V_s,\qquad K(x)-C(x)=x d(x).
$$
具体地，用 $\sqrt{x}$ 把正负荷源放缩到同一强度，$z_f$ 每次插入带 $\sqrt{x}$，$x=0$ 用连续性。按 $S$ 的真实边缘取期望，$\pi$ 正是再乘 $x$ 后的归一化。于是
$$
 \min_c\mathbb E|W-cV_s|^2
       = \mathbb E[(N-1)K+C]+\mathbb E[x]\operatorname{Var}_\pi r
       \le N\mathbb E K=K^S(f,f).
$$
末步只须空轴垂直于合场。虽然每枚 $s_j$ 未必与空轴垂直，但在 $D$ 的图上场腿已经合并，未接入此场的开路按边缘积分后恰为避开 $S$ 的普通桥。配方即得 (1)。

## 组合多个端口

任意跨割下，若有源连通分量可分组，每组单独对 $S$ 满足秩一条件，且不同组被 $S$ 中某单点彼此分隔，则 (1) 的右边可改成 $S$ 上最优有符号线性预测的平方范数。事实上每组应用 (1) 时把外侧扩为该组的补集，不影响避开核，且预测只用了原 $S$。令各组都投影到 $S$ 上全部自旋。若分隔点为 $b$，在去掉 $b$ 后不同支上的 $s_i-G_{ib}s_b$ 两两正交，因为给定 $s_b$ 时条件均值为零且不同支独立。故各组的线性投影残差之间也正交，残差方差可加。$K^S$ 在不同组间为零。见 [XY 的分离点拼接](../../../large-charge/schurpositive.md#分离点与任意秩)。同一论证允许每组只接到两点而跨割可秩二，直接用[两点定理](pair.md)。拼接没有假定对任意多个端点最优系数非负。
