# 两条独立删迹的配分比下界

用[正场闭迹](../closed.md)的记号。给定两条删迹的半径 $s,s'\in[0,1]^\Lambda$，以逐点乘法定义
$$
 v(s)=\frac{Z(s;u)Z(s;k)}{Z(\mathbf1;u)Z(\mathbf1;k)},\qquad
 S(s,s')=\frac{v(ss')}{v(s)v(s')}.
$$
两场 $u,k$ 可不同，也可均为零。对两次独立的削弱做 Cauchy–Schwarz 时，会遇到这个比值。以下给出按一点的耗时计重、再对根求和时的下界。在一类零场关联较大的候选尺度上，即使每个根各自放弃 $O(M^2)$ 的闭迹质量，这个比值的期望仍须超过尺度的任意固定次幂。这里考察的是单独的配分比，不能据此排除保留其它补偿因子的上界。下列研究推导尚待复核。[先在鬼点以外配对](pairing.md#在损耗达到一之前也有交叠障碍)还给出在实际损耗截断至一之前的加强。

## 零场二访恒等式

先在任意有限连通、正边、零场图上，用[局部时间](../../infrared/occupation.md)的 $F_q(t),\mathcal D,\rho_{jz}$ 以及[双份补偿](../../infrared/sharpness/compensation.md)的 $\mu_j,U_p$。这里 $U_p=F_{q+p}(t)/F_q(t)$，$C(p)=F_p(\mathbf1)/Z$，$G_{xy}=C(x-y)$。对 $p=x-y$ 有
$$
 \boxed{\qquad
 2\mathbb E_j\ell_x\ell_y=G_{xy}^2-\mathbb E_j t_x t_y U_p U_{-p},
 \qquad
 \mathbb E_j\ell_x\ell_y\ge \tfrac14 G_{jy} C(2x-j-y).
 \qquad}                                                            \tag{1}
$$
该式与[二访上界](triangle.md)方向互补。所有标签都允许重合。

事实上，对运动点 $z$ 取
$$
 L(z,q;t)=r_z r_j t_x t_y F_{q+p}(t)F_{q+z-j-p}(t).
$$
第一个因子用正向移荷，第二个用反向移荷，则幂次项的总系数为 $(\mathbf1_{z=j}+2\mathbf1_{z=x})/t_z$。因此
$$
 \mathcal D L=
 \mathbf1_{z=j} t_x t_y F_{q+p} F_{q-p}
 +2\mathbf1_{z=x} r_x r_j t_y F_{q+x-y} F_{q+y-j}.
$$
第二项在 $z=x$ 是[未来在 $y$ 耗时的总质量](../../infrared/exchange.md#反向估计所需的二访量)的四倍。从 $z=j,q=0,t=\mathbf1$ 做局部时间展开并除以 $Z^2$，由此
$$
 G_{xy}^2=\mathbb E_j t_xt_y U_pU_{-p}
       +4\mathbb E_j\int_{\tau<\tau'}d\tau_x\,d\tau'_y .
$$
交换 $x,y$ 相加就得第一式。有限图展开的余项由[局部时间递推](../../infrared/occupation.md#路径和终点读数)的阶乘上界控制。对 $U_p U_{-p}$ 用算术几何平均，$t_xt_y\le t_x$，再用
$$
 \mathbb E_j U_{\pm p}^2=G_{xy}^2,\qquad
 \mathbb E_j\ell_x U_{\pm p}^2=\tfrac12 G_{jy} C(2x-j-y)
$$
即得 (1) 第二式。

给有限图加场 $h$，在同一鬼点上实现，记 $G^0,C^0$ 为原图无场读数。鬼点也可作为普通顶点运行零场闭迹。其未经过鬼点的部分正是 $\nu_{j,h}$，因为此时鬼点剩余半径为一，带荷积分可将鬼点固定在角零。删掉的部分质量是 $M_j(h)^2$，而 $0\le\ell_x\ell_y\le1$。由 (1) 和 Ginibre 增边得
$$
 \int\ell_x\ell_y\,d\nu_{j,h}
 \ge \tfrac14 G^0_{jy} C^0(2x-j-y)-M_j(h)^2 .                         \tag{2}
$$

## 标记点换根

给 $\nu_{j,h}$ 的终点 $(t,q)$ 上任一非负函数 $F$，有
$$
 \int \ell_z F\,d\nu_{j,h}=\int \ell_j F\,d\nu_{z,h}.                   \tag{3}
$$
对长度 $n>0$ 的闭游走，先把根位置忘掉。若 $a_v$ 是 $0\le i<n$ 中访问 $v$ 的次数，按 $a_v$ 的局部时间权计量后，把根放在 $j$ 处的额外末次访问只多乘 $\ell_j/a_j$。先在全体起点上求和，再对 $n$ 个循环移位取平均，$j$ 作为根出现 $a_j$ 次，故乘 $\ell_z$ 后权重对 $j,z$ 对称。循环移位置换全部有序游走，即使出现周期也适用。$q$ 不变。零步仅在 $z=j$ 时有贡献，故证毕。

在含 $Q_U$ 的三维有限自由盒中，令 $Y_U=\sum_{x\in Q_U}\ell_x$。把
$$
 \sum_{j\in Q_U}\ell_0\,d\nu_{j,h}
$$
推到 $(t,q)$ 后归一化，记所得概率为 $\pi_U$。由 (3) 它就是 $Y_U\,d\nu_{0,h}/\int Y_U\,d\nu_{0,h}$。于是
$$
 \mathbb E_{\pi_U}Y_U=\frac{\int Y_U^2\,d\nu_{0,h}}{\int Y_U\,d\nu_{0,h}}.  \tag{4}
$$

## 独立交叠的代价

取两份独立 $\pi_U$，在每份上独立取 $\alpha\in[0,1]$，均值至少为固定 $c_*>0$。令 $s_x=1-\alpha(1-r_x)$。可取 $\alpha=1$，也可在整段线性插值上均匀取样。对 $\beta$ 在固定正紧区间、$\Lambda\supset Q_{U+1}$、两背景场任意非负，有
$$
 \boxed{\quad
 \log\mathbb E S(s,s')\ge \mathbb E\log S(s,s')
 \ge\frac{c}{|Q_U|}\left(\frac{\int Y_U^2\,d\nu_{0,h}}
                                   {\int Y_U\,d\nu_{0,h}}\right)^2 .
 \quad}                                                               \tag{5}
$$
只需标记律的场与 $\nu_{0,h}$ 一致。用 $1-r_0$ 代替 $\ell_0$ 作标记只损失常数，因为 $\ell_0/2\le1-r_0\le\ell_0$。

确实，给普通边写 $d_{xy}=1-s_xs_y$，场边写 $d_x=1-s_x$，另一份加撇号。对任一背景场，在每条边将原强度 $J_e$ 乘 $(1-a d_e)(1-b d'_e)$，对数配分的 $a,b$ 混合导数由两部分组成。第一部分为 $\sum_e J_e d_e d'_e\langle C_e\rangle$，其余是各边点积协方差的非负加权和，由 Ginibre 非负。$0\le a,b\le1/2$ 时，普通边强度至少为 $\beta/4$，其点积均值由孤边给出统一正下界。沿参数方块积分得
$$
 \log S(s,s')\ge c\sum_{x\in Q_U}(1-s_x)(1-s'_x).
$$
再由独立性、$1-r_x\ge \ell_x/2$、Cauchy–Schwarz 和 (4) 即证 (5)。

## 三维候选温带的尺度

设 $\beta_\chi<\beta<\beta_m$，使用[易轴响应](../../infrared/anisotropy.md)的零场 $X_R,B_R,V_R,E_R,H_R$ 及两盒和走廊。置
$$
 d_R=X_R/R^2,\qquad q_R=1+E_R/V_R .
$$
此处 $d_R$ 以半径作下标。取该文的纪录尺度 $R=2^m$，满足 $X_u/X_R\le C(u/R)^{3/2}$ 对 $1\le u\le R$ 成立，且 $X_R\gtrsim R^{3/2}$。令 $U=C_0 R$，固定大整数 $C_0$ 足以容纳将任意一个盒内点平移到零后的两个盒和走廊。取标记场 $0<h\le R^{-20}$。则在几乎每个这样的温度上，
$$
 \boxed{\qquad
 \liminf_{\Lambda\uparrow\mathbb Z^3}\log\mathbb E S(s,s')
 \ge c_\beta\frac{R d_R^4}{q_R^2(\log R)^2}
 \ge c_{\beta,\epsilon}\frac{R d_R^4}{(\log R)^{6+2\epsilon}} .
 \qquad}                                                               \tag{6}
$$
这里 $R$ 充分大，任意 $\epsilon>0$ 固定。极限先在固定的 $R,h$ 下取。

由 (2) 在 $x,y\in Q_U$ 相加，零场读数取热力学极限。设 $A,D$ 为两盒，$P_R$ 为走廊，$L=A\cup D$。每组 $a,b\in L$ 以及 $w\in P_R$ 令 $x=w-a,y=b-a$。每对 $(x,y)$ 至多有 $|L|$ 个原像。由[纪录半径](../../infrared/anisotropy.md#纪录半径)，$G^0(b-a)\gtrsim X_R/R^3$，因此
$$
 \liminf_\Lambda \int Y_U^2\,d\nu_{0,h}
 \ge c\frac{X_R H_R}{R^6}- C R^6 M_\beta(h)^2
 \ge c'\frac{X_R^4}{R^5 q_R}- C R^{-2}.
$$
第二步用[乘积下界](../../infrared/anisotropy.md#有限尺度的乘积不等式) $H_R E_R\gtrsim R^4 X_R^4$、$V_R\asymp R^3 X_R$ 和[正场的五次方上界](../field.md)。由[温度积分](../../infrared/anisotropy.md#温度预算)可取 $q_R\le C_{\beta,\epsilon}(\log R)^{2+\epsilon}$ 几乎处处，故误差可吸收。另一方面，
$$
 \int Y_U\,d\nu_{0,h}\le B_U/2
 \le C(\log R) X_R^2/R^3 .
$$
最后用纪录尺度的平方泡图上界，扩大固定倍盒的附加壳用位置比较。代回 (5) 得 (6)。

## 允许先去掉小质量

同样的 (6) 允许在每个 $\nu_{j,h}$ 中先保留任意子测度 $\widetilde\nu_{j,h}\le\nu_{j,h}$，假定每个根丢掉的质量至多 $C M_\beta(h)^2$。再用 $\sum_{j\in Q_U}\ell_0\,d\widetilde\nu_{j,h}$ 的归一化替换 $\pi_U$。事实上，(4) 的分母只会减小，分子至多损失 $C |Q_U|^2M_\beta(h)^2=O(R^{-2})$。这个估计不要求保留事件在换根后相同。若还允许丢弃事件依赖均匀的插值参数 $\alpha$，只须每个根按插值参数平均后的质量损失满足同样上界。此时将分子改用插值后的 $\sum_{x\in Q_U}(1-s_x)$ 作读数，删除前至少为原分子的 $1/4$，同一误差仍适用。

特别地，若沿纪录尺度 $X_R\ge R^{7/4+\delta}$，$\delta>0$，在 $h=R^{-20}$ 就要求 $\mathbb E S$ 超过 $R$ 的任意固定次幂。若标记律把根由 $Q_U$ 扩到全盒，再归一化，此结论也不变。确实，扩根后的总质量由 (3)、一访界及 Ward 行和至多 $2/h$。原有质量由原点零步项有统一正下界，因为只削弱一个点，配分比有常数下界。丢弃上述小质量后再将两份都限制回 $Q_U$ 只损失多项式因子。

这一结论没有断言候选温带一定存在上述幂次的纪录尺度。在具有这种尺度的情形，用独立交叠估计时若要得到仅为对数阶或多项式阶的界，需要在取期望前保留抑制该交叠的其它权，或改变参考律。单条闭迹的[空间加权指数矩](potential.md)仍然成立。

## 固定根后逐点取幂平均

[重叠判据](../overlap.md#在增压损耗达到一时停止)的 $I_{p,x}^\Lambda$ 在固定根 $0$ 上先对每个标记点 $x$ 分别取 $p$ 次方根，再对点求和。这个顺序同样有上述障碍，并且还允许逐个标记点剔除。具体地，沿前述纪录尺度假设
$$
 X_R\ge R^{7/4+\delta}\quad(\delta>0),\qquad h=R^{-20}.
$$
令 $\nu=\nu_{0,h}^\Lambda$。在每个标记点可用任意子测度 $\mu_x\le \ell_x\nu$ 代替 $\ell_x\nu$，只须
$$
 \limsup_\Lambda\sum_{x\in Q_U}\int (\ell_x\,d\nu-d\mu_x)=O(1).         \tag{7}
$$
设 $\widetilde I_{p,x}^\Lambda$ 相应采用 $\mu_x^{\otimes p}$，则对每个固定整数 $p\ge2$，
$$
 \liminf_{\Lambda}\log\left(
    \frac1{B(h)}\sum_x\widetilde I_{p,x}^\Lambda
 \right)\ge c_{p,\beta}\frac{R d_R^4}{q_R^2(\log R)^2}                  \tag{8}
$$
对充分大 $R$ 成立。右边至少是 $R^{4\delta}$ 除以对数幂再乘正常数，故 (8) 控制的重叠本身超过任意固定的 $h$ 的逆幂。

为证此式，记 $m_x=\int d\mu_x$，$L_x=\int Y_U d\mu_x$，$W=\sum_{x\in Q_U}m_x$、$L=\sum_{x\in Q_U}L_x$。由[多份重叠的逐点界](../overlap.md#重叠的空间范围)，只留两份间的交叠，按 (5) 的同一论证，
$$
 \widetilde I_{p,x}^\Lambda\ge m_x
    \exp\left(\frac{c_p L_x^2}{|Q_U|m_x^2}\right),\qquad
 \sum_{x\in Q_U}\widetilde I_{p,x}^\Lambda\ge W
    \exp\left(\frac{c_p L^2}{|Q_U|W^2}\right).
$$
零质量点跳过。第二步是以 $m_x/W$ 再作 Jensen。

由[全阶插入的指数矩](potential.md#全阶标记)，
$$
 \int e^{c Y_U/R^2}\,d\nu\le C .
$$
事实上取盒内常数权 $c/R^2$，则 $\operatorname{Tr} K^2\le C c^2 R^{-4}|Q_U| B_{2U}\le C' c^2$，只用了三维红外上界。因而 $Y_U>C_1 R^2\log R$ 部分的 $Y_U^2$ 积分为 $O(R^{-2})$，取 $C_1$ 充分大即可。余下部分按 (7) 剔除使 $L$ 的损失至多 $O(R^2\log R)$。由于原分子 $\int Y_U^2d\nu$ 的下极限至少为 $c X_R^4/(R^5 q_R)\ge c R^{2+4\delta}/q_R$，该损失可以吸收。用 $W\le C(\log R) X_R^2/R^3$ 就得 (8) 的指数。前因子 $W/B(h)$ 因 $W\ge L/|Q_U|$ 和 $B(h)\le 1/h$ 至多损失 $O(\log R)$ 的对数，故不影响结论。

## 将标记场提高到与纪录尺度相关的范围

(6) 的标记场条件还可以从 $h\le R^{-20}$ 改成
$$
 M_\beta(h)^2\le c_0\frac{X_R^2}{R^5 q_R(\log R)^3},                    \tag{9}
$$
其中 $0<h\le1$，$c_0$ 为足够小的常数。可在换根后统一舍弃 $O(M^2)$ 的单根轨道质量，$c_0$ 可依赖丢弃质量的固定乘子。对 (8)，另假设 $1/h$ 至多是 $R$ 的固定次幂。特别地，$X_R\ge R^{7/4+\delta}$ 时，(8) 可取任意固定幂 $h=R^{-a}$，$a\ge15/4$，因为 $M_\beta(h)^2\lesssim h^{2/5}$。当 $X_R=R^{2-o(1)}$ 时，任意固定 $a>5/2$ 均可。

为证 (9) 的加强，仍将正场模型看成带一个鬼点的无场图。记该图完整的归一化根闭迹律为 $\mu_j^g$，允许触及鬼点。只在 $Q_U$ 内计时。原顶点间的无场点积核等于原模型的正场点积，逐项至多 $G_\beta(x-y)+M_\beta(h)^2$。在 (9) 下有 $M_\beta(h)^2\le C X_R/R^3$，因为 $X_R/R^2$ 一致有界。于是
$$
 \sum_{x,y\in Q_U}\big(G_\beta(x-y)+M_\beta(h)^2\big)^2
 \le C R^3 B_{2U}+C R^6 M_\beta(h)^4\le C X_R^2\log R .
$$
对增广图用[指数矩](potential.md#全阶标记)，给 $Q_U$ 外的所有点包括鬼点赋零权，得到
$$
 \sup_{\Lambda,j}\int e^{c Y_U/(X_R\sqrt{\log R})}\,d\mu_j^g\le C.
$$
从而除去 $Y_U>C_1X_R(\log R)^{3/2}$ 部分在任何固定阶矩中都只损失 $O(R^{-10})$，对所取的阶数固定足够大的 $C_1$ 即可。鬼点命中的质量至多 $M_\beta(h)^2$，在截断后的 $Y_U^2$ 积分中损失至多
$$
 C X_R^2(\log R)^3 M_\beta(h)^2.
$$
按 (9) 它可由 $X_R^4/(R^5 q_R)$ 的主项吸收。这里是在增广图上先对 (1) 求和，再扣掉所有触及鬼点的闭迹，取代逐对使用 (2)。

若在按标记点 $0$ 合根的版本里，每个根 $j\in Q_U$ 再各自丢弃 $O(M_\beta(h)^2)$，直接用根数上界只给 $O(R^3 M_\beta(h)^2)$ 的总标记损失。这一估计在 (9) 下未必足够。对于各根分别剔除的情形，此处只处理剔除规则与 (3) 的换根相容的版本。此时先用 (3) 化为单根的 $Y_U^2$ 积分即可。固定根后逐点加权的另一剔除条件 (7) 在 $X_R\ge R^{7/4+\delta}$ 下仍可直接沿用 (8) 的截断证明。
