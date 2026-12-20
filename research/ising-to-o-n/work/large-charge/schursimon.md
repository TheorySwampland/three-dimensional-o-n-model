# 同边净流与孤立边系数的 Simon–Lieb 比较

**研究稿，待复核。** 把[同边抵消](schurweak.md#保留全部同边抵消去掉配分比)按单条边的净流求和。关键是[两端条件均值的极点分解](schurpole.md)给出一个带单荷插入的 Fourier 系数方向比较。得到任意有限铁磁 XY 图的逐项改进，弱耦合区每条割边的系数可取该孤立边的二点。还可明确扣除一个有绕路时的正项。

## 结论

取有限自由零场铁磁 XY 图，$z_i=e^{\mathrm i\theta_i}$，独立 Haar 概率先验，边权 $\exp(J_e\operatorname{Re}z_i\bar z_a)$，$0<J_e<\infty$，零耦合略去。令 $G_{xy}=\mathbb E z_x\bar z_y$，$D$ 为任意保留集，$S=V\setminus D$，$B=G^D$ 在 $D$ 外延零。每条割边 $e=ia$ 从 $i\in D$ 指向 $a\in S$，令
$$
 t_e=J_e/2,\qquad \alpha_e=I_1(J_e)/I_0(J_e),\qquad
 b_e=\max\{\alpha_e,t_e/2\},\qquad d_e=b_e-t_e/2.
$$
$I_n$ 为第一类修正 Bessel 函数，$\alpha_e$ 恰为孤立边二点。写 $G^{\setminus e}$ 为仅去掉该边的全图二点，$Z_e$ 为恢复此边的配分比。对 $x\in D$ 及任意 $y\in V$，
$$
 \boxed{\quad
 G_{xy}\le B_{xy}+
 \sum_{e=ia} B_{xi}
 \left[b_e G_{ay}
   -d_e\left(G_{ay}-\frac{I_0(J_e)}{Z_e}G^{\setminus e}_{ay}\right)\right].
 \quad}                                                               \tag{1}
$$
括号中的差非负。事实上 $Z_e\ge I_0(J_e)$，且 $G_{ay}\ge G^{\setminus e}_{ay}$。还有
$$
 G_{ay}-\frac{I_0(J_e)}{Z_e}G^{\setminus e}_{ay}
 \ge \frac{I_1(J_e)}{Z_e}G^{\setminus e}_{iy}.                         \tag{2}
$$
始终 $b_e<t_e$，而 $J_e\le2$ 时 $b_e=\alpha_e$。去掉扣除项后，孤立边系数在任意图上一致意义下已最优，取图为唯一一条边且 $x=i,y=a$ 即知。

## 拔掉一条边后的方向比较

固定 $e=ia$ 和 $y$，以下期望均在去掉 $e$ 的图上。定义
$$
 A_k=\mathbb E_{\setminus e}\left[z_y\bar z_a(z_a\bar z_i)^k\right].
$$
则 $A_k\ge0$ 且
$$
                         A_k\ge A_{-k}\qquad(k\ge1).                 \tag{3}
$$
非负性由有向展开。为证方向，固定 $z_a=1,z_i=s$，$|s|=1$，将其余点视作[任意两端割](schurpole.md)的内部，取 $W=z_y$。在该文式 (1) 的有限逼近中，未归一化单荷插入 $A(s)$ 由其式 (2) 写为
$$
 A(s)=(a_0+b_0s)P(s)
   +\sum_j (a_j+b_js)\frac{P(s)}{2+s+s^{-1}+y_j},
 \qquad a_j,b_j\ge0 .
$$
$y=a$ 或 $y=i$ 时直接分别取 $P(s)$ 或 $sP(s)$。这里 $P$ 是正倍数的 $\prod_j(2+s+s^{-1}+y_j)$，$y_j>0$。各乘积删去任一因子后仍具有对称、非负、从中间向外不增的 Laurent 系数。事实上清去负次幂后根均为负实数，Newton 不等式给出对数凹。若这样的系数记为 $q_k$，则乘以 $a+bs$ 后第 $k$ 项与第 $-k$ 项之差为 $b(q_{k-1}-q_{k+1})\ge0$。求和、除以配分函数并取极限得到 (3)。

## 同边净流

在两侧自由图之间展开全部割边，两向箭头的重数带阶乘分母。每条边先消掉一切反向对，再在 $D$ 上对 $z_x$ 用[指定端头配对](feedback.md#一个指定端头的配对)。配给目标 $\bar z_y$ 的贡献只有 $y\in D$ 时存在，归一化后为 $B_{xy}$。配给某条割边 $e=ia$ 的 $\bar z_i$ 标签，代价为 $B_{xi}$，且只有因子 $\bar z_i z_a$ 多于反向因子时有贡献。

固定 $e$，简写 $t=t_e$，$I_k=I_k(2t)$。该边净余 $k\ge1$ 个 $\bar z_i z_a$ 时，全部重数总权为 $I_k$。选择其中一个负标签配给 $x$ 后，余下因子为
$$
 \bar z_y z_a(\bar z_i z_a)^{k-1}.
$$
其余割边重新求和恰恢复去边图。由共轭对称性，配给 $e$ 的总上界为 $B_{xi}$ 乘以下式
$$
 \frac1{Z_e}\sum_{n\ge0}(n+1)I_{n+1}A_{-n}.
$$
另一方面，直接展开 $G_{ay}$ 给出
$$
 Z_e G_{ay}= I_0 A_0+\sum_{n\ge1}I_n(A_n+A_{-n}),\qquad
 A_0=G^{\setminus e}_{ay},\quad A_1=G^{\setminus e}_{iy}.
$$
这同时证明 (2)。对 $n\ge1$，由 Bessel 递推和 (3)，
$$
 (n+1)I_{n+1} A_{-n}= t(I_n-I_{n+2}) A_{-n}
 \le \frac t2 I_n(A_n+A_{-n}).
$$
$n=0$ 一项为 $\alpha_e I_0 A_0$。故每条边的系数至多
$$
 \frac{t_e}2G_{ay}
   +(\alpha_e-t_e/2)\frac{I_0(J_e)}{Z_e}G^{\setminus e}_{ay}.
$$
将 $\alpha_e$ 放大至 $b_e$ 得 (1)。递推式可直接由
$I_n(2t)=\sum_{l\ge0}t^{2l+n}/(l!(l+n)!)$ 验证。它还给出
$\alpha_e=t_e(1-I_2/I_0)<t_e$ 及 $I_2\le t_e I_1/2$，故
$\alpha_e\ge t_e/(1+t_e^2/2)>t_e/2$ 在 $0<t_e\le1$ 成立。

## 统一格上的绕路

若去边图中还有一条 $i$ 到 $a$ 的路 $\gamma$，则
$$
 Z_e\ge I_0(J_e)+2 I_1(J_e)G^{\setminus e}_{ia}
 \ge I_0(J_e)\left(1+2\alpha_e\prod_{f\in\gamma}\alpha_f\right).
$$
第二步由 Ginibre 单调性保留该路。把它和 $G^{\setminus e}_{ay}\le G_{ay}$ 代入 (1)，在统一耦合 $J\le2$ 且每条割边均有长度三绕路时，得到
$$
 G_{xy}\le B_{xy}
   +\left[\frac J4+\frac{I_1(J)/I_0(J)-J/4}{1+2(I_1(J)/I_0(J))^4}\right]
          \sum_{e=ia} B_{xi} G_{ay}.
$$
例如可先在足够大的三维最近邻自由盒中固定有限 $D$，再取自由盒穷竭极限。此改进是局部的，未用临界性，也没有证明一般割的常数一正源删点或全尺度平方泡图比较。
