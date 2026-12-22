# 任意幂次的磁端和法向流历史预算

**研究推导，待复核。** 三维最近邻零场单位球面模型，任意固定 $N\ge2$，取[周期磁化率端点](../../continuity/endpoint.md)的平移不变态。此处不用 W，不要求牛顿平台或二荷纪录。写
$$
      g(r)=E[z_0\bar z_{re_1}],\qquad
      C_J(r)=-E[j_0(0)j_0(re_0)],\qquad z=s^1+i s^2 ,
$$
$j_0$ 为[真实弧度角流](pulse.md)。固定整数 $R\ge2$。对 $\rho,\delta\ge1$ 置
$$
 \begin{aligned}
    M_R(\rho)&=\max_{1\le n\le R}(n/R)^\rho g(n)/g(R),\\
    H_R(\delta)&=\max_{1\le n\le R}(n/R)^\delta\, n^4 C_J(n).
 \end{aligned}
$$
则有只依赖模型的常数 $C$ 使
$$
   \boxed{\qquad
          M_R(\rho)^2\, H_R(\delta)\ \ge\ \exp[-C(\rho+\delta)] .
          \qquad}                                                   \tag{1}
$$
这里 $\delta$ 可以任意大；[离零核的连续旋转](history.md#连续两点的旋转)所需的 $\delta<2$ 限制不进入本页。证明把角作用只测在**一个**实时间测试上，测试的光滑次数预算随幂次增大。保持右端为指数而非阶乘大小，要在每个能量带另外选取反射深度。

## 能量带

取固定实切向角窗 $\xi$，在零点附近为一，$e_1$ 附近为零。取第零层的两个点，写
$$
            F_0=2s^1_0 s^2_{Re_1}/g(R),\qquad E D_\xi F_0=-1 .
$$
用反射空间向量 $B=b_R(\xi)$、$F=[F_0]$，本页以 $\mathcal H=-R\log T$ 表能量，避免与 $H_R(\delta)$ 混淆。在有限能量上工作。对 $0<u\le1$，
$$
 \begin{aligned}
      \|e^{-u\mathcal H/2} F\|^2
            &\le C^{1+\rho} M_R(\rho)^2 u^{-2\rho},\\
      \|e^{-u\mathcal H/2} B\|^2
            &\le C^{1+\delta} H_R(\delta) u^{-\delta}.
 \end{aligned}                                                       \tag{2}
$$
第一式取 $n=\lfloor uR\rfloor$，$n\ge1$ 时由[两色四腿比较](../../ward/peak.md#反射与磁腿)给，四点最小距离至少 $n$。$n=0$ 时用 $M_R(\rho)\ge R^{-\rho}g(1)/g(R)$ 和格点上确界。

第二式说明[二次时间差分](history.md#有限负能量矩)中的常数。记 $V=H_R(\delta)$，$V R^\delta\ge C_J(1)>0$，严格正性也由[原法向下界](../../ward/peak.md#任意分量的角流下界)和单调性给出。由面对角和坐标面两次反射，
$U(n)\le\sqrt{C_J(\lfloor n/4\rfloor)U(\lfloor n/4\rfloor)}$
于充分大的 $n$。归纳得
$$
       U(n)\le C^{1+\delta} V R^\delta n^{-4-\delta}
                                           \qquad(1\le n\le R).
$$
确实令 $J_n=n^{4+\delta} U(n)/(V R^\delta)$，则 $J_n\le 8^{4+\delta}\sqrt{J_{\lfloor n/4\rfloor}}$，有限个初始数也至多为 $\exp(O(1+\delta))$。对所有方向再反射一次，仍是同类常数。以此计算[缝流的二差 (4)](history.md#有限负能量矩)，两次求和及 $n\asymp R$ 的界均只付 $C^{1+\delta}$。得到
$\langle B,T^{n-1} B\rangle\le C^{1+\delta} V(R/n)^\delta$，
对 $n=\min(R,1+\lfloor uR\rfloor)$ 即为 (2)。

取 $p=\rho+\delta/2$，$\sigma$ 为 $B,F$ 的交叉谱测度，$P_L=\mathbf1_{\{0\le\mathcal H\le L\}}$。用
$u=\min(1,p/(1+L))$，有
$$
       |\sigma|([0,L])
          \le\|P_LB\|\|P_LF\|
          \le C^{1+p} M_R(\rho)\sqrt{H_R(\delta)}
                              (1+L/p)^p .                           \tag{3}
$$
第一个不等式对能量集合的任意分拆逐项使用 Cauchy，再对各项的范数作 Cauchy。第二步只多付 $e^{u L}\le e^p$。

## 有限阶的半步校正

这里给出[实时间传递](pulse.md#右半平面的边界)在不使用一致负矩时的版本。因 $g(R)\gtrsim R^{-2}$，$F_0,B$ 的原始范数只按 $R$ 的固定幂增长。该页 (3)–(5) 的构造及边界分布误差只用此条件、固定几何和有界局部函数的解析图，不用历史幂次。令 $a>0$ 为该页允许的半宽。取实偶光滑非负 $\psi$ 支在 $(-a,a)$，积分一。对正整数 $m$，取 $\psi_m$ 为 $m$ 份 $m\psi(m t)$ 的卷积。则
$$
       \|\psi_m^{(k)}\|_1\le C_k m^k,\qquad
       |\widehat\psi_m(E)|\le\min(1,(C m/|E|)^m).
$$
支撑仍在原区间。对于某个固定整数 $l$ 及任意固定 $C_0<\infty$，一致于 $m\le C_0\log(2R)$ 有
$$
     \Re\int \widehat\psi_m(E)
          \left[\sum_{j=0}^l\frac{(E/(2R))^j}{j!}\right]d\sigma(E)
                            =-\tfrac12+o(1).                        \tag{4}
$$
具体地，在[边界论证](pulse.md#右半平面的边界)中保留 $l$ 阶平移的全部项。$l$ 只须超过该处固定圆盘上的多项式幂次。右侧奇多项式的反平移误差仍为 $o(1)$；试验函数固定有限阶导数的 $L^1$ 范数至多是对数的固定幂，故在 $x=R^{-1/2}$ 回到边界的 Taylor 余项中再增加固定两阶即可。左侧 $e^{-zE}$ 上的反平移恰给方括号。这样不需要单独略去交叉谱的高阶项。

## 选取次数

先取 $p\le\log(2R)$，令 $m=\lceil 3p+2l+10\rceil$。按 $[0,m]$ 及 $[2^k m,2^{k+1}m]$ 分割 (4)。首段由 (3) 控制；后段除去
$C^{1+p} M_R(\rho)\sqrt{H_R(\delta)}$ 后至多为
$$
                  2^{k(p+l)}\min(1,(C'2^{-k})^m),
$$
常数可以扩大固定倍，因 $m/p$ 有统一上界。其和仍至多 $C^{1+p}$。与 (4) 比较，得到 (1)。若 $p>\log(2R)$，$M_R\ge1$，由[原全尺度下界 (1)](../../ward/peak.md#任意分量的角流下界)取 $n=R$ 即够；有限个小 $R$ 调大常数。这一使用只需一个粗的负幂下界。
