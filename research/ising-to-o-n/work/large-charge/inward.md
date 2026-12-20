# 只需沿一列向内尺度的次幂增长即可排除高斯子列

三维最近邻铁磁 XY，$\beta=\beta_\chi$，取零场全空间自由态。记 $z_x=e^{i\theta_x}$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R}K,\quad
 \psi(t)=\sqrt{\log(2t)\log(2+\log(2t))}\quad(t\ge1).
$$
本页证明以下只涉及荷二二点函数的判据。存在仅依赖固定模型的有限常数 $A>0$，使得若有一列 $R\to\infty$ 和一致常数 $C_1$ 满足
$$
 \boxed{\qquad Y_r\le C_1\exp[-A\psi(R/r)]Y_R\qquad(1\le r\le R),\qquad} \tag{1}
$$
则临界自旋场存在非高斯标度子列，且对应 Wightman 重构的四点不满足 Wick 分解。沿这列半径的任一收敛子列都有此结论。

与[荷二增长判据](chargecriterion.md)比较，这里内外尺度的比值只需付对数的平方根乘一个双对数的平方根。任何固定 $\epsilon>0$ 的幂比较 $Y_r\le C_\epsilon(r/R)^\epsilon Y_R$ 都蕴含 (1)。反过来，即使对所有半径 $Y_R=R^{o(1)}$，数列层面仍可能有满足 (1) 的无穷子列，见文末。条件必须对所选 $R$ 的**全部内尺度**同时成立，单独的 $Y_R\ge\exp[A\psi(R)]$ 不够。

## 适应实际距离的相遇矩

记
$$
 V_R=\max_{1\le r\le R} e^{A\psi(R/r)}Y_r.
$$
用[显式相遇矩](countbound.md)的设定，$M=\sum f_i z_i$，$f\ge0$ 支撑于 $Q_R$，$\langle|M|^2\rangle=1$，$\|f\|_\infty\le C_0/(R^3\sqrt{X_R/|Q_R|})$。取
$$
 P=\sum_{x\in Q_R}\langle M^2\bar z_x^2\rangle^2,\qquad
 d=1-\tfrac12\langle |M|^4\rangle.
$$
两份流物理源为 $a-b,c-e$，四外端均按 $f$ 求和。在差方向均匀配对，两条开迹在 $x$ 分别访问 $L_1(x),L_2(x)$ 次。令 $N=\sum_{Q_R} L_1(x)L_2(x)$，计重复。则对每个 $R$ 有
$$
 \boxed{\quad
 \limsup_{\Lambda\uparrow\mathbb Z^3}\mathbb E_\Lambda N^2
 \le C V_R\sqrt{P Y_R},\qquad
 d\ge c\frac{Y_R}{V_R}(P/Y_R)^{3/2}.
 \quad}                                                              \tag{2}
$$
这里 $A,C,c$ 可依赖 $C_0$。在 (1) 中只使用常值窗，$C_0$ 为模型常数。流的期望在有限自由盒中用有限盒重新定标的窗，先固定半径后令盒穷竭。$P>0$ 且 $P\le C Y_R$ 分别由原点贡献及[单次访问的平移平均](../switch/visit/macro.md)得到。

## 逐层选择标记数

用边长为不小于 $2R+1$ 的最小二次幂 $S_1$ 的格点立方体覆盖 $Q_R$。将根记为第一层，令
$$
 a_j=j\log(j+2),\qquad m_j=2j+1,\qquad
 L_j=\min\{S_j,2^{\lceil 2a_j\rceil}\},\qquad S_{j+1}=S_j/L_j.
$$
每层划分为 $L_j^3$ 个等边子盒，至 $S_J=1$ 停止。令 $r_j=\min(S_j,R)$。除了最后一次可能截断外，$\log L_j\asymp a_j$，故
$$
 \log(2R/r_j)\le C j^2\log(j+2),\qquad
 \psi(R/r_j)\ge c a_j .                                             \tag{3}
$$
第二式对末层也成立，因当 $j$ 大时只用前 $j-2$ 次完整划分，$\sum_{i\le j-2}a_i\ge c j^2\log(j+2)$，而 $S_1\le 6R$。有界的 $j$ 由 $\psi(1)>0$ 吸收。

在第 $j<J$ 层，简记 $m=m_j,\ h=m^2+4,\ l=S_{j+1}$。在各盒 $D$ 中只计属于 $Q_R$ 的点，令 $T_m(D)$ 计互距至少 $l$、到四端距离至少 $l'=\max(1,\lfloor l/3\rfloor)$ 的有序 $m$ 个共同访问点，以及各处两路各一次访问的选择，要求第一条路依次经过它们，第二条同序或逆序。$l'\le r_j$。有
$$
 2h^m\sum_{D}\mathbb E_\Lambda T_m(D)
 \le (Cm)^{Cm} L_j^{3m}(R/r_j)^9 Y_{r_j}^m
 \le e^{C_2 j a_j}Y_{r_j}^m.                                       \tag{4}
$$
具体地，盒数至多 $C(R/r_j)^3$，每盒元组数至多 $S_j^{3m}$。由[多次切路界 (4)](countbound.md)，每个指定元组的期望至多
$$
 (Cm)^{Cm}
 \left(\frac{Y_{l'}}{|Q_{l'}|}\right)^m
 \left(\frac{X_{l'}/|Q_{l'}|}{X_R/|Q_R|}\right)^2 .
$$
$X_{l'}\le X_R$，$l'\ge S_j/(5 L_j)$，故外端比值平方至多 $C L_j^6(R/r_j)^6$。这里多出的 $L_j^6$ 可以并入 $(C m)^{C m}$，因为 $\log L_j\le C j\log(j+2)$。这证明第一步，第二步用 (3)。这是证明中需要控制大标记数的地方，若只知道每个固定 $m$ 的常数有限，第二步没有依据。临界性通过[独立半径的双荷估计](isolation.md)中的滑动红外不等式进入。

令 $F_j=\sum_D\mathbb E_\Lambda N_D^2$，$N_D$ 只在 $D$ 内求和，取 $Z=C_*Y_R$ 使 $Z\ge P$。用[分格不等式 (5)](countbound.md)及该文单点式 (3)，对任意 $W_j\ge1$ 有
$$
 F_j\le (54h^2)^2 F_{j+1}
        + C W_j P
        + e^{C_2 j a_j} Y_{r_j}^m W_j^{2-m},
 \qquad F_J\le C P .
$$
从根到第 $j$ 层积累的递推系数至多 $e^{C_3 a_j}$，因为其对数至多 $C\sum_{i<j}\log(i+2)$。取
$$
 W_j=e^{B a_j}Y_{r_j}\sqrt{Z/P}.
$$
固定足够大的 $B$，由 $m-2=2j-1\ge j$，末项连同递推系数至多
$$
 e^{-j a_j}Y_{r_j}^2(P/Z)^{1/2}.
$$
求和至多 $C Y_R\sqrt{P Y_R}$。再固定 $A$ 足够大使 $A\psi(R/r_j)\ge(B+C_3+2)a_j$。于是中项乘累计系数后至多 $C e^{-2a_j} V_R\sqrt{P Y_R}$，末层贡献 $C e^{C_3 a_J} P$ 也满足这个界，因为 $Y_{r_J}\ge1$。相加即得 (2) 第一式。对同号连接事件 $E$，$\Pr_\Lambda(E)=d_\Lambda$ 且 $\mathbb E_\Lambda[1_E N]\ge P_\Lambda/2$。用 Cauchy–Schwarz 后取盒极限即得第二式。

## 得到正常数亏损

现在用常值窗，取满足 (1) 的 $R$。此时 $V_R\le C_1Y_R$。取固定小 $\delta>0$ 使 $C_1\exp[-A\psi(1/\delta)]\le1/2$。由 $Y_{\lfloor\delta R\rfloor}\le Y_R/2$ 和荷二位置比较，在 $\pm\lfloor\delta R/4\rfloor e_1$ 处取半径 $\lfloor\delta R/40\rfloor$ 的盒 $D_1,D_2$，其跨盒 $K(x-y)\asymp b^2=Y_R/|Q_R|$。下界因为 $k(\lfloor\delta R\rfloor)\ge b^2/2$ 且跨盒一范数距离至多 $\lfloor\delta R\rfloor$，上界由内球求和。各盒点数至少为 $c_\delta|Q_R|$。

置 $U_i=(b|D_i|)^{-1}\sum_{x\in D_i}\cos(2\theta_x)$，$F=(\Re M)^2$。重用[荷二增长判据 (5)–(7)、(10)](chargecriterion.md)的六点交换与振幅 FKG 部分。它们只要求上述两盒比较和一般分离估计，给出
$$
 1\le C_\delta\big(d+\sqrt{P/Y_R}+\operatorname{Cov}(F,U_1 U_2)\big),
 \quad
 |\operatorname{Cov}(F,[U_1]_T[U_2]_T)|\le C_\delta T\sqrt{P/Y_R}.
$$
这里 $[u]_T$ 表示截到 $[-T,T]$。原判据用幂增长求和的步骤改由[逐点反射 (12)](pointmirror.md)给出 $\|U_1 U_2\|_2\le C_\delta$。各 $\|U_i\|_2\le C_\delta$，由复 Wick 界 $\|F\|_4\le C$。因此 Hölder 给截断误差至多 $C_\delta T^{-1/2}$。固定足够大的 $T$，即有
$$
 d+\sqrt{P/Y_R}\ge c_\delta .
$$
由 (2)，$d\ge c C_1^{-1}(P/Y_R)^{3/2}$，故 $d\ge c'>0$。所有常数均与所选半径无关。

最后依[荷二增长判据末节](chargecriterion.md)，取在单位立方体上至少为一的非负光滑紧支撑窗，按 $\sqrt{R^3 X_R}$ 定标。由复 Wick 四点亏损的逐项非负性，实部的负四阶累积量有一致正下界。用[场构造](../os/field.md)及[四阶重构判据](../os/gaussian.md)取共同收敛子列并传递矩，即得所述结论。

## 判据的强弱

仅为比较两个数列条件，取 $n_j=4^j$，令 $f(t)=\psi(2^t)-\psi(1)$，$t\ge0$。从 $b(1)=0$ 开始在每段 $n_{j-1}\le n\le n_j$ 定义
$$
 b(n)=b(n_{j-1})+D\,\big[f(n_j-n_{j-1})-f(n_j-n)\big].
$$
令 $Z_R=\exp b(\log_2 R)$，$Z_1=1$。则 $Z_R$ 不减，且 $b(n)=O_D(\sqrt{n\log(2+n)})$，因为各完整段的增量按几何级数求和受最后一段控制。对 $R=2^{n_j}$，若 $r$ 在最后一段内，则 $\log(Z_R/Z_r)=D f(\log_2(R/r))$。更早的 $r$ 至少贡献最后一整段，而 $n_j-n_{j-1}=3n_j/4$。因此取足够大的固定 $D$ 即可使该数列满足 (1)，却没有正增长指数。这里只比较数列条件，没有声称该数列是格点关联。

反过来，仅从比对数快的增长不能应用 (1)。即使 $Y_R$ 有时很大，最近一段尺度内若几乎平坦，$V_R/Y_R$ 仍可能无界。尚待排除的是对实际临界 XY 模型，每个充分大的 $R$ 都能找到某个内尺度破坏所需的一致比较。这里也没有得到固定端扭转刚度的上界。
