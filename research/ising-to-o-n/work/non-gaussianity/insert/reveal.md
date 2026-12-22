# 按活动端逐步读取真空圈所藏的二点波动

**研究推导，待复核。** 采用[一份纵场](pressure.md)的 $\pi_s,H$，固定 $p\ge1$，$N=3,4$。只看 $\|\Xi_p\|$ 有正下界的列。给出检验所用的一份正路径抽样，不预先知道哪些标记属于同一圈。初始位置和**全部标记的正负号**都可直接披露，二点涨落的费用只在逐步走路时出现。

## 一张有正负端的表

用 $\zeta=(X+\mathrm i Z)/\sqrt2$，$E_x=(\zeta_x^2+\bar\zeta_x^2)/2$。在剩余平方半径 $q$ 上，另有纵源 $\sqrt{2s}Y(H)$。记 $B_s(q)=B(q)P_q(s)$，
$$
 \mathcal O=\prod_{i=1}^m\zeta_{x_i}\prod_{j=1}^m\bar\zeta_{y_j},
    \qquad A_s(q;\mathbf x,\mathbf y)=\langle\mathcal O\rangle_{q,s}.
$$
每一步读数 $A_s$ 实且非负。初始有 $2p$ 个标记，各带两个相同端，正负标记数各 $p$。以
$$
         2^{-2p}\prod_i v_{a_i}\,
                       A_s(\mathbf1;\mathbf x,\mathbf y)
$$
为权抽标号位置 $a_i$ 和符号，$\mathbf x,\mathbf y$ 分别列出所有正端、负端，初始 $m=2p$。取概率归一化，重复位置保留编号。

只要 $m>0$，按已知资料选一枚正端 $x$。在该点停留时间 $t\in(0,q_x)$，置 $r=q-t\delta_x$。有两类更新。

* 若 $x=y_j$，可与该负端接合，两端同时消失。每个可接的编号都是一个独立选项，系数 $c=1$。
* 正端沿一条边 $xw$ 移到 $w$，其余端不动，系数 $c=J_{xw}/2$。

令新表为 $\mathbf x',\mathbf y'$。相应的转移核为
$$
         c\,\frac{B_s(r) A_s(r;\mathbf x',\mathbf y')}
                      {B_s(q) A_s(q;\mathbf x,\mathbf y)}\,dt .       \tag{1}
$$
在正质量状态使用。关于同一时刻的更新，选择正端的规则在不同场下保持一致。可例如读完一条再读下一条。走到没有任何端，记终表 $q_*$。

给出和[圈表 (1)](palm.md#一种带标记的真空抽样)的对应。在径向 Laplace 变换中，$\zeta$ 的两同号腿协方差为零，异号腿协方差是 $C^{-1}$，与纵源无相互配对。因此 $B_s A_s$ 对应变换后的真空配分乘
$\operatorname{per}[(C^{-1})_{x_i y_j}]$。沿一行展开，再在所给逆阵元上读第一步，沿 $1/C_{xx}$ 反变换即得 (1)。沿任一完整的匹配和步列累乘，分母望远镜消去。逆变换中的正步列展开已给出全部质量，故有限图几乎必停。最后余图的律就是 $\pi_s$ 下 $q$ 的律。为核实这一点，在 $E(v)^{2p}$ 的展开中先作配对，再将一枚标记上的两端接回，得到交替正负的闭圈。每个圈的符号有两个选择。等价地在变换中按置换的循环分解展开
$$
       \exp\left(\sum_{l\ge1}
               \frac{u^{2l}}{2l}\operatorname{tr}[(C^{-1}V)^{2l}]
                                               \right),
                    \qquad V=\operatorname{diag}(v_i).
$$
每个 $2l$ 次项正是 $\ell^{2l}\mathcal L(dT)/(2l)!$ 的变换，未读真空的因子 $\widehat B_s$ 独立乘在外面。故先保留总扣量再取逆也给同一余图律。这里没有指定每个标记的两枚半边必须与哪些其他标记接通。

## 只读一步的检验量

在 $s=0$ 按 (1) 抽样，每一到达状态定义
$$
            M(q;\mathbf x,\mathbf y)
                 =\frac{\langle Y(H)^2\mathcal O\rangle_q}
                             {A_0(q;\mathbf x,\mathbf y)} .
$$
则 $M_\tau$ 是终值 $V_{q_*}$ 的条件期望，$\tau$ 为已读步数，走完后冻结。确实 $Y(H)^2$ 可以在所有尚未扣除的 $X,Z$ 端都读完后再插入。也可直接对 $B_s A_s$ 在 $s=0$ 求导。全历史上有
$$
                 0\le M_\tau\le V_{q_\tau}.                         \tag{2}
$$
给定每点 $X,Z$ 块实际平方振幅，$\mathcal O$ 的角均值由非负 Fourier 展开和 Ginibre 非负递增。另一块的同轴磁窗平方均值非负递减，按[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)即得。对各正余量仍适用。初始位置和符号全给定时 (2) 上界为 $V_\mathbf1\to1$，而 $\mathbb E_0 M_0=\mathbb E_{\pi_0}V_q\to1$，故初值趋一于二阶范数。

有精确到 $o(1)$ 的等式
$$
 \boxed{\quad
  \mathbb E_{\pi_0}\big(V_q^2-\langle Y(H)^4\rangle_q/3\big)
     =\mathbb E_0 \sum_{\tau<\tau_*}
       \int\big(M(r;\mathbf x',\mathbf y')-M_\tau\big)^2
            \,K_0^\tau(d r,d\mathbf x',d\mathbf y')+o(1).
       \quad}                                                       \tag{3}
$$
$K_0^\tau$ 即 (1) 的零场一步核，$\tau_*$ 为走完所需步数。左侧由[真空磁矩 (5)](palm.md#检验量的等价形式)等于 $\mathbb E_{\pi_0}(V_q-1)^2+o(1)$。在右侧用鞅正交和上述初值，得到 (3)。无界步数用终值二阶可积和条件期望收敛即可。特别是上冲检验等价于一步平方和趋零，不需在所有可能弱端上给出最坏界。若只取 $p=1$，两枚正端都从同一处出发，两枚负端都在另一指定处。可先读一条路，此时至多有两枚活动正端。第一条完成以后余下只是一条无场普通桥。

## 一份正场下的对应

同理，
$$
      W_\tau=P_{q_\tau}(s)
                  \frac{A_s(q_\tau;\mathbf x,\mathbf y)}
                       {A_0(q_\tau;\mathbf x,\mathbf y)}
$$
是零场实验中 $P_{q_*}(s)$ 的条件期望，$1\le W_\tau\le P_{q_\tau}(s)$，上界仍由两块作反向的单调比较。初值在 $\pi_0$ 对应抽样中趋于 $e^s$ 于一次范数，且对数一致有界，因为上界为确定的 $P_{\mathbf1}(s)$。所以
$$
        \operatorname{Ent}(\pi_0\mid\pi_s)
            =\mathbb E_0\sum_{\tau<\tau_*}
                      \operatorname{Ent}(K_0^\tau\mid K_s^\tau)+o(1).
$$
事实上全实验的密度比仅由终表上的 $P_{q_*}(s)$ 和归一化给出，逐步比为 $W_{\tau+1}/W_\tau$。条件相对熵逐步相加，初值项为 $o(1)$，停步极限也可用固定有限图上 $1\le W_\tau\le\exp(\sqrt{2s}\,\|Y(H)\|_\infty)$。这把[位置表以外的熵](pressure.md#三四分量中所有标记的位置已经不能区分)完全放在 (1) 上。尚未证明这些一步费用的总和小。
