# 从普通二点的区间增长到访问集合的信息下界

**研究推导，待复核。** 三维、零场、最近邻、单位球面、固定有限 $N\ge3$。取[续稿的周期磁化率端点及态](../README.md#阈值态与单位)。用[两组相反荷](groups.md)的复色 $G,g,b$，$X_r=\sum_{Q_r}G_{0x}$，$q_r=b_r/g_r$，实窗的标准差归一亏损仍记为 $d$。本页把中间尺度的额外比较化成更早的输入。

## 结论

假设
$$
       \frac{X_l}{X_R}\le C(l/R)^\delta
                  \quad(1\le l\le R),\qquad \delta>0 ,
                                                                     \tag{1}
$$
并假设 W，即方差定标磁场的每个标度子列极限的四点均满足 Wick 式。则
$$
 \boxed{\quad
      C_\epsilon^{-1}(l/R)^\epsilon q_l
            \le q_R\le C q_l \quad(1\le l\le R,\ \epsilon>0).
      \quad}                                                        \tag{2}
$$
特别，
$$
       p:=\limsup_{R\to\infty}\log_R(R^3 b_R)
                    =\limsup_{R\to\infty}\log_R X_R=:x .
$$
(1) 等价于没有纯接触协方差子列。这里迁移[XY 的区间论证](../../spectrum/transfer.md#普通二点与荷二的区间比较)，用一般分量的磁链代替带背景的开迹。下文不使用 XY 限定的背景开迹定理。

若还满足 $x>3/2$，可取[真桥相遇](../meeting/critical.md)的一组固定端窗、分离盒及子列。只读两条桥在该盒的访问集合 $D_1,D_2$。记 $D_R$ 为[较大固定体窗的亏损](groups.md#范围和结论)，$P$ 为独立律，$Q$ 为归一化同图律。有固定 $c,\xi>0$，仅由两份集合决定的事件 $E_R$，使
$$
 \boxed{\quad
       P(E_R)\le C D_R^\xi,\qquad Q(E_R)\ge c,\qquad
       I_Q(D_1;D_2)\ge c\log(1/D_R)-C .
       \quad}                                                       \tag{3}
$$
$D_R\to0$ 由 W 得到。与[先固定分辨率再取极限](../meeting/sets.md)相比，这里给出了与亏损直接相连的速度。若 $b_R/g_R\to0$，下界的系数也不消失。代价是用 (1) 和较大窗的亏损。$x\le3/2$ 仍有 (2)，没有推出 (3)。

## 全部半径上的二荷比较

先说明 (1) 的含义。若无这样的 $\delta$，则对每个固定二进倍率 $A>1$，$\sup_{R\ge A} X_{\lfloor R/A\rfloor}/X_R=1$，否则迭代即可。对 $A\to\infty$ 取比值趋一的半径。沿场收敛子列，极限位移测度在 $0<|x|_\infty<1$ 无质量。离原点的解析性和旋转不变性使其在整个穿孔空间为零。闭单位盒质量至少一，由局部弱收敛可见。故为纯接触。反向由 (1) 直接排除原点质量。

由 (1)，$X_R\asymp R^3 g_R$，且普通二点在每一固定倍率环带与 $g_R$ 一致可比。为说明对非轴向位移的下界，沿任意半径子列，用[分离差分](../visits/lattice.md#分离处的格点差分)及[轴向 Laplace 表示](../visits/lattice.md#径向对数严格凸)。该处只在排除接触时用了指数一，此处换成 $\delta$ 即可。固定倍率内外的轴值上界用 $g_r\lesssim X_r/r^3$ 和[滑动红外](../../../continuity/endpoint.md#方差单位和场)。定标极限在穿孔空间严格正，固定紧环带上的一致收敛给出断言。于是 (1) 还给
$$
               g_s/g_r\gtrsim (r/s)^{3-\delta}\qquad(r\le s).
                                                                     \tag{4}
$$
可以先把 $\delta$ 减小到小于一。

选 $3-\delta<\lambda<3$，看二进 $R$ 上 $R^\lambda b_R$ 的向上纪录，含取等。由[逐点二荷下界](../../twoplane/current.md#结论)，这些纪录有无穷多个，且向内全部整数满足指数 $\lambda$ 的统一比较。任意固定二进倍率 $a>0$，沿充分大的纪录有
$$
                    1/2\le q_{aR}/q_R\le 2 .                        \tag{5}
$$
门槛可依赖 $a$。否则沿违反子列用[任意分量的宽纪录磁链 (3)](../../tensor/apply.md#结论)，抽到共同极限 $G_\infty,K_\infty$，分别以 $g_R,b_R^2$ 归一。比值极限为 $\sqrt{K_\infty(ae_1)}/G_\infty(ae_1)$，在 $[\sqrt2\alpha,2\alpha]$ 内，$1/2\le\alpha\le1/\sqrt2$，矛盾。

固定足够大的二进 $a>1$，(4)、(5) 给 $(aR)^\lambda b_{aR}/(R^\lambda b_R)\gtrsim a^{\lambda+\delta-3}>1$。故相邻纪录相距有界个二进步。夹住一般区间的两个纪录并用轴值不增，得到所有 $R$ 都有 $b_l\lesssim (R/l)^\lambda b_R$。从而[普通增长 (1)](../../twoplane/regular.md#结论)给 $q_R\lesssim q_l$，且 (5) 现在对每个固定倍率和全部充分大的二进起点均成立。选 $a=2^k$ 且 $2\le a^\epsilon$，沿倍率 $a$ 逐步传递下界，最后不足一段用轴值可比。一般整数同样由二进邻点可比补齐。得 (2)。由 $R^3b_R\asymp q_R X_R$ 及 (2) 得 $p=x$。

## 选择分辨率

取 $1<\rho<3/2$ 使 $3-\rho<p$。于是 $R^\rho b_R$ 有无穷多个二进纪录。沿其中的子列固定[真桥相遇](../meeting/critical.md#在同一侧放好两端)给出的窗和空带盒。取 $\lambda<\sigma<3$，由全部半径上的 $b_l\lesssim(r/l)^\lambda b_r$ 得 $B_r\asymp b_r$。由 (2) 有 $B_r/g_r\lesssim_\epsilon(b_R/g_R)(R/r)^\epsilon$。取 $2\epsilon<3-2\rho$，得到[两组估计 (2)](groups.md#范围和结论)中的 $\mathcal J(h)\lesssim1$，对所有相容分辨率均成立。

置 $x_R=D_R+1/R$，$h$ 为 $x_R^{1/128}$ 向上取到二进数。$h^5R\ge1$ 且 $h^{-40}\sqrt{D_R}\le1$。两窗方差在原采样单位均与 $R^6 g_R$ 可比，故[同窗亏损的单调性](../../summable/average.md#两对变量的正性)给 $d\lesssim D_R$（先固定 $R$ 取充分大体积）。[多桥下界 (5)](../meeting/sets.md#小亏损与有界二阶密度不相容)中取 $k=\lceil x_R^{-1/4}\rceil$，则
$$
     h^{-3}(k^{-1}+k\sqrt d)=o(1).
$$
结合[单点接触损失和独立近似 (3)](../meeting/sets.md#把停留时间换成访问指示)，与本批的同图二阶界，得到
$$
   \mathbb E_Q (S_h-S)\ge 2c_0>0,\qquad
   \mathbb E_Q S_h^2\le C,\qquad
   \mathbb E_P (S_h-S)^2\le C h^{2\gamma}.
$$
取 $E_R=\{S_h-S>c_0\}$。第一式左侧至多 $c_0+C\sqrt{Q(E_R)}$，故 $Q(E_R)\gtrsim1$，最后一式给 $P(E_R)\lesssim x_R^{\gamma/64}$。还可去掉 $1/R$。大窗在某一格点的未归一权至少为一，未归一亏损至少为该单点的正常数，而方差至多 $C R^6$，故 $D_R\gtrsim R^{-12}$。这使 $x_R\lesssim D_R^{1/12}$。由[前两条边缘估计 (4)](../meeting/sets.md#同图的多条桥近似延拓前两条)，$Q$ 两个单边缘的乘积在 $E_R$ 上的质量至多 $P(E_R)+C\sqrt d$。压到二值事件计算相对熵即得 (3)。

在本节，若直接假定[两组估计的 (1) 和有界的 $\mathcal J(h)$](groups.md#范围和结论)及可积纪录，只要求较大窗 $D_R$ 充分小，同一证明也给 (3)。不需对其余极限或其它半径作 Wick 假设。

## 同图增益的剩余量

用[给定访问集合再读一位](bit.md#先给定两份完整访问集合)及[配分差](../meeting/pressure.md)的记号，$K$ 为全图真实共同点数，$V$ 为径向费用，$W_{\rm part}$ 表示方向配分的对数差，与磁场反设 W 区分。$\mathcal F$ 取两步列，或再给出第一条桥的全部时间。$A_{\mathcal F}$ 是独立律给定资料后的可行概率的负对数，$B_{\mathcal F}$ 还在可行域积分 $e^{-V}$ 再取负对数。存在常数 $c_1,c_2,c_3>0$ 使
$$
 \boxed{\quad Q\left\{ E_R,\quad W_{\rm part}>
       \max_{\mathcal F}\max(B_{\mathcal F},A_{\mathcal F}+V)
                 +c_1 K+c_2\log(1/D_R)\right\}\ge c_3 .\quad}         \tag{6}
$$
事实上 $E_R$ 由两份完整集合决定，$\log[(1-d)Q(E_R)/P(E_R)]\ge \xi\log(1/D_R)-C$。在所引文末式中对两种资料取 $v=(\xi/2)\log(1/D_R)$，合并例外事件即可。因而这里只需在同图概率下将扣除上述可行性费用和 $c_1K$ 后的正部控制到 $o_{\Pr}(\log(1/D_R))$ 就有矛盾。尚未证明这个上界。

## 共同点少时必须出现多远的正增益

仍在 (3) 的子列上，记 $L=\log(1/D_R)$。以格图距离截断，$W_{\ne}^{(>M)}$ 代表[异点混合导数积分](../meeting/pressure.md#将正增益定位到不同格点)中只保留距离严格大于整数 $M$ 的和，保留各项符号。存在固定 $a,C_*,c>0$，在 $E_R$ 内一个 $Q$ 概率至少 $c$ 的子事件上，同时对所有满足
$$
             M\ge 1,\qquad M\le a\log\frac{L}{C_*(1+K)}
$$
的整数有
$$
 \boxed{\quad
 W_{\ne}^{(>M)} >
      \max_{\mathcal F}\max(B_{\mathcal F},A_{\mathcal F}+V)
           +c_1K+\tfrac12c_2 L+\sigma\sum_i t_i u_i .
       \quad}                                                       \tag{7}
$$
如果右端的半径限制小于一，(7) 对该样本没有要求。这里 $t_i,u_i$ 是两桥的实际时间，$\sigma>0$ 来自所引文 (8)。

确实，由[近点和 (6)](surgery.md#对配分增益的限制)取 $A$ 为第二桥的全访问集合，固定 $v$ 大到 $e^{-v}<c_3/2$。除去该项例外后，由异点导数的一致上界，同时对所有 $M$ 有
$$
       |W_{\ne}^{(\le M)}|\le C e^{\lambda M}(K+v).
$$
取 $a=1/\lambda$，$C_*$ 足够大，则允许范围内的右侧至多为 $c_2 L/2$。在 (6) 的事件中应用同点负项的上界，得 (7)。此处不需要对随机选出的距离再付并集损失。

特别地，对每个固定 $0<\epsilon<1$，取 $M_R=\lfloor a\epsilon\log L/2\rfloor$，则大半径上
$$
 Q(E_R,\ K>L^{1-\epsilon})+
 Q(E_R,\ K\le L^{1-\epsilon},\
          W_{\ne}^{(>M_R)}>c_2 L/2)\ge c .
$$
首项所涉及的大量真实共同点还会被[一位报告](bit.md)读到。若 $K/L\to0$ 依概率成立，则 (7) 要求的距离上限在上述子事件上依概率趋于无穷。未证明这种小共同点条件，也未证明远项有排除 (7) 的上界。
