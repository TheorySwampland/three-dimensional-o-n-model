# 按普通单位控制同图两条桥在小盒平均后的相遇

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[周期磁化率端点和选态](../meeting/README.md)。沿用[访问集合](../meeting/sets.md)的同窗 $f$、分离盒 $I$、可积二荷纪录及子列。以下结果不需要 Wick 反设。按单色方差归一，普通桥的实际时间和访问数分别记为 $T_i^a$ 与 $I_i^a=\mathbf1_{\{T_i^a>0\}}$，桥号 $a=1,2$。$\Pi_2$ 是同图指定配对未归一律，质量 $1-d$，其中 $d$ 是同窗四点亏损。$Q$ 是归一后的同图概率，$P$ 为独立单桥的乘积概率。

写 $g=g_R=\nu(z_0\bar z_{Re_1})$，$b=b_R=\sqrt{\nu(z_0^2\bar z_{Re_1}^2)}$，$z=s^1+\mathrm i s^2$，$\kappa=N/2$，假设 $b_l\lesssim (R/l)^\rho b$ 对 $1\le l\le R$ 成立，$1<\rho<3/2$。由[同指数的普通增长 (4)](../../discovery/tilt/leg.md#普通点的高阶预测和差分)，$g_l\lesssim(R/l)^\rho g$。先固定 $R$，取依赖 $R$ 的充分大偶周期体积。

## 任意配对的盒平均

设 $\lambda$ 是 $(RI\cap\mathbb Z^3)^2$ 上的任意概率表，两边缘的最大原子均至多 $C_0 R^{-3}$。对任意整数 $p\ge1$，有
$$
  \boxed{\quad
  \int\left(\sum_{i,j}\lambda_{ij} I_i^1 I_j^2\right)^p d\Pi_2
                  \le C^p(p!)^4 g^{2p}.
        \quad}                                                       \tag{1}
$$
常数可依赖 $C_0$。这允许取完全对角、同一小盒内均匀配对、以及确定性平移后配对。只用时间时，$0\le T_i^a\le I_i^a$ 直接给相同上界。该估计与[同图逐格时间相遇](../../symmetric/shared.md#共同预算下的高阶上界)的区别在于两条桥用的标记表可以完全错开，并允许只看访问指示。对逐格时间，该文阶乘幂更好。

对二进边长 $h\ge 1/R$ 及与 $I$ 相容的格盒划分，取 $H_a(x)=I_i^a/[(\kappa+1)b]$ 于格胞 $R^{-1}(i+[0,1)^3)$ 上。写 $P_h$ 为各盒内平均，
$$
              S_h=\langle P_hH_1,P_hH_2\rangle_{L^2(I)},\qquad
              S=S_{1/R},\qquad \zeta=\min(1,b/g).
$$
第一点均匀取在 $RI$，第二点在其所在的 $h$ 盒内均匀独立取，得
$$
           \|S_h\|_{L^p(Q)}\lesssim p^4\zeta^{-2} .                 \tag{2}
$$
这里 $\Pi_2$ 总质量至少 $1/3$。换算时 $\sum\lambda_{ij}I_i^1I_j^2$ 正好是 $S_h(\kappa+1)^2 b^2/|I|$，$|I|$ 是宏观体积。

## 先处理两张不必相同的标记表

先证一个关于时间的逐表上界。令
$$
       D_{ij}=\min(1,(1\vee|i-j|_\infty)/R),\qquad
       L_\sigma(\mathbf i)=\prod_{a=1}^{p-1}
                      D_{i_{\sigma(a)},i_{\sigma(a+1)}}^{-s}
$$
其中 $\rho<s<3/2$ 固定。对任意两张各 $p$ 枚标记的表 $\mathbf i,\mathbf j$，
$$
   \int\prod_{a=1}^p T^1_{i_a}T^2_{j_a}\,d\Pi_2
       \le C^p (p!)^2 g^{2p}
                \sum_{\sigma,\tau\in\mathfrak S_p}
                       L_\sigma(\mathbf i)L_\tau(\mathbf j).
                                                                        \tag{3}
$$
先在每条桥内分别合并重复点，时间幂至多一次时间。两张合并表的长度之和记为 $l\le2p$，同一位置在两张表中都出现时仍计两次。逐桥把时间乘积分成按切口次序计的质量，固定一种次序组合，记质量为 $M$。

在两表并集的互异位置按[有限点集的随机角度 (1)](../../symmetric/angle.md)取垂直于第一实轴 $e$ 的单位向量 $u_i$。先把位置除以 $R$ 再缩小固定倍率，所用互异点距离与 $D_{ij}$ 可比。置 $v_i=e+\mathrm i u_i$，$p_{ij}=v_i^{\mathsf T}v_j=1-u_i\cdot u_j$。对 $i\ne j$ 有
$$
  \mathbb E_u\log p_{ij}\ge s\log D_{ij}-C,\qquad
  \mathbb E_u\sum_{i\ne j}p_{ij}D_{ij}^{-\rho}\lesssim l^2 .
$$
第一式用该文 $H_{ij}\le 1+C D_{ij}^{-s}$。并集只有一点时任取 $u_i$，无异点边。

记 $X=s^1$，取实窗 $f$ 已按 $\langle X_f^2\rangle=1$ 归一，令
$$
       F=X_f+g^{-1/2}\sum_i v_i\cdot s_i,\qquad
       A=\langle F^2\rangle/2 ,
$$
其中只在并集上各求和一次。由普通增长、轴向支配及[分离于端窗的二点上界](../../symmetric/exponential.md#设定和结论)，$\mathbb E_u A\lesssim l^2$。同点收缩为零，故不用对同点付 $g^{-1}$。由[复零向量的单参数估计](../../symmetric/exponential.md#给每种访问次序自己的边权)，
$$
            [t^{2l+4}]\langle e^{tF}\rangle
                        \le A^{l+2}/(l+2)! .
$$
所有收缩非负。保留四枚 $X_f$ 和每枚标记各两根 $v_i$ 腿。一个位置在两桥出现时保留四根腿，并取每条桥各一枚切口的项。[同图指定次序的切口](../../symmetric/shared.md#共同预算下的高阶上界)给
$$
      M\,\prod_{(a,b)}p_{ab}
          \le C^l g^l A^{l+2}/(l+2)! .
$$
乘积只沿两张合并表各自的相邻次序，端窗与标记的收缩均为一。每位置只付至多 $4!$ 的系数，因此常数可取 $C^l$。当 $M>0$ 时取对数，对角度平均，用 $\mathbb E_u\log A\le\log\mathbb E_u A$，再还原指数。有
$$
        M\le C^l l!\, g^l\prod_{(a,b)} D_{ab}^{-s}.
$$
将每个合并点的旧编号按原编号依次紧挨放回。每添一枚，右边新增因子 $g R^s$ 有正下界，因为 $g\gtrsim R^{-\rho}$。各次序组合得到不同的排列对，且 $l!\le 4^p(p!)^2$。对全部次序求和得 (3)。

## 去掉时间并对位置求和

使用[给定访问集合的停留次数界](surgery.md)。给定两份完整访问集合，在任一被报告的位置，停留总次数的条件期望有统一上界。这里不需要多点联合指数矩。确实，先固定两条步列，在 $i$ 的两份停留次数为 $n,m$。固定其余点时间后，$i$ 处两时间与余量的分配相对于 $\operatorname{Dirichlet}(n,m,\kappa)$ 有一致有界密度，零次的一项删去，见[给定步列后的时间](../meeting/pressure.md#先给定步列)。若 $n>0$，第一份时间负对数的条件均值至多 $C(1+\log(n+m))$。例如用独立 Gamma 的比表示 Dirichlet，分子形状 $n$ 可从下以一个指数变量控制，分母对数用 Jensen。给定完整访问集合再平均，得到每次被报告的 $-\log T_i^a$ 条件均值至多 $C$。

只在表中各个访问都发生的集合对上，对全部 $2p$ 个对数之和用 Jensen，得到
$$
     \int\prod_a I^1_{i_a}I^2_{j_a}\,d\Pi_2
            \le C^p\int\prod_a T^1_{i_a}T^2_{j_a}\,d\Pi_2 .
$$
现在独立按 $\lambda$ 抽 $p$ 对位置。由 Cauchy，
$$
 \mathbb E_{\lambda^{\otimes p}}[L_\sigma(\mathbf i)L_\tau(\mathbf j)]
    \le \sqrt{ \mathbb E_{\lambda^{\otimes p}}L_\sigma(\mathbf i)^2
                     \,\mathbb E_{\lambda^{\otimes p}}L_\tau(\mathbf j)^2 }
    \le C^p .
$$
每一张表单独是独立同分布的点，沿排列从末点逐次积分，每一步付
$\sup_i C_0 R^{-3}\sum_{j\in RI}D_{ij}^{-2s}\le C$，因为 $2s<3$。不需要两张表之间独立。用 (3) 并支付 $(p!)^2$ 种排列对，得 (1)。

## 单窗亏损给出的显式稀有事件

用 $x=d+R^{-1}$，置
$$
          \eta=\frac{\zeta^2}{(1+\log(1/\zeta))^4}.
$$
有固定 $c,\xi>0$，使 $x$ 充分小时，取 $h$ 为 $x^{1/16}$ 向上取到二进数，事件 $E=\{S_h-S>c\}$ 满足
$$
   \boxed{\quad
       P(E)\le C x^\xi,\qquad Q(E)\ge c\eta,\qquad
       I_Q(D_1;D_2)\ge c\eta\log(1/x)-C .
        \quad}                                                       \tag{4}
$$
$D_1,D_2$ 是两份在 $RI$ 内的访问集合。令 $\gamma$ 为[访问集合的式 (3)](../meeting/sets.md#把停留时间换成访问指示)中的指数。由该式和[同图多桥平均的式 (5)](../meeting/sets.md#小亏损与有界二阶密度不相容)，有
$$
     \mathbb E_Q(S_h-S)\ge 2c_0,\qquad
                   \mathbb E_P(S_h-S)^2\le C h^{2\gamma}.
$$
选门槛 $c_0$，独立概率按二阶矩估计，$\xi=\gamma/8$。同图下由 (2) 得对任意整数 $p\ge2$，
$$
    c_0\le\mathbb E_Q[S_h\mathbf1_E]
                   \le C p^4\zeta^{-2}\,Q(E)^{1-1/p}.
$$
取 $p=2+\lceil\log(1/\zeta)\rceil$ 得 $Q(E)\gtrsim\eta$。必要时减小事件门槛使两处常数都取 $c$。由[多桥边缘界 (4)](../meeting/sets.md#同图的多条桥近似延拓前两条)，$Q$ 的两份集合边缘之积给 $E$ 的概率至多 $C(x^\xi+\sqrt d)$。把互信息压到该二值事件即证末式。

还可量化[两种资料下的配分增益](../meeting/sets.md#在多少相遇损失之外还要多少增益)。沿用该处的 $W,V,A_{\mathcal F},B_{\mathcal F}$，若 $\eta\ge C_* x^\xi$，取
$$
       v=\log\frac{\eta}{C_*x^\xi}.
$$
$C_*$ 取固定充分大时，有
$$
     Q\left(E,\quad W>v+\max(B_{\mathcal F},A_{\mathcal F}+V)
            \text{ 对两种资料均成立}\right)\ge c'\eta .
$$
因为四个下尾的总质量至多 $C e^v P(E)$。特别当 $b/g$ 有正底而单窗 $d\to0$ 时，互信息至少按 $\log(1/x)$ 增长，且同量级的额外增益在固定正概率下是必须的。$b/g\to0$ 时 (4) 有损失，[Wick 反设下的定性结论](../meeting/sets.md#结论)在这种情形仍有其独立作用。
