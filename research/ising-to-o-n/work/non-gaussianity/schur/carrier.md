# 用真实首穿权支付移荷的二次矩

**研究推导，待复核。** 在[三、四分量的幂距离](../splice/polynomial.md)中，略改公共参照，再把第二份 Cauchy 权里的两个新增角对随记录带回中心。这样只需二次矩，距离幂不依赖候选首穿点数的多项式次数。核心是回到中心时仍保留首穿点的正权，可以把角插入放在该首穿点附近再求和。

## 结论

沿用[同层的首穿旋转](../splice/adjacent.md#结论)的全部设置，$N=3,4$，$t>0$ 固定。写
$$
 Q_i=n+\mathbf1_{i+},\quad
 J_j=A_j^-+A_j^+,\qquad
 L'_{pj}=J_j[m(Q_j)-m(Q_p)] .
$$
因 $\sum_jJ_j=0$，整体求和式中可把 $L_{pj}$ 换成 $L'_{pj}$。以下只对换过公共参照后的局部和作估计。对任意预定至多 $C R^A$ 个首穿点 $I$、$1\le D\le R$ 和任意 $\epsilon>0$，
$$
 \boxed{\quad
   \int_0^{v_0}\!\!\int
      \sum_{\substack{p\in I\\ \operatorname{dist}(p,j)\le D}}
       |Y_{L,p}^\chi|\big(|G_j|+|E_j|+|L'_{pj}|\big)\,d\lambda\,dv
         \ \lesssim_{\epsilon,A,t}\ R^{-1/2+\epsilon}(1+D)^{59}.
      \quad}                                                       \tag{1}
$$
这里 $\operatorname{dist}$ 为同层格路距离，允许任意真实首穿测试 $|\chi|\le1$。因此 $D=R^\delta$，$\delta<1/118$ 时仍可删去这些位置。不需 W，只有在将整体配对认作原桥测试时使用 W。热力学上极限、周期端点及宽二荷纪录顺序均同原文。

## 一枚单号磁腿的交错

在右半图以 $H(n)$ 归一，记 $\nu_n$ 为相应的磁腿泛函。$H$ 可取中心参数或[水平转移](../splice/carry.md)以后的右参数。置
$$
  r_i=\nu_n(z_i),\qquad
  A_n=\nu_n(z_j\bar z_i),\qquad
  B_n=\nu_n(z_j^2\bar z_i^2).
$$
下标 $n$ 是整张表。考虑真源 $t(z_h+\bar z_h)$，因此单号腿也严格正。对任意 $i,j$ 都有
$$
                \nu_n(z_j^2\bar z_i)\le 2r_j A_n .                 \tag{2}
$$

确实在原源上再加 $u z_j+w^{-1}\bar z_i$。由[反向源比较的稳定逼近](stripfield.md#两个反向源)，清单项式分母以后用非负系数实稳定多项式逼近。取 $w$ 的最高两次系数，分别对应不放及放一枚 $\bar z_i$。低一次与高一次之比关于 $u>0$ 递增且凹。说明细节。对 $w$ 微分到剩下这两项的线性式，其根是该比值的负常数倍，故比值把上半平面映到闭上半平面。分母的根非正，于是部分分式中整式部分至多一次，极点简单且留数非正，给出凹性。极限中这两系数是用独立负荷变量在零点取值和一次导数，收敛由该处的紧集逼近给出。故
$$
             u\longmapsto
               \frac{\nu_n(\bar z_i e^{u z_j})}{\nu_n(e^{u z_j})}
$$
在 $u\ge0$ 递增且凹。把分子写成此比与分母的积，取二阶导数时还会出现分母二阶导数项。用单号源的对数凹性
$\nu_n(z_j^2)\le r_j^2$，得到
$$
      \nu_n(z_j^2\bar z_i)
        \le 2r_j A_n+\nu_n(\bar z_i)
                            [\nu_n(z_j^2)-2r_j^2]\le 2r_j A_n .
$$

由[两向角核 (1)](wall.md#结论)的 $c_{ij}$，在 $Q_j$ 用算术恒等式
$$
     \nu_{Q_j}(z_i\bar z_j)=\nu_n(z_i|z_j|^2)/r_j\le r_i/r_j .
$$
再用 (2) 得
$$
              \frac{r_j}{r_i}\le c_{ij}^{-2}\nu_{Q_j}(z_j\bar z_i)
                            \le 2 c_{ij}^{-2} A_n .
$$
同点异号腿在正角展开下可以按 $|z_i|^2\le1$ 去掉，所以
$$
 \boxed{\qquad
 B_{Q_i}\le \nu_n(z_j^2\bar z_i)/r_i
        \le4 c_{ij}^{-2} A_n^2\le4 c_{ij}^{-4} B_n .
       \qquad}                                                      \tag{3}
$$
这一步无需知道 $H(Q_i)/H(n)$ 的逆矩。

## 按入点返回余图

下标 $c$ 表中心参数。任取依赖 $p$ 的首层两点 $i,j$，$i$ 到 $p$ 的距离至多 $D$。在中心有
$$
 \boxed{\qquad
     \int\sum_{p\in I} Y_{c,p}(n) H_c(n) B_n\,d\lambda
                                      \lesssim_t (1+D)^{16}.
       \qquad}                                                      \tag{4}
$$
注意这份 $B_n$ 依赖于 $p$，不先把 $Y_{c,p}$ 的和放大到磁窗。

把 $Y_{c,p}=\sqrt{J/2}\, C_{p-}F_{c,p}$ 的产生算子移到右侧，恰好在右侧首层另插入 $\sqrt{J/2}\,\bar z_p$。按[真实首穿公式](../splice/raise.md#产生与消去)的配对，$F_{c,p}$ 与右半图粘回后，剩下一份左起窗到该处的裸首穿权，乘实际扣过前缀的**全图**零场配分和余图读数。具体说，在给定左侧首段后，保留其余各点的实际半径，求和两列计数并积分可见高斯就恢复整图所有跨割边的点积。右侧的入点还未扣停留。以上即使另放任意右侧磁插入也成立，因为它不改变割因子。

由此，对比 (4) 左端和把 $B_n$ 换成一的积分，只须在每份零场余图 $\lambda_*$ 上分别比较
$$
  \lambda_*(\bar z_p z_j^2\bar z_i^2 e^{t(z_h+\bar z_h)}),
       \qquad \lambda_*(\bar z_p e^{t(z_h+\bar z_h)}).
$$
这里沿用右侧的复方向，两式同时取共轭也相同。写 $M_u=\lambda_*(\bar z_u e^{t(z_h+\bar z_h)})$。第一项至多 $M_p+2 M_i$。事实上在正配对中三根负腿中至少一根接到辅助正场。依次指定这根负腿并提出它所走的普通桥，余下四根腿总荷为零，模均不超过一。余图中辅助场仍是实际半径下的正实指数，所以去掉这四根腿给出上界。指定负腿为 $u$ 时剩下的全部质量正是 $M_u$，见[实场桥的末腿公式](../amplitude/transverse.md#精确的后验与两条解析界)。

用 $\langle\cdot\rangle_*$ 表这份余图在辅助实场下的归一期望，$X=s^1$。由同向场的[两块振幅比较](../splice/cube.md#固定边界的横向核)及[未动半空间的点对下界 (1)](../splice/cube.md#结论)，
$$
 \langle X_p\rangle_*
 \ge\langle X_p X_i^2\rangle_*
 \ge\langle X_p X_i\rangle_*\langle X_i\rangle_*
 \ge c(1+D)^{-16}\langle X_i\rangle_* .
$$
首步固定除 $X$ 外的投影，$X_p$ 的条件符号均值非负。第二步将 $X$ 放在一维或二维的一块，使用同向磁腿的 Griffiths 或 Ginibre 和振幅的格条件。末步先撤掉同向场。故 $M_i\lesssim(1+D)^{16}M_p$。最后
$\int\sum_p Y_{c,p}H_c\,d\lambda\le\int B_c(z_f)H_c\,d\lambda\lesssim_t1$，得到 (4)。

## 第二份平方权

固定 $j-p$ 和从 $j$ 到 $p$ 的预定最短路上的一步 $i\to l$。每次都按同一位移平移这条路。令 $K=\log(2+R)$。按[计数与高斯截断](../splice/adjacent.md#截断)，可只保留所用各点总计数至多 $C_0 K$、$|y|$ 至多 $C_0\sqrt K$ 的记录 $\Omega$，在 (1) 的原积分中误差可小于任意负幂。高斯尾可直接用该证明中单点实指数参数取 $s$ 时的费用 $\exp(C(s+s^2))$。所有候选对及路径点数均为多项式。

在 $\Omega$ 上，取 $Q_i,Q_l$ 之间的中间表 $U$ 为两者中 $H_R$ 较大者再添一对同点异号腿，位置取另一个端点。这样从另一张表到 $U$ 是相邻添对，两步均在[转移能量 (4)](../splice/carry.md#同时读出两类能量)内，并且
$$
             H_R(U)\gtrsim K^{-C}\max(H_R(Q_i),H_R(Q_l))
$$
由同点添对的下界。对 $m(Q_i)-m(U)$ 用 Cauchy，一份取 $H_L(Q_i)H_R(U)$ 乘差的平方。对每种中间表的选择，$p$ 决定 $i$ 且互异，$n\mapsto Q_i$ 是单射。因此在 $p,n$ 求和并在 $v$ 积分以后，这份至多为 $C_t/R$。另一份除 $K$ 的固定次幂外至多
$$
        S=\int_\Omega\sum_p
            Y_{L,p}(n)^2\,\frac{H_R(Q_i)}{H_L(Q_i)}
                         \left(\frac{H_R(Q_j)}{H_R(Q_i)}\right)^2
                                    d\lambda .                     \tag{5}
$$
这里已用原文的 $|J_j|\lesssim K^C H_R(Q_j)$。从 $Q_l$ 出发同理。

按首层点的球面片估计，在 $Q_j$ 下仍有
$\nu_{Q_j}(|z_i|^2)\gtrsim K^{-C}$。故在右侧
$$
  \frac{H_R(Q_j)}{H_R(Q_i)}
     =\sqrt{\frac{1+n_{i+}}{1+n_{j+}}}\,
           \frac{\nu_{Q_i}(z_j\bar z_i)}{\nu_{Q_j}(|z_i|^2)}
              \le K^C A_{Q_i}
$$
至多差固定常数。由[同向添两对 (1)](wall.md#结论)，
$A_{Q_i}^2\le c_{ij}^{-2}B_{Q_i}$。此处 $c_{ij}^{-2}\lesssim_\epsilon R^\epsilon(1+D)^{32}$。放开 $\Omega$，以 $C_{i+}Y_{L,p}$ 在 $Q_i$ 的值放大 $Y_{L,p}(n)$。对 (5) 的这份平方用[核 Jensen (6)](../splice/adjacent.md#同点添对与微分)，其中 $H_R B_{Q_i}$ 带有额外磁插入。该插入在转移后原样保留，因[转移恒等式 (2)](../splice/carry.md#割上算子)允许任意自旋插入。于是
$$
 S\lesssim_\epsilon R^\epsilon(1+D)^{32}
      \int\sum_p(1+n_{i+})Y_{c,p}(n)^2 B_{Q_i}\,d\lambda ,
$$
右端已在中心。原来的固定对数幂并入 $R^\epsilon$。

应用 (3) 和 $Y_{c,p}\le t^{-1}H_c$。中心的计数前因子及 $c_{ij}^{-4}$ 中的高斯因子仍可分别截到 $C K$ 和 $\exp(C\sqrt K)$。确实截断外对每个 $p$ 只需 $H_c^2 B_n$ 乘计数和两个高斯坐标的固定指数，积分由[退火上界](wall.md#退火与分母之比)的同一有界插入计算控制。故可先逐处损失任意负幂再求和。剩下的积分正是 (4)，从而
$$
                  S\lesssim_{\epsilon,A,t}
                     R^\epsilon(1+D)^{32+64+16} .
$$
两份平方权开根，相邻一步的费用至多 $C_{\epsilon,A,t} R^{-1/2+\epsilon}(1+D)^{56}$。至多 $O((1+D)^3)$ 个位移及步号。其余 $G_j,E_j$ 已有[扩大版 (2)](../splice/adjacent.md#结论)，故得 (1)。
