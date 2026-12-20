# 由荷二场的中等偏差反控相遇量

三维临界零场最近邻铁磁 XY，$\beta=\beta_\chi$，固定所有有限窗后取全空间自由极限。记 $z_x=e^{i\theta_x}$，$G(v)=\langle z_v\bar z_0\rangle$，$K(v)=\langle z_v^2\bar z_0^2\rangle$，$k(r)=K(re_1)$，$Q_r=[-r,r]^3\cap\mathbb Z^3$，$X_r,Y_r$ 分别为 $G,K$ 在 $Q_r$ 的和。设
$$
 M=\sum_{x\in Q_R}f_x z_x,\quad
 0\le f_x\le C_0(R^3X_R)^{-1/2},\quad
 \langle |M|^2\rangle=1,\quad d=1-\tfrac12\langle|M|^4\rangle,
$$
$$
 H_x=\langle M^2\bar z_x^2\rangle,\quad P=\sum_{x\in Q_R}H_x^2,\quad
 \rho_R=\frac{\sum_{v\in Q_{2R}}|v|_\infty K(v)}{2R\,Y_{2R}}\in(0,1].
$$
在[两流差方向实验](encounter.md)中，$P$ 恰是共同访问的不同点数的期望，限于 $Q_R$。常数可依赖模型与 $C_0$。下面证明
$$
 \boxed{\qquad
 \frac{P}{Y_R}\le C\left(\sqrt d+\frac1{\log(e/\rho_R)}\right).
 \qquad}                                                            \tag{1}
$$
因此 $d\to0$ 且荷二二点质量集中于相对小距离时，$P/Y_R\to0$，无需假设普通谱平坦或存在任何指数。用[全尺度相遇二阶矩](treecost.md)单独控制这项，需 $d$ 衰减得足够快。

对方差归一的等权窗，在任意满足 $d_R\to0$ 的半径列上还有
$$
 \boxed{\quad P_R/Y_R\to0\quad\Longleftrightarrow\quad
 \rho_R\to0\quad\Longleftrightarrow\quad R^3 k(R)/Y_R\to0.\quad}       \tag{2}
$$
在这条列上，若后两项不趋零，可进一步取子列，使
$$
 Z_R=(R^3Y_R)^{-1/2}\sum_{x\in Q_R} z_x^2
$$
与 $M_R$ 的任一联合极限 $(Z,M_\infty)$ 中都有
$$
 \mathbb E[Z\mid M_\infty]=c_* M_\infty^2,\qquad c_*>0.               \tag{3}
$$
这里 $M_\infty$ 是单位方差的圆对称复高斯。特别地，这种荷二极限满足 $\mathbb E\exp(t|Z|)=\infty$ 对 $t\ge1/c_*$ 成立。

## 用相遇权探测荷二场

由非负 Fourier 矩及[平移平均](../switch/visit/macro.md)，
$$
 0\le H_x\le C\sqrt{Y_R/R^3}\quad(x\in Q_R).
$$
简述证明。用 $f$ 的上界把窗扩为等权，对三个位置同时平移 $u\in Q_R$，把两个磁窗再放大到 $Q_{2R}$ 后平均 $u$。荷二平均的二范数至多 $C\sqrt{Y_R/R^3}$，扩大磁窗的四范数有界，由复 Wick 上界和 $X_{4R}\le C X_R$ 得到。Cauchy–Schwarz 即给此式。这里用到 $Y_{2R}\le C Y_R$，见[轴向比较](hardycharge.md)。

记 $\tau=P/Y_R\le C$。可设 $\tau>0$。令 $q_x=\cos(2\theta_x)$ 并置
$$
 u_x=H_x/\sqrt P,\qquad A=Y_R^{-1/2}\sum_{Q_R}u_x q_x.
$$
于是 $\|u\|_2=1$，$\|u\|_\infty\le C\tau^{-1/2}R^{-3/2}$，
$\|A\|_4\le C$，末步由[带权荷二矩界 (2)](hardycharge.md)给出。以下用到的临界输入在该文选择局部偶极时的滑动红外和普通二点下界。

## 有限尺度的高斯尾近似

写 $\rho=\rho_R$。可只考虑 $\rho$ 充分小且 $\tau\ge\rho^{1/4}$，否则 (1) 已成立。下证对 $B\ge1$，
$$
 \mathbb P(|A|>2B)\le C e^{-cB^2}+C\rho^{1/2}.                         \tag{4}
$$
因 $Y_{2R}-1\ge 6k(1)>0$，有 $\rho\ge c/R$。令 $m=\lceil\rho^{-1/2}\rceil$，$l=\lfloor R/m\rfloor\ge R/(2m)$，后一式对充分大的 $R$ 成立。用边长 $l$ 的格点盒分割全空间，将分割原点模 $l$ 均匀平移，记各块在 $A$ 中的贡献为 $A_i$。位移 $v$ 的两点落在不同块的概率至多 $3|v|_\infty/l$。由 $\sum_x u_x u_{x+v}\le1$ 和 $\mathbb E q_xq_y=K(x-y)/2$，可固定一组分割，使得
$$
 \sum_{i\ne j}\mathbb E A_i A_j\le C m\rho .
$$
以下只用该分割。由振幅正关联及 $u\ge0$，
$$
 \left|\mathbb E e^{isA}-\prod_i\mathbb E e^{is A_i}\right|
 \le C s^2 m\rho .
$$
事实上逐块拆出特征函数，若 $L,H$ 是两个不交的块和，则 $|s|L\pm\cos(sL), |s|L\pm\sin(sL)$ 对振幅变量 $q$ 递增，另一侧亦然。用正关联展开四种实协方差即可，每一步代价至多 $4s^2\operatorname{Cov}(L,H)$。

置 $\sigma^2=\sum_i\mathbb E A_i^2\le C$。由带权四阶矩界，
$$
 \sum_i\mathbb E|A_i|^3\le C\sum_i\|u\,1_{\text{块 }i}\|_2^3
 \le C \tau^{-1/2}m^{-3/2}\le C\rho^{5/8}.
$$
用同方差独立中心高斯逐个替换上式特征函数乘积中的因子。Taylor 二阶项相同，余项总计至多 $C |s|^3\rho^{5/8}$。因此
$$
 \left|\mathbb E e^{isA}-e^{-s^2\sigma^2/2}\right|
 \le C (s^2+|s|^3)\rho^{1/2}.
$$
取 $0\le\chi\le1$ 光滑，支撑在 $[-2,2]$，在 $[-1,1]$ 上为一。Fourier 反演给 $\mathbb E\chi(A/B)$ 与相应高斯平均之差至多 $C\rho^{1/2}$，因缩放后的 Fourier 二阶和三阶绝对矩对 $B\ge1$ 一致有界。用 $1-\chi$ 得 (4)。

## 实磁场放大

按 $\exp(\sqrt t (M+\bar M))$ 加权后归一化，记作 $\mathbb E_t$。由[固定同号荷的交错 (3)](uniformtilt.md)与共轭对称，
$$
 \mathbb E_t A\ge \frac t2 e^{-t\sqrt{2d}}\sqrt{\tau}.                \tag{5}
$$
这里特意用 $H_x$ 本身选权，因为 $\sum u_x H_x=\sqrt P$。另一方面由复 Wick 上界
$\mathbb E e^{s(M+\bar M)}\le e^{s^2}$，分母至少一。用 Hölder 和 (4)，得到
$$
 \mathbb E_t A\le 2B+C e^{2t}\big(e^{-cB^2}+\rho^{1/2}\big)^{1/4}.
$$
选 $t=c_1\min\{1/\sqrt d,\log(e/\rho)\}$，当 $d=0$ 时第一项取无穷。取 $c_1$ 充分小，并取 $B=C_2\sqrt{1+t}$，$C_2$ 充分大，右边至多 $C\sqrt{1+t}$。若 $t<1$，(1) 由 $\tau\le C$ 即得，否则与 (5) 比较，$\tau\le C/t$，得到 (1)。

## 等权窗的逆向结论

记 $\alpha_R=R^3k(R)/Y_R$。在一范数 $R/2$ 到 $R$ 的环带求和得 $\rho_R\ge c\alpha_R$。若 $\alpha_R\to0$，则任意固定 $0<\epsilon<1$ 下
$$
 \frac{R^3 k(\lfloor\epsilon R\rfloor)}{Y_R}\longrightarrow0 .
$$
事实上 $k$ 的轴向反射对数凸性把左端控制为在 $\lfloor\epsilon R/2\rfloor$ 和 $R$ 的两个读数的几何插值，第一读数至多 $C_\epsilon$，第二读数的权有正下界。故在 $\rho_R$ 中，半径 $\epsilon R$ 之外贡献趋零，之内至多 $\epsilon$。令 $\epsilon$ 趋零，得 (2) 后两项等价。(1) 于是给出充分性。

反过来若 $\alpha_R\ge c_0>0$ 且 $d_R\to0$，置 $V=|Q_R|$、$a=X_R/V$、$b^2=Y_R/V$。证明在等权窗下
$$
 \frac{\sum_{x\in Q_R} H_x}{V b}\ge c(c_0)>0.                       \tag{6}
$$
取以 $\pm\lfloor R/4\rfloor e_1$ 为心、半径 $\lfloor R/40\rfloor$ 的两个小盒 $D_1,D_2$。两盒之间 $c b^2\le K(x-y)\le C b^2$，因为 $|x-y|_1\le R$，并有 $G(x-y)\le C a$。以下用横线表示对两盒均匀平均。

若 (6) 不成立，取子列使左端趋零。应用[两枚双荷的六点交换 (5)–(7)](chargecriterion.md)，得到
$$
 \overline{\langle |M|^2 z_x^2\bar z_y^2\rangle-K(x-y)}\ge c b^2 .
$$
为明确该处输入，交换式是
$$
 K(x-y)\langle |M|^2 z_x\bar z_y\rangle
 \le G(x-y)\langle |M|^2 z_x^2\bar z_y^2\rangle
 +\langle z_x^2\bar z_y\bar M\rangle\langle z_y^2\bar z_x\bar M\rangle .
$$
左边的普通四点扣除 $G(x-y)$ 后等于
$\langle z_x\bar M\rangle\langle z_y\bar M\rangle$ 减非负误差。前项 $\asymp a$，误差在两盒平均至多 $Ca d_R$。末项两个因子各至多 $C\sqrt a\, b$，且各自平均为 $o(\sqrt a\, b)$，这是所引式 (6) 在使用 Cauchy–Schwarz 之前的界。右侧六点的差由 Ginibre 非负。这些步骤只需两盒的点态比较。

但以 $U_j=(b|D_j|)^{-1}\sum_{x\in D_j}q_x$，$F=(\Re M)^2$，旋转对称使上式所估计的六点平均差为 $4 b^2\operatorname{Cov}(F,U_1U_2)$。按[振幅截断 (11)](chargecriterion.md)，将两个 $U_j$ 各截到 $[-T,T]$ 时，协方差绝对值至多 $CT\sum H_x/(Vb)$，因给定振幅的 $F$ 条件均值递增。去掉截断误差至多 $CT^{-1/2}$，由[荷二矩界 (2)](hardycharge.md)及磁窗矩界直接得到。先固定 $T$ 再令 $T\to\infty$ 便产生矛盾。这证明 (6)，平方后由 Cauchy–Schwarz 得 $P_R/Y_R\ge c'$，完成 (2)。

## 非零投影的极限形状

在 (6) 的列上，$Z_R$ 各固定阶矩一致有界，取联合收敛子列。由[同号荷交错 (1)](uniformtilt.md)取零荷可得 $M$ 的各平衡矩趋于 $j!$，其余由整体旋转消失，故普通极限是圆对称复高斯。由 (6) 和高阶矩一致有界，
$$
 2c_*=\lim \langle\bar Z_R M^2\rangle>0.
$$
在同号荷交错中对每个 $2x$ 用上下界再求和，得到
$$
 \mathbb E[\bar Z\,M_\infty^{j+2}\bar M_\infty^j]
  =c_*(j+2)!\qquad(j\ge0).
$$
其他幂次组合由旋转给零。右边恰为把 $\bar Z$ 换为 $c_*\bar M_\infty^2$ 的读数。高斯多项式在二范数下稠密，故有 (3)。最后对 $\exp(t|\cdot|)$ 用条件 Jensen 及 $|M_\infty|^2$ 的单位指数律得到发散断言。

这里没有证明 $d_R$ 有一致正下界。若 $Y$ 在全列慢变化且等权窗趋于高斯，(1) 会迫使融合平方和相对消失，却允许荷二接触项主导方差。还需要控制这个分支的绝对相遇量或从格点排除该分支。
