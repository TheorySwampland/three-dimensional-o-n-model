# 负响应的两个矩足以排除上增长指数一

**研究推导，待复核。** 对 $N=3,4$，不预设 W，沿用仓内端点及桥估计，得到
$$
        \boxed{\qquad x=\limsup_{R\to\infty}
           \frac{\log\sum_{|i|_\infty\le R}\nu(s_0\cdot s_i)}
                {\log R}>1 .\qquad}                                \tag{1}
$$
三维零场最近邻铁磁单位球面自旋，$\nu$ 在[偶周期磁化率阈值](../README.md#阈值态与单位)取偶周期极限。本页没有得到下增长指数大于一，也没有处理 $N\ge5$。关键在于[两桥估计](../beyond/thin.md#两条前缀和共同终点)中，把负响应的 $5/2$ 阶矩和它自身的**一阶矩**合用，再与共同续接质量的四阶矩配对。数完位置以后，每档还余 $\ell^{-1/3}$。

## 反设与两桥余项

取 $z=s^1+\mathrm i s^2$、$G(i,j)=\nu(z_i\bar z_j)$、$K_m(i,j)=\nu(z_i^m\bar z_j^m)$、$X_R=\sum_{|i|\le R}G(0,i)$、$a_R^2=X_R/R^3$，距离用最大模。由[切面判据](../../../continuity/cut.md#切面)及无穷磁化率有 $x\ge1$。假定 $x=1$，则
$$
 R^3a_R^2=R^{1+o(1)},\qquad
 G(i,j)\lesssim_\epsilon(1+|i-j|)^{-2+\epsilon}
$$
对任意 $\epsilon>0$ 成立。固定 $R$，在充分大的偶周期图上读每条实际时间路径，取热力学上下极限。涉及固定盒内的二点上界时周期图可充分大，$K_m\lesssim_m G^m$ 用[真空抽对](../../../large-charge/labelexchange.md#多标签交换)。用[末步首达设定](../further/separation.md#记号与结论)中的起窗 $w$、留盒事件及目标点集 $\mathcal D_R$。$G(w,i)\lesssim a_R$ 于固定倍数盒内。$b_y$ 是 $w\to y$ 普通桥末步才到达 $y$ 所在高度、且全路留盒的未归一质量。$\mathcal M$ 先取两条这样的独立路径，再对共同终点 $y$ 求和。

在[首达后留一段路 (4)](../crossing/thin.md#首达率只损失-a_r-的固定次幂)所用宽纪录上，
$$
    \sum_y b_y^2\gtrsim R(1+X_R/R)^{-41}=R^{1-o(1)}.                \tag{2}
$$
这种纪录有无穷多次，见[二荷纪录的存在](../crossing/README.md#全程积分给出的四阶下界)。只用上述首达下界，不需该稿后文对大正增量的筛选。

两路在时间 $t,s$ 分别到达 $i,j$，前缀占时 $T,U$，仅在两前缀的顶点集不交时令
$$
 p=1-T,\quad p'=1-U,\quad q=1-T-U,\quad r=q_iq_j=p_i p'_j,\quad
 V=(-\partial_{q_i}\partial_{q_j}\log H(q))_+ .
$$
$H(q)$ 是方向配分乘 $\prod_k q_k^{N/2-1}$。称前缀可用，若还满足在 $[0,t]\times[0,s]$ 内负部的积分至多 $b=(\log R)/4096$，各点按当时的半径表计算。设 $J$ 是在可用且
$$
 D_0=\max(|i-y|,|j-y|)>R^{1/16},\qquad l=|i-j|>D_0^{1/4}
$$
上 $V\,dt\,ds$ 的积分。由[首次公共点及近端拼合 (1)](../further/separation.md#在首次公共点前收取密度差)，存在 $\eta_0>0$ 使
$$
          \sum_y b_y^2\le C R^{1-\eta_0}+\frac1b\int J\,d\mathcal M . \tag{3}
$$
原稿用 $b=(\log R)/32$，近端拼合时付 $e^b$，改小系数只减小该代价。负部累计达到门槛时除以 $b$，仅改常数。去掉原稿对 $V$ 大小的下截使 $J$ 增大。远端近接仍按原稿的单点命中界。

## 负响应的两种矩

给定 $i,j$，$\mathsf E$ 表先用两条独立的原图普通桥 $\mu_{wi},\mu_{wj}$ 积分再除以 $a_R^2$。两条均包括末停留，未筛选。置 $W=rV$ 于可用前缀上，其余置零，此处 $W$ 是数值而非四点 Wick 假设。对 $\ell\le l<2\ell$，用 $\lesssim_*$ 允许任意小的 $R^\epsilon$ 损失。则
$$
          \mathsf E W\lesssim_* e^b\ell^{-4},\qquad
          \mathsf E W^{5/2}\lesssim_* e^b\ell^{-6}.                \tag{4}
$$
事实上设 $g=G_q(i,j),\ k=K_{2,q}(i,j),\ k_3=K_{3,q}(i,j)$，标签均带实际半径。用[异点混合导数](../../stair/outer.md#先扣两外段)及[同文 (5)](../../stair/outer.md#不截中段的一个额外因子)，
$$
 W\lesssim k/r,\qquad
 W^{5/2}\lesssim k^2 g/r^{5/2}\le k_3/r^{3/2}.
$$
第二式还用了 $k\lesssim g^2$。在可用处，同表的两外段测度 $\Pi_{ij}$ 除以独立乘积为
$H(q)H(1)/(H(p)H(p'))\ge e^{-b}$。因此两个期望分别只须用 $e^b/a_R^2$ 乘
$$
      \int \frac{K_{m,q}(i,j)}{r^\alpha}\,d\Pi_{ij}
                 \le C_m G(w,i)G(w,j)K_m(i,j)
             \quad\text{于}\quad (m,\alpha)=(2,1),(3,3/2).
$$
这正是[两外段 (4)](../../stair/outer.md#不截中段的一个额外因子)，外窗都取 $w$ 并放开首达限制。两个逆幂均不超过对应的 $m$。抽对即得 (4)。


## 共同续接质量与合并

将 $1+|i-y|,1+|j-y|$ 及 $l$ 作二进分档，前两项依次为 $d,D$，必要时交换两路使 $d\le D$。$E$ 为满足前两项的目标点子集。设
$$
 c_i(z)=G_p(i,z)/p_i,\quad c_j(z)=G_{p'}(j,z)/p'_j,\qquad
                       M=\sum_{z\in E}c_i(z)c_j(z).
$$
$M$ 只用各自的余表，定义在未筛选的独立前缀上。由[共同续接质量 (11)](../beyond/thin.md#共同续接质量和负导数必须同时落在窄区间)，
$$
                       \mathsf E M^4\lesssim_* (d/D)^4 .             \tag{5}
$$
列出计数以说明 (4) 的换律不能用到这一步。按[单桥四阶矩 (3)](../beyond/thin.md#单桥上的两个矩)在第二条路上取 $v=c_i\mathbf1_E$，条件四阶矩至多为 $C_\epsilon R^\epsilon D^{-4} A_i^2 B_i$，
其中 $A_i=\sum_E c_i$，$B_i=\sum_{z,z'\in E}c_i(z)c_i(z')G(z,z')$。对距离加一为 $u$ 量级的点对，用 $O((d/u)^3)$ 个边长 $O(u)$ 的放大盒覆盖，$1\le u\lesssim d$。每个盒内 $c_i$ 的和与 $A_i$ 的四阶矩分别至多为 $C_\epsilon R^\epsilon u^{10}d^{-4}$ 和 $C_\epsilon R^\epsilon d^6$。所以按 Cauchy，每档 $\mathsf E_i A_i^2 B_i$ 至多为
$$
              C_\epsilon R^\epsilon(d/u)^3u^{-2}
                         (u^{10}d^{-4}d^6)^{1/2}
             = C_\epsilon R^\epsilon d^4 .
$$
微调 $\epsilon$ 吸收对数，即得 (5)。

固定两处标记，将两路切开，每个切口把对应停留分成两个时间变量。按[绝对时间密度](../../traceaxis/active.md#普通链的绝对时间)，放开余下两段限制，对 $y$ 求和后，被积量至多为
$V\sum_{z\in E}G_p(i,z)G_{p'}(j,z)=WM$。此时所有期望都按同一份独立测度计算，(4) 中的换律已经付清。取 Hölder 权重 $7/12,1/6,1/4$，
$$
 \boxed{\quad
  \mathsf E[WM]
   \le(\mathsf E W)^{7/12}(\mathsf E W^{5/2})^{1/6}
                                      (\mathsf E M^4)^{1/4}
   \lesssim_* e^{3b/4}\ell^{-10/3}\frac dD .
 \quad}                                                            \tag{6}
$$
负响应幂次为 $7/12+(5/2)/6=1$。每档只有 $O(R^3\ell^3)$ 对 $i,j$。乘回 $a_R^2$，用 $\ell\gtrsim R^{1/64}$，二进求和只须对数次，因此
$$
        \int J\,d\mathcal M
            \lesssim_\epsilon R^{1+\epsilon+3/16384-1/192}.
$$
这里 $3/16384<1/192$。取足够小 $\epsilon$，(3) 与 (2) 矛盾。这证明 (1)。整个余项只用两种矩在同一个 $W$ 上插值，不要求 $M$ 与 $W$ 独立。其模型限制在于 (4)、(5)、首达质量下界及近端拼合所引用的振幅格条件或相应后果。
