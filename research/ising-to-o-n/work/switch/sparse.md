# 相对熵集中位置的四次对数上界

考虑[自由柱的高斯中介](fold.md)，$2\le N<\infty$ 固定。以下比较从短柱到左端增加一层后的记录律。柱距 $n$，矩形截面 $B$，面积 $A$。令 $D_k$ 为第 $k$ 层至右端的记录相对熵。对第 $k,k+1$ 层的自旋 $X,Y$，将两层间每个位置 $j$ 的垂边用独立高斯中介
$$
 Z_j=\sqrt\beta(X_j+Y_j)+G_j
$$
表示。条件于中介以后两侧独立。沿用[指定位置的损失](propagate.md#指定点的相对熵与全柱求和)
$$
 E_{k,i}=\mathcal D(X_i,Z_{\ne i})-\mathcal D(Y_i,Z_{\ne i}),
$$
$\mathcal D$ 指同一记录在两种柱下的相对熵，短柱在前。此前的估计将各层的最大值相加，未限制同一层内可同时出现多少个异常点。

## 结论

取任意固定 $\delta>0$，记 $M_k=\#\{i:E_{k,i}\ge\delta\}$。对 $0<\epsilon<1$，有
$$
 \boxed{\quad
 \sqrt{M_k}\le C_{\delta,N,\beta}(D_k-D_{k+1}),\qquad
 \sum_{k=\lfloor\epsilon n\rfloor}^{n-1}\sqrt{M_k}
       \le C_{\epsilon,\delta,N,\beta}\frac A{n^2}\log^2(2n).
 \quad}                                                            \tag{1}
$$
特别是对三维各边同阶的普通自由盒，
$$
 \boxed{\displaystyle
       \sum_{k\ge\lfloor\epsilon n\rfloor} M_k
               \le C_{\epsilon,\delta,N,\beta}\log^4(2n).
 }\tag{2}
$$
这些都是所有横截面位置的结果，包括截面中心。结论没有排除唯一一个指定位置发生集中。

以下也给出一个不取阈值的版本。给定第 $k$ 条接缝的全部中介 $Z$，记
$$
 b_{k,i}=\mathbb E_P\left|
     \mathbb E_P[X_i\mid Z]-\mathbb E_Q[X_i\mid Z]\right|^2 ,
$$
其中 $P,Q$ 为短、长柱概率。则对任意 $S\subset B$，$m=|S|\ge1$，
$$
 \boxed{\displaystyle
    \left(\sum_{i\in S} b_{k,i}\right)^2
       \le C_{\beta,N}\,m^{3/2}(D_k-D_{k+1}).
 }\tag{3}
$$
由此处起只需 $\beta$ 位于固定正紧区间。全部柱的几何只在最后求和时进入。若按 $b_{k,i}$ 的大小而非 $E_{k,i}$ 计数，则 (1) 第一常数可取 $C_{\beta,N}\delta^{-2}$。

## 只移动所选位置的中介

在 $S$ 上取
$$
 Z_i(a)=a X_i+(\beta/a)Y_i+G_i ,
$$
其余仍取平衡系数 $\sqrt\beta$。给定 $P,Q$ 中任一种实际相邻层样本，全部 $G$ 独立标准高斯。$a$ 变化不改变原自旋联合律。以 $D(a)$ 表示两柱观测整个 $Z(a)$ 的相对熵。数据处理给
$$
 D_{k+1}\le D(a)\le D_k .
\tag{4}
$$
确实，从 $X$ 到中介的核在两柱相同，给定中介后右边的条件律也相同。令 $m_P(a,z),m_Q(a,z)$ 为两个左半柱后验的 $X_S$ 均值，均取整组向量。则
$$
 D'(a)=a\,\mathbb E_P\|m_P(a,Z(a))-m_Q(a,Z(a))\|^2.
\tag{5}
$$
这是[连续高斯中介](fold.md#连续的高斯中介)逐点选强度的版本。下面直接给出一条实变量证明，同时控制二阶导数。

把左右两边切开，写 $p_a(z),q_a(z)$ 为中介左侧在短、长柱中分别给出的未归一化权。以短柱为例，
$$
 p_a(z)=
 \int \exp\left\{a\sum_{i\in S}z_i\cdot x_i-a^2m/2
       +\sum_{i\notin S}(\sqrt\beta z_i\cdot x_i-\beta/2)\right\}
       d\omega_P(x),
$$
其中 $\omega_P$ 是未接右半柱时左面末层的权，$q_a$ 用 $\omega_Q$。两柱的右侧权相同，故存在与 $a$ 无关的常数 $C$，使
$$
 D(a)=U(a)-V(a)+C,\qquad
 U(a)=\mathbb E_P\log p_a(Z(a)),\quad V(a)=\mathbb E_P\log q_a(Z(a)).
$$
在同一真样本 $X,Y,G$ 下，上式积分中随 $a$ 变化的部分为
$$
 a^2 X_S\cdot x_S+\beta Y_S\cdot x_S+aG_S\cdot x_S-a^2 m/2 .
\tag{6}
$$
对任一左权 $r=p,q$，相应后验均值记为 $m_r$。直接沿样本求导得到
$$
 \frac d{da}\mathbb E_P\log r_a(Z(a))
 =\mathbb E_P\big[(2aX_S+G_S)\cdot m_r(a,Z(a))-am\big]
 = a\,\mathbb E_P[2m_P\cdot m_r-\|m_r\|^2].
\tag{7}
$$
后一式对 $G_S$ 分部积分，用
$\operatorname{div}_{z_S}m_r=a(m-\|m_r\|^2)$，因为各位置是单位自旋。两个读数相减就是 (5)。固定柱和 $a$ 的正紧区间上，(6) 的一阶、二阶导数至多是 $m,\sqrt m\,\|G_S\|$ 的固定倍数之和，条件方差项至多为这类界的平方。因此期望、微分及高斯分部积分均可交换。

## 一侧二阶导数

关键是只需 $D''$ 的上界。对长柱项 $V$，(6) 的二阶导数至少为 $-3m$，取对数积分后还加上非负条件方差。所以
$$
 V''(a)\ge-3m .
\tag{8}
$$
无需用短柱的观测律去估计长柱高阶后验矩。

短柱项由 (7) 有 $U'(a)=a\,\mathbb E_P\|m_P\|^2$。固定 $z$ 求后验导数时，联合观测的得分为
$$
 \Lambda=\sum_{i\in S}
  (Z_i(a)-aX_i-\beta Y_i/a)\cdot(X_i-\beta Y_i/a^2).
$$
在真实联合律中，给定 $X,Y$ 后这是方差至多 $(1+\beta/a^2)^2m$ 的中心高斯。令 $g(z)=m_P(a,z)$，则
$$
 \frac d{da}\mathbb E_P\|g(Z(a))\|^2
   =\mathbb E_P\big[(2g(Z(a))\cdot X_S-\|g(Z(a))\|^2)\Lambda\big].
\tag{9}
$$
具体地，后验导数为 $\operatorname{Cov}_P(X_S,\Lambda\mid Z)$，观测边缘的对数导数为 $\mathbb E_P[\Lambda\mid Z]$，两项合并即得。因 $|2g\cdot X_S-\|g\|^2|\le3m$，(9) 的绝对值至多 $3(1+\beta/a^2)m^{3/2}$。结合 (8)，有
$$
 \boxed{\qquad D''(a)\le C_\beta m^{3/2},
          \qquad \sqrt\beta/2\le a\le\sqrt\beta .\qquad}
\tag{10}
$$
这个界不含原柱的宽度和长度。

令 $a_0=\sqrt\beta$，$J=D'(a_0)=a_0\sum_{i\in S} b_{k,i}$。因 $J\le4a_0 m$，可取充分大的 $C_\beta$ 使 $d=J/(2C_\beta m^{3/2})\le a_0/2$。由 (10)，从 $a_0$ 往左长 $d$ 的区间上 $D'\ge J/2$。由 (4)，
$$
 D_k-D_{k+1}\ge D(a_0)-D(a_0-d)
           \ge J^2/(4C_\beta m^{3/2}).
$$
这证明 (3)。

## 从指定位置的相对熵到后验均值

对每个 $\delta>0$ 有常数 $c(\delta,N,\beta)>0$，使任意 $k,i$ 满足
$$
 E_{k,i}\ge\delta \quad\Longrightarrow\quad b_{k,i}\ge c(\delta,N,\beta).
\tag{11}
$$
为证，固定其余中介 $Z_{\ne i}$。在删除第 $i$ 条垂边的柱中，给定这些中介后左右两边独立。用 $p,q$ 表示短、长柱的左侧单点律，用 $r$ 表示共同的右侧单点律。所有这些律在球面上都有一致正的密度下界、一致上界及一致 Lipschitz 常数。理由是该点没有中介场，条件于全部其余自旋时最多有五条相邻边，估计在平均后保留。故可把 $(p,q,r)$ 限在不依赖柱的紧集上，采用密度一致收敛拓扑。

加回垂边后，固定其余中介的两单点联合律分别为
$$
 c_{p,r}^{-1}p(dx)r(dy)e^{\beta x\cdot y},\qquad
 c_{q,r}^{-1}q(dx)r(dy)e^{\beta x\cdot y}.
$$
给定 $X_i$ 后的 $Y_i$ 核相同。故 $E_{k,i}$ 是给定 $Y_i$ 后两个左单点条件律的相对熵在短柱下的平均。先只平均 $Y_i$，所得数记为 $e(p,q,r)$。它连续有界。另一方面给定新增的平衡中介 $z$ 后，左右再分离，两左单点律分别为 $p,q$ 按 $e^{\sqrt\beta z\cdot x}$ 倾斜的概率。把两均值差的平方按上述短柱联合律及 $z$ 的高斯核积分，记为 $b(p,q,r)$。它也连续有界。两函数的零点都是 $p=q$。对后者，若积分为零，因中介处处有正密度且均值连续，两个单点矩母函数的对数梯度处处相同，故两律相等。

若 $\mathbb E_P e(p,q,r)\ge\delta$，则 $e\ge\delta/2$ 的事件有一致正的概率，且在该紧集上 $b$ 有严格正下界。这就给出 (11)。只使用了每个单点条件密度的一致界，不要求整层的概率可比。

最后令 $S$ 恰为满足 $E_{k,i}\ge\delta$ 的全部位置。(3)、(11) 给出 (1) 第一式。逐层相加，再用[折回估计](fold.md#加长一个端点)给 $D_{\lfloor\epsilon n\rfloor}$，即得 (1) 第二式。各边同阶时，$\sum_k M_k\le(\sum_k\sqrt{M_k})^2$ 证明 (2)。
