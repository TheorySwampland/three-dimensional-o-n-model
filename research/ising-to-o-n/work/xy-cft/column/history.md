# 无全列极限时的单根命中上界

**条件推导，待复核。** 三维最近邻铁磁 XY，零场自由态，取 $\beta_\chi$。记 $Q_r=[-r,r]^3\cap\mathbb Z^3$，用最大范数，
$$
 \begin{gathered}
   G_\infty(u)=\langle z_0\bar z_u\rangle,\quad
   X_r=\sum_{u\in Q_r}G_\infty(u),\quad
   g_r=G_\infty(re_1)=a_r^2,\quad
   b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\quad
   d_r=b_r/g_r,\quad \Gamma_r=r^3b_r .
 \end{gathered}
$$
只假设

* 对某个 $\eta>0$ 和常数 $C$，$X_l/X_r\le C(l/r)^{1+\eta}$ 在 $1\le l\le r$ 成立。
* 按盒方差归一的磁场无高斯弱子列极限。

在这两个假设下，[单根命中估计](../twoleg/grid.md#到全部正场的单根估计)仍成立。具体地，$L$ 充分大固定，有限原格子图在 $Q_{Ls}$ 内完整，外部可任意减弱，$h\ge0$ 支在大盒外，$x$ 在外部或边界上，$F$ 为 $Q_{3s}$ 上的均匀概率。用 $m_h$ 表磁化，$G$ 为同一张图撤场后的复二点，$\mu_{xh,h}$ 为从 $x$ 到全部 $h$ 的真实横路，总质量为 $m_h(x)$。若 $\max_{Q_{3s}}m_h\le f\le a_s$，则
$$
 \boxed{\qquad
       \mu_{xh,h}\{\gamma\cap Q_s\ne\varnothing\}
                    \lesssim f\,G(x,F)/g_s .
 \qquad}                                                         \tag{1}
$$
特别地，若另有齐次场上界 $M(1/(j^3 a_j))\lesssim a_j$，则得[标准柱曲率上界 H](../../os/vector/twist.md#把三维环带压到一个标准柱体)。本页不假设二荷平方和有正幂增长，也不从上述两个假设推齐次场上界。

## 尺度输入

可将 $\eta$ 缩小到 $(0,1)$。置 $q=2-\eta$，取 $1+q<p<3$。由[普通与二荷的增长历史](../pole/history.md#结论)及[滑动红外](../../infrared/scale.md)，有 $X_r\asymp r^3g_r$，$G_\infty(u)\asymp g_r$ 于 $|u|\asymp r$，以及
$$
   c r/l\le g_l/g_r\lesssim (r/l)^q,\qquad
   b_l/b_r\lesssim (r/l)^p,\qquad
   c l/r\le d_r/d_l\lesssim(l/r)^\alpha
                          \quad(1\le l\le r) .                     \tag{2}
$$
这里 $\alpha>0$。所引资料中的普通强度 $X_r/r^3$ 与这里的 $g_r$ 可比。该文的裂腿上界 (3) 也可用。在下面前三个局部步骤，只用 (2) 中 $g,b$ 的比较与 $X_r\asymp r^3 g_r$。严格的 $d$ 降幂仅用于在小格块内迫使损失。

## 完整内区的单点

设 $D$ 是边长 $t$ 的立方格块，$n=t^3$，$\operatorname{Av}_D$ 表均匀平均。在边长充分大固定倍 $t$ 的同心立方体内保留原图。写 $C$ 为本图零场整数荷矩，外部振幅先吸入边。则
$$
   G(i,j)\asymp g_{1\vee |i-j|}\quad(i,j\in D),\qquad
   G(y,i)\gtrsim\operatorname{Av}_{j\in D}G(y,j)
                           \quad(i\in D,\ y\text{ 任意}).         \tag{3}
$$
第一项用全格自由桥，扣掉离开大立方体的部分后删去外面的边，留在内区的每步列密度不减。出盒质量至多 $C g_{\lfloor Lt/4\rfloor}$，由[六面预测](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)对每个面用两端的整面镜像范数。亦可直接用[普通桥出盒](../amplitude/reach.md)的第一项。取 $L$ 大，由 (2) 损失至多半数。有限图上界用 Ginibre。

第二项只用[背景为零的开迹](../../switch/background.md#定理)。写
$S=\sum_{j\in D}G(y,j)G(j,i)$。按已访点数的一访与二访，
$$
 \begin{aligned}
  S^2
   &\le 4G(y,i)\sum_{j,k\in D}G(y,j)G(j,k)G(k,i)\\
   &\le C G(y,i)\,n g_t S .
 \end{aligned}
$$
确实对每个 $j,k$，$|j-k|,|k-i|$ 至少一项不小于 $|j-i|/2$，对应核至多 $C G(j,i)$，另一项按行求和。因 $S\gtrsim g_t\sum_{j\in D}G(y,j)$，得到 (3)。这一步不需 $\sum_{j\in D}G(j,i)^2\lesssim n g_t^2$。

## 两根外腿的一访与时间

取 $x,v\notin D$，二者可任意弱。置
$$
 \begin{aligned}
     h_i&=C(2i-x-v),\qquad B(i,j)=C(i+j-x-v),\\
     A_D&=\operatorname{Av}_{i,j\in D} B(i,j)/g_t,\qquad
     H_D=(2\Gamma_t)^{-1}\sum_{i\in D} h_i,\qquad
     Z_D=\Gamma_t^{-1}\sum_{i\in D}T_i ,
 \end{aligned}
$$
$T_i$ 为普通桥 $\nu_{xv}$ 在 $i$ 的实际时间，$\nu_{xv}$ 的总质量为 $G(x,v)$。先有
$$
  \int Z_D\,d\nu_{xv}=H_D,\qquad
  \int Z_D^2\,d\nu_{xv}\lesssim A_D+H_D .                         \tag{4}
$$
第一式是[一访切口](../pressure/mass.md#在原测度保留一条配对)。第二式用[两弱端时间矩 (1)](../../non-gaussianity/fourarm/pair.md#结论)。列明该文实际使用的输入，避免带入全列或磁场高斯假设。

* 内部普通二点下界为 (3)。辅助偶极的下界只用这一下界及固定倍率可比。
* 在距离 $\gtrsim l$ 分离的本地中性表中，$k$ 枚二荷和 $j$ 枚普通腿的上界是 $C b_l^k g_l^{j/2}$。若允许一对普通腿 $a,b$ 彼此靠近，再乘 $1+G_\infty(a-b)/g_l$。用[带近对的行和 (7)](../../non-gaussianity/branch/cumulant.md#去掉符号结论的几何限制)取 $R=l$，分离距离为 $l$ 的小固定倍。该式证明只用有限图交换、全格短偶极和 $g,b$ 轴向比较，取其中的 $\rho=p$。含单枚二荷与两枚分离腿也可直接用[单远端 (2)](../../large-charge/onefar.md#结论)。普通近对平均用 $X_t\lesssim n g_t$。
* 分格递推用 $\Gamma_l/\Gamma_t\lesssim(l/t)^{3-p}$，取奇数 $m$ 满足 $m(3-p)>15$，即可按原证明吸收两种时间矩。$x,v$ 均在格块外，辅助点与保留端的位置和只在 $D$ 上放开。故不需端点在内的扩展。

现有
$$
                           A_D\lesssim H_D .                       \tag{5}
$$
使用[两次背景开迹的合并证明](../fractal/diagonal.md#第一枚外腿的普通响应)。该证明要求 (3) 在固定倍大格块上仍成立、局部分离三点上界 $C b_t g_t$，并要求对于每一固定的内点 $i$，在其附近一座边长为小固定倍 $t$ 的盒里，至少 $c n^2$ 对分离点 $u,w$ 有
$$
                          C(2i-u-w)\gtrsim b_t g_t .
$$
前两项已具备。说明第三项的留盒依据。取包含三个互离小块的小盒，各块边长和间隔均为 $t$ 的固定小倍。先在全格取三枚标签各在一个块中，[合格壳三点](../../embedding/association/harmonic-bridge.md#结论)给逐项下界。所有二进尺度合格，因取 $\lambda=p-3/2$ 后 (2) 正给该文的 $M_j\lesssim 2^{3j/2} b_{2^j}$。

对每对 $u,w$，标记所在块作 $D'$。在充分大的自由耗尽图中，$A_{D'}\lesssim g_t$ 由普通 Wick，$H_{D'}\lesssim g_t$ 由单远端。由 (4)，
$$
      \int Z_{D'}^2\,d\nu_{uw}\lesssim g_t .
$$
在此先用 (4)，没有用 (5)。扣掉出 $Lt$ 大盒的普通桥，归一标记时间的积分损失至多 $C\sqrt{g_t g_{\lfloor Lt/4\rfloor}}$。取固定 $L$ 充分大，保留至少一半。对标记和两端的和取平均，选定一枚标记，再将这座自由盒平移使标记落在 $i$，将其包含于完整邻域，见[未动标记](../amplitude/late.md#一枚未动的标记)。由逐项上界可保留固定比例分离点对。这就给出第三项。

因此可直接用所引合并证明得到 (5)。该证明的外端只通过 (3) 的第二项、Wick 与有限图背景交换出现。特别地，(4)–(5) 可同时用于 $D$ 及其所有子格块，若外端有读数振幅，两个式子每一项均乘同一振幅积。

## 留一枚响应充分的远端

设 $D$ 边长 $t$，$s/t$ 充分大，$v$ 到 $D$ 的距离在 $[c_*s,C_*s]$ 内，且
$$
                \operatorname{Av}_{i\in D}G(i,v)\ge c_* g_s .
                                                                    \tag{6}
$$
另一枚端 $x\notin D$ 仍可任意弱。用 $G'$ 表读完 $\nu_{xv}$ 后的余图二点，含实际余振幅。则
$$
   \boxed{\quad
    \int\frac{G(D,D)-G'(D,D)}{g_t}\,d\nu_{xv}
               \gtrsim H_D\gtrsim A_D .
   \quad}                                                           \tag{7}
$$
$D$ 出现在腿上时按概率平均。第一项的常数可依赖 $c_*,C_*$，不依赖 $s/t$。

由 (3)，$G(i,v)\gtrsim g_s$ 于全 $D$。以边长 $r=\lfloor\lambda t\rfloor$ 的立方格块 $U\subset D$ 有界重叠覆盖 $D$，对每座 $U$ 取边长及与 $U$ 的距离均为 $t$ 量级的 $V\subset D$。对 $i,u\in U$、$w\in V$，由 Ginibre 补满全格和[裂腿上界 (3)](../pole/history.md#结论)，
$$
   C(2i-v-w)\lesssim b_t g_s,\qquad
   C(i+u-v-w)\lesssim b_t g_s/d_r .
$$
第一式亦见单远端。第二式以 $i$ 为中心，较近外端为 $w$，$1\vee |i-u|\le r$，用 $d_r/d_{1\vee |i-u|}\lesssim1$。这是[一枚锚端条件](../wire/anchor.md)的零场情形，常数与 $\lambda$ 无关。

令 $L_U'=G'(U,V)$。[一枚弱端的交换 (3)–(4)](../wire/anchor.md#弱端只出现一次)给
$$
    \int T_i L_U'\,d\nu_{xv}
          \lesssim b_t\big(\operatorname{Av}_{u\in U}B(i,u)+h_i/d_r\big).
$$
取 $c_0>0$ 使 $G(U,V)\ge2c_0g_t$。若 $\mathcal D$ 是有某座 $U$ 的 $L_U'<c_0g_t$，则在 $\mathcal D^c$ 上将上式按 $i\in U$ 求和，用 (5) 于 $U$，再对 $U$ 求和，得
$$
     \int_{\mathcal D^c} Z_D\,d\nu_{xv}
            \lesssim (d_t/d_r) H_D \lesssim \lambda^\alpha H_D .
$$
先固定充分小的 $\lambda$，再取 $t$ 充分大。因此 $\int_{\mathcal D} Z_D\,d\nu_{xv}\ge H_D/2$。由 (4)–(5) 和 Cauchy，$\nu_{xv}(\mathcal D)\gtrsim H_D$。在 $\mathcal D$ 上由逐项非负，$G(D,D)-G'(D,D)\gtrsim\lambda^3g_t$，得到 (7)。有界的 $t$ 不用于以下反证。

## 在首入时选择远端

沿用[单根命中](../twoleg/grid.md#纪录)的纪录 $A(s)$、网格、停止规则和式号。假设 $A=A(s)=\max_{l\le s}A(l)\to\infty$。取大固定 $K$，网格小尺度为 $t=\lfloor s/K\rfloor$，在小窗 $D=Q_{3t}(z)$ 用上述估计，边长 $6t+1$ 与 $t$ 可交换。以下所有常数独立于 $K$。在该文 (5) 中，完整盒下界用 (3)，再由 (2) 取小固定 $\rho$ 使 $c g_{\lfloor\rho s\rfloor}\ge 2g_s$。其余只用有限图。因而 (5)–(8) 仍成立。

每座入选的窗首次接近时，记撤场余图为 $G^p$，入口为 $y$，$a_z=G^p(y,D)$，$b_z=G^p(y,F)$。这里上标 $p$ 是余振幅。由该文 (5)，$G^p(D,F)\gtrsim g_s$。可依此前缀挑出 $F$ 中一个固定正比例的点集 $E$，每个 $v\in E$ 都符合 (6)。确实取小固定 $\delta>0$，$K$ 再取充分大，则
$$
 \operatorname{Av}_{i\in D}\sum_{v:\operatorname{dist}(v,D)<\delta s}
                         F(v)G^p(i,v)
        \lesssim s^{-3}X_{\lfloor 3\delta s\rfloor}
        \lesssim\delta^{3-q} g_s .
$$
剩余各点的 $G^p(D,v)$ 至多 $C_\delta g_s$。取 $\delta$ 足够小，即得所要的比例与下界。选取只读此前缀。仍以 $F$ 的原概率权在 $E$ 上求和，记所得次概率为 $F_E$。**只在估计损失下界时限制终点**。整条普通桥的计费及继续行走的条件律仍取全部 $F$。

令 $B(i,j)=C_0^p(i+j-y-F_E)$，$i,j$ 在 $D$ 上独立均匀，平均记为 $\mathbb E$。由 (3)、(6) 和[定向数 Gram 公式](../pole/gram.md#有限图内积)，该文 (10) 给
$$
  c(a_z g_s)^2
  \le\big(\mathbb E_i G^p(y,i)G^p(i,F_E)\big)^2
  \le b_z\,\mathbb E_{i,j} G^p(i,j) B(i,j) .
$$
末步已将 $G^p(y,F_E)$ 放大到 $b_z$。取 $1<h<3/q$，则
$\sup_i\mathbb E_j G^p(i,j)^h\lesssim g_t^h$。复 Wick 给
$B(i,j)\lesssim g_s[G^p(y,i)+G^p(y,j)]$，故
$$
  \mathbb E G^p(i,j)^h B(i,j)\lesssim g_t^h g_s a_z .
$$
以权 $B$ 用 Hölder，记 $\kappa=(2h-1)/(h-1)$，得到
$$
              \mathbb E B/g_t
                      \gtrsim\frac{(a_z g_s/g_t)^\kappa}
                                        {b_z^{\kappa-1}} .          \tag{8}
$$
零分母项由 Gram 式可取零。对 $v\in E$ 逐点应用 (7)，再按 $F_E$ 求和，未取的端点损失非负。于是[单窗损失 (9)](../twoleg/grid.md#在完整窗上用一次损失)在把三次换成 $\kappa$ 后成立。此处没有在交换的两份源上分别抽两枚不同的 $F$ 标签。

## 完成纪录反证

该文 (11) 改用指数 $\kappa$ 的 Hölder 即可。具体地，$X=G(x,F)$，$P$ 为原场命中质量，$B_z$ 为入选时到场余程命中质量，$\int_*d\alpha_0$ 表入选前缀的加权撤场积分。损失和 $Z$ 满足
$$
 \int Z\,d\nu_{xF}
 \gtrsim
   \left(\frac{g_s}{Af}\right)^\kappa
       \frac{(\int_* B_z\,d\alpha_0)^\kappa}
            {(\int_* b_z\,d\alpha_0)^{\kappa-1}}
 \gtrsim_L KX .
$$
[停后总损失](../twoleg/grid.md#已知窗的加权行和)只用 $g_s/g_t\lesssim K^{-1}$ 及 $g_{\lceil tK^{1/3}\rceil}/g_t\lesssim K^{-1/3}$。由 (2) 可把该文 (13) 右边取 $C t^3g_t K^{2/3}$。合并停前及舍去坏行的费用，有上界 $C_L(1+K^{-1}+K^{2/3})X$。固定 $K$ 充分大，取 $s$ 沿纪录充分大即矛盾，证得 (1)。

最后按[从柱曲率纪录到一枚弱场根](../comparison/entry.md)操作。若另有文首齐次场上界，该文 (3) 的首个不等式仍成立。余下尺度比较只用 $a_j/a_s\lesssim (s/j)^{1/2}\to0$，因 $j/s\asymp J^\varepsilon$。故 H 成立。其实只需无界纪录上 $W_{cR}=o(a_{\lfloor R/T^\gamma\rfloor})$ 对某个固定 $1/3<\gamma<1/2$ 及充分小的固定 $c>0$ 成立，$W$ 在此为全正盒的中心磁化。此时直接在该半径用 (1)，费用 $(R/s)^2/T$ 仍为小量。

## 只检验真二荷磁化率

令 $K(x)=\langle z_0^2\bar z_x^2\rangle$，$Y_R=\sum_{Q_R}K$。于是
$$
 \boxed{\qquad
    \exists L\in\mathbb N,\quad \liminf_{R\to\infty}
                       Y_{LR}/Y_R>1
          \quad\Longrightarrow\quad \text{H}.
 \qquad}                                                            \tag{9}
$$
事实上按 $L$ 倍迭代并用 $Y$ 单调，假设等价于 $Y_l/Y_R\lesssim(l/R)^\sigma$ 对某个 $\sigma>0$ 成立。由[两种纪录传递 (3)–(4)](../winding/record.md#同一列的两个性质)，$X_l/X_R\lesssim(l/R)^{(3+\sigma)/2}$，且全部方差归一弱聚点都非高斯。第一项从二进外半径取不超过 $R$ 的相邻半径即可推广。后一项也可直接用[四阶差下界 (2)–(3)](../../large-charge/chargecriterion.md#有限尺度形式)于任意外半径。由[全尺度二荷增长下的齐次场 (2)](../aperture/history.md)得齐次场上界，故文首结论可用。

这里的假设还等价于
$$
                        Y_R\lesssim R^3 b_R^2 .
$$
若有 (9) 的增长，则 $Y_R\le C(Y_{LR}-Y_R)\lesssim_L R^3 b_R^2$，末步用[二荷位置比较](../../switch/visit/macro.md#移动插入)。反向只看 $Q_{\lfloor R/3\rfloor}\setminus Q_{\lfloor R/8\rfloor}$，其中 $K(x)\ge b_R^2$。故 $Y_R-Y_{\lfloor R/8\rfloor}\gtrsim R^3b_R^2\gtrsim Y_R$，取 $R$ 为八的倍数即可。已知的[全部大盒正幂下界](../endpoint/power.md)只给 $Y_R\ge R^{c}$，没有在此推出 (9) 的一致增长。
