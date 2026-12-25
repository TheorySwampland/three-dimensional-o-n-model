# 消去全部二点和小盒内全部次数以后，稀疏签表仍须渐近奇异

**研究推导，待复核。** 从[二值签的恢复](binary.md)出发，可以逐点独立地把一张真签表与一张另造的签表交错。这样得到的表全域两两独立，而且每个给定尺寸以内的格盒中全部签共同独立。即使再对每一枚签独立加固定噪声，在 W 下也必须恢复一个无原子的随机量。因此这张表相对独立公平签的密度在自身律下趋于无穷。下面给出其全部 Walsh 系数，低次和局部项是在对数中精确删去的。

## 结论

取[二值签](binary.md#W-下允许的读签数)的三维最近邻零场铁磁单位球面、$N=3,4$、偶周期磁化率端点 $\beta_*$、W、可积二荷的纯牛顿平台，先送热力学极限。写 $N=d+(N-d)$，取 $N=3$ 时 $d=1$，$N=4$ 时 $d=2$，
$$
  x_i=|P_A s_i|^2,\quad q_i=x_i-d/N,\quad
              b=b_R,\quad n=R^3,\quad Y=n b^2 .
$$
对所用 $1<\rho<3/2$ 的纪录设 $e=3-2\rho$，故 $Y\gtrsim R^e$。固定 $0<\epsilon<e/2$，取
$$
                         L=\lfloor R^{e/2-\epsilon}\rfloor .
$$
对固定开盒的格点集 $I$，可以取充分慢的 $\tau_R\downarrow0$，及充分小的固定 $\eta>0$，令 $J\subset I$ 以概率
$$
                           \delta=\frac{C_0\tau_R}{\eta^2 Y}
$$
独立逐点选取，$C_0$ 为充分大的绝对常数。取 $J$ 在原图抽样以前完成。

在多项式环中令各变量 $u_i^2=0$，写 $u_A=\prod_{i\in A}u_i$。这里集合下标 $A$ 与颜色块分开使用。令
$$
   Z_J(u)=\mathbb E\prod_{i\in J}(1+\eta q_i u_i),\qquad
           \log Z_J(u)=\sum_{\emptyset\ne A\subset J} c_A u_A .
$$
常数项为一的对数由有限级数给出。$c_A$ 是原振幅相应的联合累积量乘 $\eta^{|A|}$。定义
$$
    D_J(u)=\sum_{\substack{\emptyset\ne A\subset J\\
                     |A|\le2\ {\rm 或}\ \operatorname{diam}_\infty A\le L}}
                                  c_A u_A .
$$

在一批概率趋一的位置表上，存在给定 $J$ 的签表 $S\in\{-1,1\}^J$，其各次矩为
$$
 \boxed{\qquad \mathbb E\!\left[\prod_{i\in J}(1+u_i S_i)\,\middle|\,J\right]
             =\exp\!\left((\log Z_J-D_J)(u/2)\right) .
           \qquad}                                                   \tag{1}
$$
其余位置表直接取独立公平签。以下均可兼用原自旋的联合律。

* 在每张给定的位置表上，$S$ 的各点都是公平签，两两独立。任何 $\ell^\infty$ 直径不超过 $L$ 的点集内共同独立。$N=4$ 时任意三个位置也共同独立。
* 令 $S'$ 为把 $S$ 每枚以概率 $1/2$ 换成独立公平签的结果，各次选择相互独立，且独立于此前的一切。只给 $J,S'$ 即可恢复[单块高斯报告可恢复的全部磁平方](local.md#结论)。定向后的磁平方预测还可取为 $S'$ 的递增函数。
* 令 $\mathcal U_J$ 为独立公平签律，写 $W_J=d\mathcal L(S\mid J)/d\mathcal U_J$。则
  $$
                 \boxed{\qquad W_J(S)\to\infty\quad\text{依概率}.\qquad}  \tag{2}
  $$
  特别地，给定位置表后对独立公平签的总变差趋于一，相对熵趋于无穷，两项都按位置表依概率成立。

## 稀疏位置上的两个界

令 $G_{ij}$ 为未乘 $\sqrt2$ 的单轴普通二点，$\Xi_{ij}=\mathbb E q_i q_j$。格点上有
$$
      0\le G_{ij}\lesssim (1+|i-j|_\infty)^{-1},\qquad
      0\le\Xi_{ij}\lesssim G_{ij}^2,\qquad
                       \max_i\sum_{j\in I}\Xi_{ij}\lesssim Y ,
$$
见[普通二点的界](../discovery/overlap.md#两份配对)、[张量二点的比较](../../large-charge/tensorhardy.md#结论)及可积纪录。给定中心 $i\in I$，记 $B_i=\{j\in I:|i-j|_\infty\le L\}$。有一个**不依赖于固定 $\eta$** 的 $M<\infty$，使下面的事件概率趋于一，
$$
    \max_{i\in I}\sum_{j\in J}\Xi_{ij}\le M,\qquad
    \max_{i\in I}\sum_{\substack{j,k\in B_i\cap J\\j\ne k}} G_{jk}^2
                                                  \le M .             \tag{3}
$$

第一式中，距离在 $R^{e/4}$ 以内的选中点数期望至多 $C_\eta R^{-e/4}$。取整数 $h>12/e$，用第 $h$ 个下降阶乘矩后可对所有中心求并，故这部分用确定常数即够。其余每项至多 $C R^{-e/2}$，总和的期望至多 $C_\eta\tau_R\to0$。将和乘 $c R^{e/2}$ 作指数估计，用 $0\le u\le1$ 时 $e^u-1\le2u$，则超过一的概率至多 $\exp(-c' R^{e/2})$。可取遍所有位置。完全相同的证明给出
$$
              \max_{j\in I}\sum_{k\in J:\,|k-j|_\infty\le 2L}
                                         G_{jk}^2\le M_1
$$
以概率趋一成立。这里远部总期望也足够小，因为 $\delta L\lesssim_\eta R^{-e/2-\epsilon}$。

对固定 $i$ 取 $B_i\cap J$ 内所有不同端点的无序边，边重为 $G_{jk}^2$。总重记为 $U_i$。在上面的行和控制下，取走一条边及两端所连全部边，损失至多 $2M_1$。所以若 $U_i>2k M_1+1$，依次选取 $k$ 条互不触端边所得的乘积之和至少为一。其期望至多为
$$
             \left(\delta^2\sum_{j,l\in B_i:\,j\ne l}G_{jl}^2\right)^k
                       \le (C\delta^2 L^4)^k
                       \lesssim_{\eta,k} R^{-4k\epsilon}.
$$
左式用每份选法有 $2k$ 个不同位置。固定 $k>3/(4\epsilon)$，就能再取遍所有中心，证毕。

## 小盒里的对数系数

在 (3) 上，
$$
                 \max_{i\in J}\sum_{A\ni i}
                       2^{|A|}|[u_A]D_J|\le1                      \tag{4}
$$
只需 $\eta>0$ 固定得足够小。两点部分由 (3) 第一式和 $c_{\{i,j\}}=\eta^2\Xi_{ij}$ 直接得到。其余只须控制 $B_i\cap J$ 上全部对数系数的带权绝对和。

为此令 $K=B_i\cap J$。所有子集 $A\subset K$ 都有 $\mathbb E\prod_{i\in A}q_i\ge0$。事实上用[无色圈的独立染色](../amplitude/sparse.md#给定无色圈的独立染色)，每处只取一次，取到一点的余量时其中心化因子均值为零。其余只剩各圈的中心化 Bernoulli$(d/N)$ 变量的矩，因 $d/N\le1/2$ 全部非负。

在这些位置取 $d$ 份独立实高斯向量 $\Phi_a$，每份核为 $G$。$0<t\le1$ 时，由[一个或两个分量的同色 Wick 上界](../../os/vector/cluster.md#常数-1-的范围)，
$$
  \sum_{\emptyset\ne A\subset K}t^{|A|}\mathbb E\prod_{i\in A}q_i
   \le \mathbb E\prod_{i\in K}
        \left(1-t d/N+t\sum_{a=1}^d\Phi_{a,i}^2\right)-1 .          \tag{5}
$$
先把每个原因子写成 $1-td/N+t x_i$ 再展开，所以应用 Wick 上界时所有系数非负。

将右边的每个平方减去方差 $1/N$，常数项变成一。在 Wick 配对中，同一点的两条腿不再彼此相接。非空项按圈分解，每个圈至少有两个点且共用一种颜色。写 $B_{jl}=G_{jl}\mathbf1_{j\ne l}$，取 $K$ 上的矩阵。于是右边至多为
$$
        \exp\!\left(d\sum_{r\ge2}(2t)^r\operatorname{tr} B^r\right)-1.
$$
确实按每个圈任取一份有起点和方向的列举，每个点只有两种槽次序。对给定圈数取有序圈表并除以圈数的阶乘，再放开互异位置的约束即得此上界，长度二的重边也已包括。由 (3)，$\operatorname{tr} B^r\le M^{r/2}$。故取 $t=2\eta$，(5) 左侧至多 $C_M\eta^2$。

在 $K$ 的多仿环上，所有系数的绝对值乘 $2^{|A|}$ 再求和是次乘性的范数。此范数下 $Z_K-1$ 的大小正是刚估计的左侧。若其小于 $1/2$，则 $\log Z_K$ 的范数至多两倍。置其余变量为零与取对数交换，所有包含 $i$ 且直径至多 $L$ 的系数均已覆盖。这证明了 (4)。

## 用虚拟签表消去或放回这些系数

给定有限点集，假设 $D=\sum_{A\ne\emptyset}d_A u_A$ 满足 (4) 的条件，即每点的 $\sum_{A\ni i}2^{|A|}|d_A|\le1$。那么 $\exp(D)$ 和 $\exp(-D)$ 都是某些真实签表的矩多项式。

为证，先造一族随机的互不相交子集，使每族互不交的预定子集同时入选的概率恰为对应 $|d_A|$ 的乘积。对任意点集 $T$ 定义
$$
          B(T)=\sum_{\mathcal M}\prod_{A\in\mathcal M}(-|d_A|),
$$
和遍历 $T$ 中互不相交的非空子集族，包含空族。逐点归纳得 $B(T)\ge B(T\setminus\{i\})/2>0$。确实若已知真子集上的结论，在
$$
 B(T)=B(T\setminus\{i\})-
               \sum_{i\in A\subseteq T}|d_A|B(T\setminus A)
$$
中将 $B(T\setminus A)$ 用 $2^{|A|-1}B(T\setminus\{i\})$ 上控即可。故对规定的同时入选概率作容斥，恰取某族 $\mathcal M$ 的概率为
$$
     \prod_{A\in\mathcal M}|d_A|\,
                         B\!\left(T\setminus\bigcup_{A\in\mathcal M} A\right)
                         \ge0 .
$$
空约束的概率为一，因此这给出所要概率律。

在每个入选 $A$ 内独立抽取乘积为 $\operatorname{sgn}d_A$ 的均匀签，未占点用独立公平签。任何入选集合内取非空真子集的乘积期望为零。故联合矩恰为按各个不交分割求 $d_A$ 乘积之和，即多仿环中的 $\exp D$。换号后同理。

对两份独立签表 $U,V$，逐点独立以等概率选择该处的 $U$ 或 $V$，记结果为 $U\star V$。记 $T_r$ 为逐点独立地以概率 $r$ 保留原签，否则换为新公平签。以 $Z$ 表示相应矩多项式，有
$$
              Z_{U\star V}(u)=Z_U(u/2)Z_V(u/2),\qquad
                         Z_{T_r U}(u)=Z_U(ru).
$$
各次交错和加噪用新的独立随机数。

现在取 (3) 上的 $J$。按上面的构造，令 $V_-,V_+$ 是矩多项式为 $\exp(-D_J),\exp(D_J)$ 的两份虚拟签表，相互独立且不读原图。取真签表 $U$，给定 $x$ 时各点独立且 $\mathbb E[U_i\mid x]=\eta q_i$。则
$$
             S=U\star V_-,\quad S'=T_{1/2}S,\qquad
                       W=S'\star (T_{1/4}V_+)
$$
给出 (1)，且在给定原图以后，$W$ 的矩多项式为
$$
           \prod_{i\in J}(1+\eta q_i u_i/8).
$$
因此 $W$ 仍是逐点独立的真签，只将强度减到原来的八分之一。这一最后一步可以只用 $J,S'$ 以及独立随机数实现。

由 (1)，任何直径至多 $L$ 的一组位置，把其余变量取零后只余常数一，故该组签共同独立公平。所有两点也一样。$N=4$ 时两块等维，真签同时换号分布不变，全部奇次对数系数都为零，故三点一样成立。

将[二值签比较](binary.md#一个坐标的比较)中的取一概率改成 $1/2+\eta q_i/16$，计算不变，取 $C_0$ 充分大即能支配精度 $\tau_R/Y$ 的高斯报告。故 $W$ 恢复所需磁平方。坏位置表的概率趋零，先截断再由高矩恢复即可。实际在 $S'$ 上使用预测时，先按上述方法模拟 $W$，再平均去掉模拟随机数。给定 $W$ 后的定向磁平方预测为递增函数，由格条件及每枚签的似然比单调。模拟时，固定虚拟表和逐点选择后，$W$ 对 $S'$ 逐点递增，故预测器也保持递增。

## 从可再加噪的恢复推出渐近奇异

先说明独立换签对相对熵的作用。固定 $J$，对任一签律 $\nu$，有
$$
                 \mathrm{KL}(T_r\nu\mid\mathcal U_J)
                          \le r\,\mathrm{KL}(\nu\mid\mathcal U_J).
                                                                    \tag{6}
$$
确实先给出哪些位置保留。给定保留集 $A$ 后，左侧的条件费用等于 $\nu$ 在 $A$ 上的边缘相对公平签的费用。按任意固定次序用链式公式，每个保留位置在只给此前保留位置时的平均费用，不超过给出全部此前位置时的平均费用。再对 $A$ 取均值，并用混合的凸性即可。

在可恢复的块里取一枚非零非负光滑测试，其极限没有原子。实际上对牛顿高斯场的 Wick 平方取该窗，沿一个使窗内平方积分为正的高斯坐标条件展开，给出其它坐标后是该坐标的二次多项式，最高次系数非零。故对于任意固定整数 $k\ge2$，可以只用原图构造 $k$ 值读数 $F$，概率趋于均匀，且由 $J,S'$ 预测的错误率趋零。取按极限分布等分的门槛并使平滑半径沿对角列趋零即可。特别 $F$ 与 $J$ 独立。

若 (2) 不成立，沿一列有 $E=\{W_J(S)\le M\}$，固定 $M\ge1$，且 $\Pr(E)\ge c>0$。以 $H_E,I_E$ 表限制到 $E$ 并归一以后的熵及互信息。则
$$
 \begin{aligned}
          H_E(F\mid J)&\ge\log k-\log(1/c)-o(1),\\
     H_E(F\mid S',J)&=o(1),\\
       \mathbb E_E\mathrm{KL}(\mathcal L_E(S\mid J)\mid\mathcal U_J)
                    &\le\log(M/c) .
 \end{aligned}
$$
第一式因限制后 $(F,J)$ 的律相对于均匀 $k$ 值乘原位置律的密度至多 $(1+o(1))/c$。第二式用固定 $k$ 的错误率界。第三式同样是联合密度界再用链式公式。

事件 $E$ 在给 $S$ 加噪以前决定，故在给定 $F,J$ 后可以对限制律用 (6)，得到
$$
 \begin{aligned}
    I_E(F;S'\mid J)
       &\le\mathbb E_E\mathrm{KL}(\mathcal L_E(S'\mid F,J)
                                                     \mid\mathcal U_J)\\
       &\le\tfrac12\big(I_E(F;S\mid J)+\log(M/c)\big)
        \le\tfrac12\big(H_E(F\mid J)+\log(M/c)\big).
 \end{aligned}
$$
与前两项比较，$H_E(F\mid J)\le\log(M/c)+o(1)$，取足够大的固定 $k$ 矛盾。故 (2) 成立。给定 $J$，事件 $W_J>M$ 在公平签下的概率至多 $1/M$，在真律下的概率依位置表趋一。让 $M$ 任意大给出总变差及相对熵的结论。

特别由 Parseval 恒等式，有以下只涉及原图联合累积量与随机位置的必要条件，
$$
       \sum_{\emptyset\ne A\subset J}
       4^{-|A|}\left|[u_A]\exp(\log Z_J-D_J)\right|^2
                   \longrightarrow\infty\quad\text{依概率}.
$$
这里只在 (3) 上使用该多项式。去掉的局部次数没有上限。尚须控制跨越长距离而又含有许多短距离点对的项，以及随格距增长的高次项。
