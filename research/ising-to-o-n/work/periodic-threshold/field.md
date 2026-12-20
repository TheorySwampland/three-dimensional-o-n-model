# 从一个零场盒子的涨落得到正场压强

取[短弦计数](chord.md)的三维模型与 $G,g,X_R$。外场在指数中加 $h\sum_x X_x$，$X_x$ 为第一坐标。以 $p_\beta(h)$ 记每点压强，置
$$
 P_\beta(h)=p_\beta(h)-p_\beta(0),\qquad M_\beta(h)=\partial_h p_\beta(h)\quad(h>0).
$$
正场导数的存在用[平移不变态唯一性](../continuity/face.md)与压强的变分原理。以下为研究推导。

## 盒子比较

对所有 $h>0$ 与整数 $R\ge1$，
$$
 \boxed{\qquad
   h M_\beta(h)\ge P_\beta(h)\ge
       \frac{c}{R^3}\log(1+c h^2 R^3 X_R).
 \qquad}                                                          \tag{1}
$$
这里不需假设二点不可和。也不需要体磁化随逆温度不减。

取边长 $4R$ 的格盒 $B$，$S_B=\sum_{i\in B}X_i$，先在大偶环面上测量。给出各点 $r_i=|X_i|$ 后，符号为耦合 $\beta r_i r_j$ 的零场 Ising，记相应条件期望为 $\rho_r$。对若干不交盒，按符号单项式展开各 $e^{hS_B}$，系数非负。条件 Ising 的 Griffiths 不等式逐盒给
$$
 \rho_r\left(\prod_B e^{hS_B}\right)
  \ge\prod_B\rho_r(e^{hS_B})
  \ge\prod_B(1+\tfrac12 h^2 F_B),\qquad F_B=\rho_r(S_B^2).
$$
只需在 $r$ 下对这个乘积的对数用 Jensen，无需振幅的格条件。

令 $V_B=\langle S_B^2\rangle$。有 $\mathbb E F_B=V_B$，并由条件 Jensen 及[零场压强估计](../continuity/endpoint.md#方差单位和场)得
$$
 \mathbb E F_B^2\le\langle S_B^4\rangle\le3 V_B^2 .
$$
确实在这个有限图上 $\log\langle e^{tS_B}\rangle\le t^2V_B/2$，二次项相同，故四次项满足所需上界。于是 $\Pr(F_B\ge V_B/2)\ge1/12$。沿边长为 $4R$ 的倍数的环面平铺，每点压强增量至少为
$$
   \frac1{12|B|}\log(1+h^2V_B/4).
$$
固定 $R$ 取局部极限。因 $G\ge0$ 且盒中每个 $Q_R$ 内的位移都有至少 $(3R)^3$ 个有序点对，极限 $V_B\ge (3R)^3 X_R/N$。得到 (1) 右式，左式是凸性。

## 不可和时的积分下界

若 $\sum_x G(x)=\infty$，则每个 $\epsilon>0$ 有
$$
 \boxed{\begin{gathered}
 \lim_{h\downarrow0}\frac{P_\beta(h)}{h^{3/2}}
 =\lim_{h\downarrow0}\frac{M_\beta(h)}{\sqrt h}=\infty,\\[2mm]
 \int_0^1\left(\frac{h^{3/2}}{P_\beta(h)}\right)^{4/3+\epsilon}
                     \frac{dh}{h}\le C_\epsilon .
 \end{gathered}}                                                    \tag{2}
$$
积分上界对不可和的逆温度在正紧区间内一致。故将被积式中的比换成 $\sqrt h/M_\beta(h)$ 同样成立。

取二进 $R$，置 $t_R=(R^3 X_R)^{-1/2}$。有 $1<c_1\le t_R/t_{2R}\le C_1$。事实上 $X_{2R}\le X_R+C R^3 g(R)\le C' X_R$，用[轴向平均](chord.md#一轴向读数和标签链)。在 $t_{2R}\le h\le t_R$，(1) 给
$$
 \frac{P_\beta(h)}{h^{3/2}}\ge c(X_R/R)^{3/4}.
$$
用[尺度求和 (2)](chord.md#结论)即得两条结论，剩下的 $t_1\le h\le1$ 用 (1) 在 $R=1$ 处即可。

反过来，若 $\chi=\sum_xG(x)<\infty$，偶周期磁化率由[周期收缩判据](../continuity/cut.md#切面)趋于 $\chi$。零场次高斯上界给 $P_\beta(h)\le h^2\chi/(2N)$，所以 (2) 的两个压强断言均不成立。另由正场 Ward 行和及纵横比较，$M_\beta(h)/h$ 在 $h>0$ 不增，故 $M_\beta(h)\le2 P_\beta(h)/h$。

## 代价的等价检验与缺口

记
$$
 I_\beta(u)=\sup_{h\ge0}\{hu-P_\beta(h)\}\qquad (0\le u<1).
$$
由[零模代价](../lee/momentum.md#宏观零模事件的精确代价)，$I_\beta(u)=0$ 当且仅当 $u\le m_*(\beta)$。又有
$$
 \sum_xG(x)=\infty\quad\Longleftrightarrow\quad
                         I_\beta(u)=o(u^3)\quad(u\downarrow0).       \tag{3}
$$
确实，给定 $D>0$，(2) 在一个小区间 $0<h\le h_0$ 给 $P_\beta(h)\ge D h^{3/2}$。对充分小的 $u$，$h>h_0$ 时由 $P_\beta(h)/h$ 不减可知目标函数非正，故 $0\le I_\beta(u)\le 4u^3/(27D^2)$。可和时由上一节的二次上界则有 $I_\beta(u)\ge Nu^2/(2\chi)$。

因此若 $\beta_*<\beta_{\rm ord}$，可在 $\beta_*$ 读到一个处处严格正的 $I_{\beta_*}(u)$（$0<u<1$），在零附近却比三次幂更小。若一段区间均无磁化且二点不可和，(2)–(3) 在该段逐点成立。由于尚未取得逆温变化对 $I_\beta$ 的足够强的下降估计，这里没有排除上述情形。一般 $N$ 下还不能预设 $\beta_*$ 与 $\beta_{\rm ord}$ 之间每个温度的二点均不可和。
