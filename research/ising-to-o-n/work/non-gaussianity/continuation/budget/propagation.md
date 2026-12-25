# 从任意确定性格点窗传播条件角方差的控制

**研究推导，待复核。** 固定有限整数 $N\ge3$，取[周期端点、偶周期态及场单位](../decay/README.md#模型和量词)。先在充分大的有限偶周期图上计算。$a_i=|z_i|^2$ 为第一平面的平方振幅，$z_i=s_i^1+\mathrm i s_i^2$。在给定 $a$ 的零场 XY 图中取 $X_i=\sqrt2\,s_i^1$，对非负窗 $u$ 定义
$$
 V_a(u)=\langle X_u^2\rangle_a,\qquad
 D_a(u)=V_a(u)^2-\tfrac13\langle X_u^4\rangle_a,\qquad
 \mathcal D(u)=\mathbb E_a D_a(u).
$$
对确定性 $u$，用 $G(u,u)=\mathbb E V_a(u)$ 和 $D(u)=G(u,u)^2-\langle X_u^4\rangle/3$ 记物理量。则
$$
              \mathcal D(u)=D(u)+\operatorname{Var}_a V_a(u).       \tag{1}
$$
这里不除以任何一份方差。给定振幅的图无需平移对称，物理图及振幅表的律都具有此对称性。

## 任意多次平移

固定 $C>0$，以 $Q_{CR}$ 表半径 $CR$ 的格盒，$X_R=\sum_{i\in Q_R}G(0,i)$ 在无限态计算，$A_R=(X_R/R^3)^{1/2}$。给非负窗 $u$ 写
$$
        M(u)=A_R\sum_i u_i,\qquad
        F=\frac{\mathbf1_{Q_{CR}}}{R^3 A_R}.
$$
$G(F,F)\asymp_C 1$，$M(F)\asymp_C1$。取任意支在此盒内的非负确定性 $u$，可以随 $R$ 改变，无格点上界、规则性或最小支撑数要求。则
$$
 \boxed{\qquad
    M(u)^2\mathcal D(F)\ \lesssim_C\ \mathcal D(u)^{1/2}.
        \qquad}                                                     \tag{2}
$$
同一式对物理 $D$ 也成立。左侧的 $F$ 可换为任一受它固定倍数支配的非负窗。只要求周期充分大，能容纳下述盒子并有固定倍率的二点比较。若两边均用 $\limsup_{\rm vol}$，结论保持。

证明时取 $u$ 在 $Q_{\lceil 2CR\rceil}$ 中所有格点平移 $u_j$ 的均值 $h$。则 $c_C M(u) F\le h$，且 $h$ 在半径 $3CR+2$ 的盒中被 $C' M(u)/(R^3 A_R)$ 支配。由[盒和比较](../../../continuity/endpoint.md#方差单位和场)，$G(h,h)\lesssim M(u)^2$。固定 $a$，条件 XY 图的非负实际长度可吸收进耦合与窗权。在该图用[同窗亏损的单调性](../../summable/average.md#两对变量的正性)和[多窗和的上界 (6)](../decay/one.md#窗的加法和两尺度比较)，有
$$
 M(u)^4 D_a(F)\lesssim D_a(h)
       \le 51 V_a(h)\left(\operatorname{avg}_j D_a(u_j)^{1/4}\right)^2 .
$$
由条件 Jensen 和物理四阶界，
$\mathbb E V_a(h)^2\le\langle X_h^4\rangle\le3G(h,h)^2$。对两个因子先作 Cauchy，再对第四次幂作 Jensen，使用 $\mathbb E_a D_a(u_j)=\mathcal D(u)$，约去 $M(u)^2$ 即可，零窗另行处理。物理图直接用同一多窗和界。

## 快增长时的同一批半径

假定有无穷二进半径满足
$$
        b_l\le C_0 b_R(R/l)^\rho\quad(1\le l\le R),
         \qquad 1<\rho<3/2,\qquad b_l^2=\nu(z_0^2\bar z_{le_1}^2).
$$
沿[真实相遇的四盒选择](../meeting/critical.md#在同一侧放好两端)的同一无穷子列，对每个固定 $C$，充分大半径和周期体积有
$$
 \boxed{\qquad D(u)+\operatorname{Var}_a V_a(u)
                         \ \ge\ c_C M(u)^4
          \qquad(\operatorname{supp}u\subset Q_{CR},\ u\ge0).\qquad} \tag{3}
$$
所有窗共用常数。特别若物理场四点沿该列为 Wick，则每个被固定倍 $F$ 支配、$M(u)\ge c>0$ 的确定性子窗，其条件角方差都有一致正的涨落。这包括事前指定的任意正比例格点子集。这里的结论不依赖一般 $N$ 的振幅正关联。

具体地，取上述四盒选择的非负端窗 $w$，按 $G(w,w)=1$ 归一，$I$ 为其分离盒。由一访下界及[实际时间切口 (5)](../../traceaxis/active.md#普通链的绝对时间)，
$$
       \sum_{i\in RI}\langle z_i^2\bar z_w^2\rangle\gtrsim R^3 b_R .
$$
令 $T=\sum_{i\in RI}(a_i-2/N)$，$K_{ij}=\langle z_i^2\bar z_j^2\rangle$。由[正交旋转 (5)](../common/overlap.md#单点看见了什么)，此处第一块维数二、余块维数 $N-2$，实磁腿有 $\sqrt2$，有
$$
 \operatorname{Cov}(V_a(w),T)
      =\frac{N-2}{2N}\sum_{i\in RI}\langle z_i^2\bar z_w^2\rangle,
 \qquad
 \mathbb E T^2=\frac{N-2}{2N}\sum_{i,j\in RI}K_{ij}
                    \lesssim R^6 b_R^2 .
$$
旋转等式只用单点半径固定及正交对称，该页在低分量才使用的格条件在此无关。末式按轴向支配及 $2\rho<3$ 求和，对角由 $b_R\gtrsim R^{-\rho}$ 吸收。于是 $\operatorname{Var}_a V_a(w)\gtrsim1$。用足够大的固定盒覆盖 $w$ 和 $Q_{CR}$，$w$ 受相应 $F$ 的常数倍支配。将 (2) 用于此盒，结合 (1) 即得 (3)。当 $u$ 受固定倍 $F$ 支配时，物理亏损由该大盒的亏损一致上控，故有上述 Wick 分支的结论。

这也给[有限图传播](transfer.md)在格点模型上的一种简化。任何半径列，只要有 $M(u)\gtrsim1$ 的确定性窗使 $D(u)$ 和 $\operatorname{Var} V_a(u)$ 都趋零，则所有固定体窗都有相同的两项收敛。这里无需先找振幅决定的割。反过来，对不受体窗支配的稀疏 $u$，(3) 本身没有把两项分开。

## 一张角图上选择子窗

在给定 $a$ 的图上令 $S_a$ 为上述[两对变量的形式](../../summable/average.md#两对变量的正性)，实色仍带 $\sqrt2$。以表内固定的 $F$ 定义一份随机非负权
$$
       \lambda_i(a)=\frac{S_a(F,F;F,\delta_i)}
                               {\sqrt{D_a(F)V_a(F)}} ,
$$
分母为零时置零。$S_a(F,F;\cdot,\cdot)$ 逐项非负且半正定，所以对每张表同时有
$$
  \lambda(F)=\sqrt{D_a(F)/V_a(F)},\qquad
  \lambda(u)\le
       \sqrt{\frac{S_a(F,F;u,u)}{V_a(F)}}
                 \le \sqrt{51}\,D_a(u)^{1/4},\qquad u\ge0 .          \tag{4}
$$
第一步是半正定 Cauchy，第二步为[单窗比较 (1)](../decay/one.md#两种荷源独立变化)在条件角图上交换两组窗。定义所有 $0/0$ 时统一取零。

在 (3) 的半径上，存在常数 $c>0$，使 $\lambda(F)\ge c$ 且 $V_a(F)\le c^{-1}$ 的表有至少 $c$ 的概率。确实 $\mathbb E D_a(F)\gtrsim1$，$D_a(F)\le V_a(F)^2$，而 $\mathbb E V_a(F)^4\lesssim1$ 由条件 Jensen 和物理八阶界。截去 $V_a(F)$ 过大的部分即可。于是任何按表选择的非负窗族 $u_j(a)$ 和非负系数 $t_j(a)$，只要 $\sum_j t_j u_j\ge F$，就在同一批表上满足
$$
           \sum_j t_j D_a(u_j)^{1/4}\ge c/\sqrt{51}.
$$
更局部地，对任意按表选的 $B$，若 $D_a(F\mathbf1_B)\le\epsilon$，那么 $B$ 至多承载 $\sqrt{51}\epsilon^{1/4}$ 的 $F_i\lambda_i$ 质量。该质量可以集中在随表变化的位置，不能在 (2) 中用依赖振幅的 $u$ 代替确定性 $u$。
