# 两色标记势对单点角的敏感度

采用[两色随机核](macro-potential.md)的三维 XY 零场纯态及记号。下文得到 (7) 所用尺度上的一类测试，能直接逼近随机核。这里的角导数带有速度权。记 $\partial_k=\partial/\partial t_k$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。令 $0\le f_i,g_i\le1$，支在 $Q_R$，$U_i(g)$ 为[第一色扣除短程项后的势](scalar-variance/potential.md)。取
$$
    w_i=x_i N_i^2,\qquad
    H_R(f,g)= R^{-3}\sum_i f_i w_i U_i(g),\qquad
    d_0=\frac{\mu w_0}{\mu x_0}>0 .
$$

**结论。** 对 $1<p<2$ 有
$$
 \boxed{\qquad
    \sup_{z\in\mathbb Z^3}
       R^{-3}\sum_{k\in z+Q_R}
                \mu |R^2 a_k N_k\partial_k H_R(f,g)|^p
                      \le C_{p,\beta}.
       \qquad}                                                       \tag{1}
$$
导数指每个单点开角区间内的弱导数。特别可把权 $a_k N_k$ 换成 $v_k=M_kN_k$，因为 $M_k\le C a_k$。对于来自固定光滑紧支测试的格点值，
$$
        H_R(f,g)-d_0 C_R^1(f,g)\longrightarrow0
                        \quad\text{在每个有限阶范数中}.              \tag{2}
$$
允许固定倍的支撑及一致有界的实数阵列，只须改常数。第二色有交换两轴的结论。由[随机势的空间平移及遍历替换 (3)–(4)](macro-potential.md#随机势在空间上的紧性)对 $w_i$ 再用一次即得 (2)。下面证明 (1)。全过程对同向场 $0<h\le1$ 一致，最后撤去场。

## 一　有限个活动点

均匀场为 $s(1,1)$，$s=h/\sqrt2$。角律仍为全格律。记 $g$ 侧的源和系数
$$
   \eta_i=-\partial_i\sum_l g_l x_l,\quad
   A_{ij}=\beta\mathbf1_{i\sim j} y_i x_j,\quad
   q_i=s y_i,\qquad q'_i=s x_i.
$$
令 $B,B'$ 为[两个互伴随算子](scalar-variance/adjoint.md)。先将活动点限制在有限集 $W\supset Q_R$，走出时终止，等价于把未知函数在 $W^c$ 延为零，保留全部离开速率。记限制后的算子仍为 $B,B'$，
$$
     (B P)_i=-v_i\partial_iP_i+\sum_j A_{ij}(P_i-P_j)+q_iP_i,
 \qquad
     (B'P)_i=v_i\partial_iP_i+\sum_j A_{ji}(P_i-P_j)+q'_iP_i .
$$
取
$$
       u=B^{-1}(v\eta/R^2),\qquad u_i=0\quad(i\notin W).             \tag{3}
$$
即按[逐点增加角度的路径](road.md#四逐点增加角度的路径)积分 $\eta_i/R^2$ 至吸收或初次离开。同理，$B'^{-1}$ 用逐点减角的路径，源项同样先除以 $v_i$。只用这些正积分算子，不需一般定义域上的可逆性。每一步吸收概率至少 $s/(s+6\beta)$。由全格势的路径式及 (3) 有
$0\le u_i\le U_i(g)$。以下各处代价与 $W$ 无关。

两个积分算子互伴随。这一点对任意非负可测源都成立，允许无穷。具体地，把 $B$ 拆成不跳转的
$-v_i\partial_i+q_i+\sum_j A_{ij}$ 和非对角项 $-A_{ij}$。第一部分的逆在给定其余角时以生存概率积分。若该角的条件密度为 $p$，则
$$
             \partial_i(pv_i)=p\Big(q'_i-q_i+\sum_j(A_{ji}-A_{ij})\Big).
$$
所以沿增角方向从 $a$ 到 $b>a$ 的生存概率乘 $p(a)v_i(a)$，等于沿减角方向从 $b$ 到 $a$ 的生存概率乘 $p(b)v_i(b)$。这就给出了单段积分算子的伴随。加上有限次跳转，矩阵按反向转置，再用单调收敛。

由[标记势的局部矩](scalar-variance/potential.md#二幂次能量)及[负次幂的去权](macro-potential.md#随机势在空间上的紧性)，$u$ 的每个有限阶矩在任意平移 $R$ 盒内平均后有一致上界。保留吸收项有
$$
   \sum_{i\in W} \mu\left[\sum_j A_{ij}(u_i-u_j)^2+q_i u_i^2\right]
                      \le C R .                                    \tag{4}
$$
事实上对 (3) 用 $2u$ 检验并减去 $B u^2$，其积分等于 $u^2$ 与 $B'1_W\ge0$ 的配对。只计 $i\in W$ 即够。右侧用局部矩和 $\eta_i$ 关于距 $Q_R$ 的拉伸指数尾。任意有限 $p\ge1$ 以下均写 $\|\cdot\|_p$ 表示在 $\mu$ 上的范数。

## 二　局部导数及其尾

记 $T_k=a_k N_k$。对任意固定 $1\le p<\infty$ 有
$$
  \|\partial_k w_i\|_p+\|\partial_k\eta_i\|_p
             +\|a_k\partial_k\log x_i\|_p
            \le C_p e^{-c_p |i-k|^{1/4}} .                          \tag{5}
$$
这里只对第一色的对数取导，$\eta_i$ 中仍可用任意 $0\le g_l\le1$。前两项来自[符号条件协方差](scalar-variance/field.md)。补充说明二阶导的求和。改变 $t_i,t_k$ 的作用只涉及接触这两点的边及两点的场，导数有界。故 $\partial_i\partial_k x_l$ 展开后是相应三个局部读数的三阶累积量、两支撑相接时的二阶累积量及全部相接时的局部项。若三点直径为 $D$，有一点与另两点都相隔至少 $D/2$。把三阶累积量写成该点与另外两点的中心化乘积的条件协方差，按两符号的正关联展开支撑对，即得 $C_p e^{-c_p D^{1/4}}$。涉及重合的项同理。对 $l$ 求和即可。

对末项先给出一致的逐环境界。以第一色正边界或正场有限图为例，$a_k\partial_{a_k}\log M_i$ 是涉及 $k$ 的边耦合乘其对数偏导之和，另加该点场乘对数偏导。对于单边耦合 $J>0$，删去它后把均值的分子写成 $\cosh J\,(A+B\tanh J)$，其中 $A,B\ge0$，分母有同样形式。因而 $J\partial_J\log M_i$ 一致有界，场用同样计算。也可用正场有限图后取极限。再计入 $x_i$ 的显式因子，得 $|a_k\partial_k\log x_i|\le C$。在 $x_i\ge e^{-\epsilon |i-k|^{1/4}}$ 上用 $\partial_k x_i$ 的条件协方差界，补集用[小磁化概率](road.md#二小磁化集)，取充分小的 $\epsilon>0$ 即得 (5)。

固定有限的 $W$ 及 $R,h>0$ 的微分可直接在逐段转移积分上做。这里记录端点及长历史的细节。以 $a_i$ 为变量在每段用新旧振幅的比例参数化，整个历史中各振幅都是原振幅乘给定比例。一次跳至 $j$ 的密度及吸收的密度分别为
$$
      \frac{a_i Z_1(a^{i,r a_i})}{Z_1(a)M_i(a)}
          \ \times\
        \begin{cases}
          \beta x_j(a^{i,r a_i}) & (j\sim i),\\
          s &(\text{吸收}),
        \end{cases}
           \qquad 0<r<1 .
$$
这里 $a$ 为段首振幅，$Z_1$ 只用比值。对原始 $\log a_k$ 的导数，转移密度的对数导数有常数界。均值部分如上，配分比用有界的局部得分。停留积分的参数同样取 $r$，被积量为生存概率乘 $a_i\,\partial_{a_i}\sum g_l x_l/R^2$，其中外面的 $a_i$ 为段首值，偏导在新值计算。这是因为 $b_i$ 与角度换元抵消。生存概率为新旧 $Z_1 M_i$ 之比。被积量及关于原始 $\log a_k$ 的一阶导均有依赖 $R$ 的上界。于是逐跳积分的导数绝对和由带一次多项式的几何尾控制。对不同的 $i,k$ 需要微分 (3) 时，也可对段首的单段积分公式先求 $t_k$ 导，再对积分端点求导。故下文所有 $\partial_k$ 在开区间成立，且 $a_k\partial_k u_i$ 一致有界，此处常数允许依赖 $R,h$。

## 三　反向停留测度

取任一平移盒 $E=z+Q_R$，令 $P>2$。给定非负测试 $F_k(t)$，在 $k\notin E$ 时取零，假定
$$
                      R^{-3}\sum_k\mu F_k^P\le1 .
$$
可先取有界测试。对每个 $k$ 记反向势
$$
    Z^k=(B')^{-1}(w f F_k/R^2),\qquad
    Z=(B')^{-1}(w f/R^2).
$$
这里 $F_k$ 作为同一个环境函数乘在各空间槽上，不能直接提出逆算子。由于
$$
         v_i\partial_i\sum_l f_l y_l
                  \ge v_i a_i N_i f_i=w_i f_i ,
$$
$Z$ 由第二色的扣除势逐项支配，因而有一致的任意阶局部平均矩。对每个 $2<r<P$ 和任意位移 $n$ 有
$$
       R^{-3}\sum_k\mu\!\left[y_{k+n} (Z^k_{k+n})^r\right]\le C_r,
                                                                    \tag{6}
$$
常数也可依赖 $P$。盒外的 $Z^k$ 按零延拓。

选 $r<r'<P$，最关键的是控制
$$
       R^{-3}\sum_k
         \mu\left[y_{k+n}
           \big((B')^{-1}(w f F_k^{r'}/R^2)\big)_{k+n}\right] .
$$
用伴随性将逆转移到从 $i=k+n$ 发出的单点源 $y_i$ 上。由[原标记势](scalar-variance/adjoint.md#标记终点的两个互伴随输运算子)，全格 $B^{-1}(y_i \mathbf1_{\{i\}})$ 在 $j$ 处等于 $K^1_{ji}/x_j$，限制在 $W$ 只使它减小。确实在正场用终点标签 $\mathbf1_{\{i\}}/s$ 即可。再用 $w_j\le x_j$ 和标记核对称性，上式至多
$$
            R^{-3}\sum_k \mu\!\left[
                      F_k^{r'}\,\frac{(K^1 f)_{k+n}}{R^2}\right]
             \le C .
$$
最后一步由 $r'<P$ 及[势的局部矩 (3)](macro-potential.md#随机势在空间上的紧性)，该处 $x_i U_i+a_i c_i$ 的估计在正场也一致。按反向停留测度作 Hölder，
$(Z_i^k)^r\le Z_i^{r(1-1/r')}\big((B')^{-1}(w f F_k^{r'}/R^2)_i\big)^{r/r'}$，
再对格点与环境的乘积测度用 Hölder 即得 (6)。

## 四　到达求导点

固定 $k$。在 $i\ne k$ 时，对 (3) 先除以 $v_i$ 再求 $\partial_k$。对吸收率和跳转率，利用
$$
      \frac{q_i}{v_i}=\frac{s b_i}{M_i},\qquad
      \frac{A_{ij}}{v_i}=\frac{\beta b_i x_j}{M_i}
                   \quad(j\sim i).
$$
置 $L_{ik}=|a_k\partial_k\log x_i|$，$e_i^2=\sum_j A_{ij}(u_i-u_j)^2+q_i u_i^2$。则沿尚未到达 $k$ 的路径，$T_k|\partial_k u_i|$ 被以下非负源的停留积分及初次跳到 $k$ 时的端值 $T_k|\partial_k u_k|$ 所控制，
$$
 \begin{aligned}
   D_{ik}
     &= R^{-2}v_i|\partial_k\eta_i|
       +\sum_{j\sim i} A_{ij}(L_{ik}+L_{jk})|u_i-u_j|
       +q_i L_{ik} u_i \\
     &\le C\sqrt{y_i}\left[
          R^{-2}|\partial_k\eta_i|
       +\left(L_{ik}+\sum_{j\sim i}L_{jk}\right)e_i
                                      \right] .                     \tag{7}
 \end{aligned}
$$
停留积分采用 $D_{ik}/v_i$。这里用 $v_i/\sqrt{y_i}\le C$，因为 $N_i\le C b_i$。更具体地，先以 $a_k|\partial_k u_i|$ 作估计。微分方程中其余各项不超过 (7) 的源，积分至首次到达 $k$，几何尾使未终止余项消失。到达前 $a_k$ 不变，且各角只增，故 $N_k$ 不减。于是初始的 $N_k$ 可在端点改用到达时的 $N_k$，源项处只用 $N_k\le1$。这一步避免了对变化中的 $N_k$ 再作微分。

在 $k$ 本身直接使用 (3)。有
$$
  x_k T_k|\partial_k u_k|\le
         C\big(R^{-2}\eta_k+e_k\big),                               \tag{8}
$$
因为 $x_k T_k/v_k=a_k^2$。若 $k\notin W$，端值取零。无论从 $k$ 出发或从邻点跳到 $k$，(8) 左边的 $x_k$ 都能由入点因子支付。

## 五　配对估计

用 (3) 的 $u$ 代替 $U(g)$ 定义 $H^W_R$。目标是
$$
        \sum_k\mu[F_k T_k |\partial_k H^W_R|]\le C_P R.            \tag{9}
$$
显式微分 $w_i$ 的项只需 $O_P(1)$，由 (5) 及 $u_i$ 的局部矩逐位移求和即可。其余项以 $R^{-3}w_i f_i F_k$ 为起始权，用 (7)、(8) 并放大为允许重复到达的反向停留积分。按第三节的伴随性，至多为
$$
 \frac C{R^3}\sum_{k\in W}\mu[F_k(R^{-2}\eta_k+e_k)]
  +\frac1R\sum_{k\in E,\ i\in W,\ i\ne k}\mu[Z_i^k D_{ik}]
  +\frac C R\sum_{k\in W,\ i\sim k}
                  \mu[Z_i^k y_i(R^{-2}\eta_k+e_k)] .                \tag{10}
$$
中间一项中 $k$ 遍及 $E$，即使 $k\notin W$ 也需保留，$i$ 遍及 $W$，$i\ne k$。首项是已经从 $k$ 出发，末项是按入率 $A_{ik}/v_i$ 计的跳入，使用 $A_{ik}\le C y_i x_k$。这里放大的源都是非负的。

对中间一项按 $n=i-k$ 分组。由 (6)，在 $R^{-3}\sum_{k\in E}\mu$ 下 $\sqrt{y_i}Z_i^k$ 的 $r$ 阶范数一致有界，因为 $r>2$。同一测度下 $e_i$ 的二阶范数由 (4) 至多为 $C/R$。由 (5) 及 Hölder，(7) 剩下的各个系数给出关于 $n$ 可和的拉伸指数尾。故中间一项至多为 $C R^{-1}R^3(R^{-2}+R^{-1})\le C'R$。末项只需六个位移，估计相同。首项直接由 (4) 及源的矩界得到 (9)。

对 $F_k$ 取对偶，令 $1/p+1/P=1$，即得 (1) 的有限活动集版本。固定 $h>0$、$R$，沿 $W$ 穷竭时 (3) 单调增至全格解，因为路径吸收前步数几乎必然有限，终值有界。再送 $h\downarrow0$ 时，用[真实标记路的联合极限](scalar-variance/potential.md#五零场的实际标记路)。这两步均可把导数界传到极限。具体地，在任一坐标 $k$ 上取有界光滑柱测试 $\psi$，支在该角的内部，用
$$
  \mu[\psi T_k\partial_k H^W_R]
     =-\mu[H^W_R (T_k\partial_k\psi+
                   (\partial_k T_k+T_k\partial_k\log p_k)\psi)] ,
$$
$p_k$ 为该点条件角密度。右边系数一致有界，且只涉及固定组条件符号矩及角，随两步联合收敛。对左边的线性泛函传递 (9) 的对偶界，用柱测试稠密性得到同一 $L^p$ 界。它给出逐角弱导数乘 $T_k$，因为对几乎所有外角，$T_k$ 在内区光滑且严格正。识别时可先取关于外角的任意有界测试与关于该角的光滑内支测试的乘积，再逐外角作一维分部积分。

这里得到的是 $R^2$ 尺度上的有界性。要让两色差与 $H_R$ 的配对趋零，还要处理这个尺度上的弱极限。仅用 Hölder 不能再省去常数阶。
