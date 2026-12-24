# 各用自己的半径，分离多点只付指数常数

**研究推导，待复核。** 固定有限 $N\ge2$。三维最近邻球面铁磁，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。使用[固定个数的多点界](../twoplane/envelope.md)、[根式交换](../tensor/coarse.md)和[远处预测](../../continuity/prediction.md)。这里需要的是一张表的点数可以随最大尺度的对数一起增长。不用磁场 Wick。

## 分离条件

记 $z=s^1+\mathrm i s^2$，$C(P)$ 是平衡表的期望，正负标签分别读 $z,\bar z$，保留同点异号。$g_r=\langle z_0\bar z_{re_1}\rangle$，$b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle$。固定 $3/2<\rho<3$ 和 $C_0<\infty$，在每个标签中心 $x_i$ 给定一个二进半径 $r_i$，满足
$$
           B(r_i):=\max_{1\le l\le r_i}(l/r_i)^\rho b_l
                                      \le C_0 b_{r_i}.
$$
取任意 $k$ 枚中心，各放一枚普通或一枚双荷，即两枚同号标签。假定对固定 $\sigma>0,H<\infty$ 有
$$
  d_{ij}=|x_i-x_j|_\infty\ge\sigma\max(r_i,r_j),\qquad
         \sup_i\sum_{j\ne i}
               \frac{(r_i r_j)^{1/4}}{\sqrt{d_{ij}}}\le H .
$$
例如在每个二进档的中心数有统一上界时，由第一式自动得到第二式。则取最小半径的固定门槛充分大，有
$$
  \boxed{\qquad 0\le C(P)\le
          C^k\!\prod_{\rm 普通}\sqrt{g_{r_i}}\!
                     \prod_{\rm 双荷} b_{r_i} .\qquad}              \tag{1}
$$
$C$ 和门槛可依赖 $N,\rho,C_0,\sigma,H$。允许各尺度无界分离。有限周期图对任何预定的有限组构形先取得足够大，再乘固定余量即可。特别可先选最大尺度和相应的全部测试表。

## 各中心的辅助偶极

取充分小的固定 $c>0$。从不超过 $c r_i$ 的最大二次幂 $l_i$ 起，沿 $l_i16^{-j}$ 向内取第一个满足 $g(h_i/16)\le C_*g(h_i)$ 的 $h_i$，取 $C_*>16^{2\rho}$。按[首次倍增 (4)–(6)](../twoplane/envelope.md#分离多点)，这个 $j$ 有与 $k$ 无关的上界。确实在第一个合格处及以前，按[纪录处的普通增长](../twoplane/regular.md#结论)，
$$
   C_*^j g_{r_i}\le g(l_i16^{-j})
                \le C(r_i/l_i)^\rho 16^{\rho j}g_{r_i}.
$$
置 $v_i=x_i+h_i e_1$，$U_i=g_{h_i}$，$B_i=B(h_i)$。于是
$$
       h_i\le c r_i,\qquad
       U_i\le C(c)g_{r_i},\qquad B_i\le C(c)b_{r_i},
                       \qquad g(h_i/16)\le C_* U_i .
$$
所有反射的局部常数只依赖 $C_*$ 和 $\rho,N$。

用 $a_i,b_i'$ 表 $x_i,v_i$ 的任一次序，给子表 $I$ 作背景 $Q_I=\sum_{i\in I}(b_i'-a_i)$，允许自行选择各次序。记
$$
         L^I_{rs}=\frac{C(Q_I+r-s)}{C(Q_I)},\qquad
         \omega_i=
           \begin{cases}B_i/U_i&i\in I,\\1&i\notin I.\end{cases}
$$
$r,s$ 可在第 $i,j$ 组各自的两个位置中选择，若 $i\in I$ 则只用 $r=b_i'$，若 $j\in I$ 则只用 $s=a_j$。定义零对角的对称矩阵
$$
           V_{ij}=C_1 (h_i h_j)^{1/4}/\sqrt{d_{ij}}\quad(i\ne j).
$$
$C_1$ 先固定。其行和至多 $C_1\sqrt c\, H$，可取 $c$ 使之小于 $1/32$。令 $W^I_{ij}$ 为从 $i$ 到 $j$、中间编号都在 $I$ 的步列权之和。每步用 $V$，一条 $l\ge1$ 步的步列再乘 $2^{l-1}$。允许重复，故最大行和小于 $1/8$。有
$$
 \begin{aligned}
     L^I_{b_i'a_i}&\ge U_i/2\quad(i\notin I),\\
     \sqrt{L^I_{rs}}&\le
             (U_i U_j)^{1/4}\sqrt{\omega_i\omega_j}\,W^I_{ij}
                                                 \quad(i\ne j).
 \end{aligned}                                                       \tag{2}
$$

先只留 $i,j$ 两组中的背景。每组分子只有一枚普通腿，或形如 $z_{b_i'}^2\bar z_{a_i}$ 的三腿及其共轭。这些局部观测都中心化。在离中心 $16h_i$ 的六张面反射，普通腿的平方范数至多 $C U_i$，三腿的至多 $C B_i^2 U_i$，因为[固定端数 (1)](../twoplane/envelope.md#分离多点)中可将全部距离截到 $h_i$。两组的乘积因[远处预测 (2)](../../continuity/prediction.md#结论)再乘 $C\sqrt{h_i h_j}/d_{ij}$。复值可分实虚，反射带共轭。若两组都有偶极，分母至少为 $U_i U_j/2$，由[四标签三角](../../large-charge/labelexchange.md#三角不等式)及刚才普通腿的远处预测即可。单偶极分母为 $U_i$ 或 $U_j$。故 (2) 第二行在这一步只需 $V_{ij}$，可用与 $c$ 无关的 $C_1$。

再按背景数归纳。在 $I$ 中去掉 $l\notin\{i,j\}$ 得 $J$，用四标签三角，
$$
       |\sqrt{L^I_{rs}}-\sqrt{L^J_{rs}}|
                \le\sqrt{L^J_{r a_l}L^J_{b_l' s}/L^J_{b_l'a_l}} .
$$
右边代入归纳假设，$U_l^{1/2}$ 与分母消去，留下
$(U_i U_j)^{1/4}\sqrt{2\omega_i\omega_j}\,W^J_{il}W^J_{lj}$。不经过 $l$ 和恰经过一次 $l$ 的步列给 $W^I_{ij}\ge W^J_{ij}+2W^J_{il}W^J_{lj}$。对于第一行，从空背景依次加入 $I$ 中的全部偶极，在 $\sqrt{U_i}$ 单位下累计误差至多 $\sqrt2\sum_l W^I_{il}W^I_{li}$，也得到所需下界。该归纳同时保证各分母为正。

## 换出双荷

按[逐次去掉二荷](../tensor/coarse.md#逐次去掉二荷)的两表交换。对当前表 $P'$ 令 $D(P')$ 为各中心剩余双荷的 $B_i$ 与全部普通腿的 $\sqrt{U_i}$ 的乘积，辅助位置的普通腿也用所在组的 $\sqrt{U_i}$。没有双荷时对真空作[根式交换 (1)](../tensor/coarse.md#平面标签的根式交换)，每去掉一对普通腿，除以相应的 $\sqrt{D}$ 后，异组的系数至多 $V_{ij}$，本组另一位置至多一。每组至多两个位置。因此 $\sqrt{C(P')/D(P')}\le C_2^{\#\text{普通腿}}$。

有双荷时取正双荷 $x_i$，必要时全表换号。背景在 $i$ 用 $x_i-v_i$，其余取全部负双荷中心 $j$ 的 $v_j-x_j$。先保留两表共有的同名标签，在 $x_i$ 交换多出的一根正腿，除以背景的根号质量。下表列出第一表的 $D$ 比及第二表的根号系数上界，最后一列省去共同的 $W^I_{ij}$。

| 交换的负端或移出的辅助端 | $D(\text{新})/D(\text{旧})$ | 系数上界除以 $W^I_{ij}$ |
| --- | --- | --- |
| 背景外的普通负端 | $\sqrt{U_i}/(B_i\sqrt{U_j})$ | $\sqrt{B_i}(U_j/U_i)^{1/4}$ |
| 负双荷中心 $x_j$ | $\sqrt{U_i U_j}/(B_i B_j)$ | $\sqrt{B_i B_j}/(U_i U_j)^{1/4}$ |
| 背景的 $v_j$，原表在此无辅助腿 | $\sqrt{U_i U_j}/B_i$ | $\sqrt{2 B_i}/(U_i U_j)^{1/4}$ |

确实前两行用 $\sqrt{L^I_{x_i s}}$，最后一行用 $\sqrt{L^{I-j}_{x_i x_j}/L^{I-j}_{v_j x_j}}$。由 (2)，表中中列开方与右列相乘均不超过 $\sqrt2$。每个目标组的全部选择之和至多 $4W^I_{ij}$。交换后双荷数减少，任何辅助点仍至多一根与中心原符号相反的腿，普通腿数至多 $2k$。由行和界归纳即得 $\sqrt{C(P')/D(P')}\le C_2^{2k}$。最后用 $U_i,B_i$ 与 $g_{r_i},b_{r_i}$ 的固定倍数比较，得到 (1)。
