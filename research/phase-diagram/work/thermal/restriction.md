# 有序纯态在任意窗口上的光滑温度响应

三维最近邻单位球面，任意 $N\ge2$，取有序集内任意紧区间 $J$。令 $\mu_h$ 是沿 $e$ 的齐次场 $h>0$ 下的体量，$\nu_e$ 是撤场后的零场纯态。采用[任意阶变温](smoothness.md)的输入和记号，$D=\partial_\beta$，$R=h^{-1/2}$。以下推导待复核。

## 结论

每个固定窗口的边缘 $\beta\mapsto\nu_e$ 在全变差范数中为 $C^\infty$。取任意有限非空点集 $B$，记 $n=1+\operatorname{diam}(B)$，$b=|B|$，$s=\max(n,b^2)$。对任意固定整数 $k\ge0$、$\epsilon>0$，
$$
  \boxed{\begin{aligned}
   \|D^k\nu_e\|_{\mathrm{TV},B}
        +\sup_{R\ge s}\|D^k\mu_h\|_{\mathrm{TV},B}
                   &\le C_{k,\epsilon}s^{3k/2+\epsilon},\\
   \|D^k(\mu_h-\nu_e)\|_{\mathrm{TV},B}
        +\|h\partial_h D^k\mu_h\|_{\mathrm{TV},B}
                   &\le C_{k,\epsilon} s^{3k/2} R^\epsilon
                       \frac{s}{R},\qquad R\ge s .
  \end{aligned}}                                                     \tag{1}
$$
范数指以支在 $B$、绝对值至多一的任意实 Borel 测试取上确界。只须考虑 $R\ge R_{\min}$ 的小场范围。方向 $e$ 在单位球面上任取。这里不要求测试为旋转不变量，也不需要光滑性。对于边长 $n$ 的整盒，可把 $s$ 换成 $C n^4$，见末节。这里的体积次数尚可改进。

## 不变性以外的读数

固定一个这样的测试 $F$，令 $U_F=\sum_x F\circ\tau_x$ 为所有平移的和。在[变场累积量](velocity.md#结论)以及[任意阶变温](smoothness.md#为什么保留当前中心)的记号中，令
$$
    E^F=\mu_H U_F/V,\qquad
    F^F_{\mathcal I}=V^{-1}\kappa_H(U_F,X_{m_1},\ldots,X_{m_{r-1}}),
        \qquad d_r=3(r-2)/2 .
$$
$V$ 为体积，场波导数下标 $j$ 照旧，波数满足 $R|q_l|\le c R^\delta$，各个 $X_m$ 使用平滑乘子和当前中心。下文表 $\mathcal I$ 总含一枚 $U_F$。取 $R\ge\max(R_{\min},s,m_i)$，每点量及相应的导数按[体量规则](motion.md#体量与插值规则)传递。该规则允许固定个窗的支撑半径随 $R$ 长至 $R$，在互信息、相对位置计数及周期加倍中只多出固定多项式。

对任意固定 $k,j$ 和 $\epsilon>0$，可选充分小的 $\delta>0$，有
$$
 \boxed{\begin{aligned}
   |(D^k E^F)_j|&\le C_\epsilon s^{(3k+j)/2}R^\epsilon,\\
   R^{-d_r}|(D^k F^F_{\mathcal I})_j|
       &\le C_\epsilon s^{(3k+j)/2+1}
                                  R^{1/2+\epsilon}\qquad(r\ge2).
 \end{aligned}}                                                     \tag{2}
$$
这里两行均允许 $j=0$。证明只传递增长界，所以无需在零频用旋转对称性。

## 有界测试的实轴插值

先在边长 $L\asymp R^{1+\eta}$ 的周期盒上工作，$\eta>0$ 任意小。需把[实轴插值](motion.md#体量与插值规则)用于带一枚 $U_F$ 的固定阶累积量。其余读数是有限次多项式的固定个和，包括扣除当前均值的频带，并可有固定个场波单腿。实轴上的起始界传给零点的 $j$ 阶导数时，允许多付
$$
                         C_{j,\epsilon} b^j R^\epsilon .             \tag{3}
$$

具体地，按 $B$ 上乘积球面先验，将 $F$ 正交投影到总次至多 $d$ 的多项式，记为 $P_d$。每点先验球面调和的第 $p$ 阶投影核为 $d_{p,N}P_{p,N}(u\cdot v)$，见[带状谐波](density.md#消去纯轴向部分)。其普通坐标单项式系数绝对和至多 $C_N^{p+1}$，由旋转平均 $(T+\mathrm i Z)^p$ 即可，亦可先对 $v$ 保持固定再读 $u$ 的系数。逐点相乘并合计次数，故 $P_d$ 有一份系数绝对和至多 $C_N^{d+b}$ 的展开。

在全部实倾斜上，将某个局部 $F$ 换成 $P_d$ 时，给定 $B$ 外全部自旋，读数中其它每个单项式对 $B$ 只多固定次数，而条件指数的绝对值至多 $C b$。将指数函数按其自变量截到 $\lfloor d/3\rfloor$ 阶，若 $d$ 充分大，乘上其它单项式后总次不超过 $d$，与 $F-P_d$ 的先验积分严格为零。剩余部分用 $\|F-P_d\|_2\le1$，除以条件配分的损失至多 $e^{Cb}$。故取 $d=C_A(b+\log R)$，$C_A$ 充分大，使全部实轴误差小于 $R^{-A}$，包括任意预定固定阶参数导数。确实将导数先写为多出固定数目单腿或能量的矩，位置展开、系数与归一化只多付固定多项式。仅在这一步取实轴，未使用任何依赖 $b$ 的上确界估算 $P_d$ 的实矩。

换成 $P_d$ 后，在固定稍大的复参数多圆盘上，全部量的模至多 $\exp(C_A(d+b)\log R)$。对次数 $d+O(1)$ 的单项式矩可在锥管中依次使用单点源，或在每枚自旋标签上用半径 $ch/(d+1)$ 的独立参数作 Cauchy 估计。对数配分有多项式界，由矩与累积量的划分公式再多付至多 $\exp(C d\log(d+2))$，仍在所称界内。将场波参数级数截到 $C'_A d\log R$ 项，则固定小实区间内函数及零处所需导数的误差均可取到 $R^{-A}$。沿任意单位实方向在实区间中点用 Bernstein 多项式导数界，付截断次数的 $j$ 次方。固定阶时也可将参数换成余弦，在三角多项式的实轴上用 Bernstein 界后逐阶求回中点导数。极化得混合导数，便是 (3)。

## 在当前窗口尺度以上传递

以 $C^F_{\mathcal I}=V^{-r/2}\kappa(\mathcal I)$ 及 $P^F,Q^F$ 表示[加一枚或两枚自旋](velocity.md#加一枚或两枚自旋)的归一化，这里 $\mathcal I$ 中的 $U$ 由 $U_F$ 替代。设 $w_{kj}=s^{(3k+j)/2}$。将证明按真实温度导数 $k$ 归纳，$k=0$ 时不需要低阶输入。频带中心、真实能量以及只含 $X$ 的各项不读 $F$，直接用[任意阶变温](smoothness.md)的结论及其中 (6) 至 (8)。

先有粗界
$$
             |(D^k C^F_{\mathcal I})_j|
                    \le C_\epsilon b^j R^{3k/2+3/2+\epsilon}
                              \qquad(r\ge1).                         \tag{4}
$$
确实 $|U_F|\le V$，其余中心化读数每枚可用 $C_\epsilon\sqrt V R^\epsilon$。对 $\beta$ 求导时，概率的导数每枚多添一份 $U$，各给同一上界。还可能显式微分 $X_m$，产生若干 $S(A_m D^u a)$，$1\le u\le k$，$S(v)=\sum_x v_x\cdot s_x$。因始终有 $U_F$，显式读数中的常数均可丢掉。把场波导数按乘法法则分给这些系数和带确定单腿的联合累积量。系数求值后只用低频率的 $D^u a$ 导数，由[低阶估计 (6)、(7)](smoothness.md#较低次数的输入)有 $C_\epsilon R^{-1/2+\delta/2+\epsilon}$ 的振幅界，这里可用到 $u=k$。每个确定的模一单腿在实倾斜上按[变向场块和](tilt.md#结论)中心化后至多 $C_q\sqrt V L$，故相对于原来的 $\sqrt V$ 多付至多 $C_\epsilon R^{1/2+\delta/2+2\epsilon}$，可由该处消费的 $u$ 次微分支付。带确定单腿的累积量用 (3) 求场导数，得 (4)。

给定最后所需的小损失，先取 $\tau>0$ 足够小，使 $(3k+3)\tau$ 远小于该损失。再取 $\delta>0$ 和所有低阶结果中的损失远小于 $\tau$。在 $s\le R\le s^{1+\tau}$ 时，(4) 对应 (2) 已只比目标多一个可吸收的幂，因为 $R/s\le R^\tau$。下面取 $R\ge s^{1+\tau}$，故 $s\le R^{1-\tau/2}$，可令 $\tau<1$。

先用暂定指数 $\alpha\ge0$，对所有 $r\ge1$ 及 $j\ge0$ 假设
$$
              |(D^k C^F_{\mathcal I})_j|
                           \le C w_{kj} R^{3/2+\alpha}.              \tag{5}
$$
在体量上，左端按 $R^{-d_r}$ 乘每点读数解释，有限盒换算损失任意小。由 (4) 可从 $\alpha=3k/2+1$ 开始。表长一时，(5) 指 $|(D^k E^F)_j|\le C w_{kj} R^\alpha$。

在[单腿递推 (3)](velocity.md#加一枚或两枚自旋)及其 $P,Q$ 版本取 $D^k$，有
$$
 \begin{aligned}
   |(D^k P^F_{\mathcal I})_j|
        &\le C_\epsilon w_{kj} \sqrt{s}\, R^{2+\alpha+\epsilon},\\
   |(D^k Q^F_{\mathcal I})_j|
        &\le C_\epsilon w_{kj} s\, R^{5/2+\alpha+\epsilon}.
 \end{aligned}                                                      \tag{6}
$$
这里 $\epsilon$ 损失包含已指定的低阶损失，均可取远小于 $\tau$。每次递推求一枚新的场导数，至多花费 $h^{-1}V^{-1/2}\sqrt s\le C\sqrt{R s}$。删去一份 $X$ 的均值项用[光滑性证明中的 (7)](smoothness.md#较低次数的输入)，$u=0$ 时只损失任意小幂。$u>0$ 时可将 $\delta/2$ 一并计入 (6) 的损失，并使用低阶已得的 (6)，有限次迭代最多为 $k$ 次降阶。该递推始终保留 $U_F$。对只含 $X$ 的单腿估计仍是 $C_\epsilon R^{1/2+\epsilon}$，各温度阶数都可用。

## 取出大块并返回原阶

利用[两枚单腿分拆](velocity.md#取出一份大块)，合计 $j$ 次场微分和 $k$ 次温度微分。分开的两份 $P$ 中仅一份含 $U_F$，因此 (6) 两行都至多使乘积或 $Q$ 付 $C_\epsilon w_{kj}s R^{5/2+\alpha+\epsilon}$。只要 $l\ge R^{1-\delta}/2$ 及 $l\le R$，
$$
   \left|\left(D^k\big[V^{-(r+1)/2}
                            \kappa(\mathcal I,H_l^\circ)\big]\right)_j\right|
            \le C_\epsilon w_{kj} s R^{4+\alpha+\epsilon} l^{-3}.
                                                                    \tag{7}
$$
因此当 $r\ge2$ 且至少有一个 $m_i\ge R^{1-\delta}$ 时，取出该份 $X_{m_i}$，得
$$
            R^{-d_r}|(D^k F^F_{\mathcal I})_j|
                     \le C_\epsilon w_{kj}s R^{1/2+\alpha+4\delta+\epsilon}.
                                                                    \tag{8}
$$

取 $l$ 为不超过 $R^{1-\delta}$ 的最大二次幂。对[微分递推 (6)](velocity.md#场微分与下一阶)取 $D^k$，把 $U$ 改为 $U_F$，如[交换项的计算](smoothness.md#大块与输运项)。在 $r=1$ 时记 $F^F_{\mathcal I}=E^F$，$d_1=-3/2$，可统一写为
$$
 \begin{aligned}
      R^{-d_r}|(\mathcal V D^k F^F_{\mathcal I})_j|
       \le{}& C_\epsilon w_{kj} s R^{1/2+\alpha+4\delta+\epsilon}
             +T_{r,j}\\
            &+R^{-1/2}\sum_{m<l}\sqrt m\,
                       R^{-d_{r+1}}|(D^k F^F_{\mathcal I,X_m})_j|,\\
            T_{r,j}&\le C_\epsilon w_{kj} R^\epsilon
                         \begin{cases}
                            R^{3/2}, & r=1,\\
                            s R^{1/2}, & r\ge2 .
                         \end{cases}
 \end{aligned}                                                      \tag{9}
$$
首项用 (7)，以及 (6) 首行和 $A_m D^u(\mathcal V a)$ 的 $C_\epsilon R^{-3/2+\delta/2+\epsilon}$ 界。$T_{r,j}$ 只在 $k\ge1$ 出现，对应 $D^u a$ 乘 $D^{k-u}F^F_{\mathcal I}$ 的一枚场微分，$1\le u\le k$。因 $w_{k-u,j+1}\le w_{kj}$，可直接用低阶的 (2)。

在 (5) 已有 $\alpha$ 的情况下，(9) 的带和项至多为 $C w_{kj} R^{3/2+\alpha-\delta/2}$。第一项因 $s\le R^{1-\tau/2}$ 取得更大的增益。返回 (5) 时用[微分方程 (1)](motion.md#单位长度给出的微分)，这里只需以下简化。若右侧估计为 $C w_{kj} R^a$ 且 $d_r+a>0$，则从初值积分后，$R^{-d_r}$ 乘未微分的量有同一增长界，允许任意小损失。确实从较小 $R$ 积到较大 $R$，微分算子中每个 $1-hQ/M$ 都非负，$d_r+a>0$ 保证对数积分可由末项控制。按 $j$ 递增，合并场腿项的权 $w_{ku}$ 只有 $u<j$，因此也符合上界。无需空间反演或旋转不变性。

$r\ge2$ 时，从 $\max(R_{\min},s^{1+\tau},(\max m_i)^{1/(1-\delta)})$ 起用该积分，起点由 (8) 或 (4) 控制，较小的 $R$ 直接用起点所用的同一估计。$r=1$ 时不用含 $m_i$ 的项。由此将 (5) 中的 $\alpha$ 每次至少减少 $\delta/4$，直至所需的任意小正数。这里在达到目标前 $3/2+\alpha+d_r>0$，$T_{r,j}$ 所用低阶损失预先取小于目标；由 $s^{1+\tau}$ 处的 (4) 引入的 $(3k/2)\tau$ 也预先取小于目标。含和项的有限盒换算与沿 $j$ 归纳的损失可独立于上述低阶输入取小于 $\delta/8$。这给 (2) 首行，也给 (6) 对后续温度阶数所需的 $\alpha$ 任意小版本。

保持刚得到的 (5)，只对 $r\ge2$ 在 (9) 中迭代，首项和 $T_{r,j}$ 均已达到 (2) 第二行，含和项始终使用 $r+1\ge3$。若暂以 $w_{kj}sR^a$ 为界，从 $a=3/2+\alpha$ 起每次减少至少 $\delta/4$，直至目标。起点 $R=s^{1+\tau}$ 的比值另有 $R/s\le R^\tau$，同样由初选 $\tau$ 吸收。选 $\alpha,\tau,\delta$ 的次序可取 $\alpha$ 远小于最终损失，$\tau$ 远小于 $\alpha/(1+k)$，再取较低阶损失远小于 $\tau$，最后取 $\delta$ 小于所有已用频率范围并远小于 $\tau/(1+k)$。如[任意阶变温的迭代](smoothness.md#从粗界开始提升)，各次只需有限个表长及场微分数。这就证明 (2)。

## 回到常场

在齐次场上，$M=\mu_h(e\cdot s_0)$，由单位长度
$$
     M h\partial_h E^F
        =-h V^{-1}\kappa(U_F,H_l^\circ)
                           -h\sum_{m<l}\sqrt m\, F^F_{U_F,X_m}.
$$
对实际温度取 $D^k$。右侧用 (7) 及 (2) 第二行，得 $C_\epsilon s^{3k/2+1} R^{-1+\epsilon}$ 的上界。此处对第一项用 (7) 时须乘 $h$，对第二项用 $\sum_{m<l}\sqrt m\le C\sqrt R$。用 $M$ 一致离零且温度导数有界，见[有序区光滑性 (2)](smoothness.md#结论)，除去 $M$ 后界不变。上述 (7)、(2) 也适用于 $s\le R\le s^{1+\tau}$，在这一小段内直接将 (4) 代入单腿计算即可。

沿 $\log h$ 积到负无穷，各阶导数以全变差范数一致收敛。固定正场上的温度导数公式可以在全变差范数中使用，因为任意固定阶的体量比较一致于所有这些有界测试，有限盒可在该范数中直接微分。极限本身由局部选态等于 $\nu_e$。按温差积分，极限的各阶导数正是这些全变差极限，得到 (1) 第二行。再从 $R=\max(R_{\min},s)$ 处的 (2) 首行出发，即得 (1) 第一行。

当 $B$ 是整个立方盒时，先给定外顶点边界，用盒内 Gibbs 更新替换测试。更新核对温度取 $u$ 阶导数后的范数至多为 $C_u n^{3u}$，多加一次 $h$ 导数则再乘 $C_u n^3$，由有限能量和自旋和有界直接得到。对边界上的测试用 (1)，取 $s=C n^4$ 足够大。使用 Leibniz 公式时，$n^{3u}\le C_u s^{3u/2}$；场变化的额外误差只再多 $C h n^3\le C s/R$，故得到同一形式的两行。
