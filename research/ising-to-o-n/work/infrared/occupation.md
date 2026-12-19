# XY 四点函数的局部时间表示

本文在原图上给出正的路径表示，不引入无限多个克隆。它把同号荷四点缺损化为终点处的平方，把一条边上的有符号回归问题化为同一条路径上逐段累加的双线性型。前者的半正定性也可从[匹配的残余核极化](../sector/residue/polarization.md)得到。下文给出独立的微分推导。最终的混合荷符号问题还未解决。

## 正的微分递推

在有限无自环铁磁图上取 $t_v\in[0,1]$，$r_v=\sqrt{t_v}$。格点字母同时代表整数单位电荷。定义

$$
F_q(t)=\int \exp\left\{\sum_{uv}J_{uv}r_u r_v\cos(\theta_u-\theta_v)+i\sum_v q_v\theta_v\right\}
\,\prod_v\frac{d\theta_v}{2\pi},\qquad
Z=F_0(\mathbf 1).
$$

由 Fourier 展开 $0\le F_q(t)\le Z$，$F_q=F_{-q}$。对 $t_x>0$，对角变量 $\theta_x$ 分部积分，结合 $t_x$ 微分得两个等式

$$
\partial_{t_x}F_q=\frac{q_x}{2t_x}F_q+
  \sum_{y\sim x}\frac{J_{xy}r_y}{2r_x}F_{q+x-y}
=-\frac{q_x}{2t_x}F_q+
  \sum_{y\sim x}\frac{J_{xy}r_y}{2r_x}F_{q-x+y}.                        \tag{1}
$$

对函数族 $L(x,q;t)$ 定义

$$
(\mathcal D L)(x,q;t)=\partial_{t_x}L(x,q;t)
-\sum_{y\sim x}\frac{J_{xy}}2\big[L(y,q;t)+L(y,q+x-y;t)\big].
$$

用两种边更新分别处理两个因子。令

$$
P_j(x,q;t)=r_x r_j F_q F_{q+x-j},
$$

$$
T_{a;jb}(x,q;t)=\tfrac12r_xr_ar_jr_b
 \big(F_{q+x-j}F_{q+a-b}+F_{q+x-b}F_{q+a-j}
                       -F_{q+x+a-j-b}F_q\big).
$$

则有精确的递推

$$
\mathcal D P_j=\mathbf1_{\{x=j\}}F_q^2,\qquad
\mathcal D T_{a;jb}=\mathbf1_{\{x=a\}}\,r_jr_b F_{q+x-j}F_{q+x-b}.         \tag{2}
$$

验证时，对每项承担移动标签 $x$ 的因子用 (1) 的第二式，另一因子用第一式。$P$ 的幂次项恰为上式的接触项。在 $T$ 的三项中，幂次分别给出乘数 $(\delta_{xa}+\delta_{xj})/t_x$、$(\delta_{xa}+\delta_{xb})/t_x$、$(\delta_{xj}+\delta_{xb})/t_x$。第三项之前为负号，故 $x=j,b$ 的项抵消，$x=a$ 的两项相等。重复标签仍逐项成立。

## 路径和终点读数

从 $i$ 起步，令 $q=0,t=\mathbf1$。路径每到 $x$，先从当前 $t_x$ 减去一个局部时间增量 $\ell\in[0,t_x]$，权为 $d\ell$，然后停止，或选择邻点 $y$，以权 $J_{xy}/2$ 跳步。跳步有两种选择，分别保留 $q$ 或更新 $q\leftarrow q+x-y$。允许重访。把停止于 $a$ 的全部有限路线连同末次局部时间积分记为测度 $\rho_{ia}$，并在总权中乘 $Z^{-2}$。$q,t,r$ 在积分中均指末态。

(2) 的两个左端函数在 $t_x=0$ 都消失，对 $t_x$ 积分后迭代即可按此路径求和。若有 $n$ 个跳步，局部时间增量总和不超过顶点数 $|V|$，积分体积最多为 $|V|^{n+1}/(n+1)!$。跳步总分支权至多 $(\max_x\sum_y J_{xy})^n$。$P,T$ 一致有界，故迭代余项趋零，亦给绝对收敛。

记 $z_x=e^{i\theta_x}$，$G_{ij}=\langle z_i\bar z_j\rangle$，定义荷四点缺损

$$
J(ia;jb)=\tfrac12\big(G_{ij}G_{ab}+G_{ib}G_{aj}
                 -\langle z_i z_a \bar z_j\bar z_b\rangle\big).
$$

用括号与边耦合 $J_{ij}$ 区分。由 (2) 得

$$
G_{ia}=\int F_q^2\,d\rho_{ia},\qquad
\boxed{\quad J(ia;jb)=\int (r_j F_{q+a-j})(r_b F_{q+a-b})\,d\rho_{ia}.\quad}    \tag{3}
$$

系数和同址归一化可直接核对。四标签重合且无任何边时，右式为 $\int_0^1 t_i\,dt_i=1/2$。由 (3)，对固定 $i,a$，$J(ia;\cdot,\cdot)$ 逐项非负且半正定，且对任意实 $f$ 有

$$
\langle z_i z_a\,\overline{z_f}^2\rangle\le 2G_{if}G_{af},
\qquad z_f=\sum_b f_b z_b,\quad G_{if}=\sum_b f_bG_{ib}.                      \tag{4}
$$

对连通正边支撑，路径积分的几乎每个末态都有 $t_v>0$，故 $F_q>0$。以 $F_q^2 d\rho_{ia}/G_{ia}$ 作为概率，记

$$
\eta_b=r_b F_{q+a-b}/F_q .
$$

于是 $J(ia;jb)=G_{ia}\mathbb E_{ia}[\eta_j\eta_b]$。用 $z_a\bar z_a=z_i\bar z_i=1$ 得

$$
\mathbb E_{ia}[\eta_a\eta_b]=G_{ab}/2,\qquad
\mathbb E_{ia}[\eta_i\eta_b]=G_{ib}/2,\qquad
\mathbb E_{ia}[\eta_a^2]=\mathbb E_{ia}[\eta_i^2]=1/2 .
$$

$\eta_a=r_a$，但 $\eta_i$ 是两个配分函数之比，不能无条件当作概率。由这两个端点与 Cauchy–Schwarz，

$$
J(ia;ff)\ge\tfrac12 G_{ia}\max\{G_{if}^2,G_{af}^2\}.
$$

更精确地，当 $i\ne a$ 时还能同时投影到上述两个向量上，得到

$$
J(ia;ff)\ge \frac{G_{ia}}2
\frac{G_{if}^2-2G_{ia}G_{if}G_{af}+G_{af}^2}{1-G_{ia}^2}.                    \tag{5}
$$

若 $i=a$，单端点版本仍然有效。相应地，对 $j$ 固定，核
$G_{ja}G_{jb}-\langle z_j^2\bar z_a\bar z_b\rangle$ 半正定。将 $j$ 作为外场鬼点，固定其角为零，得到任意非负纵向场中有符号组合的比较

$$
\operatorname{Var}\left(\sum_a f_a\cos\theta_a\right)
\le\operatorname{Var}\left(\sum_a f_a\sin\theta_a\right).
$$

## 沿整条路径的混合荷公式

在 $P_j$ 的路径展开中，不允许任意停止。只在当前点等于 $j$ 时，以末态 $F_q^2$ 停止，得到总质量 $G_{ij}$ 的正测度 $\mu_{ij}$。给定一条样本，在每个时间段逐渐消耗 $t_x$，令 $\tau=\sum_v(1-t_v)$ 表示累计时间。记

$$
H_b(x,q,t)=\frac{r_b}{r_x}\frac{F_{q+x-b}}{F_q},\qquad H_x=1 .
$$

若图的正边支撑连通，则 $\mu_{ij}$ 的几乎每个采样时刻该比值都有定义。积分于各段的时间内部，取右连续状态的选择不影响读数。对任意实向量 $f,g$，

$$
\boxed{\quad
J(if;jg)=\int d\mu_{ij}\int_0^{\tau_{\rm end}}
 f_{x(\tau)}\left(\sum_b g_b H_b(x(\tau),q(\tau),t(\tau))\right)\,d\tau .
\quad}                                                                    \tag{6}
$$

这里左式按第二、第四条腿线性延拓。证明把内积分处选作前缀末态，前缀权正是 $\rho_{ix}$。积分后面的路径求和给出 $P_j(x,q;t)$。乘 $H_b$ 恰得 $r_jr_b F_{q+x-j}F_{q+x-b}$，故 (3) 给出结论。对非负外腿先用 Tonelli，其他情况取正负部。取 $f=g=\delta_a$ 得到精确局部时间一阶矩

$$
\int (1-t_a^{\rm end})\,d\mu_{ij}
=\tfrac12 G_{ia}G_{aj}.                                                     \tag{7}
$$

在 (6) 的推导中固定 $a,b$ 后，可先对前缀权降序求和。不应把 $\mu_{ij}$ 的方向条件省略，因为 $F_{q+x-b}$ 依赖前缀累积的电荷。

## 剩余的符号障碍

若能对有符号 $f$ 证明 $J(if;jf)\ge0$，由直接微分将有

$$
\partial_{J_{ij}}G(f,f)=G_{if}G_{jf}-2J(if;jf)\le G_{if}G_{jf}.              \tag{8}
$$

这将给出 [Huang，第 3 章](https://hexagonmath.org/pdf/2612.02399v2) 所需的非负系数预测。已证 (4) 只控制两个正腿都固定的情形，(8) 则把同一有符号向量分别放到正腿和负腿。式 (6) 给出这个问题的具体形式。沿每条路径的 $H_b$ 非负，但它一般不同于未条件化的 $G_{xb}$，也不能把括号直接作为 $f_x$ 的同号量。证明需要对整条路径的双线性型利用额外的消去或能量估计。

Ising 模型的现场恒等式 $\sigma_x^2=1$ 使三种荷分配合为一种，故相应的混合荷符号没有这个区分。对圆自旋，$\bar z_x z_x=1$ 和 $z_x^2\ne1$ 同时出现在 (3)–(8)。
