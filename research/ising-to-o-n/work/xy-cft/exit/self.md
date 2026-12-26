# 从全部粗报告差到有限表及字典序尾条件的障碍

**此页的一场条件在所列几何中不可能成立。** [字典序首行下界](../isolation/line.md)给出 $E_P(M,T)\gtrsim T^{1/4}M^{1-4\Delta_P}$，在本文尺度上趋于无穷。压缩计算保留作换用[双侧真条件](turn.md)时的目标，特别是只要另行取得式 (3)、(7) 和式 (8) 第一个等号，便能沿用有限表吸收及分层。

**条件定理，待复核。** 在三维自由 XY 的共形聚点间，以下去掉[短表比较](../isolation/short.md#输入)中比较两模型的那一项。条件只涉及每个场自身的单位格报告、有限径向谱带及维数三的三点数。此处的字典序前提已被排除。

## 一场条件

取一族非高斯共形磁场聚点 $\mathcal S$，用同一固定光滑磁窗的方差一作单位，$1/2<\Delta_P<1$。假定每个 $P$ 的每个有界径向谱带有限维。取一枚固定的[再生窗](noisy.md#再生与噪声) $\psi$，阶数 $128$。各场只在自己的整数格上读
$$
             Y_i=\Phi(\psi(\,\cdot-i))+\xi_i
$$
的双分量，$\xi_i$ 独立标准高斯。在 $|i+u|\le T$ 列出的格上，按字典序读到 $i$ 时，长前史为已读全部，短前史为其中与当前格最大范数距离不超过 $M$ 的部分。设
$$
   E_P(M,T)=\int_{[0,1)^3}\sum_i
         \mathbb E_P H^2\left(
        \mathcal L_P(Y_i\mid Y_{<i}),\
        \mathcal L_P(Y_i\mid Y_{J_i})\right)du ,
$$
其中 $H^2(p,q)=\int(\sqrt p-\sqrt q)^2$。给下列简便充分条件，
$$
    E_P(M,T)\le C_{P,A} T^3 M^{-A}
         \qquad(1\le M\le T,\ A<\infty).                            \tag{1}
$$
每个 $P$ 有自己的常数。实际只须一个充分大而有限的 $A$，也只在一条幂次关系上使用，见末节。

若再有[维数三三点数的检测条件 (1)](../isolation/countable.md#从有噪格胞到任意秩等式场的可数性)，则 **$\mathcal S$ 至多可数**。即在每个基场的内部及全立方不变维数三态空间上，只要求
$$
       \big[\mathcal C_P(A,B,C)=0\text{ 对所有 } B,C\big]
                                  \Longrightarrow\mathcal V_P(A)=0.
$$
若整个实格距聚点集都在此族，便有全格距收敛和[任意确定正单位的非零子列分类](../normalization.md)。[一个局部单调量的极大点](../isolation/local.md)也可只用等号集合上的上述条件。下文的短表压缩和磁矩余量在使用三点数以前成立。

## 选定两场和尺度

先在同一基场 $P$ 和一列不同的 $Q\to P$ 上，取[细格解码](decode.md)的全部条件。末节说明如何仅由逐场前提在可数分层中取得这些条件。沿用
$$
       D=\sup_{m\ge1}m^{-a}H_m,\qquad \epsilon=D^{1/48},\qquad
       M=\lceil\epsilon^{-\kappa}\rceil,\quad L=\epsilon^{-1},\quad
                         \kappa a<\eta/100 .
$$
这里 $H_m$ 为两份在 $[-m,m]^3$ 整数格上报告的 Hellinger 距离。$a$ 取充分大的固定整数，见下文。令
$$
    d=\max_{0\le j\le l}|\delta_Q F_j|,\qquad
    \delta_Q=\mathbb E_Q-\mathbb E_P ,
$$
其中 $F_0,\dots,F_l$ 是[远端加表](far.md#增加严格收缩的坐标)对 $W^+$ 选的一组余弦，截止 $b=8$，$F_0$ 也参加最大值，不改变原来的方差单位。$W^+$ 在这张表的值唯一确定整个泛函。

由[单位格比较](../isolation/unit.md)，$D\to0$ 且 $D>0$。对任意充分小的固定 $\theta>0$，将证明
$$
              \boxed{\qquad D^{1+\theta}\le C_\theta d .\qquad}     \tag{2}
$$
允许常数依赖基场和 $\theta$。这里排除的是一个特定障碍，即主导的误差只在随 $Q$ 扩大的报告盒或极少数报告上出现。

## 以粗报告作检验

取使 $D=m^{-a}H_m$ 的最大位置。因 $H_m\le\sqrt2$，最大值达到，$a\ge1000$ 时对充分小 $\epsilon$ 有 $m\le\epsilon^{-1/20}$。在这些盒上还有
$$
                              H_m\le C\epsilon^{44}.                \tag{3}
$$
确实按[真前史 Hellinger (4)](../isolation/hellinger.md#从单步到整表)，细表两份联合律的距离在格移平均下至多
$$
             C\big(D\epsilon + \sqrt n\, H_M\big)
                      \le C' D\epsilon^{-3-\kappa a}.
$$
其中已用[解码的尾条件 (1)](decode.md#尺度和两种观测)及真实短条件的联合律界。从细表 $Y$ 同时送到 $AY+\xi$，距离只能减小。两端解码的误差（包括将第二场 $Q'$ 的单位恢复到 $Q$）至多 $C m^{3/2}(\epsilon^{128}+D|\log D|)$，由[解码的再生](decode.md#细格中解码粗表)和高斯平移即得。粗表的两律不依赖细表的格移，故有 (3)。

写 $p_m,q_m$ 为粗表的密度，取
$$
       \omega=H_m,\qquad
       f=\frac{q_m-p_m}{q_m+p_m},\quad
       G(v)=\mathbb E_Z f(v+Z),\quad F=G(S).
$$
$S$ 是粗表的真信号。$f$ 内部不变，$|f|\le1$，且
$$
     \omega^2
         \le\delta_Q F=\int\frac{(q_m-p_m)^2}{p_m+q_m}
          =\|f\|_{L^2(p_m)}^2+\|f\|_{L^2(q_m)}^2\le2\omega^2.        \tag{4}
$$
这正是[解码比较 (2)](decode.md#尺度和两种观测)需要的均方根，$D\le\omega\le1$。

## 负振幅变化只是再加独立高斯

令 $N_R(F)=\mathbb E_R S\cdot\nabla G(S)$，$R=P,Q$。对 $j=0,1,2$，$|v|\le2\epsilon^{10}$，有
$$
   \left|\left(\frac{d}{dv}\right)^j\mathbb E_R G(e^v S)\right|
                           \le C m^3\omega .                        \tag{5}
$$
先按给定信号的[高斯移位导数 (5)](broad.md#各环上的导数)估计，所得上界为
$$
  C(1+|S|^2)(1+|w|)^2 e^{|w|^2/2}
              \big(\mathbb E_Z |f(S+Z)|^2\big)^{1/2},
                         \qquad w=(e^v-1)S .
$$
每个分量次高斯矩有共同上界，故 $\mathbb E_R e^{c|S|^2/m^3}\le C$，只需 Jensen。由 $m\le\epsilon^{-1/20}$ 与 Cauchy 即得 (5)。

取 $v=-\epsilon^{10}$。两场从原报告同时作
$$
                    Y\longmapsto e^v Y+\sqrt{1-e^{2v}}\,Z'
$$
的同一随机映射，所得报告恰为 $e^v S+Z$ 的律。故两份新报告距离仍至多 $\omega$。此外对任意 $\theta>0$，
$$
              \|f(e^v S+Z)\|_{L^2(R)}
                         \le C_\theta \omega^{1-\theta}.
$$
给定 $S$，按高斯平移 $w$ 的密度和 $|f|\le1$ 用 Hölder，再由 $\mathbb E_R e^{C_\theta|w|^2}\le C'_\theta$，用 (4) 即得。于是两场的一阶导数差用负向单侧有限差分计算，按 (3)、(5) 有
$$
   |N_Q(F)-N_P(F)|
      \le C_\theta\epsilon^{-10} H_m\,\omega^{1-\theta}
                           +C\epsilon^{10}m^3\omega
      \le C'_\theta\epsilon^{10}m^3\omega^{1-\theta}.               \tag{6}
$$
这个步骤同时保留了检验的均方根和两份报告的距离。仅用粗检验在两场上的固定矩不能推出所需的增益。

## 撤回单位并吸收

对固定表的每项，按[单位格的固定窗比较 (2)](../isolation/unit.md#全部固定磁窗的粗误差)有
$$
        |N_Q(F_j)-N_P(F_j)|\le C D^{4/(a+4)}.
$$
第一次用到的 $Q'$ 是将 $Q$ 的振幅乘 $e^t$，$|t|\le CD|\log D|$。对 $R_F$ 的振幅 Taylor，基场一阶项因 $N_P(R_F)=0$ 消失。用 (5)–(6)、固定表的估计及[插值系数界 (1)](broad.md#插值与结论)，再加上[解码余项 (2)](decode.md#尺度和两种观测)，得到
$$
        |\delta_Q R_F|
            \le C_\theta D\epsilon^\rho m^B\omega^{1-\theta},
       \qquad
         \rho=\min\{\eta/4,\ 96/(a+4)\}>0 .                         \tag{7}
$$
$B$ 可固定在选 $\theta,a,\kappa$ 之前。事实上 (5)–(6) 仅用 $m^3$，粗检验的积分和远区界中 $m$ 幂只来自固定的支撑、低能截止及有限表。细格噪声的交叉项仅再多用 $m^3$。因此先取 $a>\max(1000,B)$ 可行。此后选 $\kappa$，再选 $0<48\theta<\rho/2$。

由 (4)、(7) 及 $F=R_F+\sum_j a_j(F)F_j$，
$$
         \omega^2\le C_\theta m^B\omega^{1-\theta}
                                  (d+D\epsilon^\rho).
$$
代入 $\omega=m^aD$，$a(1+\theta)>B$，得 $D^{1+\theta}\le C_\theta(d+D\epsilon^\rho)$。末项可以吸收，证明 (2)。这里没有从同一固定有限表预设对增长盒的任何逆估计。

## 固定磁矩的幂次余量

在固定支撑球和固定 $C^{128}$ 范数界内的复窗 $g$ 上，直接使用[真实短条件的展开](../isolation/short.md#平均短条件的使用)及[复振幅取系数](entire.md)。以 $D$ 作输入，取 $K=48,\gamma=1,k=128,b=8$，不必作空间平均。具体地，整表的 $u^2\le C(nD^2\epsilon^{-2\kappa a}+D^2\epsilon^2)$ 取格移平均，$n\lesssim\epsilon^{-6}$，故[平方根展开 (2)](../isolation/hellinger.md#记号和结论)取 $s=8$ 时余项为 $O(D\epsilon)$。再生误差 $O(\epsilon^{128})$，局部换窗另至多 $O(nD\epsilon^{128-\eta/10})$。短核任意略高于二阶的范数按[解码 (7)](decode.md#撤去共享噪声)控制。近球余量 $\epsilon^{\eta-\eta/10}M^{3+\eta}$，噪声余量 $\epsilon^{3-2\Delta_P-\eta/10}M^3$，远区余量 $\epsilon^{b-6-\eta/10}$，均有严格高于 $\eta/3$ 的幂。这些都是除以 $D$ 后的上界。恢复 $Q$ 单位用[固定窗校正 (3)](../isolation/unit.md#消除短表中的共同缩放偏差)。故令 $w\in W^+$ 的表值为 $(\delta_Q F_j)_j$，则对 $E_g=\exp(\mathrm i\Phi(g))$，
$$
             \delta_Q E_g=w(E_g)+O(D\epsilon^\rho)
                                =w(E_g)+O(d^{1+\alpha}),             \tag{8}
$$
某个 $\alpha>0$，最后由 (2)。对任意固定阶磁矩同样成立，代价乘各窗的 $C^{128}$ 范数之积。

说明单位。$V=\Phi(g_0)^2$ 为双方共同定成一的方差，故 $w(V)=O(d^{1+\alpha})$。由[两点比值](../isolation/countable.md#物理误差给出的双尺度余量)及 (8)，$\Delta_Q-\Delta_P=O(d)$。对每个固定 $t_0$，两场各自伸缩协变和 (8) 给
$$
    w(D_{t_0} F_j)-w(F_j)
          =(\Delta_P-\Delta_Q)t_0\, N_P(F_j)+O(d^{1+\alpha}),
$$
必要时把 $\alpha$ 降至不超过一。振幅一阶导数之差是 $O(d)$，由 (8) 取 Cauchy 系数。取商 $W^+/\mathbb R N_P$ 后，负向固定一步除特征值一的部分外都严格收缩，而该特征空间只由维数三不变标量积分给出，见[远端加表](far.md#增加严格收缩的坐标)。故在此商内 $w$ 距该特征空间至多 $O(d^{1+\alpha})$。再用 $w(V)$ 恢复原单位，即得有界 $A_Q$ 使
$$
      \delta_Q\Big(\prod_i\Phi(g_i)\Big)
          =d\,\mathcal V_P(A_Q)\Big(\prod_i\Phi(g_i)\Big)
                  +O\Big(d^{1+\alpha}\prod_i\|g_i\|_{C^{128}}\Big).
                                                                    \tag{9}
$$
在有限表上 $\mathcal V_P(A_Q)$ 的最大绝对值趋于一。对模板内窗的二次缩放损失只按固定指数增长，故 (9) 满足[双尺度消元](../isolation/countable.md#物理误差给出的双尺度余量)的幂次版本。

## 逐场分层

对每个 $P$ 取上述充分大的整数 $a$，$\kappa$ 为充分小的正整数倒数，取整数 $A$ 使 $\kappa A>104$。在 (1) 只须用该 $A$，甚至只须取 $T=\epsilon^{-2}$，$M=\lceil\epsilon^{-\kappa}\rceil$。因为 $T^3M^{-A}\le\epsilon^{98}=D^2\epsilon^2$，故[解码尾条件 (1)](decode.md#尺度和两种观测)成立。将 $(a,\kappa,A,\lceil C_{P,A}\rceil)$ 记作可数标记的一部分。再按[局部罕见事件所需的谱带](rare.md#一致径向准备)，记一个充分大的整数 $b'$ 及 $[0,b'+1)$ 的维数。沿同标记 $Q\to P$，用 $P$ 处选定的截断多项式基及 Gram 连续性取得两份场共同的准备。无须事先给整个族统一的谱计数。

最后加入[等式场可数性中的四个标记](../isolation/countable.md#按有限个整数分层)，其中尺度消元截止由 (9) 给定的幂次选择。若同标记内有不同的 $Q\to P$，取子列 $A_Q\to A$。由 (9) 及有限表检测得 $\mathcal V_P(A)\ne0$。同标记给共同的维数三隔离带和所需固定能带的维数上界，[两场消元](../isolation/fixed.md#不微分相邻场的能量)推出 $\mathcal C_P(A,B,C)=0$ 对所有 $B,C$ 成立，矛盾。因此同标记的场组成离散子集，至多可数。这也完成了一场条件下的结论。
