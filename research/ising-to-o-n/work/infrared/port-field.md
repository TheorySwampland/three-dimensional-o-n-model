# 局部高阶角读数在复场中的一致估计

取有限零场单位球面铁磁图，$N\ge 3$，另给非负实场列 $h$ 和单位轴 $e$，记 $X_i=e\cdot s_i$。以下用 $\langle\cdot\rangle_\lambda$ 表示指数中加 $\lambda\sum h_i X_i$，$\Re\lambda>0$。分母无零点见[球面锥管定理](../continuity/cone-source.md#实铁磁图)，含零的场列可先加小正数再用 Hurwitz 和正实轴上的严格正性。

取非空点集 $A$，以 $B$ 记 $A$ 连同所有邻点。假定
$$
 |B|\le n,\qquad
 \max_{i\in B}\left(h_i+\sum_j J_{ij}\right)\le D,\qquad
 m=\max_{i\in B}\langle X_i\rangle_1 .
$$
不限制其它点的度或场。对 $A$ 上的有界 Borel 读数 $F$，假设对每个 $a\in(S^{N-1})^A$ 及每个次数严格小于 $k$ 的矩阵条目多项式 $P$，
$$
             \int_{O(N)} F(Ra)P(R)\,dR=0                              \tag{1}
$$
其中 $dR$ 为 Haar 概率，$k\ge0$ 为固定整数。$k=0$ 时没有限制。

**结论。** 对右半平面每个紧集 $K$，
$$
   \boxed{\quad
        \sup_{\lambda\in K}|\langle F\rangle_\lambda|
                 \le C_{N,n,D,k,K}\,m^k\|F\|_\infty .
          \quad}                                                       \tag{2}
$$
取 $m^0=1$。在任意给定非负场的射线上，对局部角读数作任意固定阶的对数场导数均保留该幂次。事实上取小定值 $r>0$ 使 $\{e^z: |z|\le r\}$ 落在右半平面，Cauchy 公式给出
$$
      \left|\partial_z^p\langle F\rangle_{e^z}\big|_{z=0}\right|
         \le C\,p!\,r^{-p}\,m^k\|F\|_\infty .                         \tag{3}
$$
例如 $X_iX_j-Y_iY_j$ 对任一正交轴 $Y$ 满足 $k=2$，故其响应也是 $O(m^2)$。这不处理角标量 $s_i\cdot s_j$ 本身的二次衰减。

## 实轴与单个无界度端点

在场 $h$ 对应的零场扩图中添一个点 $g$，连到每个 $i$ 的键强为 $h_i$。固定 $s_g=e$ 即恢复 $\lambda=1$ 的律。因此 $\langle X_i\rangle_1$ 是扩图的 $i,g$ 两点积均值。[有限端集的跨线估计](sharpness/port-order.md)对两组 $B,\{g\}$ 仍成立，虽然后一组端点总度没有上界。理由如下。

将触及 $B$ 的全部键乘二，组内补边也只在 $B$ 内作。由[放大星及补边](sharpness/four-star.md)和单伙伴界，有关跨组二点仍至多 $C_{n,D}m$，配分比有常数界。每条留作单项的开线至少有一端在 $B$，因为两端都在 $g$ 的线给 $s_g\cdot s_g=1$，可先直接删去。在强制跨线前，先将这些常数因子全部计入各自系数。故次数为 $q$ 的单项在放大后仍得到 $2^q$ 增益，固定次数的跨线强制只对留存的 $q$ 个点积付配对代价。强制时 $g$ 一侧不用补边。由同一证明，对 $j=1,\ldots,k$，含至少 $j$ 条跨线的归一系数总和至多 $C_{N,n,D,k}m^j$。

取单位向量 $v\perp e$，$z_i=(e+\mathrm i v)\cdot s_i$。任取带重复的 $d$ 个标号 $i_\ell\in B$，另取
$$
       W=\prod_{a=1}^q(1+s_{u_a}\cdot s_{w_a}),\qquad u_a,w_a\in B .
$$
上节实轴界给出
$$
       \left|\left\langle W\prod_{\ell=1}^d z_{i_\ell}
                                        \right\rangle_1\right|
           \le C_{N,n,D,k}\,2^q m^{\min(d,k)} .                       \tag{4}
$$
确实 $W$ 在 $B$ 共同转动下不变，$d$ 个同号因子在 $e,v$ 平面共同转动下有频率 $d$。固定 $g$ 方向后，少于 $d$ 条跨线的项平均为零。其余用 $|z_i|\le1$ 即可。$d=0$ 直接用 $W\le2^q$。

## 沿闭锥方向逐次微分

对每个这样的 $W$，配分乘 $W$ 后仍有[实稳定逼近](../dimer-hit/cubic/shift.md#多个径向因子)，因为每个因子为 $|s_{u_a}+s_{w_a}|^2/2$。设场列先处处正。依次插入
$z_{i_\ell}^{(\ell)}=(e+\mathrm i v_\ell)\cdot s_{i_\ell}$，这里可以取不同的单位向量 $v_\ell\perp e$。记 $Z_\ell$ 为从带 $W$ 的配分开始已插入前 $\ell$ 个因子的未归一积分。则
$$
       R_\ell(\lambda)=Z_\ell(\lambda)/Z_{\ell-1}(\lambda)
$$
只要分母不恒零，就是右半平面上的解析函数，实部非负，在正实轴上为实数。

确实，在锥管变量 $x$ 中，这次插入为 $\mathrm i D_b$，$b$ 在相应点为 $(1,v_\ell)$，在其它点为零。对逼近多项式 $P$，在管内固定 $x$ 后，$P(x+\tau b)$ 的根都在下半平面。故 $\Re(\mathrm i D_b P/P)\ge0$。方向微分仍保无零点或给零多项式，可先取开锥方向使最高非零齐次项在该方向不消失，再用一元导数根的凸包性质和 Hurwitz。逐次使用并取复紧极限即可。沿 $x_{i0}=\mathrm i\lambda h_i,\ x'_i=0$ 限制后仍保这些性质。正实轴上的实值来自共同反射垂直于 $e$ 的全部分量。若某一级在管内恒零，此后各级也都为零。

由半平面 Schwarz 引理，$|R_\ell(\lambda)|\le C_K R_\ell(1)$ 于 $K$，包括恒零情形。连乘得到
$$
   \left|\frac{Z_d(\lambda)}{Z_0(\lambda)}\right|
       \le C_K^d\left|\frac{Z_d(1)}{Z_0(1)}\right|.
$$
还需控制 $Z_0(\lambda)$ 与未加 $W$ 的配分之比。对 $W=1$ 使用刚得的比较，每个真坐标都是至多两个上述因子的线性组合，系数绝对值和至多一。故 $p$ 个坐标的任意单项在复场下的期望模至多 $C_K^p$。将 $W$ 逐项展开，得到
$|\langle W\rangle_\lambda|\le(1+NC_K^2)^q$。
另一方面，$\langle W\rangle_1\ge1$，因扩图中各点积单项的均值非负。令全部 $v_\ell=v$，结合 (4)，再将场列按连续性放宽回非负，得到
$$
    \left|\left\langle W\prod_{\ell=1}^d z_{i_\ell}\right\rangle_\lambda\right|
        \le C_{N,n,D,k}\,C_{N,K}^{d+q}\,m^{\min(d,k)} .                \tag{5}
$$
将各个点积写成 $(1+s_u\cdot s_w)-1$，(5) 也适用于把 $W$ 换成任意 $q$ 个点积的积，调大 $C_{N,K}$ 即可。

## 多项式的转动分解

对 $B$ 上的次数 $p$ 坐标单项，先在固定 $e$ 的正交群下平均，这不改变任一复场期望。依次平均垂直坐标轴，每次给定前面已保留的轴，在正交补中对最后一根轴作球面平均。若该轴出现 $2a$ 次，以维数 $d_0$ 的球面偶矩配对，全部配对系数之和
$$
      \frac{(2a-1)!!}{d_0(d_0+2)\cdots(d_0+2a-2)}\le1 .
$$
奇数次则为零。每个投影点积为原点积减去各已保留轴上的分量乘积，每次展开至多 $N$ 项。重复至只剩点积和 $X_i$ 的积，总系数绝对值和至多 $C_N^p$。

对 $b$ 个 $X_i$ 之积，用球谐再生核分解。记 $D_l$ 为 $l$ 阶球谐维数，$u$ 为均匀球面方向，$v$ 均匀于 $e^\perp$ 单位球面，二者独立。则
$$
    \prod_{\nu=1}^b X_{i_\nu}
       =\sum_{l=0}^b D_l\,
            \mathbb E_{u,v}
              \left[(u\cdot(e+\mathrm i v))^l
                         \prod_{\nu=1}^b (u\cdot s_{i_\nu})\right].
$$
这是因为对 $v$ 的平均是以 $e$ 为极、在 $e$ 等于一的 $l$ 阶带状球谐，调和性来自 $(e+\mathrm i v)^2=0$。乘以维数正是正交投影核。对 $u$ 用偶矩公式，两个同号复向量腿相配为零，故每个 $l$ 阶项是 $l$ 个同号 $z$ 和若干点积的积再平均 $v$，系数绝对值和至多 $D_l$。维数和至多 $C_N^b$。

于是若多项式满足 (1)，其稳定子平均后的 $l<k$ 项为零。确实把旋转群积分先按 $R^{\mathsf T}e$ 分解，所得函数正是上述球面投影的输入，而 $R^{\mathsf T}e$ 上的 $l$ 阶球谐是矩阵条目的 $l$ 次多项式。因此对次数至多 $p$、给定展开的系数绝对值和为 $M$ 的这类多项式，(5) 给出
$$
       |\langle F\rangle_\lambda|
           \le C_{N,n,D,k}\, M\, C_{N,K}^p\,m^k .                    \tag{6}
$$
此处 (1) 的点集可直接取成 $B$，不需继续加邻点。

## 局部重抽样

记 $V_\lambda(s)$ 为触及 $A$ 的全部键指数加上 $\lambda\sum_{i\in A}h_iX_i$，$s^{a}$ 表示把 $s$ 在 $A$ 上改成 $a$。记 $d\sigma_A$ 为独立均匀先验。有精确恒等式
$$
    \langle F\rangle_\lambda
       =\int F(a)\left\langle
                e^{V_\lambda(s^a)-V_\lambda(s)}
                        \right\rangle_\lambda d\sigma_A(a).           \tag{7}
$$
消去 $V_\lambda(s)$ 后在 $s_A$ 上的积分为一，余下即原积分。

将指数差写成 $U(s,a)+\lambda T(s,a)$，前者是键差，后者是实场差。考虑
$$
      P_{b,t}(s)=\int F(a)U(s,a)^b T(s,a)^t\,d\sigma_A(a).
$$
这是 $B$ 上次数至多 $2b+t$ 的多项式，满足 (1) 中把 $k$ 换成 $(k-t)_+$ 的条件。事实上计算 $P_{b,t}(Rs)$ 时令 $a=Ra'$，$U$ 保持不变，$T^t$ 只多出至多 $t$ 次旋转矩阵条目。因 $m\ge c_{N,D}h_i$ 对 $i\in A$ 成立，展开系数绝对值之和至多
$\|F\|_\infty C_{N,n,D}^{b+t}m^t$。这里的磁化下界可给定除 $X$ 符号外的投影，条件 Ising 单点均值至少为 $\tanh(h_i|X_i|)$，再用单点条件密度对均匀先验的正下界。

由 (6)，在 $K$ 上有
$$
      |\lambda^t\langle P_{b,t}\rangle_\lambda|
          \le C_{N,n,D,k}\|F\|_\infty
                    C_{N,n,D,K}^{b+t}m^{t+(k-t)_+}.
$$
除以 $b!\,t!$ 求和即从 (7) 得到 (2)。最初展开在每张有限图上均可直接逐项积分，最后的界才要求对图的其余部分一致。
