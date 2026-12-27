# 弱原函数在极小速度处也有带符号的一步界

**研究推导，待复核。** 使用[有限阶延拓](extension.md)和[有限阶配对中的法向收缩](../relative/finite.md#法向收缩)。在后者的证明中，给定到聚点集的距离上盖是为了把所有步放在同一侧。这里将此项假设去掉，在全部步上同时保留一项误差。

## 结论

任取整数 $m\ge3$，先取 $H\ge(r+3)m+2$。可在原开片内选更小的非空相对开片，找到一份固定的局部 Lipschitz 函数 $U$，在这片的聚点柱 $Z$ 上取零。在更小的实际邻域，对每个充分晚的步写 $U_i=U(x_i)$，$\rho_i=\operatorname{dist}(x_i,Z)$，仍用 $w_i,s_i,u_i$ 表速度包络、时间尾及柱位移。则
$$
 \boxed{\begin{aligned}
         |U_i|&\le C\rho_i(w_i+\rho_i^m),\\
         |U_{i+1}-U_i|&\le C(w_i+\rho_i^m)w_i,\\
         U_{i+1}-U_i&\ge c w_i^2-C w_i(\rho_i^m+s_i).
 \end{aligned}}                                                     \tag{1}
$$
$Z$ 在稍大的相对闭片中取像。片内实际报告随时间的选择在整段上相同。不要求 $w_i$ 对 $\rho_i$ 有幂下界。

## 保留距离的余项

在 $z=x(Q)$，$F$ 的有限展开是 $F_Q$。由[正式中心配对](../taylor/metric.md#全部有限弧上的同一配对)可对每个 $z$ 选多项式矩阵 $B_z$，$B_z(0)$ 对称正定，满足
$$
   |\operatorname{skew}(B_z(\xi)DF(z+\xi))|
                   \le C_z (|F(z+\xi)|+|\xi|^m).
$$
此处 $DF(z)=0$，故常数项的正性不受一步位移二次项改变。取[底片、参数选择及收缩 (7)–(10)](../relative/finite.md#选择底片)，只用其中关于 $Z$ 的结论。矩阵常数项用全方向正性取开条件，可以同时取得一致的严格下界。该构造依次用秩不再增加的一档、参数域的常数片及保持零层和图的联合双 Lipschitz 平凡化，后者见 [Valette 定理 5.5、注 5.6 及命题 5.8](https://arxiv.org/pdf/2110.05759#page=24)。这些步骤不使用访问速度。

具体地，$x=\chi(u,y)=(u,\psi(u)+y)$，$Z$ 在 $y=0$ 上，其底坐标集为 $Z_0$。记 $R_s(x)=\chi(u,r_{\widetilde a(u),s}(y))$，$0\le s\le1$。于是
$$
     |y|+\operatorname{dist}(u,Z_0)\asymp \rho(x)=\operatorname{dist}(x,Z),
     \qquad |\partial_s R_s(x)|\le C\rho(x),\qquad
             \operatorname{Lip}(R_s)\le C .
$$

用其 $C^1$ 一形式 $\alpha=(B(\widetilde a(u),y) F(x))\cdot dx$ 及[积分沿带的估计 (11)](../relative/finite.md#访问中的积分)。在缩到一点附近的共同邻域，上式矩阵的对称部至少 $c_0 I$。由法向多项式的上盖，
$$
     |\alpha(R_s(x))|+|\mathrm d\alpha(R_s(x))|
               \le C\big(|F(x)|+\rho(x)^m\big),\qquad
        |\alpha(\chi(u,0))|\le C\operatorname{dist}(u,Z_0)^m.      \tag{2}
$$
同一上盖也控制收缩路上 $F$ 的模。若底片已是全维，用该文 (7) 直接得 $|F(x)|\le C\rho(x)^m$，取 $U=0$ 并用[实际检测 (1)](extension.md#同一小片)，(1) 随即成立。

否则定义
$$
             U(x)=\int_0^1\alpha(R_s(x))[\partial_s R_s(x)]\,ds .
$$
(2) 给第一行，用到 $|F(x_i)|\le C(w_i+\rho_i^m)$。比较从 $x$ 到 $x'=x+v$ 的原函数，以同一 $s$ 的直线段连接两条曲线。由 (2) 及法向多项式对参数和点的一致 Lipschitz 界，整条带上的 $|\mathrm d\alpha|$ 至多 $C(|F(x)|+\rho(x)^m+|v|)$。底部直线段到光滑底片的距离为 $O(|v|^2)$，其上一形式至多 $C(\rho(x)^m+|v|^2)$。

故由[运动线段的积分式](../isolation/weighted.md#同时收缩)，$U$ 局部 Lipschitz，且
$$
 \begin{aligned}
 \left|U(x')-U(x)-\int_{[x,x']}\alpha\right|
 \le C |v|\Big\{
   (\rho(x)+|v|)(|F(x)|+\rho(x)^m+|v|)
                      +\rho(x)^m+|v|^2\Big\}.
 \end{aligned}                                                     \tag{3}
$$
取 $x=x_i$ 和 $v=u_i$。因 $D\alpha|_Z=0$，直线积分与 $\alpha(x_i)[u_i]$ 之差为 $o(w_i^2)$。由 (3) 及 $F(x_i)=u_i+O(\rho_i^m+w_i^m)$，
$$
            U_{i+1}-U_i
                  \ge c_0 |u_i|^2 - o(w_i^2)- C w_i \rho_i^m ,
$$
上界为 $C w_i(w_i+\rho_i^m)$。$w_i\ge 2s_i$ 时用检测下界，另一种情形用 $w_i^2\le 2s_i w_i$，得到 (1)。这次没有在相隔若干小速度步的两个区间上分别抛弃其端点值。
