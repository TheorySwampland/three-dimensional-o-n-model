# 单对数损失的正场横向质量下界

**研究推导，待复核。** 三维临界最近邻自由 XY 取 $\beta_\chi$，假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)一致有界及[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。以 $a_s^2=G_\infty(0,s e_1)$ 记全格普通零场单分量二点，$a_s$ 正规变化，指数为 $-\Delta$。令 $H_s=(s^3a_s)^{-1}$。对沿第一轴的真实正场 $H$，写 $K_H(x)=\langle\sin\theta_0\sin\theta_x\rangle_H$，
$$
          m_T(H)=\sup\{m\ge0:\ \sum_x e^{m|x_1|}K_H(x)<\infty\}.
$$
则有
$$
     \boxed{\qquad
           \frac{c}{\log(2+s)}\le s\,m_T(H_s)\le C .
              \qquad}                                               \tag{1}
$$
把 $a_s$ 换成同阶的磁单位，或把剂量乘任意固定正常数，结论不变，常数可随之改变。上界及归一比较用[自然指数及实场单调性](../../../ising-to-o-n/work/xy-cft/smoothing/mass.md)。下面只证下界。相对于该页的 $\exp(-C\sqrt{\log(2+s)})$，改进来自[两窗接触](port.md)及在贯穿上每小段各截断一次。尚未去掉 (1) 的对数。

## 接触簇的体积先截断

先在任意有限削弱图上取非负纵场 $h$，$u\le h$，$u\ge0$ 有固定逐点上界，支于直径至多 $C_0s$ 的点集。取非负体窗 $f$ 满足 $G_\infty(f,f)\le C_0$。沿用[二窗估计](port.md#二窗估计)的簇表，记
$$
     F_C=\sum_{i\in C} f_i r_i,\qquad U_C=\sum_{i\in C}u_i r_i,
     \qquad V=\sum_{C:U_C>0}F_C,\qquad M=E\sum_C F_C U_C .
$$
则
$$
         \boxed{\qquad E\min(V,1)
                    \ge c\,\frac{M}{M+\log(2+s)} .\qquad}          \tag{2}
$$
只要求 $M$ 有正下界时右侧即有 $c'/\log(2+s)$，允许 $M$ 很大。

确实按独立簇号和[实色配偶](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，
$$
       E\sum_C U_C F_C^3\le \langle Y_uY_f^3\rangle_h
                            \le 3M G_\infty(f,f).
$$
先取走 $u$ 到其实际配偶的一条路，剩下两枚 $f$ 标签在任一余振幅图的核至多为全格零场值。固定 $A$ 充分大，令 $Z=\sum_{C:F_C\le A}F_C U_C$，则 $E Z\ge M/2$。由[对数二阶界 (2)](port.md#二窗估计)，
$$
    E\sum_C F_C U_C^2\le C M\log(2+s).
$$
异簇部分有
$$
         E\sum_{C\ne C'} F_C U_C F_{C'} U_{C'}\le M^2 .
$$
给定四枚编号标签，两对在不同簇时各自必须按指定的配偶连接，因为每条横色实路都在某一簇内。去掉异簇要求后，右边用[指定腿的矩阵上界 (1)](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一次有号的横场检验)中 $a=b=u$、共同另一端为 $f$。所以
$$
         E Z^2\le M^2+C_A M\log(2+s).
$$
逐份由 Cauchy 有 $Z^2/V\le\sum_C F_C U_C^2$，在 $V=0$ 时置商为零。对 $Z$ 用权 $\min(V,1)$ 的 Cauchy，并用 $1/\min(V,1)\le1+1/V$，得 (2)。

## 每段内的条件截断质量

采用[中间正场的几何](../../../ising-to-o-n/work/xy-cft/smoothing/graded.md)，$R\ge s$，$J=R/s$，两端 $u,v$ 分别支于 $Q_R$ 及 $Q_{8R-1}^c$，$Q_b$ 是最大范数球。置
$$
         l=u+v,\quad w=H_s\mathbf1_{Q_{6R}\setminus Q_{2R}},
                    \qquad T=K_{l+w}(u,v).
$$
先取有限场，在含 $Q_{9R}$ 的有限自由盒中，或只取 $Q_{8R}$ 且把外端放在其最外层。以 $\perp$ 表外场改作 $Y_l+X_w$。在实际配对中数 $u$ 到 $v$ 的路径数 $N$，把第二色符号的场边接到固定正号 $\partial$，置
$$
             S=\sum_i w_i r_i\mathbf1_{\{i\leftrightarrow\partial\}} .
$$
用[正交场抽样](../../../ising-to-o-n/work/xy-cft/smoothing/orthogonal.md)及两场端各离中间场有固定比例间隙，得
$$
              E_\perp N\ge T,\qquad E_\perp N^2\le C T,
                         \qquad E_\perp S\le C .                    \tag{3}
$$
在按 $N$ 加权的测度上标出一条贯穿，给定路径 $\gamma$ 与余振幅。由同页的联合律，可在只保留 $X_w$ 的余图中取横色 FK 表及独立补开位，路径本身全部通到 $\partial$。用余图连通到该路并只在最后一条边上使用补开，所有接上的点在原图均通到 $\partial$。用 $q_i=|\sin\theta'_i|$ 记余图单位绝对值，$r_i'=p_i q_i$，原图 $r_i^2\ge1-p_i^2+(r_i')^2$（撤去横场以前为等式），故 $r_i\ge q_i$。在路外 $p_i=1$。

取 $d=\lfloor\epsilon s\rfloor$，$\epsilon>0$ 充分小固定。先只取大 $s$。在路上任选 $3R\le|b|_\infty\le 5R$ 的点。在 $b+Q_{Cd}$ 内只取局部连接，$C$ 足够大固定。令
$$
       f=H_s \mathbf1_{b+Q_d},\qquad
       B_b=\min\left(1,\sum_{i} f_i q_i
                   \mathbf1_{\{i\text{ 局部接上 }\gamma\}}\right).
$$
路点本身算接上。最后一步只用[局部补开](../../../ising-to-o-n/work/xy-cft/arm/box.md#一个较小的接线图)给出的较小图，特别其独立位可永久设定。则对余图在大盒外的绝对值、两端均在外的开边和局部补开位的任意记录，有
$$
               E[B_b\mid\gamma,p,\text{外记录}]
                                   \ge c/\log(2+s).                \tag{4}
$$

为证 (4)，内退两层，在 $b+Q_{Cd-2}$ 中挖去路径全部点，得 $\Omega$。将孔及外沿全钉第一轴正向，诱导纵场分别记 $u',v'$，并保留 $w|_\Omega$，记总场 $h'$。对 $z\in b+Q_d$ 且 $z\notin\gamma$，有
$$
            K_{h'}(z,u')\ge c a_d .
$$
这正是[中间场内的 Ward 下界](../../../ising-to-o-n/work/xy-cft/smoothing/graded.md#路径经过的每一处都有接入质量)。由路径从 $b$ 至首次离开 $b+Q_d$ 的坐标投影，使用[线场下界](../../../ising-to-o-n/work/xy-cft/channel/filament.md#内端有线段时的-ward-下界)，再减去外边界及本地场的磁化上界 $C_1 a_{\lfloor(C-2)d\rfloor}+C_2(Cd)^3 a_{\lfloor Cd\rfloor}^2 H_s$。按正规变化先选大 $C$ 再选小 $\epsilon$ 即可。$G_\infty(f,f)$ 一致有界。

若 $b+Q_d$ 至少一半的点不在路上，则在 $\Omega$ 中取 $f|_\Omega$ 及 $u'$ 作 (2) 的窗，$M\ge c H_s d^3 a_d\ge c_\epsilon>0$。故在孔域比较图中，只数与孔的邻点相接的簇，其截断体积期望至少为 $c/\log(2+s)$。从[余图的局部条件](../../../ising-to-o-n/work/xy-cft/channel/ward.md#余图的局部条件)知，放回路径的实际余振幅，保留外记录，上述只用 $\Omega$ 内部边和绝对值的递增读数仍有此下界。

最后的补开还需保持截断。只给出 $\Omega$ 内开边及原外记录，用 $I$ 记已接到邻孔点的点集，$V_0=\sum_{i\in I} f_i$。对每个 $i\in I$ 按固定次序选一枚本簇的邻孔点 $j$ 及孔点 $y\sim j$。按[最后一边的比较](../../../ising-to-o-n/work/xy-cft/smoothing/touch.md#给定一条已抽路径后的接通)，同时要求 $q_i,q_j,q_y$ 至少为 $1/2$ 有固定正概率。确实这至多是三个未给定振幅的点，有界邻强和场下，已读开边的因子随端幅递增，已读闭边和纵色配分只付固定倍，未读边的横色符号配分亦递增。若 $p_y\ge1/4$ 用未读的余图末边，否则用独立补开位。因此每个 $i\in I$ 有
$$
                  E[q_i\mathbf1_{\{i\text{ 接上}\}}\mid
                               \text{所给边和外记录}]\ge c .
$$
以 $1+V_0$ 为分母对 $i$ 加权求和，得到 $E[B_b\mid\text{所给边和外记录}]\ge c V_0/(1+V_0)$，因为只取这些点的未截断质量至多为 $V_0$。而 $\min(1,V_0)$ 已从上盖住前面的截断体积。若至少一半点已在路上，只用这些点和同一分母办法，单点振幅下界直接给常数。于是 (4) 成立。

## 沿路累积

沿最大范数从 $3R$ 到 $5R$ 选 $k\ge c J$ 个这样的点 $b_j$，使对应的大盒两两分开至少两层。每处 $B_{b_j}$ 只用本大盒内记录。按 (4) 和 $e^{-b}\le 1-(1-e^{-1})b$ 对 $0\le b\le1$ 成立，逐盒条件化得
$$
       E\left[e^{-\sum_{j=1}^k B_{b_j}}\mid\gamma,p\right]
                           \le \exp(-cJ/\log(2+s)).
$$
这里先给出路及余振幅后才选定盒。取 $t=c'J/\log(2+s)$，常数充分小，因 $\sum_j B_{b_j}\le S$，按每条被标出的路积分得到
$$
      E_\perp[N\mathbf1_{\{S<t\}}]\le e^{-t} E_\perp N.
$$
若 $t\ge1$，在互补事件上由 (3) 及 Cauchy 有
$$
      (1-e^{-t})T\le E_\perp[N\mathbf1_{\{S\ge t\}}]
                  \le C\sqrt{T/t}.
$$
故包括 $t<1$ 的情形，利用未加中间场时两端曲率有界，
$$
           \boxed{\qquad T\le C\min(1,\log(2+s)/J).\qquad}          \tag{5}
$$
对有界小 $s$ 可沿路直接选固定间距的路点，各点有固定正的截断均值下界。亦可只在充分大 $s$ 使用 (5)。

取 $R=\lceil A s\log(2+s)\rceil$。令 $A$ 充分大，按[正交端的同号比与条件穿越](../../../ising-to-o-n/work/xy-cft/smoothing/mass.md#正交端的同号比)，同号和异号第二轴硬端配分差除以和至多为 $C T$，因此可使一块在任意外记录下的横色 FK 穿越概率小于任意固定正数。分块选取不交大盒，按该页的格块链计数即得 (1)。此处使用的是正场的真格点率。
