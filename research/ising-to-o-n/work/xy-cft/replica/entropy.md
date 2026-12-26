# 给定三字母后可以按二荷以上的概率用整壁换整盒

**条件定理，研究推导待复核。** 沿用[移动盒三字母](block.md)的 W、H、三维最近邻自由 XY、$\beta_\chi$ 及 $s,R,N,A,X,Z$，取 $N=R/s\ge R^\sigma$，$\sigma>0$ 固定。把外表 $Z$ 缩为 $\partial Q_R$。内表 $A$ 是 $Q_s$ **全部真角**。条件变差改用平方 Hellinger 距离
$$
               H^2(P,Q)=\int(\sqrt{dP}-\sqrt{dQ})^2 .
$$
每个有限正测度对都用这一定义，不另除以二。

## 结论

置
$$
          \alpha=D_2-2\Delta,\qquad e=D_2-\Delta,\qquad
       \eta=\frac{\alpha}{1+e},\qquad
       \delta_0=\frac{\alpha(1-e)}{1+e}>0,\qquad
                  l=\lfloor sN^\eta\rfloor .
$$
正号由 $\Delta>1/2$ 和 $2\Delta<D_2<3/2$。改用这个 $l$，按[内层校正](block.md#只在可逆处校正)用 $X$ 和 $Q_l$ 内一枚磁窗抽 $Y$。仍有逐点 $|3W_i-1|\le\epsilon$，$\epsilon>0$ 任意固定且小于 $1/2$。对每一字母和固定 $1\le p<\infty$ 有
$$
 \boxed{\qquad
 \left\|H^2\big(\mathcal L(A\mid Z,Y=i),\mathcal L(A\mid Y=i)\big)
                              \right\|_{L^p(\mu(\cdot\mid Y=i))}
                    \le N^{-D_2-\delta_0+o(1)} .
 \qquad}                                                            \tag{1}
$$

固定 $0<\delta<\delta_0$ 与 $J>0$。令 $T,H_0$ 为任意外部资料，要求给定 $Z,Y=i$ 后与 $A$ 独立。同一匹配试验中有
$$
 \boxed{\quad
       I(A:T\mid H_0,Y=i)\le N^{-D_2-\delta}
                  I(Z:T\mid H_0,Y=i)+O_J(N^{-J}) .
 \quad}                                                             \tag{2}
$$
不要求历史密度比有界或历史只取有限个值。任何给定 $Y$ 后只读 $Q_{R-1}$ 外真场的联合处理均可用作 $T,H_0$。若目标是一张额外内表报告，允许用依赖 $H_0,Y$ 的任意私有通道从 $A$ 抽取，左边换成这张表仍成立。因而以独立概率 $N^{-D_2-\delta}$ 增读整壁，遗漏时只读空符号，可以在所示加法误差内支配增读整盒的互信息。

## 反号偶表的平方 Hellinger 距离有所有固定阶

先只假设 H。取半径 $r$ 的格盒，将其中全部真角模去共同反号，按盒心坐标读取。$\nu$ 是全格的该表边缘，$\nu_{x,W}$ 是给定外壁 $W$ 时盒心在 $x$ 的条件律。对 $W=\partial Q_L$，全格下有
$$
           \left\|H^2(\nu_{0,W},\nu)\right\|_p
                       \le C_p(r/L)^2,\qquad L\ge4r.               \tag{3}
$$
指数二有少量余地。先用[共同反号商的互信息](../risk/flags.md#两端真角的互信息和半周商)，取
$$
                   2<\beta<\min(4\gamma,3)
$$
其中 $\gamma>1/2$ 是该文指数。若 $n\ge4r,\ x\in Q_n$，相对于 $W_n=\partial Q_{2n}$ 和同一 $\nu$，有
$$
                        E H^2(\nu_{x,W_n},\nu)\le C(r/n)^\beta
$$
在全格和 $Q_{128n}$ 自由图中都成立。确实用本图的真边缘时由 $H^2\le D$ 及上述互信息得到，固定小倍率直接用二。两图边缘的平方 Hellinger 距离由[外图比较 (1)](../risk/affinity.md#自由外图对整张真角表的平方-hellinger-损失)在同一幂内，取三角不等式即可。条件核在两图上相同。

作位置平均
$$
 F_n=(n/r)^\beta\,|Q_n|^{-1}
                \sum_{x\in Q_n}H^2(\nu_{x,W_n},\nu).
$$
按[同一张壁的递归](../channel/power.md#先控制给定同一张壁后整组位置的和)，$E\exp(cF_n)\le2$，$c>0$ 与 $r,n$ 无关。说明更换所用量的部分。对固定大整数 $K$，$n\ge16Kr$ 时取 $m=\lfloor n/K\rfloor$，用至多 $C K^3$ 个中心间距至少 $m$ 的平移 $Q_m$ 覆盖 $Q_n$，中心在 $Q_n$ 内。以 $F_{m,j}$ 记各盒用自己外壁算出的量。对给定 $x$，条件律是对应小壁条件律再给定大壁的平均。平方 Hellinger 距离关于第一份测度凸，故
$$
           F_n\le E\!\left[C K^{\beta-3}\sum_j F_{m,j}
                                                   \,\middle|\,W_n\right].
$$
按固定颜色数分开子盒，使同色的 $128m$ 参考盒互离。两种母图的同色记录都由[多盒删边](../smoothing/sum.md#两个比较)在代价 $C_K$ 下以这些参考盒乘积支配。由 Jensen 和颜色间的 Hölder，取 $K$ 充分大，若两种图的上一层均有 $E e^{cF_m}\le2$，则 $E e^{2c F_n}\le C_K$。后者常数与 $c$ 无关。先按 $E F_n\le C$ 选取固定大高度截断，使该高度以上的 $E e^{cF_n}$ 由 Cauchy 控制在 $1/2$ 内，再选 $c$ 充分小使截断部分至多 $3/2$，并包含 $n<16Kr$ 的平凡起点，归纳即得。

从平均回到中心要先逼近**测度**。固定小 $\xi>0$ 使 $(1-\xi)\beta>2$，置 $m=\lfloor L(r/L)^\xi\rfloor$。只须处理 $L/r$ 足够大。取整数 $k>2p/\xi$，$P$ 为按 $Q_m$ 均匀平移的算子，$K=1-(1-P)^k$，$c_x$ 为其卷积权。有 $\sum c_x=1$，$|c_x|\le C_k m^{-3}\mathbf1_{Q_{km}}(x)$。由[空间差分的一阶矩 (2)](../channel/spacing.md#完整包围外部下真盒位移的全阶尺度界)的零指数行，在固定 $W$ 的条件测度上
$$
   E\left\|\nu_{0,W}-\sum_x c_x\nu_{x,W}\right\|_1
                        \le C_k(m/L)^k .
$$
确实 $(1-P)^k$ 先平均 $k$ 枚平移差，每一枚沿三个坐标展开为 $O(m)$ 个单位差，所有中心均在 $Q_{L/8}$。模去共同反号只会缩小变差。变差还有逐点上界 $C_k$，故其 $p$ 阶范数至多 $C_k(m/L)^{k/p}$。

对任意概率 $P_0,P_x$ 及 $\nu$，同样的有号权满足
$$
  H^2(P_0,\nu)\le C_k\left(
        \left\|P_0-\sum c_xP_x\right\|_1+
                    \sum |c_x| H^2(P_x,\nu)\right).
$$
按共同支配测度取密度，以 $a$ 表参考密度，$q_x$ 表各被测密度。用 $D=\sum |c_x|(\sqrt{q_x}-\sqrt a)^2$，则
$|\sum c_x q_x-a|\le C_k(D+\sqrt{a D})$。
对 $a>0$，函数 $\min(|z-a|,(z-a)^2/a)$ 在实线上有 Lipschitz 常数二，在非负轴与平方根差的平方等价。代入上界，该函数在 $z=\sum c_x q_x$ 处至多 $C_k D$。$a=0$ 直接用绝对值，积分即得。

对右端的和，先看 $W_{km}$，再给定 $W$，按凸性和 $F_{km}$ 的矩，其 $p$ 阶范数至多 $C_{p,k}(r/m)^\beta$。加上前项即得 (3)。这里没有要求平方根密度对位移具有高阶差分。

## 先保留完整首荷，再对字母取条件

回到 W、H。取 $D=Q_l$，按[逐外表首荷估计](block.md#逐外表控制首荷主积)的记号，用 $q=d\mu_{D\mid Z}/d\mu_D$ 和 $\rho$ 表其共同转角零频。写
$$
                 q'=1+2\Re(h_l g(Z)).
$$
这是非负均值一密度，充分大时逐点在 $[1/2,3/2]$ 内。则
$$
       \big\|H^2(q\,d\mu_D,q'\,d\mu_D)\big\|_{L^p(\mu_Z)}
                              \le N^{-2e(1-\eta)+o(1)}.             \tag{4}
$$
证明如下。由 $|k_j|\le\rho\tau_j$ 及 $\tau_1\to0$，有 $q\ge\rho/2$。故平方根差的平方至多 $C |q-q'|^2/(1+\rho)$。先对 $D$ 的根角用 Parseval。零频项至多常数乘 $H^2(\rho\,d\mu_D,d\mu_D)$，它是先取反号偶表再忘掉共同转角的损失，按 (3) 至多 $C_p(l/R)^2$ 于所取范数。首荷项由[带 $\rho$ 分母的上界 (4)](block.md#逐外表控制首荷主积)及该处分母外因子的全部固定阶，至多
$$
        C\,\frac{\tau_2(l,R)}{\tau_1(l,R)^2}
                       \|1-v_0/K\|_p
          \le R^{o(1)} (E_{l,R}/C_{l,R})^2 .
$$
其余项按 $|k_j|\le \rho\tau_j$ 及 $\int\rho\,d\mu_D=1$，逐外表至多 $C\tau_2(l,R)^2$。合并即得 (4)，因 $e<1$。

校正依旧用[内层矩阵及例外集](block.md#只在可逆处校正)。这次在估计 $D_0$ 时，$h_l U^\mathsf T$ 只读 $Q_{\lfloor l/4\rfloor}$ 外，模不超过 $R^{o(1)}C_{l,R}$，且关于反号为偶。条件均值与无条件均值之差的平方平均至多
$$
                  R^{o(1)} C_{l,R}^2 (s/l)^2 .
$$
的确把所用外部表模去共同反号，由[反号偶表的互信息 (1)](../risk/flags.md)给出两端的互信息至多 $C(s/l)^2$，再用 Pinsker。其余各项照旧，从而
$$
     \mu(D_0)\le N^{-2\eta+o(1)},\qquad
        |r_i|\le C T\mathbf1_{D_0},\qquad
        T=C_\epsilon\tau_1(s,R)\le N^{-\Delta+o(1)}.                 \tag{5}
$$

在 (4) 的两测度都乘 $W_i$，只保留 $A$，平方 Hellinger 距离不增。由[校正等式 (6)](block.md#只在可逆处校正)，第二份在 $A$ 的密度为
$$
             (1+2\Re(v_i g(Z)))\,q_i+ 2\Re(r_i g(Z)).
$$
去掉末项的平方 Hellinger 代价至多 $C T^2\mu(D_0)$，因第一项有固定正下界。剩余测度归一化后正是给定 $Y=i$ 时的 $A$ 律。两份质量均有固定正下界，归一前后距离上界只变固定倍数，这可对平方根向量直接用三角不等式。$Z$ 也可换成给定 $Y=i$ 的律。用
$$
        2e(1-\eta)=2\Delta+2\eta=D_2+\delta_0
$$
即得 (1)。

## 在所有好输入上同时比较相对熵

取 $\delta<\delta'<\delta_0$。若 $Z$ 在 (1) 中的平方距离大于 $N^{-D_2-\delta'}$，称为坏。按任意高固定矩，在给定 $Y=i$ 下的坏概率小于任意固定负幂。对好输入，令 $P_z$ 表给定 $Z=z,Y=i$ 的内端核。任意两个好输入有
$$
                   H^2(P_z,P_{z'})\le 4 N^{-D_2-\delta'}.
$$
以下给出对任意只取好输入的概率 $\pi$ 的比较。对满足 $(\pi P) f=0$ 的实函数 $f$，
$$
 \begin{aligned}
    \operatorname{Var}_\pi(P_z f)
       &=\tfrac12\iint |P_z f-P_{z'}f|^2d\pi(z)d\pi(z')\\
       &\le \iint H^2(P_z,P_{z'})(P_z f^2+P_{z'} f^2)
                                               d\pi(z)d\pi(z')\\
       &\le 8 N^{-D_2-\delta'} \operatorname{Var}_{\pi P}(f).
 \end{aligned}
$$
第二步对平方根之差与和作 Cauchy。对偶给 $\chi^2(\lambda P\Vert \pi P)\le 8N^{-D_2-\delta'}\chi^2(\lambda\Vert\pi)$。这也控制相对熵。在路径 $\pi_t=(1-t)\pi+t\lambda$ 上，对 $0<t<1$ 用上述二阶算子界，输入零均值函数为 $d(\lambda-\pi)/d\pi_t$。按 $1-t$ 的权积分即得相对熵比较，因为
$$
   D(\lambda\Vert\pi)=\int_0^1(1-t)
                 \int \left|\frac{d(\lambda-\pi)}{d\pi_t}\right|^2
                                                           d\pi_t\,dt ,
$$
可逐点对 $x\log x$ 用二阶积分余项验证。$\delta'-\delta$ 足够吸收常数。

在 (2) 左边先再给出是否为坏，增加这一位只须付坏概率的二元熵。在好事件内逐 $H_0$ 用上段于给定和不给定 $T$ 的输入律，再平均。给定好坏位后的输入互信息按链式不超过原有输入互信息。坏事件上，任一 $P_z$ 相对 $A$ 的积 Haar 概率有 $e^{C s^3}$ 的上界，由原格有限能量和 $W_i$ 的两面界得到。故任意输入律下的输出互信息至多 $C s^3$，乘坏概率仍小于任意固定负幂，因为 $N\ge R^\sigma$。这证明了 (2)。

若外层输入另行重权，证明仍给同一乘法项，加上重权后的坏概率乘 $C s^3$ 和该概率的二元熵。所用角核必须仍是这里的 $P_z$。特别当同一层有若干这样的试验，且每张表的新增内端或外壁资料都在其它试验的大盒以外时，可依次比较，保留全部三字母和先前已经替换的表。每一步其余资料都属这一张表的外部，故 (2) 只在加法余项上按试验数求和。跨入当前保护壳的旧报告会改变 $P_z$，不能直接据此作多层代换。
