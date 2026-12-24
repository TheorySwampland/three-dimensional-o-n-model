# 一次接入时看到的另一轴平方场

**研究推导，待复核。** 沿用[外点运动](../plateau/ghost.md)及[未接入块的自由图](frozen.md)。以下允许在所读时刻有两枚任给的非负实磁源 $u,h$，权为 $e^{X(u)+Y(h)}$。所取瞬时速度为 $\dot u=h,\dot h=-u$。可先令两者在共同支撑上严格正，以下等式按单时刻积分写，源有零点时由连续逼近使用。$A(p)$、$B(p)$ 分别为 $X,Y$ 外点块的磁质量。$L$ 表正向生成元。

## 角速度的线性表示

在[条件接入率 (2)](frozen.md#给定到时记录的自由-ising-图)中令 $D$ 为未接入 $X$ 的集合，$E$ 为未接入 $Y$ 的集合。$G_D^X,G_E^Y$ 是相应自由 Ising 图带绝对值的二点。在只读当前绝对值和两份已接入外点的状态下，
$$
 \begin{aligned}
      \mathbb E[L A(p)\mid\text{已读}]
                  &=G_D^X(p,h)+\sum_i R_i(p)y_i H_i ,\\
      R_i(p)&=
       \begin{cases}
          p_i+\tfrac12\sum_{j\in D} J_{ij} G_D^X(j,p),
                                              &i\notin D,\\
          \dfrac{G_D^X(i,p)}{x_i}
                   \big(u_i+\tfrac12\sum_{j\notin D}J_{ij}x_j\big),
                                              &i\in D .
        \end{cases}
 \end{aligned}                                                       \tag{1}
$$
这里 $x_i=|X_i|, y_i=|Y_i|$，$H_i$ 为 $Y$ 接入指标。各 $R_i$ 非负，只读 $X$ 的绝对值、接入位置和 $u$。确实只须在所引公式中将磁源项换成 $h_i x_i+u_i y_i H_i$ 再收集系数。

有精确的一次换端式
$$
  \boxed{\quad
     \mathbb E[B(q)L A(p)]
          =\mathbb E Y(p)Y(q)-\mathbb E G_D^X(p,q)
                -\mathbb E\sum_i R_i(p)G_E^Y(i,q) .
                    \quad}                                          \tag{2}
$$
证明时由 $\mathbb E A(p)=\mathbb E X(p)$ 及共同转角先得 $\mathbb E L A(p)=\mathbb E Y(p)$。用 (1) 后，在只保留 $X$ 选边时可将 $y_i H_i$ 换成 $Y_i$。将两边都乘配分，再沿 $h$ 加一枚 $q$ 微分。$R_i$ 与 $G_D^X$ 没有显式 $h$ 依赖。微分后把 $Y_iY(q)$ 按块符号平均，未接入部分用自由图，得 $B_i B(q)+G_E^Y(i,q)$，其中 $B_i=y_iH_i$。代回即为 (2)。若 $p=q$，前两项的差是 $\mathbb E A(p)^2+\mathbb E[Y(p)^2-X(p)^2]$。单独放掉最后一项仍有同窗的奇性。

## 三分量的静态独立

现取三维最近邻 $N=3$、周期磁化率端点 $\beta_*$、W 和[可积牛顿纪录](../plateau/selector.md)。取光滑紧支非负母窗 $u,h,p,q$，磁窗都按 $1/(R^3\sqrt{g_R})$，先取热力学极限。余轴为 $Z$。在格距极限记 $G(z)=1/|z|,\ \mathcal L=G^{-1}=-\Delta/(4\pi)$，$X,Y,Z$ 为三个协方差均为 $G$ 的独立高斯场，均值分别为 $Gu,Gh,0$。记
$$
        P_Y=\tfrac12{:Y^2:},\qquad
           K(p,q)=\operatorname{Cov}(A(p),A(q)).
$$
平方总按无场中心化。对任一共同子列，$A(p)A(q)$ 在与 $Y,Z$ 的任意固定窗测试相乘后均可用其均值替换。$A(p)$、$A(p)X(q)$ 和 $G_D^X(p,q)$ 也有这一性质，且 $\mathbb E A(p)X(q)=\mathbb E A(p)A(q)$。特别 $K$ 不取决于 $h$。

为证，在零场时先给定 $X$ 绝对值和内部开边，写各内部块的磁质量为 $m_c$。给定资料后加 $u$ 场，再接入外点，第 $c$ 块接入概率为 $\tanh(m_c(u))$，不同块条件独立。换律因子是 $\prod_c\cosh(m_c(u))$ 除以归一。接入后 $A(p)A(q)$ 的条件均值是两条件均值之积加
$$
           \sum_c m_c(p)m_c(q)
            \big[\tanh(m_c(u))-\tanh^2(m_c(u))\big].
$$
第一项所需的磁化及换律因子由[整套块符号矩](../skew/order.md#连实际磁场一起独立)给出。对显示的和，所有
$\sum_c m_c(p)m_c(q)m_c(u)^{2j}$
也由同一套读数确定。确实对各块等概独立符号的条件对数配分取 $p,q$ 各一次、$u$ 方向 $2j$ 次导数，就得到该和乘 $\log\cosh$ 在零点的 $2j+2$ 阶导数。该常数非零，可由 $\tanh'=1-\tanh^2$ 逐阶得到。极限中这些矩确定相应的随机正测度，因为其支撑上界由 $\sum_c m_c(u)^2$ 开根给出。也可在该上界先截断时用平方变量的多项式一致逼近。所有磁窗的固定高矩及实指数矩由条件 Jensen 和磁高斯上界控制。故在极限中上述读数仍与 $Y,Z$ 的全部磁窗独立。再乘入 $h$ 的磁指数并归一，得到所述替换。$A(p)X(q)$ 只须先平均 $X$ 符号；$G_D^X$ 则用真实 $X(p)X(q)$ 的均值减去 $A(p)A(q)$。相同论证对固定数目的附加磁腿成立。

## 接入偏置下的平方

在有限图上以非负的 $L A(p)$ 为权。以[只压低第二色的读数](../skew/endpoint.md#只压低第二色)
$$
     U_R(w)=\frac{1}{2\alpha m_R}\sum_i w(i/R)(Y_i^2-Z_i^2)
                                  +P_{Z,R,\epsilon}(w)
$$
记录 $P_Y(w)$。其中 $P_{Z,R,\epsilon}$ 为只看不动第三色的磁平方平滑逼近，$\alpha=1/\sqrt2$。先送格距再送 $\epsilon\downarrow0$。对任意光滑紧支 $w\ge0$，置 $G_w=(\mathcal L+w)^{-1}$。所得到的未归一测度 $\nu_p$ 满足
$$
    \boxed{\qquad
       \frac{\nu_p(e^{-P_Y(w)})}{\mathbb E e^{-P_Y(w)}}
               =(p,Gh)-K(p,wG_w h).
               \qquad}                                              \tag{3}
$$
左边的指数在极限以后使用。分母取带 $h$ 场的均值。用 (1) 中的第二项单独加权，则有
$$
    \boxed{\qquad
          \frac{\nu_p^{\rm int}(e^{-P_Y(w)})}{\mathbb E e^{-P_Y(w)}}
                =K(p,h-wG_w h).
               \qquad}                                              \tag{4}
$$
这两式右边均非负。下面同时给出对固定有限套平方窗的极限及其概率解释。

令 $b$ 为有界光滑柱测试，各一阶导数有界，$b_j$ 是对第 $j$ 个平方窗 $w_j$ 的偏导。有限图上 $U_R(w)$ 在开边跳时连续，沿角速度的变化恰为 $-\Gamma_R(w)/\alpha$，其中
$\Gamma_R(w)=m_R^{-1}\sum_i w(i/R)x_i y_i I_i H_i$。对 $A(p)b(U_R)$ 用旋转分部，
$$
   \mathbb E[b(U_R)L A(p)]
       =\mathbb E[Y(p)b(U_R)]
          +\frac1\alpha\sum_j
               \mathbb E[(A(p)-X(p))\,b_j(U_R)\,T_R(w_j)] ,
                                                                    \tag{5}
$$
其中 $T_R(w)=m_R^{-1}\sum_i w(i/R)X_iY_i$。确实对固定状态平均块符号时 $A(p)$ 和 $b$ 均已给定，$T_R$ 的条件均值是 $\Gamma_R$。期望对角时间的导数还可先把 $A(p)$ 换为 $X(p)$，在真实自旋上作共同转动，$X(p)$ 的速度为 $Y(p)$，$U_R$ 的速度为 $-T_R/\alpha$。两种求导方式给出 (5)。

由静态独立及纯张量极限，(5) 右侧取限给
$$
        \mathbb E[Y(p)b(P_Y)]
           +\sum_j (K-G)\big(p,w_j\,\mathbb E[Y b_j(P_Y)]\big) .
                                                                    \tag{6}
$$
具体先把 $T_R$ 换为平滑磁积，误差用[平方逼近及实源换律](stamp.md#向内配两端的交量为零)和 $A(p)$ 的固定磁矩支付，再令平滑度趋零。式中 $K-G$ 是双线性型。由条件 Jensen，$0\le K\le G$ 按二次型成立，且 $K(p,q)\le(p,Gq)$ 对非负窗成立，后一项由 $G_D^X(p,q)\ge0$。式 (6) 先对特征函数使用即可，此时高斯加复二次源后的磁均值是光滑函数。右边在原点连续，故有各有限套读数下的正测度极限；总质量为 $(p,Gh)$。对 (1) 首项，静态独立直接给极限是原 $P_Y$ 律乘 $(G-K)(p,h)$。因此第二项也有正极限。两者均按同一 $U_R$ 取值。

对有界光滑函数可先由 (5) 取限再使用 (6)。尤其取
$b_L(z)=e^{-z}/(1+e^{-z}/L)$。在 $L\to\infty$ 时，函数和导数的绝对值都受 $e^{-z}$ 控制。对 $w\ge0$，$e^{-P_Y(w)}$ 有全部固定正矩，故 (5) 的极限右侧可作支配收敛。左侧用单调收敛。高斯平方倾斜将 $Y$ 的均值换为 $G_w h$，故所得比值为
$$
        (p,G_w h)+(G-K)(p,wG_w h)
                      =(p,Gh)-K(p,wG_w h).
$$
减去 $(G-K)(p,h)$ 即得 (4)。这一计算也可先对复频率作，再用下面的占用表示识别。

## 一条起点随机的参考桥

存在有限正测度 $\rho_p$，只依赖 $p,u$ 和所取共同极限，使
$$
        K(p,q)=\int(Gq)(z)\,\rho_p(dz),\qquad
                 \rho_p(\mathbb R^3)\le\int p .
                                                                    \tag{7}
$$
确实 (4) 中的 $h$ 可任取非负光滑紧支窗，因 $K$ 不依赖 $h$。取 $w=L\chi$，其中 $\chi$ 非负紧支光滑且在 $h$ 的支撑邻域等于一。以 $L$ 乘 (4)，由[大势的能量极限](../skew/endpoint.md#用大势留下-laplace)，$L G_{L\chi}h\to h$ 于 $\dot H^1$，故 $K(p,\mathcal L h)\ge0$。令 $k_p$ 表 $K(p,\cdot)$ 的密度。取 $w=0$ 以及 (1) 首项的非负性，知 $0\le k_p\le Gp$。因此 $\rho_p=\mathcal L k_p$ 是正测度。将 $k_p$ 用非负紧支光滑核卷积，再在球中作 Green 表示。球半径趋于无穷时，边界贡献由 $Gp$ 在无穷远趋零而消失。使球内 Green 核单调趋于 $G$，再撤去卷积，得 $k_p=G\rho_p$。取大球面的平均，按牛顿壳定理乘半径再送无穷，得到总质量上界。也可在卷积后先作这一平均得到总质量界，再按分布撤去卷积。

于是 (4) 等价于
$$
       \boxed{\quad
        \nu_p^{\rm int}
             =\int (Gh)(z)\,\rho_p(dz)\
                      \operatorname{Law}(P_Y+L_{zh}/\alpha).
           \quad}                                                   \tag{8}
$$
这里右边 $P_Y$ 仍有实磁源 $h$，另加的[参考桥](../thickness/shift.md#两种正测度)独立，起于 $z$，终端为 $h$，生成元 $\Delta/(4\pi\alpha)$。确实
$\mathbb E e^{-L_{zh}(w)/\alpha}=(G_w h)(z)/(Gh)(z)$；
将 (7) 用于 (4) 即得。若 $h=0$ 左右都取零。对任意有限套非负平方窗，负指数的正组合给出严格正正交象限上的 Laplace 变换。选内点再将两份测度同时倾斜，就在零点邻域有相同变换，故相同。带号窗按差读出。

接入的全部偏置还要把 $(G-K)(p,h)$ 倍的原律加回去。式 (8) 是平方场的边缘结论。它没有将偏置下的 $Y$ 外点块也识别成独立参考桥，特别尚不能把 (2) 的左边当作一份普通磁化。
