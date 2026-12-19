# 双副本闭迹上的电荷补偿

在[局部时间表示](../occupation.md)的有限连通正边图上，记 $Z=F_0(\mathbf1)$，$C(p)=F_p(\mathbf1)/Z$，$G_{ik}=C(i-k)$。从固定 $j$ 出发，按该文的两种跳步走到 $j$，含末段局部时间。$q$ 为累积电荷，$t$ 为各点剩余局部时间，$r_x=\sqrt{t_x}$，$\ell_x=1-t_x$。取概率

$$
d\mu_j= F_q(t)^2\,d\rho_{jj}.
$$

这里 $\rho_{jj}$ 已含 $Z^{-2}$。无源根允许不跳步。对每个总和为零的整数荷 $p$ 定义

$$
U_p=\frac{F_{q+p}(t)}{F_q(t)}.
$$

所有比值在几乎处处有定义，因为跳步次数有限且局部时间积分绝对连续，$t_v>0$。考察非负 $f$，置

$$
V=\sum_{i,k}f_i f_k G_{ik},\qquad
u_x=\sum_i f_i G_{xi},\qquad
R=\sum_{i,k}f_i f_k r_i r_k U_{i-k}.
$$

## 单荷与带标记的二次矩

对任意中性整数荷 $p$，均有

$$
\boxed{\quad
\mathbb E_{\mu_j}U_p^2=C(p)^2,\qquad
\mathbb E_{\mu_j}\ell_w U_p^2=\tfrac12 C(p+j-w) C(p+w-j).
\quad}                                                                  \tag{1}
$$

对 $p=i-k$，另有精确均值

$$
\boxed{\qquad
\mathbb E_{\mu_j} r_i r_k U_{i-k}
=G_{ik}-\tfrac12 G_{ji}G_{jk}.
\qquad}                                                                  \tag{2}
$$

全部外腿按标签计数，可彼此重合。特别地，$p=0$ 给出 $\mathbb E\ell_w=G_{jw}^2/2$。

**证明。** 沿用运动点 $x$、后缀质量 $P_j(x,q;t)=r_xr_j F_q F_{q+x-j}$ 和算子 $\mathcal D$。在该恒等式中将初始荷改成 $p$ 并不改变每次跳步的两个权，只把所有后续 $q$ 同时加 $p$。故带 $F_{q+p}^2$ 的终点积分等于初始 $P_j(j,p;\mathbf1)/Z^2=C(p)^2$。若再读 $\ell_w$，在任一访问 $w$ 的时刻切开，后缀仍是 $P_j$，由[二访公式](../exchange.md#反向估计所需的二访量)的单次局部时间读数

$$
T_{w;jw}(x,p;t)=\tfrac12 r_x r_w^2 r_j F_{p+x-w} F_{p+w-j}
$$

在 $x=j,t=\mathbf1$ 的初值除以 $Z^2$ 得 (1) 第二式。也可直接验证 $\mathcal D T_{w;jw}=\mathbf1_{x=w}P_j$。

为证 (2)，置

$$
L(x,q;t)=r_i r_k r_x r_j F_{q+i-k} F_{q+x-j}.
$$

第一因子用正向移荷，第二因子用反向移荷。$t_x$ 微分的幂次部分为 $(\mathbf1_{x=j}+\mathbf1_{x=i})L/t_x$，移荷部分正好给出 $\mathcal D$ 中的跳步。于是

$$
\mathcal D L=
\mathbf1_{x=j}r_i r_k F_{q+i-k}F_q+
\mathbf1_{x=i}r_j r_k F_{q+i-k}F_{q+i-j}.
$$

初值除以 $Z^2$ 是 $G_{ik}$，第一项给 (2) 左端。第二项按[同号荷的 Gram 恒等式](../occupation.md#路径和终点读数)是

$$
J(ji;kj)=\tfrac12(G_{jk}G_{ij}+G_{jj}G_{ik}-G_{ik})=\tfrac12G_{ji}G_{jk}.
$$

这些递推中的函数在 $t_x=0$ 均为零。余项收敛用同一有限体积阶乘上界，无需对比值 $U_p$ 作逐样本有界性假设。

## 两条补偿过程

可把 (2) 理解为沿同一条闭迹的两个正超鞅。按 $P_j$ 变换得到条件跳步过程。时间增加时只消耗当前 $t_x$。在内部时刻写 $s=q+x-j$，两条读数为

$$
R(q,t)=\sum_{i,k} f_i f_k r_i r_k F_{q+i-k}/F_q,
\qquad B(s,t)=R(s,t).
$$

两种跳步分别改变 $q$ 或 $s$，另一者不变。终止时 $x=j$，故读数重合。具体地，变换后的跳率等于 $J_{xy}/2$ 乘相应后缀与当前 $P_j$ 的比，停止率为 $\mathbf1_{x=j}/t_j$。这是直接把 $\mathcal D P_j=\mathbf1_{x=j}F_q^2$ 除以 $P_j$ 所得。将 $R,B$ 在终止后固定为终点值，二者的负漂移率分别为

$$
a_x=\sum_k f_x f_k r_x r_k\frac{F_{q+x-k}}{t_x F_q},
\qquad
b_x=\sum_i f_i f_x r_i r_x\frac{F_{s+i-x}}{t_x F_s}.
$$

第一式就是上面 $\mathcal D L$ 的第二项除以 $P_j$。第二式由对另一因子插荷得到，接触点为 $x=k$。由于每次跳步只改一个读数，其积的负漂移率为 $B a_x+R b_x$。三条补偿等式可直接从任意当前状态向后作路径展开，得到各当前值等于终点值的条件期望加剩余非负耗散的条件期望。对积的展开用 $P_j R B$，两个分母恰消去，迭代函数仍有界。这样不需假设两个超鞅在中间时刻有有限二阶矩。

写 $\tau_*$ 为终止时刻，终点 $R=R(q_{\tau_*},t_{\tau_*})$。得到

$$
\mathbb E\int_0^{\tau_*} a_x\,d\tau
=\mathbb E\int_0^{\tau_*} b_x\,d\tau=u_j^2/2,\qquad
V^2-\mathbb E R^2=\mathbb E\int_0^{\tau_*}(B a_x+R b_x)\,d\tau.                 \tag{3}
$$

积分内 $R,B,x$ 都在当前时刻取值。

## 损耗与二访

由 (1)、(2) 或 (3)，

$$
\mathbb E R=V-u_j^2/2,\qquad
\mathbb E (R-V)^2\le V u_j^2.
$$

还有保留局部时间的估计

$$
\boxed{\quad
\left(\mathbb E\ell_w R^2\right)^{1/2}
   \le \frac{V G_{jw}+u_j u_w}{\sqrt2},\qquad
\mathbb E\ell_w R\le \tfrac12G_{jw}(VG_{jw}+u_j u_w).
\quad}                                                                 \tag{4}
$$

事实上，按 $i,k$ 对带权二范数取三角不等式，由 (1) 得到的几何平均不超过算术平均。再用[同号荷上界](../../switch/identity.md) $C(i-k+j-w)\le G_{ik}G_{jw}+G_{iw}G_{jk}$，负号交换同理，即得第一式。第二式由 $\mathbb E\ell_w=G_{jw}^2/2$ 和 Cauchy–Schwarz。

令 $V(t)=\sum_{i,k} f_i f_k r_i r_k F_{i-k}(t)/F_0(t)$ 为弱化后的零荷响应。对 $q$ 与 $i-k$ 用 Ginibre 余弦正相关，且 $f_i f_k$ 对称，得 $R\ge V(t)$。故

$$
\frac{u_j^2}{2}
\le\mathbb E_{\mu_j}[V-V(t)]
=\mathbb E_{\mu_j}\int_0^{\tau_*}\partial_{t_x}V(t)\,d\tau .                    \tag{5}
$$

这是[单份闭迹损耗](../excursion.md)的双份版本，左端直接是 $u_j^2/2$。它不依赖荷二通道的衰减。将 (5) 的导数替换为未弱化导数尚无证明。(4) 只控制带电终点读数，其跳步中 $q$ 记录了此前的颜色选择。把带电测试直接当成只依赖合并重数和一套配对的函数，再对另一套方向无条件平均，会丢失这个依赖。故这些补偿等式尚未完成磁化率阈值与磁化阈值的比较。

## 中间相要求的损耗放大

取[单份闭迹损耗](../excursion.md)的三维自由态、两个盒的测试 $f$、$V=V_R$、$u_w,b_w,E_R$，以及[易轴响应](../anisotropy.md)中的 $Q_R,X_R,B_R,D_R$。这里 $R$ 只再表示空间尺度。记

$$
\begin{aligned}
L_R&=\liminf_{\Lambda\uparrow\mathbb Z^3}
   \sum_{j\in Q_{R/2}}\mathbb E_{\mu_j^\Lambda}
        [V_\Lambda-V_\Lambda(t)],\\
M_R&=\tfrac12\sum_{j\in Q_{R/2}}\sum_{w\in\mathbb Z^3}
     G_{jw}^2 u_w\sqrt{b_w}.
\end{aligned}
$$

自由盒取同心整数立方体。由 (1)，$M_R$ 正好是将 (5) 中的 $\partial_{t_x}V(t)$ 换成 $u_x\sqrt{b_x}$ 后求和再取自由极限的值。极限存在，因为有限盒 $b_w\le C u_w^2$，而无限体积 $\sum_wG_{jw}^2u_w^2$ 在固定 $R$ 下由三维红外界可和。$M_R$ 严格正，$L_R$ 不要求事先有闭迹的无限体积构造。

**推论。** 若 $\beta_\chi<\beta_m$，则中间开区间内几乎每一温度都有

$$
\boxed{\qquad
\limsup_{k\to\infty}\frac{L_{2^k}}{k^{3/2}M_{2^k}}=\infty .
\qquad}                                                                   \tag{6}
$$

因此双副本的平均比较即使损失 $(\log R)^{3/2}$，只要在某正测度集上最终成立，也足以排除该区间。

**证明。** 令 $q_R=1+E_R/V_R$。由 (5) 及 $u_j\ge X_{R/2}\gtrsim X_R$，

$$
L_R\gtrsim R^3 X_R^2,\qquad
M_R\lesssim R^3 B_R X_R^{3/2}\sqrt{q_R}.                                   \tag{7}
$$

第二式令 $W_w=\sum_{j\in Q_{R/2}}G_{jw}^2$。由[闭迹损耗中的尾和估计](../excursion.md#一个充分的平均损耗估计)，$\sup W_w\lesssim B_R$、$\sum_w W_w u_w^2\lesssim B_R R^3 X_R^2$。用 Cauchy–Schwarz 和 $\sum b_w=V_R+\beta E_R$ 即得。

若 (6) 在正测度集上失效，取中间相内一非退化闭区间，使失效集 $S$ 在区间内仍有正测度。记 $R=2^k,a_k=X_R/R^2$。由[温度预算](../anisotropy.md#温度预算)，可删去零测集，令 $S$ 中每个温度都满足 $q_R\le C_\beta k^3$。故在 $S$ 上全部充分大 $k$ 满足

$$
\sqrt{X_R}\le C_\beta k^{3/2}B_R\sqrt{q_R}.                                \tag{8}
$$

按[纪录半径](../anisotropy.md#纪录半径)选无界的半径列，有 $B_R\le C_\beta kD_R$。此列中 (8) 给 $1\le C_\beta k^4 a_k^{3/2}$，故 $a_k\ge c_\beta k^{-8/3}$。取 $\beta_0\in S$，使 $S$ 在其上方仍有正测度，在 $\beta_0$ 取上述序列的指标 $N\to\infty$。

对区间内 $\beta\ge\beta_0$，由单调性与滑动红外比较，$a_k\ge c N^{-8/3}$ 对 $N/2\le k\le N$ 成立。依[纪录到整个温区的论证](../excursion.md#由纪录到整个温区的矛盾)，该段除 $O(\log N)$ 个指标外，都有 $X_s/X_R\lesssim(s/R)^{2-1/8}$ 对 $1\le s\le R$ 成立，从而 $B_R\lesssim D_R$。在这些尺度，若 $\beta\in S$，代入 (8) 得 $q_R\ge c_\beta(k a_k)^{-3}$。由[内壳温度估计](../../os/temperature.md)，$ka_k\to0$，故充分大的这些尺度可将 $q_R$ 换成 $E_R/V_R$。

记 $A_k=V_R/R^5\asymp a_k$。它随 $\beta$ 单调，且几乎处处 $A_k'\ge E_R/R^5$，同样由有限盒微分和正项极限得到。因此 $S$ 在 $\beta_0$ 上方的几乎处处，所取各段的合适尺度最终满足

$$
\frac{d}{d\beta}A_k^3\ge c_\beta k^{-3}.
$$

取 $N/2\le k\le N$ 的平均再乘 $N^3$，则上述导数的下极限在正测度集上严格正。由 Fatou 其积分下极限也严格正。另一方面，积分至多为单调函数端点之差的相应平均，在闭区间右端 $A_k=o(1/k)$，故乘 $N^3$ 后趋零，矛盾。

该推论的关键输入是 (5) 给出的 $u_j^2$。单份闭迹的左侧是荷二响应，两种判据使用不同的闭迹律，不能由其中一个的上界直接推出另一个。
