# 首单态标量与真应力的一阶互换

**研究推导，待复核。** 取三维最近邻临界自由 XY 的一个共形不动磁聚点。$\varepsilon$ 是[首个非真空单态](../oddgain/simple.md)的实单位初级，能量 $d\in(1,3)$，$T$ 是真应力，$Z$ 是能量三、内部及空间全正交不变的实初级。本页讨论无权积分，不预设有真实可微场族。只需这一个固定场，亦无须[磁对双端的带间上盖](blocks.md)。

## 结论

记 $M$ 为本场点矩，$F$ 为只含 $\varepsilon,T$ 的互离点词，$n_\varepsilon,n_T$ 计枚数。按初级球图定标无穷远，置
$$
 \begin{aligned}
   \kappa&=\langle Z(e)\varepsilon(0)\varepsilon(\infty)\rangle ,
                                                    \qquad |e|=1,\\
   \delta(F)&=\lim_{\rho\downarrow0}\left[
        \int_{\operatorname{dist}(y,F)>\rho}
                                 \langle Z(y)F\rangle\,d^3y
           -4\pi\kappa n_\varepsilon M(F)\log(1/\rho)\right]
                +(b_\varepsilon n_\varepsilon+b_T n_T) M(F) .
 \end{aligned}                                                     \tag{1}
$$
下列三项等价。

* 存在实数 $b_\varepsilon$ 使所有纯 $\varepsilon$ 词的 (1) 为零。
* 存在实数 $b_T$ 使所有纯 $T$ 词的 (1) 为零。
* $\kappa=0$ 且取 $b_T=b_\varepsilon=0$ 时全部混合词的 (1) 为零。

前两项各自的常数必为零。此时[应力二点的一阶系数 (2)](coefficient.md#结论)给出整份 $\langle Z T T\rangle=0$。故无权响应以纯 $\varepsilon$ 为输入时，[应力单对判据](linearward.md#仅余两端的一项图估计)仍然可用。这里没有从这些无权响应单独推出 $Z=0$。

还有有限阶版本。取一份球内纯 $T$ 词对 $\varepsilon$ 的投影非零，设它有 $p$ 枚应力。由[应力词稠密性 (1)](double.md#结论)这样的有限 $p$ 存在。对固定 $Z$ 有如下蕴含，结论中两种常数均取零。

* 纯 $\varepsilon$ 的 (1) 直到 $N\ge4$ 阶为零，则 $n_\varepsilon+2n_T\le N$ 的 (1) 皆为零。
* 纯 $T$ 的 (1) 直到 $N\ge2p$ 阶为零，则 $p n_\varepsilon+n_T\le N$ 的 (1) 皆为零。

## 边项与两个极系数

在 $\varepsilon$ 孔，真空系数因 $d\ne3$ 为零，随后的首层只有 $\varepsilon$，故短对的不可积项只有 $\kappa r^{-3}\varepsilon$，余项为 $O(r^{-3+\gamma})$，某 $\gamma>0$。这是在固定外球留缓冲后按态范数成立的界。应力孔则用[短边及角平均 (2)–(3)](detect.md#固定场的应力短边)。故 (1) 存在。纯 $\varepsilon$ 二点响应在两个距离都为零就给 $\kappa=0$，由[换图式 (2)](boundary.md#欧氏有限部)同样的长度对数。此时 $\langle Z\varepsilon\varepsilon\rangle$ 恒零，故 $b_\varepsilon=0$。纯 $T$ 二点响应为零则 $b_T=0$，由[两孔的有限部](coefficient.md#两个小孔的有限部为零)。

在没有对数的表上，(1) 是原有初级权下的共形协变核。固定 $q\in(0,1/16)$，用[圆柱两端的公式 (3)](sew.md#一段圆柱的两端)，将该页的 $u_F$ 中接触常数取零。$F,G$ 为球内词，记 $f=[F],g=[G]$。取径向能量 $\lambda$，记其投影为 $E_\lambda$，逆 $Q_\lambda$ 在正交补上为 $(D-\lambda)^{-1}$，在该层为零。定义
$$
       f_\lambda=E_\lambda f,\qquad
       b_\lambda(F)=E_\lambda(u_F+B_0 Q_\lambda f).
$$
于是 $\delta((\mathscr D_{qe^{-t}} F)(\Theta\mathscr D_q G))$ 的 Laplace 变换在 $s=-\lambda$ 处，二阶和一次极系数依次为
$$
        (B_0 f_\lambda,g_\lambda),\qquad
        (b_\lambda(F),g_\lambda)+(f_\lambda,b_\lambda(G)).
                                                                    \tag{2}
$$
应力和标量的孔取各自上述界，故允许混合词。内端 $F$ 亦可为单枚放在球心的初级，外端 $G$ 仍避开球心。内段按半径切开伸缩时，球心孔始终在内段，有限部没有伸缩对数。纯应力表上的 (2) 在尚未确定 $\kappa$ 时也可直接使用。

## 用一端把一枚点插入换出

设目标初级 $a$ 为 $T$ 或 $\varepsilon$，取相应 $(\lambda,j)=(3,2)$ 或 $(d,0)$，令 $V$ 是单态空间该能量和自旋的子空间。它恰是这一份初级。对 $T$，初级重数按[守恒场的筛选](../oddgain/conserved.md)，后裔只能来自能量一的单态标量或能量二的单态矢量，两者皆无。

当 $a=T$ 时，源词取两枚 $\varepsilon$。其在 $V$ 上的投影非零可取，由[非零平移 Ward (1)](neutral.md#一枚非恒定单态标量读出真应力)。当 $a=\varepsilon$ 时，源词取结论中的 $p$ 枚 $T$。均可避开球心。旋转这份源词并取线性组合，得一族 $F$，使 $f_\lambda$ 和 $b_\lambda(F)$ 都只在 $V$，且 $f_\lambda$ 张满 $V$。具体先对共同旋转取自旋 $j$ 的 Haar 投影，再取旋转张成。因只需作用在有限维的两份能层，投影也可写成有限个旋转的线性组合。$b_\lambda$ 对旋转等变，因所有孔与两端切面都是圆球。

两端都用这族源词时，假设中的阶数足以使 (2) 全零。于是 $B_0$ 在 $V$ 上的压缩为零，且 $b_\lambda(F)=L f_\lambda$，其中 $L$ 是 $V$ 上反对称矩阵。确实 $f_\lambda=0$ 时代入 (2)，变动对端即可得 $b_\lambda(F)=0$。旋转等变迫使 $L$ 为零，因为 $V$ 是一份实标量或一份实对称无迹二阶张量。对 $a=\varepsilon$，此时
$$
                0=(\varepsilon,B_0\varepsilon)
                              =4\pi q^{2d}\kappa ,
$$
遂允许在外词中加入 $\varepsilon$ 而不引进对数。

现在任取外端 $G$。若与上述一族源词 $F$ 配对的响应均为零，(2) 就说 $b_\lambda(G)\perp V$。将内端换成单枚 $A=a(0)$，取任一极化。因 $[A]\in V$，有 $Q_\lambda[A]=0$，且
$$
                           b_\lambda(A)=0 .
$$
后一式可在 $u_A$ 的积分中逐半径查看。每一球面的能量 $\lambda$ 项是 $V$ 中的向量，因球面平均保持自旋。与同层配对恰由 $B_0$ 在 $V$ 的压缩给出，故在取有限部以前已为零。于是 $(A,G)$ 的一次极系数为零。另一方面
$$
       \delta\big((\mathscr D_{qe^{-t}}A)(\Theta\mathscr D_qG)\big)
                   =q^\lambda e^{-\lambda t}
                                  \delta\big(A(\Theta\mathscr D_qG)\big).
$$
这一个留数已读出全部右端，不需要对其它能级的留数求和。因此右端为零。任意指定的外表只须先平移及放大，使活动点在零且其它点位于半径 $1/q$ 之外，便可这样取 $G$。这证明了换出一枚目标初级的规则。

从纯 $\varepsilon$ 开始，换出一枚 $T$ 花两枚 $\varepsilon$。从纯 $T$ 开始，换出一枚 $\varepsilon$ 花 $p$ 枚 $T$。在各自的总阶数限制内，按目标初级的枚数归纳，得两项有限阶断言和全部等价。
