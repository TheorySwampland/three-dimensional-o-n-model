# 有限截面的严格荷凸性与单侧源的逐根读数

令 $B$ 为任意非空有限连通图，考虑直积 $\mathbb Z\times B$ 上的圆自旋模型，各实际边耦合 $\beta>0$，截面采用自由边界。记沿第一坐标的单层传输算子各整数荷扇区最大本征值为 $\Lambda_q$，能量 $E_q=\log(\Lambda_0/\Lambda_q)$。具体归一化见[横截面传递谱](../lee/spectrum.md)。这页证明对每个固定截面有

$$
\boxed{E_{q+1}+E_{q-1}>2 E_q\qquad(q\ge1).}
\tag{1}
$$

同时给出一个逐个 Lee–Yang 根的读数。严格性在固定截面成立，尚无足以推出三维临界非高斯性的截面一致加强。

## 双流的折返阻断

先取有 $n+1$ 个截面的自由柱 $\{0,\ldots,n\}\times B$，两端各在同一横向位置 $o\in B$ 选一点 $x,y$。写 $Z_q(n)$ 为插入 $z_x^q\bar z_y^q$ 的未归一化积分。用两份独立有向流，令 $\delta$ 为两份箭头方向之和，$\alpha$ 为第一份减第二份。固定全部无向编号边副本后，$\alpha,\delta$ 定向独立，每条副本的两个方向选择等价于物理流的颜色和方向。$Z_q(n)^2$ 的两层电荷是 $0,2q(x-y)$，$Z_{q+1}(n)Z_{q-1}(n)$ 的则是 $2(x-y),2q(x-y)$。

在 $\alpha$ 层除 $x,y$ 外的每个点做出入半边均匀配对。固定另一层方向及这些点上的无向配对，配对权分母只依赖全度数。轨迹为闭圈、返回同一个端点的线和若干条 $x$ 到 $y$ 的线。两层可行时，最后这类线的条数为偶数 $2k$。前两类轨迹的方向数在比较中抵消。无源与两单位荷所需的跨线定向数分别为 $\binom{2k}k$ 和 $\binom{2k}{k+1}$。若两单位荷可行则无源也可行。故

$$
\frac{Z_{q+1}(n)Z_{q-1}(n)}{Z_q(n)^2}
=\mathbb E_{q,q}\frac{k}{k+1}
\le\mathbb P_{q,q}(k>0).
\tag{2}
$$

这里右边是从两份各自带 $q$ 单位荷的物理流出发，额外在差层做配对得到的概率。只要某一中间截面上所有从左进入的线均返回左、从右进入的均返回右，就必有 $k=0$。此法与 [van Engelenburg–Lis 的端点拆开计数](https://arxiv.org/abs/2110.09465)相关。

## 严格扣减一个矩阵元

为控制各层的依赖，保留逐条竖边正反向的全部次数，记作状态 $m=(m_i^+,m_i^-)_{i\in B}$。令 $\pi(m)_i=m_i^+-m_i^-$，限制 $\sum_i\pi(m)_i=q$，权为

$$
w(m)=\prod_{i\in B}\frac{(\beta/2)^{m_i^++m_i^-}}{m_i^+!m_i^-!}.
$$

设 $H(P)$ 是单层内部所有横向边的电荷配分函数，$P$ 为总量零的整电荷。由于截面正耦合连通，$H(P)>0$。逐层求和得

$$
Z_q(n)=\langle b,A^{n-1}b\rangle,\qquad
A_{m,l}=\sqrt{w(m)w(l)} H(\pi(m)-\pi(l)),\qquad
b_m=\sqrt{w(m)} H(qo-\pi(m)).
$$

矩阵 $A$ 实对称，元素严格正。由 $|H(P)|\le H(0)$ 和 $\sum w(m)<\infty$，$A$ 为 Hilbert–Schmidt 算子，$b$ 平方可和。它的最大本征值就是 $\Lambda_q$。确切地说，令 $U$ 是截面内部的 Gibbs 指数，定义
$Ve_m=\sqrt{w(m)}e^{U/2} e^{i\pi(m)\cdot\theta}$
为从边状态空间到层角度空间的映射。$A=V^*V$，$VV^*$ 是角传输算子在荷 $q$ 扇区的限制。故二者的非零谱一致。正首本征向量对 $b$ 有正投影，因而 $Z_q(n)^{1/n}\to\Lambda_q$。

取状态 $m_*$ 只在位置 $o$ 放 $q$ 条正向边，其他全零，令 $s=(m_*,m_*)$。在双传输 $A\otimes A$ 的一次 $s\to s$ 过渡中，取两份内部横向流都完全空。此时差层在 $o$ 左右各有 $q$ 条入边与 $q$ 条出边。均匀配对把左侧全部接回左且右侧全部接回右的概率为

$$
p_q=\frac{(q!)^2}{(2q)!}>0.
$$

这一个局部选择就阻断所有 $x$ 到 $y$ 线。在不同中间层，给定所有竖边次数后，各层的横向流与配对选择独立。故只需把双传输替为

$$
D=A\otimes A-p_q w(m_*)^2 |e_s\rangle\langle e_s|
$$

即可精确计算不发生这类指定阻断的权。特别地 (2) 给出

$$
Z_{q+1}(n)Z_{q-1}(n)
\le \langle b\otimes b,D^{n-1}(b\otimes b)\rangle.
$$

$D$ 的元素非负，且 $\|D\|<\Lambda_q^2$。若等号成立，紧自伴性给一个达到范数的本征向量 $u$。用逐项绝对值有
$|\langle u,Du\rangle|\le\langle |u|,D|u|\rangle\le\langle |u|,(A\otimes A)|u|\rangle\le\Lambda_q^2\|u\|^2$。
处处等号将迫使 $|u|$ 是双传输首本征向量且 $|u_s|=0$，与每个矩阵元严格正矛盾。取 $n$ 次根即得
$\Lambda_{q+1}\Lambda_{q-1}\le\|D\|<\Lambda_q^2$，证明 (1)。

## 单侧源与逐根读数

在无限长柱的自由极限中，取距离 $n$ 的两层上的非负非零权 $h,v$，它们的截面形状固定。令 $z_h=\sum_i h_i z_i$，$z_v$ 同理，定义

$$
P_n(t)=\left\langle e^{z_h+t\bar z_v}\right\rangle
=\sum_{k\ge0} e_k(n)t^k,\qquad
e_k(n)=\frac{\langle z_h^k\bar z_v^k\rangle}{(k!)^2}.
$$

有降序正数列 $\lambda_1(n)\ge\lambda_2(n)\ge\cdots$，使得

$$
P_n(t)=\prod_{j\ge1}(1+t\lambda_j(n)),\qquad
\boxed{\displaystyle
\lim_{n\to\infty}-\frac{\log\lambda_j(n)}{n}=E_j-E_{j-1}.}
\tag{3}
$$

先说明乘积。由[单侧源的实根证明](pencil.md)，有限图有限匹配逼近的多项式只有负实零点。将 $h,v$ 先取严格正再逼近也可处理不相交的支撑。按局部一致收敛传到无限长柱，$P_n(0)=1$，全部零点仍在负实轴。由上式系数的绝对值界，$|P_n(t)|\le e^{2\sqrt{|t|\|h\|_1\|v\|_1}}$，故 Hadamard 分解无需指数因子。固定 $k$ 的系数由传输谱给出

$$
e_k(n)\sim c_k e^{-nE_k},\qquad c_k>0.
$$

事实上转移矩阵在该荷的 Fourier 基中逐项严格正，因为 $e^{U/2}$ 的系数在零总荷扇区逐项正，中间卷积的每个 Fourier 系数也正。故首本征值单重，可取所有 Fourier 系数严格正的归一化本征向量 $\psi_k$。把 $z_h^k\psi_0$ 与 $z_v^k\psi_0$ 分别放在传输的两端，二者都是非零的非负 Fourier 向量，所以与 $\psi_k$ 都有正内积，$c_k$ 是这两个内积之积除以 $(k!)^2$。$k=0$ 时 $c_0=1$。特别地所有 $e_k(n)>0$，正根参数确实无限多。

固定 $k\ge1$。$e_k(n)$ 是 $\lambda_j(n)$ 的第 $k$ 个初等对称多项式。按正比于 $\prod_{j\in S}\lambda_j(n)$ 的权独立抽两个大小为 $k$ 的子集 $S,T$。若 $S\ne T$，从 $S\setminus T$ 取最小指标移到 $T$。保留被移的指标就可恢复原样本，转移后有至多 $k+1$ 种标记，故

$$
\mathbb P(S\ne T)\le (k+1)\frac{e_{k-1}(n)e_{k+1}(n)}{e_k(n)^2}\longrightarrow0
$$

由 (1) 和系数渐近式即得。最大单个子集概率至少是两次抽中同一子集的概率，于是 $\prod_{j=1}^k\lambda_j(n)\sim e_k(n)$。相邻两式相除，实际得到
$\lambda_k(n)\sim (c_k/c_{k-1}) e^{-n(E_k-E_{k-1})}$。

## 同号两窗的碰撞概率

对任意有限图或柱体上两正窗，若 $G_{hv}=\langle z_h\bar z_v\rangle>0$，置 $p_j=\lambda_j/G_{hv}$，则 $\sum p_j=1$。按此分布独立取 $k$ 个指标，全部不同的概率为

$$
\frac{k! e_k}{G_{hv}^k}
=\frac{\langle z_h^k\bar z_v^k\rangle}{k!G_{hv}^k}.
$$

两次碰撞概率为 $\sum_j p_j^2=L_{hh;vv}/G_{hv}^2$。故 $k$ 次全部不同的概率介于 $\max(0,1-\binom{k}{2}\sum p_j^2)$ 与 $(1-\sum p_j^2)^{\lfloor k/2\rfloor}$ 之间。前者用并集界，后者只看不交的指标对。固定截面时，由 (1) 知高荷相对独立荷一的衰减率严格为正。但指定阻断的代价和首本征向量的相关分量都可随截面改变，尚未得到[大荷判据](../lee/spectrum.md)所需的截面一致超线性增长。

## 多线穿越与截面一致问题

在式 (2) 的同一概率空间上，任取 $1\le r\le q$，把两单位荷换成 $2r$ 单位荷即可得

$$
\frac{Z_{q+r}(n)Z_{q-r}(n)}{Z_q(n)^2}
=\mathbb E_{q,q}\frac{\binom{2k}{k+r}}{\binom{2k}k}.
$$

当 $k\ge r$，右侧被平均的量等于 $\prod_{j=1}^r (k+1-j)/(k+j)$，随 $k$ 不减，故介于 $1/\binom{2r}r$ 和 $1$。于是令 $n\to\infty$，得到精确速率

$$
\Gamma_{q,r}(B):=-\lim_{n\to\infty}\frac1n
  \log\mathbb P_{q,q}(k\ge r)
=E_{q+r}+E_{q-r}-2E_q .
\tag{4}
$$

这里要求的是按实际局部配对有至少 $2r$ 条从 $x$ 到 $y$ 的线，线可共用顶点但不共用边副本。无需把它换成未配对图中的最大流事件。对 $r=1$，(4) 给出二阶荷差的穿越解释。对 $r=q$，它给出把一对等荷扇区合到单扇区的代价。

特别地，在[标准柱](../lee/spectrum.md)的截面 $B_R$ 上有精确望远镜

$$
\frac{R E_{2^m}(R)}{2^m}
=R E_1(R)+\frac12\sum_{j=0}^{m-1}
   \frac{R}{2^j}\,\Gamma_{2^j,2^j}(B_R).
$$

因此若能对无穷多个二进整数 $q$ 证明
$\liminf_{R\to\infty}R\Gamma_{q,q}(B_R)/q\ge c>0$
且 $c$ 一致，则由非负性在每个固定的有限求和式中取下极限，再令 $m\to\infty$，即满足大荷判据。反过来，若柱曲率无界，则[传递谱必要条件](../lee/spectrum.md)给一列 $R_l\to\infty$，在每个固定有限荷区间上最终有 $R_l E_q(R_l)\le C q$ 且 $C$ 一致。故

$$
\sum_{j\ge0}\liminf_{l\to\infty}
\frac{R_l}{2^j}\,\Gamma_{2^j,2^j}(B_{R_l})\le2C.
$$

这把大荷目标换成了在两个等荷样本中对多线穿越概率的指数上界。式 (1) 的单个截面阻断方式尚不足以获得该上界的目标量级。

## 电荷远大于截面积时的统一估计

令 $M=|B|$。用同一传输矩阵可在另一种极限中给出上下界。对 $q\ge M$，

$$
\begin{aligned}
E_q&=\log(q!)-q\log(\beta M/2)+O_\beta\big(M\log(2+q/M)\big),\\
\Gamma_{q,q}&=2q\log 2+O_\beta\big(M\log(2+q/M)\big).
\end{aligned}
\tag{5}
$$

横向耦合只需保证前述连通正性，常数与截面形状无关。由 $A$ 的正半定性，

$$
\max_{\pi(m)\text{ 总量为 }q} w(m)
\le \Lambda_q/H(0)\le\operatorname{Tr}A/H(0)=I_q(\beta M).
$$

左端仅取全为正向的竖边次数，它们的权之和是 $(\beta M/2)^q/q!$，向量个数 $\binom{q+M-1}{M-1}\le[e(1+q/M)]^M$。右端用 Bessel 级数有
$I_q(\beta M)\le (\beta M/2)^q\exp((\beta M)^2/(4(q+1)))/q!$。
又 $1\le\Lambda_0/H(0)\le e^{\beta M}$。取对数得第一式。第二式用 (4) 及 $\log\binom{2q}{q}=2q\log2+O(\log(2+q))$。故当 $q/M\to\infty$ 时，多线穿越率除以 $q$ 一致趋于 $2\log 2$。此极限将电荷先取到大于截面积，和临界判据要求的先扩大截面有实质区别。

## 任意图上点源的离散曲率

式 (2) 并不依赖柱体。对任意有限零场 XY 铁磁图上两个不同的正耦合连通顶点 $x,y$，置
$C_q=\langle z_x^q\bar z_y^q\rangle$，$C_0=1$，以及

$$
b=\min\left(\sum_j J_{xj}G_{xj},\ \sum_j J_{yj}G_{yj}\right).
$$

则对 $q\ge1$，

$$
\boxed{\displaystyle
\frac{C_{q+1}C_{q-1}}{C_q^2}\le \frac{q+b}{q+1+b},
\qquad
\frac{C_q}{C_{q-1}}\le G_{xy}\frac{1+b}{q+b}.}
\tag{6}
$$

确实，一个从 $x$ 流向 $y$ 的 $q$ 单位荷样本在 $x$ 处的总度数为 $q$ 加两倍入边数。标记一条 $j\to x$ 的箭头，阶乘约去后有

$$
\mathbb E_q n_{j\to x}
=\frac{J_{xj}}2\frac{C((q+1)x-qy-j)}{C_q}
\le \frac{J_{xj}}2 G_{xj}.
$$

最后一步是[同一汇点的次乘性](../switch/visit/bridge.md)，把所有电荷反号后以 $x$ 为共同汇点。两独立样本在 $x$ 的总度数至少为 $2k$，因为每条贯通线使用一条入射半边。故 $\mathbb E_{q,q} k\le q+\sum_j J_{xj}G_{xj}$，交换 $x,y$ 可取较小值。代入 (2) 并对凹函数 $k/(k+1)$ 用 Jensen，得到第一式。对相邻比逐项相乘得第二式。若某端度数和有统一上界，则所有固定 $q$ 的离散曲率都有与体积及两点距离无关的严格间隙。这只是端点产生的一次代价，并不等于每单位传输距离的代价。
