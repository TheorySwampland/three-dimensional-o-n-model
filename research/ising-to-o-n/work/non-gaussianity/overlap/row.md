# 由累计跳差提高初始角二点的可检验行指数

**研究推导，待复核。** 沿用[初始角图行范数](../schur/angular.md#结论)的 $N=3,4$、三维最近邻零场、偶周期磁化率端点及该温度的周期极限态。假定 W，在同一 $3/2<\rho<2$ 的宽二荷纪录子列上假定磁谱至少有两种质量。用[倒向选择](control.md)把该文的行指数上限 $7/4$ 提高到 $(7+\sqrt{13})/6$。代价是较高的固定次矩，以及任意小的幂损失。较小行指数下仍可直接用原来的七阶矩判据。

## 结论

取 $L=\lceil R^3\rceil$。给定初始平面平方振幅 $a$，以 $G^a$ 表条件 XY 二点，含真实半径。定义
$$
 \begin{gathered}
   Z=1+\max_{i\in Q_L}\left(\sum_{j\in Q_L}G^a(i,j)^u\right)^{1/u},
   \qquad \frac53\le u<u_*=\frac{7+\sqrt{13}}6,\\
   \nu=2-\frac2u,\qquad
   \theta=\frac{4-2u}{u-1},\qquad
   \delta=\frac{2+\theta-3\nu}{6+\theta}>0 .
 \end{gathered}
$$
对任意 $0<\epsilon<\delta$，有充分大的固定整数 $n=n(u,\epsilon)$ 使
$$
      \boxed{\qquad
       \liminf_R\liminf_{\rm vol}
              R^{-\delta+\epsilon}\|Z\|_{L^n(\rho_{\mathbf1})}>0 .
           \qquad}                                                 \tag{1}
$$
也可换成固定一行，对平移后所用的 $Q_{2L}$ 行范数先取充分高的固定次矩，幂损失任意小。确实最大值的 $n$ 次幂至多为各点 $n$ 次幂之和，所付 $O(R^{9/n})$ 可计入 $\epsilon$。

特别是若普通盒和的上指数 $x<3-3/u_*=(\sqrt{13}-1)/2$，可选上述 $u$ 使原图**确定**磁二点有一致有界的 $\ell^u$ 行，而同一行的条件角图高次矩却必须按正幂增长。确定磁核的上界由 $G(i,j)\lesssim_\eta (1+|i-j|)^{x-3+\eta}$ 即得。(1) 还不是矛盾。

## 两个角图矩阵

沿[初图判据](control.md#初始角图判据)取 $S,E$ 和固定的 $M,A$，$m=O_M(R^3)$，取 $d=\lfloor R/\log R\rfloor$、$t=A/d$。先只对无色根闭迹留在 $Q_{\lfloor L/2\rfloor}$ 内的跳作鞅估计，补偿也作相同限制。在[初图投影 (1)](project.md#一条桥)及[单次大跳 (5)](root.md#单次大跳)的上界中只累加这个小盒内的导数，再**去掉**根闭迹的留盒限制。因而 (3) 型的两项只需把 $M_i^a$ 在该盒以外置零。具体说，跳前给定 $q$，在所限制事件上 $\Delta V$ 的每项绝对值至多为所选各位置的绝对变差，故积分非负上界时可去掉事件。换根和时间衰减所用的新根闭迹仍未受限制。

沿用[逐项平滑矩阵](../schur/angular.md#先限制求导位置) $W=C(I+B)(I+G^a)(I+B)$，$B$ 为 $Q_L$ 的邻接阵，$G^a$ 取该盒内的子矩阵。故 $W$ 对称非负，行 $\ell^u$ 范数至多 $C Z$。对保留的 $i$ 及 $j,k$ 在 $E$ 的坐标上，
$$
           M_i^a(j,k)\le C W_{ij}W_{ik}.
$$
记 $D=W E^*E W$，将 $E$ 也作为 $Q_L$ 上的限制。按[换根两种上界](root.md#时间积分的高矩)，
$$
 \begin{aligned}
   \tfrac12 K^a(i,k)&\lesssim W_{ik}^2,\\
   \sum_{x\in S}R^a_{xik}&\lesssim W_{ik} D_{ik}.
 \end{aligned}
$$
第一式是同号二腿比较，第二式用 $G^a(i,k)U_x^a(i,k)$ 及同一比较。以下幂和较小值都先按矩阵元取。因而
$$
 \begin{aligned}
     E\bar H_{t,E}E^*&\le C E W C_t W E^* ,\\
           C_t(i,k)&=D_{ik}\min\{W_{ik}^2,t W_{ik}D_{ik}\}
                    \le t^\theta W_{ik}^{2-\theta} D_{ik}^{1+\theta}.
 \end{aligned}                                                     \tag{2}
$$
这里 $0<\theta\le1$。由 $\ell^1\to\ell^u$ 及 $\ell^{u'}\to\ell^\infty$ 插值，$W$ 在 $1/r-1/v=1-1/u,\ 1\le r\le u'$ 时的 $\ell^r\to\ell^v$ 范数至多 $C Z$。从而
$$
   \|W E^*\|_{\rm op}\lesssim Z m^{\nu/2},\qquad
   \sup_i\|D_{i\cdot}\|_{u/(2-u)}\lesssim Z^2.
$$
用 $(2-\theta)/u+(1+\theta)(2-u)/u=1$，得 $C_t$ 行和至多 $C t^\theta Z^{4+\theta}$。由对称性及 (2)，
$$
         \|E\bar H_{t,E}E^*\|_{\rm op}
                   \lesssim m^\nu t^\theta Z^{6+\theta}.            \tag{3}
$$

## 大跳只读一次角桥

取一条初始条件 XY 根闭迹，实际时间 $T_k^\sigma$ 在 $Q_{\lfloor L/2\rfloor}$ 以外置零，写成对角阵 $T$。只对 $D^a(\sigma)=\sum_i T_i^\sigma M_i^a$ 作此限制。逐项上界和对称性给出
$$
 \begin{aligned}
   \|E D^a(\sigma) E^*\|_{\rm op}
      &\le C\|E W T W E^*\|_{\rm op}
       =C\|\sqrt T D\sqrt T\|_{\rm op}\\
      &\le C\max_{i\in Q_L}\sum_{k\in Q_{\lfloor L/2\rfloor}}
                                      D_{ik} T_k^\sigma .
 \end{aligned}                                                     \tag{4}
$$
末步在 $T>0$ 的坐标上与 $D T$ 相似，后者用行和。

在同一张角图上给定非负权 $v$，支在 $Q_{\lfloor L/2\rfloor}$，则
$$
    \int (T^\sigma(v))^b d\mu_{xx}^a
          \le b!\left[\sup_{y\in Q_L}\sum_k G^a(y,k)v_k\right]^b
                 \qquad(b\ge1,\ b\text{ 为整数}).
$$
切开 $b$ 枚按时间排序的标记，逐条读入，各余图的普通桥质量由圆周 Ginibre 上控为 $G^a$。最后一条回到 $x$ 的质量至多一。中间各条的终点都在权的支撑上，步列仍可走出 $Q_L$。对 $v_k=D_{ik}$，右边的行和上界至多
$$
  \max_{y,i}\sum_{j\in E} (W^2)_{yj} W_{ji}
        \lesssim Z^3 m^{2-3/u}.
$$
这里 $j\in E$ 指 $E$ 保留的坐标，$W^2$ 为通常的矩阵积，行 $u/(2-u)$ 次范数仍至多 $C Z^2$。因此由 (4)、实对称矩阵偶次迹至多维数乘算子范数偶次幂，以及[单次大跳](root.md#单次大跳)中时间乘子至多 $t$，
$$
       Q_l(a,E,t)\lesssim_l
             t\,|S|\,m\,L^3\big[Z^3 m^{2-3/u}\big]^{2l}.
                                                                    \tag{5}
$$
此处允许多项式个格点的并集费用，因为只用一个足够大的固定 $l$。

## 撤掉大盒限制

若 (1) 失败，可沿一列充分大周期图使 $\|Z\|_n\le R^{\delta-\epsilon}$，$n$ 在最后选择。令 $\mathcal E$ 表一次根闭迹走出 $Q_{\lfloor L/2\rfloor}$。对 $x\in S$，
$$
       \mathbb E\mu^{q(s)}_{xx}(\mathcal E)
           \lesssim b_{\lfloor L/4\rfloor}\lesssim R^{-3}
                 \qquad (0\le s\le t).
$$
这是[远圈上界](../schur/angular.md#离开大盒的一跳)及轴向红外估计。要控制相应补偿鞅，给定跳前 $q$ 及该条无色圈的步列与时间，把它染在平面 $A$。按[共同染色](../traceaxis/color.md#一份公共的底层测度)，跳后核 $V_{q-T^\sigma}$ 是角图 $G^{a-T^\sigma}$ 的后验平均，$a$ 为本次跳前抽取的初始振幅。故限制到 $E$ 后的算子范数至多为 $C m^{1-1/u} Z(a)$ 的后验均值，由圆周 Ginibre 与 $G^a$ 的盒内行和即可。对跳前核 $V_q$ 使用 $\rho_q$ 平均的同一上界。在全根闭迹测度下，$Z(a)$ 的 $n$ 次矩积分平均至多是 $\mathbb E_{\rho_{\mathbf1}} Z^n$，因每一角根的质量至多一，再用[双组删圈](project.md#多次删圈)。$V_q$ 一项亦然。Hölder 后，出盒跳及相应补偿在时段 $[0,t]$ 上的总变差期望至多
$$
        C t |S| m^{1-1/u} \|Z\|_n R^{-3(1-1/n)} = o(t^{-1})
$$
于 $n$ 充分大。事实上 $3-3/u+\delta<2$ 在所用区间有一致余量。故这部分鞅以趋一的概率在上确界范数下为 $o(t^{-1})$。

对留盒部分只需验证[倒向判据 (3)](control.md#初始角图判据)中的两项。取 $n\ge(6+\theta)l$。由 (3)、(5)，乘上 $(t\log R)^{2l}$ 后，略去固定对数幂，第一项至多
$$
       C_l R^{3+l[-2+3\nu-\theta+(6+\theta)(\delta-\epsilon)]}
           = C_l R^{3-l(6+\theta)\epsilon}.
$$
第二项至多
$$
       C_l R^{14+2l[-1+3(2-3/u)+3(\delta-\epsilon)]}.
$$
这里 $3\delta<9/u-5$ 在 $[5/3,u_*]$ 上成立，代入 $\theta,\nu$ 化简即可。因此先选充分大的 $l$，再取 $n$，两项均趋零。在[鞅尾界 (2)](control.md#一个有界跳估计)将 $y$ 改成 $1/(32t)$，$\theta$ 取 $192t\log R$，为出盒部分留一半余量。因此同一倒向比较仍排除多质量，得 (1)。这只检验初始振幅上的高矩，未给出其所需的上界。
