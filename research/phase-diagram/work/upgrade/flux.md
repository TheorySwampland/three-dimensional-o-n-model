# 固定边界通量的近极小整数流

研究推导，待复核。$Q_R=[-R,R]^3\cap\mathbb Z^3$，边沿正坐标定向，$E_R$ 只计两端均在 $Q_R$ 的最近邻边。取[指数能量](elliptic.md)，$J$ 在正紧区间，整块内为常数。对于实流 $f$ 记
$$
       I_R(f)=\sum_{E_R}\Phi_J(f_e),\qquad
            n_R(f)=\sum_{E_R}(1+|f_e|).
$$
散度按入减出，和正向梯度互为伴随。给定 $R\ge16$，$1\le r\le R/8$，$f$ 在内点 $Q_{R-1}$ 散度为零。令
$$
     \mathcal E=I_R(f)-\min\{I_R(g):
                          \operatorname{div}g=\operatorname{div}f\}.
$$
极小化遍历实流，在边界点也要保持散度。

## 结论

只要 $M\ge C_0\log(2+n_R(f))$，有
$$
 \boxed{\qquad
    n_r(f)\le C M^C\left[(r/R)^3+1/R\right] n_R(f)
                         +C\mathcal E .
       \qquad}                                                       \tag{1}
$$
因而即使 $r=1$，大次数也迫使外球总量至少线性增加，允许损失对数幂。$R\le r^{3/2}$ 时，首项直接是体积比，只损对数幂。这里利用连续极小解的估计，避免将连续链式法则直接用于格上梯度。$1/R$ 来自对接边界的误差。

## 格上极小解

记格上实极小流为 $a$，由严格凸性和增长性唯一存在。对偶给出格点势 $u$ 满足
$$
       a_{x,j}=J\sinh(u(x+e_j)-u(x)).
$$
确实能量梯度正交于零散度流，即属于格点梯度空间。又 $\Phi_J(s)\asymp |s|\log(2+|s|)$ 在 $|s|\ge1$ 成立，所以 $n_R(a)\le C M n_R(f)$，且只要 $C_0$ 足够大，$\|\nabla u\|_\infty\le M/10$。聚合对偶差给
$$
     \sum_{E_R}\{\Phi_J(f_e)+\Phi_J^*(\nabla_eu)-f_e\nabla_eu\}
                          =\mathcal E .
$$
下文反复使用，对 $|v|\le M$ 且任意 $s$，
$$
  |s|\le C(1+\Phi_J^*(v))+
                       \Phi_J(s)+\Phi_J^*(v)-sv .                    \tag{2}
$$
由对偶在 $v+\operatorname{sgn}s$ 处求值及 $\cosh(v\pm1)\le e\cosh v$ 即得。因此只须估计 $n_r(a)$，因为 $\Phi_J^*(\nabla_eu)\le |a_e|$。

## 同时插值两张表

取 $R/2\le t\le 3R/4$ 的整数，使距 $Q_t$ 边界至多三的边上 $1+|a_e|$ 之和至多为 $C n_R(a)/R$，按壳层平均即可。设 $\Omega=(-t-1/2,t+1/2)^3$。用格点 $u$ 作通常三线性插值 $U$。把 $\Omega$ 分成以 $x\in Q_t$ 为心的单位小立方体，在其中每个坐标 $j$ 定义 $A_j$ 为分别在该小立方体的负、正两面取 $a_{x-e_j,j}, a_{x,j}$，沿第 $j$ 方向线性，垂直方向常数。法向分量在小立方体间连续，且每个立方体中散度为零，故整区弱散度为零。

以 $\Psi$ 表[截断的对偶密度](elliptic.md#截断问题)，以 $\Psi^\star$ 表它的凸共轭。$A_j$ 所在的数值段内，$\Psi^\star(A)=\sum_j\Phi_J(A_j)$，因逆梯度未到截断端。由凸性和插值，
$$
 \begin{aligned}
  \int_\Omega(\Psi^\star(A)+\Psi(\nabla U))
     &\le\sum_{E_t}\big(\Phi_J(a_e)+\Phi_J^*(\nabla_eu)\big)
                                     + C M n_R(a)/R,\\
  \int_\Omega A\cdot\nabla U
     &=\sum_{E_t}a_e\nabla_e u + O(M n_R(a)/R).
 \end{aligned}                                                       \tag{3}
$$
第一式中 $U$ 的每个偏导是四条平行边差分的凸组合，整格上每条边的积分权正好为一，切到的边都落在所选薄层内。第二式按散度为零，左边是外表面法向通量乘 $U$ 的积分。每个外单位面上可将 $U$ 换成对应内格点的值，只付 $C M$ 乘通量绝对值。再用格上散度为零，便是右边。

## 回到小立方体

在 $\Omega$ 上以 $U$ 为边值，求 $\Psi$ 的连续极小解 $V$。因散度为零，(3) 给
$$
       0\le\int_\Omega
          \left(\Psi^\star(A)+\Psi(\nabla V)-A\cdot\nabla V\right)
                                      \le C M n_R(a)/R .            \tag{4}
$$
又 $\int_\Omega (1+\Psi(\nabla V))\le C n_R(a)$，可直接从插值和 $\Phi_J^*(\nabla_eu)\le |a_e|$ 得到。$C_0$ 充分大使均值至多 $e^M$。由[连续内部估计 (1)](elliptic.md#截断问题)，
$$
       \operatorname*{ess\,sup}_{\Omega/2}(1+\Psi(\nabla V))
                               \le C M^C n_R(a)/R^3 .
$$
在 (2) 改用截断的 $\Psi$ 与 $\Psi^\star$ 仍成立，因为 $g(s\pm1)\le C g(s)$，无需在 $\nabla V$ 处去截断。按分量相加，在以 $Q_r$ 各点为心的单位立方体上积分，利用 (4)，得 $\int (1+|A|)\le C M^C[(r/R)^3+1/R]n_R(a)$。这些小立方体都在 $\Omega/2$。一条仿射函数在单位线段的绝对值积分控制两端值的模之和，故左端也支付 $n_r(a)$。结合格上极小解一节即得 (1)。

## 整数格流与有界个标记

若 $f$ 本为整数，只用整数竞争者计算 $\mathcal E$，则 (1) 右端再加 $C M R^3$ 即可。事实上 $a$ 可以保持散度并逐边向上下整入。非整数边上若有一处度一，则该点散度不能是整数，故只要有非整数边就有无向圈，沿圈调整至至少一条新边整数即可。由导数界，只付 $C M R^3$。

若内点散度的绝对值和至多为 $B$，按单位量沿格路送到边界后即可改成无内点散度。每条改量不超过 $B$，总改量至多 $C B R$。将任何竞争者也按相反方向改回，保持所有散度。对原表、相应实极小表和整入后的表，所有流值仍在关于原 $n_R(f)+B$ 的多项式范围内。故若 $B\le C_* R^2$（常数允许读 $C_*$），估计中使用 $M\ge C_0\log(2+n_R(f)+B)$，由此造成的额外费用至多是 $C M R^3$。这一步同样适用于由一枚内部读数带来的额外单位边流。
