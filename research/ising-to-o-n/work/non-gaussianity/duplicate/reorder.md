# 在一访奇异的格点先读末段

**研究推导，待复核。** 在[高根切口的格点分类](../returnpath/point.md#结论)中，末图另开桥的一访可远小于主桥余路的一访。换成后者抽样，给出被抽时刻以后的真实末段。把未走的两端各接到一枚磁窗的共表质量现在远小于两端直接相接的质量。这一比较允许再加任意固定次数的时间权。两端单独接向磁窗的配分各自消去全部额外根，且两臂的乘积响应与直接质量之比就是当前图的额外根。

## 选点和读法

三维最近邻零场单位球面，固定有限 $N\ge3$，在偶周期磁化率端点取该温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录及磁链共同子列，先热力学后格距。取非负非零光滑紧支磁窗 $w,F$，令 $G(F,F)=1$，$G$ 是磁核极限。按 $\mu_{w,F}$ 普通桥的归一概率读任一真实停法 $\sigma$，保留成功未终止部分，给出全部报告 $\omega$。用 $q,i,h=V_q(i,F)$ 表此时的图、活动点和真实余段质量，$\mathbb E_\omega$ 为读完余段的条件平均，$p$ 为末图。在固定紧区内写
$$
    m_x=\mathbb E_\omega T_x,\qquad
       C_x=\mathbb E_\omega\int T_x\,d\mu_{FF}^p ,
$$
$T_x$ 均读所说的路径在 $x$ 的**未定标**时间。取任意依赖报告的点集 $D$，要求
$$
      \mathbb E\frac1{m_R}\sum_{x\in D}C_x\longrightarrow0,
                       \qquad m_R=R^3 b_R .                         \tag{1}
$$
例如取 $C_x\le\epsilon_R m_x$，$\epsilon_R\downarrow0$ 任意慢。这已覆盖所引分类的 $C=0,\ m>0$ 部分。无需预设当前根的大小。

在主桥余路按定标时间抽一枚落在 $D$ 的时刻，保留这份有限测度，不除以有可能趋零的成功质量。记位置 $x$，给出从这刀到终点的实际末段 $\gamma$，保留切点上分给末段的停留。记
$$
     Q=q-T^\gamma,\qquad
     H=V_Q(i,x),\quad W_i=V_Q(i,F),\quad W_x=V_Q(x,F).
$$
用 $P$ 表给出报告及 $(x,\gamma)$ 的边缘，计所有 $H>0$ 的情形。由[实际时间密度](../traceaxis/active.md#普通链的绝对时间)，
$$
         dP=d\mathbb P_0(\omega)
                  \sum_{x\in D}\frac{H}{m_R h}\,d\mu_{xF}^q(\gamma).
                                                                     \tag{2}
$$
给定这些资料，未读中段 $\eta$ 正是 $Q$ 上按自身质量 $H$ 归一的 $i\to x$ 普通桥。它接上 $\gamma$ 后恢复原余段。以下各个收敛均按 $P$ 的测度意义。

## 两个不同的续法

在 $Q$ 上用 $\Pi_{iF;xF}$ 表两条普通桥 $i\to F,x\to F$ 的共表未归一测度。可以再添任意固定批磁窗桥，所有端取 $F$ 或其非负有界倍数以下，记总测度为 $\Pi_+$。用 $\mathcal T$ 表所有这些桥在任一固定定标紧盒的定标时间之和。则对每个固定整数 $k\ge0$，
$$
    \boxed{\qquad
       \frac1H \int (1+\mathcal T)^k\,d\Pi_+
                      \longrightarrow0\quad\text{于 }L^1(P).
          \qquad}                                                  \tag{3}
$$
直接续法 $\mu_{ix}^Q$ 读完的图为 $p$。记 $L_v(\eta)$ 为中段在固定光滑非负紧支钟 $v$ 上的定标时间，$n_v=H^{-1}\int L_v(\eta)\,d\mu_{ix}^Q$。置
$$
 Z_b(a,c;\lambda)=\langle\exp\{z_a+\bar z_c+\lambda D_v\}\rangle_b,
 \qquad D_v=m_R^{-1}\sum_y v(y/R) z_y^2 ,
$$
$z$ 用相应图内带实际半径的 $s^1+\mathrm i s^2$，$a,c$ 取若干 $[0,F]$ 内固定光滑窗与 $F$ 的实线性组合。若
$\mathcal E=\exp\{G(a,c)+\lambda\alpha\int v(G*c)^2\}$，则逐个固定系数有
$$
   \boxed{\quad
      \frac1H\int (1+L_v(\eta))\,
                 \big|[\,Z_p(a,c;\lambda)-\mathcal E\,]_{\rm 系数}\big|
                 \,d\mu_{ix}^Q\longrightarrow0\quad\text{于 }L^1(P).
       \quad}                                                       \tag{4}
$$
$n_v$ 的全部固定矩依 $P$ 有界。亦可将一枚钟改成任意固定有限张表，或在 (4) 乘中段紧区时间的任意固定次幂。

(3) 在 $k=0$ 没有附加桥时，按 (2) 消去 $H$，将 $i\to F$ 接回主桥，把 $x\to F$ 与 $\gamma$ 反向拼成一条带一次时间的辅助桥，所得积分就是 (1)，若略去 $H=0$ 的样本则取上界。添新桥而不用时间时，只须在这两条读完以后的图上乘一项同窗磁矩。此图的方差在完整两条普通桥上有界于任意固定次矩，见[末图恢复 (3)](../arrival/linear.md#结论)。放开位置限制时另带一枚紧区总时间，仍由[真时间的高阶界](../offdiagonal/separate.md#真实时间的高阶界)和 Cauchy 得高矩。故该限制测度的质量仍趋零。再乘时间时用同一个高阶界及 Hölder。对 (4) 则保留直接续法，恰为真实主桥乘一枚时间，故由[末图系数 (6)](../overlap/heat.md#从末图传回的两份系数)及其两列延伸并用相同的时间矩即可。无需让停法在倒读时仍是停法。

## 直接项消去额外磁根

记 $E=\exp\{z_a+\bar z_c+\lambda D_v\}$。按 (3)–(4)，逐个固定系数，
$$
   \boxed{\qquad
       H^{-1}\left\langle
             (z_i z_x,\, \bar z_i z_x,\, z_i\bar z_x,\, \bar z_i\bar z_x)
                                                         E\right\rangle_Q
                 \simeq \mathcal E\,(0,1,1,2\lambda n_v).
       \qquad}                                                      \tag{5}
$$
$\simeq$ 指系数误差在 $L^1(P)$ 趋零。每根活动腿若接一枚磁端，或经二荷转一次再接磁端，均由 (3) 支付。剩下的反号项为直接桥，两负号项为直接桥在 $v$ 上的一次时间，见[反号接法 (5)](../overlap/argument.md#全部反号以后)。

令 $e=W_iW_x/H$。在 $\lambda=0$ 时，$e$ 紧，在任一联合聚点上对 $j=i,x$ 记 $L_j(a)=\lim V_Q(j,a)/W_j$，则在复紧集上一致，
$$
 \boxed{\begin{aligned}
       e^{-G(a,c)}Z_Q(a,c;0)&\longrightarrow 1+e L_i(a)L_x(c),\\
       e^{-G(a,c)}\langle z_j E\rangle_Q/W_j&\longrightarrow L_j(c),\\
       e>0\quad&\Longrightarrow\quad L_i=L_x .
 \end{aligned}}                                                     \tag{6}
$$
因 $F$ 的规范，特别有 $V_Q(F,F)=1+e+o_P(1)$。$e=0$ 的可能性保留，两份单臂结论仍成立。

确实 $V_Q(F,F)$ 由 (4) 和[任意两端的自配下界](../nullcone/balance.md#结论)紧。以 $V=V_Q(F,F), M=H^{-1}\int V_p(F,F)\,d\mu_{ix}^Q$，$l=H^{-1}\|\Pi_{iF;xF}\|$ 记各量。由[有号二次型 (2)](../schur/gram.md#何处确实半正定)对 $D_{iF}(x,F)$ 用 Cauchy，
$$
        (e-l+V-M)^2\le4 e V.
$$
右边使用 $D_{iF}(x,x)\le H W_x$、$D_{iF}(F,F)\le W_i V$，由此 $e$ 紧。先用包含 $F$ 的正开集，有限连通图上各响应均可设为正。

沿 $\xi a,\xi c$ 取 $\xi^2$ 为根变量。两枚相反活动腿的偶函数除以 $H$ 后，常数项一，由 (5) 前两阶知最大根参数趋零，一次和连同指数因子趋于 $G(a,c)$。由[反号插入的交错](../overlap/label.md#给换接表的末图留一枚反号荷)，在单枚活动腿的奇函数除去原点幂以后，根参数每一枚受该偶函数相应一枚上控，且下控下一枚。故也没有额外根，指数相同。再由[正荷交错](../overlap/interlace.md#一边沿正荷源交错)退回 $Z_Q$，至多剩一根，因而所得余因子为 $1+B(a,c)$，$B$ 是对称双线性式。各项可用 $F$ 固定倍数控制复紧集，再作解析延拓。

最后把 $a,c$ 取纯虚方向 $\mathrm i a,\mathrm i c$，在相反活动腿 $\bar z_i,z_x$ 处读[实边界 Rayleigh](../largefield/two.md#实边界的两份-rayleigh-不等式)，除去指数平方和 $H$，
$$
                 1-B(a,c)+eL_i(a)L_x(c)\ge0 .
$$
实 $a,c$ 可任意改变符号、放大，故后两项相等。由对称性及 $L_i(F)=L_x(F)=1$ 得 (6)。
