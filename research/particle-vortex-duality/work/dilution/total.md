# 整表定标的远距运输与绝对误差

**研究定理，推导待复核。** 接[任意整数荷表](../localcost/limit.md#结论)的 GG 内层实验，用[局部 Coulomb 移位](screen.md#移走源的短距部分)处理实际端距。这里对每份宏观极限荷测度也不要求有有限的 Newton 能。允许端点重合、异号、强聚集，不限每一团内的总变差与净荷之比。

## 实验和结论

固定原 GG 参数，$t_N\to t$，物理磁通按整表的单位，$C=e^2/(4\pi^2)$，$\beta_0=1/(2C)$，$\lambda=\eta(3/2)/\sqrt{4\pi}$ 是[大磁密度余项](../localcost/mesh.md#结论)的系数。记 $A=A(t,\cdot)$，$h=h_*(t)$。每次先固定 $T\ge2$。按内层结论每个 $L,N$ 先取任意无偏正方偶周期热力学聚点，再送 $L,N\to\infty$，相对速度任意。设整数表 $q=\sum n_i\delta_{p_i}$，物理位置 $x(p_i)$，满足
$$
      \sum n_i=0,\qquad \sum|n_i|\le C_1 L^2,\qquad
          L^{-2}\sum n_i\delta_{x(p_i)/(LT)}
                                   \rightharpoonup\rho_T.
$$
位置除以 $LT$ 后在共同紧集，$C_1$ 共同。最后送 $T\to\infty$，$\rho_T\rightharpoonup\rho$。

写 $s=TL^3$，
$$
   Y(F)=\frac{J_N(F(\cdot/(LT)))}{TL^3},\qquad
    \Xi^\#(dv)=e^{R_N(q)}z_N(q)\Pr_q(Y\in dv),\qquad
    R_N(q)=\frac{(q,G_{\mathbb Z^3}q)}{2C\epsilon}
                        +\mathcal D(q).
$$
$\epsilon$ 是物理格距，$\mathcal D$ 是该页的无质量复标量行列式。这份乘子保留整表所有交叉项，**并非独立逐点定标**。以 $P_T(F)=\lim_{\rm in}s^{-1}\log\Xi^\#[e^{sY(F)}]$ 表示实 Schwartz 窗的内层对数矩。取[闭路读数](window.md#实窗半径的闭路读法) $r(F)$ 和[有向费用](screen.md#边界偏置) $D_F$，则
$$
 \boxed{\quad
    \lim_{T\to\infty}P_T(F)=
       \begin{cases}
         -D_F(\rho),&r(F)\le h,\\
         +\infty,&r(F)>h .
       \end{cases}
 \quad}                                                            \tag{1}
$$
$h=0$ 的有限情形为梯度。特别在任意 $h\ge0$，$-P_T(0)\to hW_1(\rho^+,\rho^-)$。

若 $h>0$，未归一 $\Xi^\#$ 在强、弱缓增分布拓扑，按上述两次极限有速度 $s$ 的好大偏差，费用
$$
     J_\rho(v)=h\|v\|_{\rm TV}\quad
             (\operatorname{div}v=\rho,\ v\text{ 为有限向量测度}),    \tag{2}
$$
其余取无穷。在 $r(F)<h$ 按窗改权并概率归一，好率为 $J_\rho-v(F)-D_F(\rho)$，这一步不再有整表乘子。若 $h=\mu$ 且 XY 满足[稀释多端流](sparse.md#条件和结论)的条件，这些读数和[两相检验](compare.md#共同费用)相同。GG 侧不需要预设每个端是点或面。

## 缩放费用和光滑部分

对任意 $T$ 令 $u_T=g*\rho_T$，$g(x)=x/(4\pi|x|^3)$，取固定非负光滑径向单位核 $\xi$ 支在单位球内，$\xi_d(x)=d^{-3}\xi(x/d)$。写
$$
     \bar u_T=\xi_{1/T}*u_T,\quad a_T=u_T-\bar u_T,\quad
         \bar\rho_T=\xi_{1/T}*\rho_T,\quad
     J_T(z)=T^2\big[A(z/T^2)-\beta_0|z/T^2|^2\big].
$$
按[整表费用](../localcost/measure.md#费用)以 $v(x)=T^2V(Tx)$ 换元，内层速度 $s$ 的费用为
$$
 \mathcal F_T(v)=\frac{\beta_0}{T^2}\|v-u_T\|_2^2
             +\int\left[J_T(v)-\frac{\lambda}{T}|u_T|^{3/2}\right],
                                                                    \tag{3}
$$
条件是 $v-u_T$ 平方可积且无散，差只在括号内积分。实窗内层对数矩等于 $\sup_v(v(F)-\mathcal F_T(v))$。

置 $A_T(z)=T^2 A(z/T^2)$ 及
$$
           B_T^{\rm sm}=\frac{\beta_0}{T^2}\|\bar u_T\|_2^2
                     +\frac\lambda T\int|\bar u_T|^{3/2}.
$$
有 $0\le B_T^{\rm sm}\le C_2\log(2+T)/T$。令 $v=a_T+w$，其中 $\operatorname{div}w=\bar\rho_T$，$w\in L^2$。则 $\mathcal F_T(v)$ 与 $\int A_T(w)$ 同时有限，且
$$
 \boxed{\quad
   \left|\mathcal F_T(a_T+w)+B_T^{\rm sm}-\int A_T(w)\right|
          \le C_3\left[\frac1T+
                    \frac1{\sqrt T}\sqrt{\int(A_T(w)-h|w|)}\right].
 \quad}                                                            \tag{4}
$$
常数只用共同紧集、总变差上界、固定的核和模型。

**证明。** [短场的一阶界](screen.md#移走源的短距部分)仍给 $\|a_T\|_1\le C_4/T$、$\|\bar u_T\|_\infty\le C_4 T^2$、$\|\bar u_T\|_2^2\le C_4 T$，不要求 $u_T\in L^2$。$u_T,\bar u_T,a_T$ 均满足[弱三半次界 (3)](../localcost/measure.md#coulomb-场和紧支化)，且在远处满足 $O(|x|^{-3})$，因此 $\int|\bar u_T|^{3/2}\le C\log(2+T)$。又
$$
  \int \big||u_T|^{3/2}-|a_T|^{3/2}-|\bar u_T|^{3/2}\big|
       \le C\int\sqrt{|a_T|}\,|\bar u_T|
       \le C\|a_T\|_1^{1/2}\|\bar u_T\|_2\le C .
$$
首个不等式按两个模的大小分开用均值估计。按[余项及斜率 (5)](../localcost/measure.md#定义域和凸性)，
$$
       \int\left|J_T(a_T)-\frac\lambda T |a_T|^{3/2}\right|
                                     \le C/T .
$$
确实 $|a_T|\le T^2$ 时被积函数以 $C|a_T|$ 控制。其余按 $2^j T^2\le |a_T|<2^{j+1}T^2$ 求和，每段用 $C T^2 2^{4j/3}(1+j)^m$ 乘体积 $C 2^{-3j/2}T^{-3}$，级数收敛。

$J_T(a_T+w)-J_T(a_T)-J_T(w)$ 的绝对积分直接由[局部移位的混合差](screen.md#移走源的短距部分)给出 (4) 右端的控制。那里仅使用 $\|a_T\|_1$，不使用它平方可积。$w\in L^2$ 已保证混合差可积。最后 $w-\bar u_T$ 无散，$\bar u_T$ 是平方可积梯度，故 $\|v-u_T\|_2^2=\|w\|_2^2-\|\bar u_T\|_2^2$。逐项代入即证 (4)。

## 保留闭路阈值

$h>0$ 时，由 (4) 和 $\|a_T\|_1=O(T^{-1})$，费用序列 $\mathcal F_T$ 与约束为 $\operatorname{div}w=\bar\rho_T$ 的 $\int A_T(w)$ 有相同的等紧 $\Gamma$ 极限，严格内区实偏置亦同。后一个极限是[局部扣除定理 (1)](screen.md#结论)的特例，因为 $\|\bar\rho_T\|_{\dot H^{-1}}^2=O(T)$，扣除量趋零。由固定 $T$ 的好大偏差和[开闭集传递](window.md#测度的读法)得 (2)。

$r(F)\le h$ 时 (4) 的误差由 $\int(A_T(w)-h|w|)$ 吸收，附加 $O(1/T)$，故
$$
          P_T(F)\le B_T^{\rm sm}-D_F(\rho_T)+C_F/T .               \tag{5}
$$
这里用 $\bar\rho_T$ 和 $\rho_T$ 的有向费用相差至多 $C_F/T$，按[有向势 (5)](screen.md#边界偏置)的共同 Lipschitz 界。反向用未倾斜费用的上逼近，外区用盈利闭路，得 (1)。若 $h=0$，有限情形只需零偏置，因为 $r(F)=0$ 时 $F$ 为梯度。取任意紧支、有限总变差、散度为 $\rho$ 的场，按[指定测度的恢复](screen.md#恢复指定测度)构造 $w$，有 $\int A_T(w)\to0$。该上逼近的构造仅用原点斜率，可以是零。用 (4) 和任意附加闭路即证此情形。

## 严格内区的双向误差

给 $r(F)<h$，记 $\omega(z)=A(z e_1)/z-h$，$z>0$，这是趋零于原点的非降函数。对任意 $T^{-1}\le d\le1$ 有
$$
    \boxed{\quad
     |P_T(F)-B_T^{\rm sm}+D_F(\rho_T)|
               \le C_F\big[d+\omega(C_F/(T d)^2)\big].
    \quad}                                                         \tag{6}
$$
常数不依赖端表。此式在 (5) 之外还需要一份可控的极小流。

先加紧支梯度使 $\|F\|_\infty<h$，则每条路径的有向费用与长度两面可比。存在有限向量测度 $v_*$，$\operatorname{div}v_*=\rho_T$，满足
$$
       h\|v_*\|_{\rm TV}-v_*(F)=D_F(\rho_T),\qquad
           \|v_*\|_{\rm TV}\le C_F,\qquad |v_*|(B_r(y))\le C_F r .
$$
为证，按[有向运输](screen.md#边界偏置)量化源，用有限最优耦合，在每条边取误差 $\epsilon$ 的近最短路径。若路径遇到 $B_r(y)$，从首次进入其闭球至最后离开，用一条直线代替。原路径这段的代价不会超过直线的代价加 $\epsilon$，故长度至多 $C_F(r+\epsilon)$。同理路径总长有共同上界，支撑也在共同紧集。加权相加并取量化精度和 $\epsilon$ 同时趋零，弱星极限即有要求的变差上界并达到最小。

置
$$
           z=\xi_d*v_*,\qquad
           b=\bar u_T-\xi_d*u_T,\qquad w=z+b .
$$
则 $\operatorname{div}w=\bar\rho_T$，$\|z\|_\infty\le C_F d^{-2}$，$\|z\|_1\le\|v_*\|_{\rm TV}$，$\|b\|_1\le C d$，$\|b\|_2^2\le C T$。因此
$$
   \int A_T(z)\le h\|v_*\|_{\rm TV}+C_F\omega(C_F/(Td)^2),\qquad
    \int A_T(z+b)\le\int A_T(z)+C_F d .
$$
第二式中 Maxwell 增量上界为 $C_F T^{-2}(d^{-1}+T)$。$J_T$ 的增量由斜率界至多为 $C_F(d+T^{-1}+\sqrt{d/T})$。还有 $\int(A_T(w)-h|w|)\le C_F$。若在 (4) 中对该试场重新估计混合差，误差可改为 $C_F/T$。事实上 $|w|\le M T^2$ 时仍用 $C_M|a_T|$。固定 $M$ 充分大后，余下处 $|w|\le 2|b|$，用
$$
                 T^{-1}\|a_T\|_1^{1/2}\|b\|_2\le C/T
$$
即可。$a_T+w$ 在 $F$ 上距离 $v_*$ 的读数至多 $C_F d$。把试场代入 (3)、合 (5) 即得 (6)。加梯度时两边涉及的 $\rho_T$ 项完全抵消。
