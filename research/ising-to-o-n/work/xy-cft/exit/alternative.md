# 维数三方向或两条指数轨道

**条件定理，待复核。** 三维零场自由 XY，取 $\beta_\chi$。与[首次进入](entry.md)相比，只要求在一个共形聚点旁的有限时间区间有[移动格距的绝对余量](moving.md)。所得结论允许一种额外的障碍。若全格距不收敛而没有维数三方向，实际聚点集必须同时容纳一条指数靠近和一条指数离开基场的完整伸缩轨道。这里的指数是对数长度上的指数，即物理尺度的幂。未排除这些轨道，也未由 XY 验证报告条件。

## 条件和结论

用[移动格距](moving.md#一段伸缩)的 $P,\mathcal K,D,T_t,\Delta,c_Q(t)$，并用同文的参数和有限表 $x(Q)$。仅要求其 (1) 成立时可用 (3)，即对所有充分小的 $d$ 和满足该段上界的 $Q$ 有
$$
 \begin{split}
  D(Q)&\le C\big(|x(Q)|+d\epsilon^\rho\big),\\
  \delta_Q F&=w_Q(F)+O_F(d\epsilon^\rho),
                         \qquad \epsilon=d^{1/K},\qquad \rho>0.
 \end{split}                                                        \tag{1}
$$
第二式在固定支撑和固定 $C^k$ 界的复指数窗上统一，因而也在任意固定磁矩上成立。整个论证只用聚点集上的这些输入，无须对格距伪轨道给一个可和的跟踪误差。记
$$
    \mathcal V(A)= I_A-\tfrac12 I_A(F_0)N ,\qquad A\in E_3,
$$
为基场的[维数三不变标量响应](../isolation/insertion.md)扣除单位。$E_3$ 可有任意有限重数。

若 $\mathcal K\ne\{P\}$，则下述两项中至少一项成立。

1. 有 $Q_i\in\mathcal K\setminus\{P\}$ 趋于 $P$，记 $d_i=D(Q_i)$，有界实态 $A_i\in E_3$ 趋于 $A$，$\mathcal V(A)\ne0$，以及固定 $\alpha>0$，使
$$
  \begin{aligned}
      \delta_{Q_i}F
        &=d_i\mathcal V(A_i)(F)+O_F(d_i^{1+\alpha}),\\
    \left.\frac{d}{dt}\right|_{t=0}\log c_{Q_i}(t)
        &=4\pi d_i\lambda_{A_i}+O(d_i^{1+\alpha}).
  \end{aligned}                                                       \tag{2}
$$
第一式对上述全部复窗和固定阶磁矩成立，$\lambda_A$ 是与两枚磁腿的三点数，沿用[积分的缩放约定](real.md#把积分延拓到所有互离词)。

2. 有 $Q_{\rm in},Q_{\rm out}\in\mathcal K\setminus\{P\}$ 和常数 $\sigma>0$，
$$
       \boxed{\quad
         D(T_t Q_{\rm in})+D(T_{-t}Q_{\rm out})
                             \le C e^{-\sigma t}\qquad(t\ge0).
             \quad}                                                 \tag{3}
$$
两份场可取在离 $P$ 任意小的同一 $D$ 水平面上。不排除它们属于同一条轨道。各条轨道的每个固定磁矩和固定复指数窗也有 (3) 的速率。

若已有[二点正规变化](../axis/prediction.md)，(2) 还强迫 $\lambda_A=0$。故在 $E_3$ 上 $\ker\lambda\subset\ker\mathcal V$ 时，只须排除 (3) 中任意一端。没有二点先验时也可在全部 $\mathcal V(E_3)=0$ 的情形直接应用。两项均排除即得[全格距收敛与任意正归一化分类](../normalization.md#只需要哪一种唯一性)。

## 一段尺度变化只留下中性部分

考虑 $Q\ne P$，$d=D(Q)$，$\epsilon=d^{1/K}$，$l=\log(1/\epsilon)$。称下式为本页所用的区间条件，
$$
                  D(T_tQ)\le d\epsilon^{-\zeta}
                           \qquad (-2l\le t\le 6l).                \tag{4}
$$
对任意 $0\le j\le\lfloor l\rfloor$，令 $Q_j=T_jQ$，对它沿用同一个 $d$ 及 (1)。以 $F_0$ 归一化后 $W^+$ 的有限维坐标作用记为 $M$，时间取 $-1$。令 $\Pi$ 为特征值一的谱投影，无此特征值取零。由[有限维缩放](table.md#推导有限维步)及[增加的远端读数](far.md#增加严格收缩的坐标)，
$$
              M\Pi=\Pi,\qquad
           \|M^j(I-\Pi)\|\le C e^{-\gamma j}\qquad(j\ge0)
$$
有某个 $\gamma>0$，允许正能量处的 Jordan 项。$\operatorname{im}\Pi$ 恰为 $\mathcal V(E_3)$ 的有限表像。选参数时把 $\zeta$ 再取得小于 $\gamma/4$。有限带截止和 $\gamma$ 都可先于这项选择固定。

对 $j\ge1$，以前一时刻的有限表为测试，(1) 及恢复磁单位的 Taylor 公式给
$$
           x(Q_{j-1})=M x(Q_j)+
                       O(d\epsilon^\rho+d^2\epsilon^{-2\zeta}).
                                                                    \tag{5}
$$
确实 $|x(Q_j)|\le C D(Q_j)$，固定窗的方差和振幅一阶导数与基场的差也均为 $O(D(Q_j))$，由[单表去噪](moving.md#一段伸缩)。单位变动 $O(D(Q_j))$，因此乘子的一阶变化只需在基场取，交叉项与二阶余项同阶。

从 $j=\lfloor l\rfloor$ 回代到零，严格收缩部分的误差按几何级数相加，
$$
     |(I-\Pi)x(Q)|\le C d\big(\epsilon^{\gamma-\zeta}
                       +\epsilon^\rho+d\epsilon^{-2\zeta}\big)
                       \le C d^{1+\alpha}
                                                                    \tag{6}
$$
对某个 $\alpha>0$ 成立。由 (1) 又有 $|\Pi x(Q)|\ge c d$。取 $\mathcal V$ 到此有限表像的一份固定线性右逆，令 $A_Q$ 对应 $\Pi x(Q)/d$。$A_Q$ 一致有界且响应不接近零。由表内插值和 (6) 得 (2) 的第一式。对含 $\left.\partial_t D_t p\right|_{0}$ 的二点用该式，有
$$
   (\log c_Q)'(0)
         =\tfrac12 d\left.\partial_t\right|_0
                    \mathcal V(A_Q)(D_t F_0)+O(d^{1+\alpha}).
$$
由缩放中 $4\pi\lambda_{A_Q} t N(F_0)$ 且 $N(F_0)=2$ 得第二式。这一微分只用一枚确定二点，未对 $O$ 项直接求导。

因此只要有任意接近 $P$ 的不同 $Q$ 满足 (4)，就得第一种情形。特别包括任意接近 $P$ 的不同不动场，也包括整个轨道留在不断缩小的闭邻域内时取距离最大的一点。

## 不能缓慢穿越时的指数估计

否则存在 $d_0\in(0,1)$，使 $0<D(Q)\le d_0$ 时 (4) 失败。取 $\sigma=\zeta/6$。于是有某个正或负的 $t$ 满足
$$
     D(T_tQ)>D(Q)^{1-\zeta/K},
             \qquad D(T_tQ)>e^{\sigma|t|}D(Q).                      \tag{7}
$$
对任一段真实伸缩轨道在区间 $I$ 上始终有 $D(T_sQ)\le d_0$，必有
$$
          D(T_sQ)\le \sqrt2\,
                   e^{-\sigma\,{\rm dist}(s,\mathbb R\setminus I)}
                                           \quad(s\in I).          \tag{8}
$$
确实从 $s$ 开始，若非 $P$ 就反复取 (7) 的一步。在区间内每次增长至少乘 $d_0^{-\zeta/K}>1$，故有限步内必离开。第二式沿这些步相乘，总步长至少是起点到区间外的距离，而 $D$ 总不超过 $\sqrt2$。若区间是整条实轴，同一论证迫使原轨道恒为 $P$。特别地 $P$ 在此条件下为孤立不变集，未据此推断它是聚点集中的孤点。

## 在实际聚点集中取得两条半轨道

距离 $D$ 以完全相同的定义延至原始方差单位的场 $\Phi_{e^{-t}}$。它随 $t$ 连续，且每一条格距子列取场极限时也收敛。固定 $m$ 的窗族逼近只需固定紧集内磁二点总质量有界，这在[格点磁矩控制](../../os/field.md)中已经具备。对固定正格距的局部连续性，也可直接用同一有限个自旋及高斯卷积。

若 $\mathcal K\ne\{P\}$，取足够小的 $\delta\le d_0$。可以在任意晚选取 $t_i\to\infty$，$D(\Phi_{e^{-t_i}})\to0$，并保证在此之前和之后均有距离大于 $\delta$ 的时刻，前一时刻也趋于无穷。取包含 $t_i$ 的 $D<\delta$ 连通分支 $(a_i,b_i)$，两端距离均为 $\delta$。两侧长度都趋于无穷，否则按固定倍率换元和 $T_tP=P$，相应端点也趋于 $P$。

在两端各取实际聚点，分别记为 $Q_{\rm in},Q_{\rm out}$，距离皆为 $\delta$。由[精确换元](../normalization.md#标度和指数)，每个固定 $s\ge0$ 有
$$
           D(T_sQ_{\rm in})\le\delta,\qquad
                     D(T_{-s}Q_{\rm out})\le\delta .
$$
用 (8) 即得 (3)。固定窗的速率用 (1) 以前的单表去噪界。还可对两个方向分别求和
$$
     |\log c_{T_{\pm s}Q}(u)|\le C D(T_{\pm s}Q),\qquad |u|\le1 .
$$
因此 $c_{Q_{\rm in}}(s)$ 和 $c_{Q_{\rm out}}(-s)$ 均有严格正常数极限，误差同为 $O(e^{-\sigma s})$。以固定磁幂 $D_{\pm s}$ 直接换元而不逐步恢复单位，两端也分别以该速率趋向 $P$ 的一个正倍数。

这两份极限结论针对聚点的完整伸缩轨道。它们不给出原格距轨道上的幂次速率。用 (7) 逃出邻域的方向也不必固定，只有 (8) 用了两端距离。
