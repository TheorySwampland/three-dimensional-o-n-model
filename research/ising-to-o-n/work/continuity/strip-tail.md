# 两色标记势在远处薄带上的平方和

取[源区消均值](balance.md)的 $V_i=\alpha_R U_i(g)-\gamma_R U_i(h)$。仍是三维最近邻 XY 的固定有序温度，取磁化 $m(1,1)/\sqrt2$ 的零场纯态，$g$ 光滑紧支且积分为零。记 $v_i=M_iN_i$，$\mu$ 是象限角律，$\mathcal A_L=\{i:LR\le |i|_\infty\le2LR\}$。给定任意随机权 $K_i\ge0$，只要求所有固定正阶矩一致有界，允许依赖全部环境和尺度。

**结论。** 存在 $\eta>0,\ L_0<\infty$，对任意 $0<\epsilon<1$，在 $R$ 足够大时，任取 $L_0\le L\le R^{2+1/100}$，坐标轴方向 $j$ 和 $s\in\mathbb R$，有
$$
 \boxed{\qquad
      R^{-3}\sum_{i\in\mathcal A_L,\ |i_j-s|\le\epsilon R}
            \mu\!\left[K_i^2 v_i^2 V_i^2\right]
                        \le C \epsilon L^{-\eta}.
       \qquad}                                                       \tag{1}
$$
$R$ 的下界可依赖 $\epsilon$，$C$ 与 $\epsilon,L,R,s$ 无关。任意固定倍的外壳及宽度只改常数。以下允许保留更宽的范围 $L\le C R^{2+1/100}$，常数可再依赖这个固定倍数。

证明分两步。先对[保留集](road.md#三保留集合上的空间能量)上的值用三维能量估计及两维迹。步骤中需要对坏孔内的值做一次**平均**误差估计。随后用角度路径把薄带中任意起点送到保留集，不逐点估计坏孔误差的平方。

## 一　两个梯度

采用[外壳能量](scalar-variance/shell.md)中的记号 $c_e=\beta(x_i y_l+x_l y_i)$，$e=\{i,l\}$。令 $\pi(i)$ 为保留集上的代表点，$\widetilde V_i=V_{\pi(i)}$。在任意固定倍外壳 $\mathcal A_L^+$（内外半径分别为 $cLR,CLR,\ c>0$）内，用两种随机权 $D_e,W_e\ge1$，分别有
$$
 \begin{aligned}
    \mu\sum_{e\subset\mathcal A_L^+}
       \left(\frac{|\nabla_e V|^2}{D_e}
                   +\frac{|\nabla_e\widetilde V|^2}{W_e}\right)
                    &\le C R L^{-\delta},\\
    \sup_{R,i}\mu(|V_i|^q+|\widetilde V_i|^q)+\sup_e\mu W_e^q
                    &\le C_q\qquad(1\le q<\infty).
 \end{aligned}                                                       \tag{2}
$$
这里和下文的 $\delta>0$ 可以变小。第一项用[六路绕边](stem.md#四邻边的并联绕路)，只扩大两层。第二项用[代表点的路径 (11)](road.md#三保留集合上的空间能量)，只对所列边求和。各处的 $\alpha_R,\gamma_R$ 都是与空间指标无关的一致有界系数，作差时不产生新项。为使代表路径也留在一个固定倍外壳，可先去掉长度或距原边的距离超过 $cLR/4$ 的路径。这些边用第二行的任意阶矩及路径的拉伸指数尾控制，总误差比 $LR$ 的任意负次幂小。第二行由[单点势矩及代表位移](scalar-variance/shell.md#一两种空间梯度及局部高矩)。所需的外壳半径全部在该文 (2) 的适用范围内，因为 $2+1/100<21/10$。

## 二　从真实均值换成代表均值

用边长 $R$ 的半开格点立方体 $B$ 平铺，$\mathscr B_L$ 为接触 $\mathcal A_L$ 的那部分。记 $\langle F\rangle_B=R^{-3}\sum_B F$。证明
$$
   \sum_{B\in\mathscr B_L}
      \mu\!\left[\langle|V-\widetilde V|\rangle_B^2\right]
                                      \le C L^{-\delta}.            \tag{3}
$$
注意这里平方在空间平均之后。取
$$
              b=\lceil C_1\log^4(2R)\rceil,\qquad T=R^{\,2-1/50}.
$$
先去掉 $|\pi(i)-i|>b$ 的点，代价由位移尾和单点矩控制，取 $C_1$ 足够大使总和为 $O(R^{-2})$。再把距 $i$ 至多 $4b$ 内有 $D_e>T$ 的点记作坏点，其在 $B$ 内的数目为 $N_B$。由[分离格边的同时尾 (7)](stem.md)，取 $p=17/10$，有
$$
                 \mu N_B^2\le C b^C
                       \left(R^3 T^{-p}+R^6 T^{-2p}\right).
                                                                    \tag{4}
$$
事实上每条大电阻边至多记 $C b^3$ 个点，相距小于 $\log T$ 的边对用一次尾，其余用二次尾。坏点对 (3) 的贡献至多为
$$
    C L^3\left[b^C(R^{-3}T^{-p}+T^{-2p})\right]^{1-\gamma}
$$
对任意固定小 $\gamma>0$ 成立。把平方展开，逐点对用 Hölder，以单点高矩支付两个函数因子，再对点对平均用凹性即得。由于 $3+(2-1/50)p>6.36$、$2(2-1/50)p>6.73$，而 $L^3\le C R^{6.03}$，可取足够小的 $\gamma$ 使此界为 $O(R^{-1/10})$。

余下的点到代表按一条确定的坐标路走，长度 $O(b)$，每条边的 $D_e\le T$，每条边最多为 $C b^3$ 个点用到。其对 (3) 的贡献用 Jensen 及沿路 Cauchy 至多为
$$
             C b^4 R^{-3} T\,\mu\sum_{e\subset\mathcal A_L^+}
                       \frac{|\nabla_e V|^2}{D_e}
                     \le C b^4 R^{-2} T L^{-\delta}.
$$
这就证明 (3)。凡 $R$ 的固定负幂都可用 $L$ 的某个固定负幂控制。上述论证也适用于把每个 $B$ 扩大固定倍数后的有界重数覆盖。

## 三　保留集上的薄带

由 (3) 和[消去带权总量 (2)](balance.md)，得
$$
                    \sum_{B\in\mathscr B_L}
                       \mu|\langle x\widetilde V\rangle_B|^2
                                  \le C L^{-\delta}.                 \tag{5}
$$
在每个盒用 $3/2<p_0<2$，例如 $p_0=9/5$。取
$$
         D_B^*=\left(R^{-3}\sum_{e\subset B}
                       W_e^{p_0/(2-p_0)}\right)^{(2-p_0)/p_0}.
$$
它有一致的任意阶矩。空间 Hölder 给
$$
       \left(R^{-3}\sum_{e\subset B}
                          |R\nabla_e\widetilde V|^{p_0}\right)^{2/p_0}
               \le R^{-1}D_B^*\sum_{e\subset B}
                              |\nabla_e\widetilde V|^2/W_e.
$$
分 $D_B^*\le L^\gamma$ 与补集，$\gamma$ 充分小。前者求和取平均，由 (2) 得 $C L^{-\delta+\gamma}$。补集上只需直接控制**薄带内的值**，不再对梯度取高矩。

具体地，对任意坐标带 $T_\epsilon=\{|i_j-s|\le\epsilon R\}$，若 $\langle x\rangle_B\ge m/(2\sqrt2)$，则
$$
 \frac1{R^3}\sum_{B\cap T_\epsilon}\widetilde V_i^2
    \le C(\epsilon+1/R)
     \left(
       |\langle x\widetilde V\rangle_B|^2+
       \left(R^{-3}\sum_{e\subset B}|R\nabla_e\widetilde V|^{p_0}
                                             \right)^{2/p_0}
     \right).                                                       \tag{6}
$$
这是立方体上的分层迹不等式。减去普通均值后，在单位盒上用网宽 $1/R$ 的分片仿射插值。每个单纯形上各顶点的固定阶平均与插值的相应积分平均相互控制，梯度由所属小立方体的格边控制。若最外一面需多一层，就以相同的值补齐。用 Sobolev–Poincaré 及
$p_0/(p_0-1)\le 3p_0/(3-p_0)$，该插值 $w$ 的二阶及 $p_0/(p_0-1)$ 阶范数都由右边的梯度范数控制。原格点上减的是离散均值，若再减插值均值，所差常数由顶点平均及上述积分比较控制。由
$$
       \sup_s\int |w(s,x')|^2 dx'
              \le\int |w|^2+2\int |w|\,|\partial_j w|
$$
得到每层的二阶界，再按平面三角形的积分比较传至格点。常数部分由
$\langle x\rangle_B\ge m/(2\sqrt2)$ 与 $0\le x_i\le1$ 控制即可。

$\langle x\rangle_B$ 低于所需阈值的概率为 $O(e^{-cR})$，这是[磁窗次高斯界与条件 Jensen](road.md#二小磁化集)。它和前述 $D_B^*>L^\gamma$ 各自的概率都至多为 $C_P L^{-P}$，$P$ 任意。因此由 (2) 的单点矩、每盒至多 $C(\epsilon+1/R)R^3$ 个带内点和盒数上界，坏盒对 (6) 左侧总和的期望贡献至多是 $C(\epsilon+1/R)L^{-2}$。在其余盒用 (5)、(6) 及前述能量估计，缩小 $\delta$ 得
$$
       R^{-3}\sum_{i\in\mathcal A_L\cap T_\epsilon}
                          \mu\widetilde V_i^2
                               \le C(\epsilon+1/R)L^{-\delta}.     \tag{7}
$$
对固定倍的扩大外壳也可同样使用此式。

## 四　到达保留集

沿用[第一色的增角路径](road.md#四逐点增加角度的路径)。活动点 $i$ 的角以单位速度增加，按 $A_{il}/v_i$ 跳向 $l$，其中 $A_{il}=\beta y_i x_l\mathbf1_{i\sim l}$。从初始测度 $\sum_i v_i\mu$ 出发，在时间 $t\ge1$ 内每一处的停留时间测度至多 $C t\,v_i\mu$，跳入计数测度至多 $C t\,\mu\sum_l A_{li}$。在零场仍可用该计数界，证明中的单段伴随积分只需把两种吸收率都置零。确实 $M_i,N_i$ 在开角区间严格正，一段增角的生存概率仍为新旧 $Z_1 M_i$ 的比，至 $\pi/2$ 时为零。在固定时间内从有限个点以 $v_i\mu$ 出发，若始终留在有限集，该集的总跳入次数几乎处处有限，由上述计数界即可。下文在离开有限集前就停止。

记 $\eta_i(g)=-\partial_i\sum g_j x_j$，令
$$
         \eta_i^*=\alpha_R\eta_i(g)-\gamma_R\eta_i(h).
$$
在远壳上，两个修正系数（见[源区系数](balance.md#选择系数)）都保持不动。故增角路径上 $V_i$ 满足与单色势同样的停留公式，其中源为 $\eta_i^*/R^2$。这里说明零场公式。对每个 $U(g)$ 用[短程扣除的单点方程 (4)](scalar-variance/potential.md#一条件协方差消去非局部源)，乘局部柱测试并对第 $i$ 个角作分部积分，固定 $R$ 后令正场降至零。由该页末节，$U_i$、$v_i$、$\eta_i$ 和涉及局部得分的条件符号矩联合收敛，且固定 $R$ 时有界，求导移到测试后出现的 $v_i$ 导数也只用局部重加权。因此单点方程在零场以弱导数成立。给定其余角后，在开角区间局部，$v_i$ 光滑严格正，故可用绝对连续版本逐段积分。停留和入点测度的绝对连续性使各步都可用这一等式。另有 $|V_i|\le C_g R$，由[势的逐点界 (1)](scalar-variance/potential.md)。所以在以下有界范围、有界时间的停止时刻，可先限制跳数再取极限。

从 $\mathcal A_L\cap T_\epsilon$ 的起点以测度 $R^{-3}v_i\mu$ 出发，合计质量至多 $C\epsilon L^3$，取 $R$ 足够大使 $\epsilon R\ge1$。置 $d=\lceil L^\gamma\rceil$，$\gamma>0$ 足够小。初始或跳入保留集时停止，若更早在一次跳入时到达离起点距离 $d$，也停止。整个路径时间至多 $T=C d^3$，因为每个角只增，所有先前的点在起点半径 $d$ 盒内。记停止时间为 $\tau$，则
$$
             V_i(t)=\mathbb E_{i,t}\left[
                     V_{\rm end}+R^{-2}\int_0^\tau
                               \eta^*_{i(u)}(t(u))\,du\right].       \tag{8}
$$
注意 $t$ 在此表示初始角环境。$\gamma$ 可取到使 $d=o(R)$ 一致于 $L$ 的所列范围，故对每个固定 $\epsilon$，路径留在扩大外壳及 $T_{2\epsilon}$ 中，远离 $Q_{3R}$。

按初始测度积分 (8) 的平方，使用 Jensen。

1. 积分项的平方由时间上界、停留计数及[源的距离尾 (5)](scalar-variance/potential.md#一条件协方差消去非局部源)，至多贡献 $C\epsilon L^3 T^2 R^{-4}e^{-c(LR)^{1/4}}$。
2. 到达保留集后，$V_{\rm end}$ 是到达环境中的代表值。包括初始在位情形，用跳入计数及 (7)，其平方至多贡献 $C T\epsilon L^{-\delta}$。
3. 还未到保留集已到距离 $d$ 的路径，质量至多为 $C\epsilon L^3 d^C e^{-c d^{1/4}}$。这是[用起末环境同时控制坏孔](road.md#五到达保留集合)的估计。对固定起点终点暂去掉 $R^{-3}$，两个环境的边缘分别由 $\mu$ 与 $C T\mu$ 控制。沿路一色磁化逐点不增，另一色不减，故所有时刻的低点集都在起末两份相应低点集的并中。将该并扩大及填满后，整条最近邻路留在同一填满块里，因而该块直径至少为 $d$。用两份环境的块直径尾并对可能终点求和即可。零场两环境的结论仍由[低点集 (6)–(9)](road.md#二小磁化集)给出，该证明只需各边缘有界支配及零场次高斯估计。另一方面，以同一初始测度对终值四次方用跳入计数及单点矩，至多为 $C T\epsilon L^3$。用 Cauchy 即得本项代价小于 $C_P\epsilon L^{-P}$，任意 $P$ 均可。

先固定 $3\gamma<\delta$，合并三项即得对某个 $\delta'>0$，
$$
          R^{-3}\sum_{i\in\mathcal A_L\cap T_\epsilon}
                        \mu(v_i V_i^2)\le C\epsilon L^{-\delta'} .
$$
最后用 $0<v_i\le1$，对每项抽出 $(v_i V_i^2)^{1-\kappa}$，其余用 $K_i,V_i$ 的一致高矩。由于体积代价至多 $C\epsilon L^3$，取 $\kappa>0$ 足够小即得 (1)。这一插值保留了 $\epsilon$ 的一次方。
