# 可见层的预测及其对过去半径的导数

**研究推导，待复核。** 用[小场下的四图选择](../oneaxis/shell.md#整柱求和)，$N\ge5$，三维最近邻球面铁磁，$m_*(\beta)=0$。若居中自由立方盒有沿柱轴不平移不变的局部弱极限，则有如下必要条件。以下仍用一张有限柱，且**只隐去一根轴的符号**。在[整表投影](../oneaxis/radial.md#径向和切向)中先用整层预测再投影。本页在每个时刻只用已到达的可见资料作预测。新来的坐标有精确的耗散预算，过去部分只出现隐符号的局部能量。

## 一对实角流

原端相距 $n$，截面面积 $A\asymp n^2$，$D=A/n$，沿子列取相应的四图之一。取三根正交轴 $X,T,Y$，场为
$$
      \sum_i h_i X_i+b\sum_i(L_i+R_i)T_i,\quad
         h_i=w+a(L_i+R_i),\quad a=b=1/\sqrt2,\quad
           w=n^{-2+2\theta}\log^{-2\theta}(2n) .
$$
$\theta$ 如[内块磁化](../oneaxis/shell.md#真实内块)，$L,R$ 各支在一个原端。选取的场使
$\Gamma=\mathbb E[(L\cdot Y)(R\cdot Y)]\ge cD/\log(2n)$。

令 $f$ 在左端及左侧为一，至 $n/4$ 层前线性降到零，以后为零。令 $g$ 从右端作对称安排。按 $f,g$ 在 $T,Y$ 平面作转动，$DT_i=-f_iY_i,\ DY_i=f_iT_i$，边作用在零角的一阶导数记为 $J_f,J_g$。两者只读可见分量且支撑分离。与[角流方差](../oneaxis/radial.md#两个只用可见方向的信号)相同，有
$$
      \mathbb E J_f=\mathbb E J_g=0,\qquad
      \mathbb E J_f^2+\mathbb E J_g^2\le CD,\qquad
             \mathbb E[J_fJ_g]=b^2\Gamma .                        \tag{1}
$$
末式按 $f$ 分部把 $J_f$ 换成 $b L\cdot Y$，再按 $g$ 分部。注意这里只转动一端时配分的对数二阶导数为 $-b^2\Gamma$，故方差上界仍成立。

## 按可见坐标滤过

写 $s_i=(X_i,z_i)$，$z_i$ 为全部其余分量，$X_i=\sigma_i r_i$，$r_i=\sqrt{1-|z_i|^2}$，$\sigma_i=\pm1$。以 $k(i)$ 记所在层数。把[布朗桥](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)只保留可见部分，层坐标记为 $\zeta_t$，整数时为该层 $z$。以 $\mathcal F_t$ 为从柱最左层起至 $t$ 的全部可见坐标和可见桥轨迹生成的滤过。对任一只读真实自旋的有界 $B$，令 $P_t^B=\mathbb E[B\mid\mathcal F_t]$。在 $t=k+s,\ 0<s<1$ 时，只需已到达的真实层和 $\zeta_t$。其对**最后这个变量**的梯度满足
$$
      \nabla_*P_t^B=\frac{\beta}{1-s}
                \operatorname{Cov}(B,\zeta_{k+1}\mid\mathcal F_t).
                                                                    \tag{2}
$$
而且任意 $u<v$ 有
$$
 \boxed{\quad
   \operatorname{Cov}(P_v^B,P_v^C\mid\mathcal F_u)
       =\frac1\beta\mathbb E\left[
          \int_u^v\nabla_* P_t^B\cdot\nabla_* P_t^C\,dt
                                      \ \middle|\ \mathcal F_u\right].
       \quad}                                                       \tag{3}
$$
不用假定可见层组成 Markov 链。固定第 $k$ 层以前连同该层的记录。给定真实自旋，在本步只看新来的可见桥位置 $x$，似然正比于
$$
 \frac{p_s(\zeta_k,x)p_{1-s}(x,\zeta_{k+1})}
                        {p_1(\zeta_k,\zeta_{k+1})},
$$
$p$ 是可见维数上的热核。分母必须保留，因为可见层的模长不固定。对照[连续切口的分部](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)，将右侧测度取为当前条件律除以 $p_1$，左侧取 $\zeta_k$ 上的点质量，再从 $s$ 的内点起用同一算法。得到 (2) 及 (3) 在单步内的平方版本。也可把起点换成 $u$ 时的桥位置，余下的条件桥长度换成到下一整数的时间。各真实坐标有界。在本步终点，给定新层后之前的桥噪声无用，故开步内的条件均值在二次平均下趋于该点的条件均值。此处可用连续函数逼近新层上的条件均值。于本步起点取极限直接用上述似然的连续性和有界收敛即可。由两边极化、鞅增量正交和塔式得 (3)。

## 旧记录的导数

以下 $M_t=P_t^{J_g}$。取 $I$ 为中间三分之一内各整步的中间半步之并，如 $k+1/4\le t\le k+3/4$。由 (1) 至 (3)，
$$
        \mathbb E[J_f M_t]=b^2\Gamma,\qquad
       \mathbb E M_t^2\le CD,\qquad
            \int_I\mathbb E|\nabla_* M_t|^2\,dt\le CD.             \tag{4}
$$
给定 $k$ 及更早的可见层，$M_t$ 对这些层只通过 $r_i$ 有依赖。确实，旧层可见作用已是常数，最后一层到未来的可见边作用被上面的 $p_1$ 消掉，所余 $\exp(\beta|\zeta_{k+1}|^2/2)$ 由未来资料决定，$\exp(\beta|\zeta_k|^2/2)$ 在归一化时消去。定义
$$
         H_i=\sigma_i\Big(h_i+\sum_j J_{ij} X_j\Big),\qquad
          C_i(t)=\operatorname{Cov}(J_g,H_i\mid\mathcal F_t).
$$
于是对于 $k(i)\le k$，固定最后的桥位置不动，旧层方向的导数为
$$
                \partial_{z_i} M_t=-z_i C_i(t)/r_i.                \tag{5}
$$
这将旧层乘以半径的导数完全写成带符号的局部隐能量。包括 $k(i)=k$ 时 $H_i$ 的下一层那项，不能把未来自旋固定。对原端的锁定场也保留实际的 $h_i$。

若 $v$ 是滤过已经读到 $J_g$ 的任一整数时刻，(3) 还给出
$$
       C_i(t)=\frac1\beta\mathbb E\left[
             \int_t^v \nabla_* M_\tau\cdot\nabla_*P_\tau^{H_i}\,
                            d\tau\ \middle|\ \mathcal F_t\right].    \tag{6}
$$
这里只用了 $J_g$ 对 $\mathcal F_v$ 可测。隐能量 $H_i$ 不要求对可见滤过可测，即使终点也如此。

## 合并过去对未来的影响

写 $m_i(z)=\mathbb E[X_i\mid z]$ 为整张可见表下的单符号磁化。记 $\mathbb E_\xi$ 为固定真实自旋后的单个桥噪声平均。则在选中的这张柱上
$$
 \boxed{\quad
   \sum_i\mathbb E\left[
        \frac{m_i(z)|z_i|^2}{h_i r_i^2}
          \left(\frac1{|I|}\int_{I\cap(k(i),\infty)}
                                  \mathbb E_\xi C_i(t)\,dt\right)^2\right]
          \ \ge\ c\,D/\log^2(2n).
       \quad}                                                       \tag{7}
$$
证明时令
$$
                V(z)=\frac1{|I|}\int_I\mathbb E_\xi M_t\,dt .
$$
条件预报只看可见资料，故右端只读 $z$，且由 (1)、(4) 有 $\operatorname{Var}V\ge cD/\log^2(2n)$。用[投掉一根符号 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)，
$$
         \operatorname{Var}V
          \le\mathbb E\sum_i\frac{m_i(z)}{h_i}|\partial_{z_i}V|^2 .
$$
各有限图的投影光滑性可先在内点核对。对已给定的 $r_i$，归一化积分中逐个同时改 $r_i,\sigma_i$ 的符号，故分子分母都是 $r_i$ 的偶整函数，$r_i=0$ 也可按平方作光滑延拓。固定图上局部场有界，单个旧点归一化前的全部半径导数可由在该点求和符号后的双曲函数控制。最新位置的导数由 (2) 及固定图上的有界性控制，桥噪声平均可微分。

对桥位置随真实层变化的部分，每个点只参加相邻两整步，桥均值导数至多一。由 (4)、$h_i\ge w$ 以及逐点 Cauchy，这部分的加权梯度平方和至多
$$
            C D/(w n^2)=o(D/\log^2(2n)).
$$
其余即 (5) 经过积分后给出的 (7)。这里对过去只保留了单侧时间区间，且每一点都可按 (6) 改为可见滤过中两组未来预测梯度的乘积。仍缺 (7) 左端的反向小量估计。
