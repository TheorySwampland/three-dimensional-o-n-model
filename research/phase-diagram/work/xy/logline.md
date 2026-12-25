# 同一随机图上实际条件角律的辨认与逐根矩

后续的[逐根起点](root.md)已用任意高矩包络解决逐图磁化率起点及全部正阶矩起点。

研究推导，待复核。三维最近邻零场 XY，取全格自由真空的电缆半径路径，角时间律记为 $P_\beta$。给定 $\tau$ 后取各边圆周热核的自由穷竭，记为 $\mu^\tau$，二点记为 $G^\tau$。以下先说明该律和原角在给定全部时间后的核相同，再使用[平方次数的对数比较](muntz.md)。

## 全格上的条件角律

对每个有限整数表 $p$，有
$$
     \boxed{\quad
       \mathbb E_\beta[e^{\mathrm i p\cdot\theta}\mid
                  \text{全部半径路径}]
                         =\mu^\tau(e^{\mathrm i p\cdot\theta})
                      \qquad\text{几乎必然}.
       \quad}                                                       \tag{1}
$$
特别 $\mathbb E_{P_\beta} G^\tau(x,y)=G_\beta(x-y)$。本节不需要先假设 $\beta\le\beta_c$。

在任意有限自由盒 $V$ 内以 $F_V(\tau)$ 记插入该荷后的条件矩。由[时间表的单调性](quenched.md#先验条件尾与增大图)，$F_V$ 随盒增大及 $\tau$ 减小而不减。对任意整数荷，这两条单调性分别来自将热核细分为普通 XY 路的极限和[固定时间的导数平方](cable.md#整数高斯流的两个平方公式)。总荷非零时均为零。以 $P^V$ 记盒内自由时间律。对于 $D\subset V$ 且包含 $p$ 的支撑，有
$$
           \mathbb E_{P^D} F_D
                 \le\mathbb E_{P^V} F_D
                 \le\mathbb E_{P^V} F_V .
$$
两端分别是普通自由 $D,V$ 的荷矩。在有限组上时钟有联合弱收敛，$F_D$ 有界且在严格正有限时间上连续。因此先送 $V$ 至全格再增大 $D$，得到 $\mathbb E_{P_\beta}\mu^\tau(e^{\mathrm ip\cdot\theta})$ 正是原荷矩。更精确地，$\mathbb E_{P^V}|F_V-F_D|$ 至多为原来两份自由荷矩之差。对任意固定窗的有界连续半径路径读数 $H$，将 $H F_V$ 中 $F_V$ 先换成 $F_D$，误差由此式乘 $\|H\|_\infty$ 控制。在有限图有 $\mathbb E_{P^V}H F_V=\mathbb E_{\beta,V} H e^{\mathrm ip\cdot\theta}$。取极限即得 (1)，先对连续柱测试，然后用单调类。所有 Fourier 矩共同决定有限窗条件角律，所用表集可取可数。

## 环面上算的对数矩可以直接用

令 $\beta$ 在任一正紧区间内，先取固定有限对 $x,y$，由偶立方环面趋于全格。对相应时间律 $P^{(L)}$ 下的条件点积 $G^{(L),\tau}(x,y)$，其分布连同所有固定窗的时间记录收敛到 (1) 的读数。事实上[普通中性矩](../../../ising-to-o-n/work/continuity/order.md)在周期与自由穷竭中相同。环面的原角律也旋转不变，故时间记录在固定窗内收敛。上节只保留 $G^\tau_D$ 的逼近照常成立，因为在环面中删去 $D$ 以外的边，得到的正是该读数，大盒期望仍趋向原荷矩。

任意固定点对在整个环面的负对数具有统一的 $2+\delta$ 次矩，可取任何 $0<\delta<1/2$。沿一条固定格路用三角乘积，每一步用[中央边的五条路](muntz.md#局部小盒的取法)，所付 $K_e$ 的尾至多为 $C s^{-5/2}$。因此对任意固定的非零非负权 $w$，有限支撑，
$$
         F(\tau)=\sum_{x,y}w_{xy}G^\tau(x,y),\qquad f=\log F ,
$$
同样有 $f$ 的一、二阶矩收敛；只需固定其中一对权正的点来上估负部。用[局部绕路 (1)](muntz.md#结论)的积分形式及 Fatou，得到
$$
 \boxed{\begin{aligned}
   \int_\beta^{\beta'}\operatorname{Var}_{P_s} f\,ds
                &\le C(\mathbb E_{P_{\beta'}}f-\mathbb E_{P_\beta}f),\\
         M_{\beta,q}(F)&\le M_{\beta',q'}(F)
          \qquad(0\le q'\le q\le1,\ C(q-q')\le\beta'-\beta).
 \end{aligned}}                                                     \tag{2}
$$
$M$ 是同一随机自由核的正阶或零阶均值，常数可对固定正紧温区统一。积分只要求各点的矩可测，由有限图极限即得。$\mathbb E_{P_s} f$ 关于 $s$ 不减。

## 对数距离的方差

若 $\beta_\chi<a<b<\infty$，则由[逐对对数上界 (2)](logcost.md#结论)，对 $r=|x-y|_\infty\ge2$ 有
$$
         \int_a^b\operatorname{Var}_{P_s}(\log G^\tau(x,y))\,ds
                            \le C_{a,b}\log r .
$$
因此对任何确定的点对列和 $r\to\infty$，从先取 $s$ 在 $[a,b]$ 上均匀再抽取其时间表的联合律看，对数距离除以 $\log r$ 与其每个固定 $s$ 下的均值之差趋于零于二次平均。沿 $\sum_n1/\log r_n<\infty$ 的点对列，对几乎每个固定参数几乎必然也成立。这里只控制以各自期望为中心的差，没有证明这些期望除以 $\log r$ 自己有极限。

## 固定根的磁化率

置
$$
    X_R^\tau=\sum_{x\in Q_R}G^\tau(o,x),\qquad
                       \chi^\tau=\lim_R X_R^\tau .
$$
$\chi^\tau<\infty$ 是平移不变事件，因为移动根只需用有限距离上的严格正点积及三角乘积。$P_\beta$ 遍历，事实上任意固定窗的路径及时间按给定全格自旋后在各边独立，它们的有界局部读数条件平均为中性角函数。相隔两组的联合平均用[中性聚簇](../../../ising-to-o-n/work/continuity/order.md)或选定一个定向纯态中的混合性即可，因中性局部矩相同。在 $\beta\le\beta_c$ 直接用普通参考态的纯性。该事件概率随 $\beta$ 不增。

若 $P_b(\chi^\tau<\infty)=1$，则任一 $0<a<b$ 都有某一 $\eta>0$ 使
$$
                    \mathbb E_{P_a}(\chi^\tau)^\eta<\infty .
                                                                    \tag{3}
$$
取 $t=(a+b)/2$。存在固定 $K$ 使在 $s\in[t,b]$ 一致有
$P_s\{\log X_R^\tau\le K\}\ge1/2$。固定 $R$，写 $A(s)=\mathbb E_{P_s}\log X_R^\tau$。当 $A(s)>K$ 时，方差至少为 $(A(s)-K)^2/2$。故由 (2) 和单调性，
$$
            A'(s)\ge c(A(s)-K)^2
                       \quad\text{几乎处处于 }\{A(s)>K\}.
$$
从 $t$ 向上积分 $-1/(A-K)$ 得 $A(t)\le K+C/(b-t)$，非负跳跃只使之更强。再在 $a,t$ 之间用 (2) 第二行到零阶，再送 $R$ 趋于无穷，即得 (3)。若预先只在 $b$ 处知道有限事件为正概率，也可在上述推导中用任意固定的正下界代替 $1/2$。

于是以 $b_0$ 记 $\chi^\tau$ 几乎必然无穷的起始参数，允许 $b_0=\infty$。则在严格低于 $b_0$ 的每一点都有正阶矩有限。在严格高于 $b_0$ 的每一点，几乎必然所有根都发散。$\beta<\beta_\chi$ 时由 (1) 已有一阶矩有限。$\beta>\beta_c$ 且普通模型有序时，取发生长程序的轴向点列，(1) 和有界性说明不能有 $\chi^\tau<\infty$ 几乎必然。故
$$
                        \beta_\chi\le b_0\le\beta_c .
$$
这里仍没有由[磁窗的盒平均下界](windowpower.md#全格任意非负磁窗与局部化)推出两端相同。如果 $b_0>\beta_\chi$，则中间的条件图会同时满足零轴向指数质量、每一根的行和有某个正阶有限矩、任意非负磁窗在较大温度参数下有负阶矩比较。
