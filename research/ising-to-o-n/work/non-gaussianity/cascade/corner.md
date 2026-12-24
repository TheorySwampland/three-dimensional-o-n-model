# 两个坐标递归分块，只需检验角域外的二阶预测

**研究推导，待复核。** 在[两个磁开关](switch.md)的实验中，按平面分档后，尚须排除切向很远的测量点上的异常响应。这里把读报告的次序改成在两个坐标上同时递归分块。保留一个完整的自由坐标也能给每档省一个正幂。得到的充分条件只用无报告时的先验。待证的是给出**两个半空间的并集**时，一枚未来振幅能否用小尺度平均代替。只给出一个半空间时已有更强的消矩估计。

## 结论

取三维最近邻铁磁单位球面模型，$N=3,4$，在[周期磁化率端点](../../continuity/endpoint.md)取全格态，先送偶周期热力学极限。也可在[原文的 XY 选择](switch.md#两个相反方向的开关)使用下述归约。取二进 $R$、$b=b_R,\ n=R^3,\ Y=nb^2$，取
$$
       b_l\le C b(R/l)^\rho\quad(1\le l\le R),\qquad
       \rho=1+\eta,\quad 0<\eta\le 10^{-3}.
$$
记 $\nu$ 为原文的开关先验，两开关为 $P,Q$，振幅为 $q_i$，磁亏损为 $D$。用同一正密度点集 $I$，在第一坐标上领先磁窗支撑至少 $c_*R$。特别有
$$
   \operatorname{Cov}_\nu(P,Q)\lesssim D,\qquad
   \operatorname{Cov}_\nu(T,q_j)\asymp b\quad (T=P,Q,\ j\in I),\qquad
   0\le \operatorname{Cov}_\nu(q_j,q_k)
      \lesssim b^2\left(\frac R{1+|j-k|_\infty}\right)^{2\rho}
                                                                    \tag{1}
$$
最后一项用于 $I$ 的固定小比例加厚盒，见[开关初值](switch.md#两个相反方向的开关)及[薄层行和](exchange.md#合并)。涉及有界倍数的盒时常数可以变化。

令 $z$ 遍历 $1/R$ 到一的二进数，取
$$
 \kappa=1/200,\qquad \theta=1/10,\qquad
 h_z=\lfloor c_0 R z^{1+\kappa}\rfloor,\qquad
 l_z=\lfloor c_1 R z^{1+\theta}\rfloor ,
$$
$c_0>0$ 固定充分小，$0<c_1<c_0/100$。置
$$
 \mathcal H_{j,h}=\sigma\left(P,Q,\
       q_i:\ i_1\le j_1-h\ \text{或}\ i_2\le j_2-h\right).
$$
对于 $l_z\ge 1$，设存在固定实系数的线性量 $A_j=\sum_i a_{ji}q_i$，允许依赖 $R,z$，满足
$$
   |a_{ji}|\le C l_z^{-3}\mathbf1_{\{|i-j|_\infty\le C_1 l_z\}},
                   \qquad C_1 c_1<c_0/10.
$$
在 $l_z=0$ 时用 $A_j=q_j$。考虑条件
$$
 \boxed{\quad
        \frac1n\sum_{j\in I}
        \left\|\mathbb E_\nu[q_j-A_j\mid\mathcal H_{j,h_z}]\right\|_2^2
                           \le C b^2 z^{-9/10}.
          \quad}                                                     \tag{2}
$$
若一列二荷纪录上有 (2)，则 $\liminf D>0$。更一般地，(2) 的右侧可换成 $b^2 e_{R,z}$，只须
$$
              \sup_R\sum_z z^{\,1-3\eta} e_{R,z}<\infty .            \tag{3}
$$
只在 $l_z\ge1$ 时要求 (2)，无须控制距离趋于零的外部预测。给定更少资料也足够，具体只用下文在目标小方块之前已经处理过的整柱以及两个开关。

## 激活次序和时钟

在前两个坐标用包含测量盒投影的一个二进方块，边长取 $2^J R$，$J$ 固定。每次四等分，先读第一坐标低半中的两个子方块，再读高半中的两个，第一坐标同一半时第二坐标低半在前。每个子方块必须全部读完后才进下一个。达到单点时，读该点上第三坐标整柱中的 $I$，同时启用一单位时间。空柱也可保留。这样每一块的测量占连续时段。对 $R$ 以上的有限档以下一律按 $z=1$ 估计。

对每个 $j$，先删去它离任一所处方块的两条低侧边太近的情况。具体对边长 $zR$ 的方块，要求两个坐标都不在开头 $h_z$ 个位置。在每档被删的格点数至多 $C n c_0 z^\kappa$，总比例可以预先压到小于 $|I|/(2n)$。保留的集合记作 $I_*$。**仍按原顺序测量全部 $I$。**

对于 $j\in I_*$ 和任一较早的不同柱 $k$，在它们的最小共同方块内，令 $J_0,B$ 分别是包含 $j,k$ 的两个不同子方块，边长 $zR$。到读完 $B$ 为止，所有已读柱都在 $\mathcal H_{j,h_z}$ 指定的区域。事实上任意更早的柱与 $J_0$ 首次分开时，至少一坐标在相应低半，而 $J_0$ 在高半。这个坐标不超过 $J_0$ 的对应最小坐标减一。相同柱的费用在 $z=1/R$ 另计一次，此时取 $A_j=q_j$。在固定 $z$，每个目标只用有界多个这样的 $B$，每个 $B$ 对应的目标集合 $\mathcal J$ 至多有 $C n z^2$ 个点。

记 $s$ 为报告时间，$k$ 为当前柱上的活跃点，$C_{ki}$ 是当前振幅协方差，$c_{Tk}=\operatorname{Cov}_s(T,q_k)$。在[适应性高斯实验](../symmetric/adaptive.md#振幅和旋转)中取速率
$$
 \begin{aligned}
     \gamma&=1-3\eta,\qquad
     \lambda_k=\tau/(Y d_k),\\
     d_k&=1+\frac{c_{Pk}+c_{Qk}}b+
          \frac1Y\sum_{B\ni k} z_B^{-\gamma}
                             \sum_{i\in B\cap I} C_{ki}.
 \end{aligned}                                                       \tag{4}
$$
$B\ni k$ 指全部嵌套方块对应的整柱并，$z_B$ 是其边长与 $R$ 之比截到一。其余点速率为零。对边长 $zR$ 的整柱并，用 (1) 有
$$
 \sum_{i\in B\cap I}\operatorname{Cov}_\nu(q_k,q_i)
                            \lesssim Y z^{3-2\rho}.
$$
在 $zR$ 内为三维求和，在更远的壳 $uR$ 至多有 $C n z^2 u$ 枚点，$2\rho>1$ 即能从 $u=z$ 向上求和。协方差均为非负超鞅，故 $\mathbb E d_k\lesssim_\eta1$，因为 $3-2\rho-\gamma=\eta$。每块 $B$ 上有[一段时钟](../discovery/tilt/clock.md#伴随估计)，常数
$$
                           u=\tau z^\gamma.
$$
取该块为允许坐标集，权为一，启用函数是各自整柱时段的指示，(4) 即给出所需不等式。还有 $\lambda_k c_{Tk}\le\tau b/Y$。

## 一条整柱并上的积分

沿用[三阶响应](response.md#一段内的平方积分)的 $K_{T A k}=\operatorname{cum}_s(T,A,q_k)$。在 $B$ 的时段用 $\int_B\sum_k$ 表对活跃点求和及时间积分。令
$$
       m=b z^{-(1+\theta)\rho},\qquad
       M=n b z^{5/2-\rho},\qquad N_0=n z^2 .
$$
以 $\overline A_j$ 记逐项取绝对系数的量，有
$$
 \begin{gathered}
   \|A_j\|_p+\|\overline A_j\|_p\lesssim_p m,\qquad
   \left\|\sum_{k\in B\cap I}q_k\right\|_p\lesssim_p M,\\
   \sum_{j,l\in\mathcal J}
        \operatorname{Cov}_\nu(\overline A_j,\overline A_l)
                                         \lesssim M^2.
                                                                    \tag{5}
 \end{gathered}
$$
第一式用小立方体内的[二荷高矩](../../large-charge/tensorhardy.md#结论)和先验换律。$l_z=0$ 时由 $bR^\rho\gtrsim1$ 得 $m\gtrsim1$。第二式可先按第三坐标切成立方体，不能直接对它们用三角。改用[薄层矩](../discovery/tilt/thin.md#薄层和变测度)的同一证明，将该柱并包含在三维边长 $O(R)$ 的盒，用核 $b^2(R/(1+|x|_\infty))^{2\rho}$ 在柱并上的最大行和 $O(Y z^{3-2\rho})$，再乘点数 $C N_0$ 开根。具体地，在[分离多点](../twoplane/envelope.md#分离多点)中对每枚中心保留最近距离权，按[最近邻图求和](../../large-charge/tensorhardy.md#求和与预测)用上述平方行和即可。末式是同一行和，所有绝对系数在固定 $i$ 上求和有固定上界，且支撑只多扩大方块固定倍数。$p$ 可取任意固定有限阶。

对每一对 $j,l$，允许在 $B$ 内以模至多一的可预测数 $x_k$ 逐时累加 $W_s=\int^s_B\sum_k x_k q_k\,dt$。则[平方积分 (2)](response.md#一段内的平方积分)对至多三枚读数成立，允许其中一枚为 $W_s$，右侧用 $\sqrt u$ 乘其它各读数的高矩范数及 $M$。末值的后验中心化也由 $C_p M$ 控制。为说明逐时累加的版本，将 $B$ 依实际次序逐级四等分。相对边长 $r$ 的子块在结束时，后验中心化读数由[有号凸比较 (3)](../discovery/tilt/clock.md#一份有符号的顺序和)及 (5) 控制在 $C_p M r^{5/2-\rho}$。它在后读的兄弟块上可用固定读数的平方积分界。每级至多 $C r^{-2}$ 个兄弟对，先加平方再开根，剩余 $r^{3/2-\rho}$ 可和。在单柱内继续二等分时间，长度为 $r'$ 的子段多出 $r'$，同样可和。后验累积量的时间极大值用同一分解和 Doob 即可。这里的全部 $p$ 阶估计只需选有限多个固定阶。

## 四阶交换给出的幂

以下只用[原来的四阶交换](exchange.md#交换量)，不需再作第二次累加。写 $\mathcal T$ 为该页的交换量，固定 $T=P$ 或 $Q$。每一对上有
$$
 \begin{aligned}
   \mathbb E\int_B\sum_k|\mathcal T(T,q_k;A_j,A_l)|\,ds
      \ \lesssim_\eta\
        M\left[z^{-\eta}\operatorname{Cov}_\nu
                 (\overline A_j,\overline A_l)
                          +b^2 z^4+u m^2\right] .                    \tag{6}
 \end{aligned}
$$
确实，在 $\mathcal T(T,W_s;A_j,A_l)$ 中用当前被积量取符号累加。此时系数微分给出左侧，冻结读数后的漂移由[四次混合微分](exchange.md#每一对浅点上先对活跃点取绝对和)的二分展开，各项在积分及期望后至多 $C u M m^2$，用上一节的平方积分、时间极大值和 $T$ 有界。末值由两副本的[无序对交换](exchange.md#交换量)控制为
$$
       2\mathbb E\left[ Z_{\overline A_j,\overline A_l}
                                    |W+W'-2\widehat W|\right] .
$$
其中 $Z$ 非负，均值不超过初始协方差，二阶范数至多 $C m^2$。将第二因子截到 $M z^{-\eta}$，由 (5) 及中心化后的任意固定高阶估计，尾部用 Cauchy 至多付 $C_\eta M b^2 z^4$。这给出 (6)。把 $j,l$ 全加上，由
$$
                  u N_0^2 m^2/M^2
                           =\tau z^{\gamma-1-2\theta\rho}\le z^{-\omega},\qquad \omega=3\eta+2\theta\rho
$$
得上界 $C_\eta M^3 z^{-\omega}$。逐个活跃点以[交换后的 Cauchy (4)](exchange.md#交换量)求和，再沿时间与历史用 Cauchy，有
$$
  \mathbb E\int_B\sum_{j\in\mathcal J,k}|K_{T A_j k}|\,ds
               \lesssim_\eta (N_0 b M^3 z^{-\omega})^{1/2},
                                                                    \tag{7}
$$
因 $\mathbb E\int_B\sum_k c_{Tk}\,ds\lesssim N_0 b$。

在[截断一枚未来点 (9)](response.md#截断一枚未来点)中用 $T,A_j$、截断高度 $m z^{-\eta}$。该证明在取出 (5) 的矩界后只用任意可积的固定读数的平方积分和无序对正性，适用于本页。故
$$
   |K_{T A_j k}|\le C m z^{-\eta} c_{Tk}+|e_{jk}|,\qquad
   \mathbb E\int_B\sum_k\lambda_k |e_{jk}|^2\,ds
                                      \lesssim_\eta \tau b^2 z^4 .
$$
取尾部时只须把高阶固定得足够大以补偿 $m/b$。由 $a^2\le 2a d+e^2$ 当 $0\le a\le d+|e|$，(4)、(7) 给每档
$$
 \begin{aligned}
   \frac1Y\sum_B\mathbb E\int_B\sum_{j\in\mathcal J,k}
                         \lambda_k |K_{T A_j k}|^2 ds
      &\lesssim_\eta
         \tau z^4+
         \frac{\tau m b}{Y^2}z^{-2-\eta}
                         (N_0 b M^3 z^{-\omega})^{1/2}\\
      &=O_\eta(\tau z^{1/25}).
 \end{aligned}                                                      \tag{8}
$$
这里方块及其后读的兄弟之配对数至多 $C z^{-2}$。第二项的幂为 $11/4-(5/2+\theta)\rho-\eta-\omega/2>1/25$。这就是用两坐标次序得到的余量。

## 只需二阶的替换

给定 $B$ 及 $j\in\mathcal J$，令 $E=\mathbb E_\nu[q_j-A_j\mid\mathcal H_{j,h_z}]$。由于开关和用到的全部振幅都在这个域内，所有报告的似然也只读该域，在 $B$ 上有
$$
           K_{T q_j k}-K_{T A_j k}=K_{T E k}
               =c_{TE,k}-\widehat T c_{E,k}-\widehat E c_{T,k}.
$$
前两项的带速率平方积分均值至多 $C u\|E\|_2^2$，直接由[时钟对偶](../discovery/tilt/clock.md#伴随估计)及 $|T|\le1$。后一项也如此。令 $A(t)$ 为 $B$ 上 $c_{T,k}$ 的带速率平方积分过程，从 $B$ 起点到 $t$，则
$\mathbb E[A(\mathrm{end})-A(t)\mid\mathcal F_t]\le u$
在任一停时也成立，由时钟的条件版本。取 $|\widehat E|^2$ 首次超过 $r$ 的停时，积分 $r>0$，得到
$$
    \mathbb E\int_B|\widehat E|^2\,dA
                     \le u\,\mathbb E\sup_{s\in B}|\widehat E_s|^2
                     \le 4u\|E\|_2^2 .
$$
相同柱时 $E=0$。按 (3) 求和，(8) 仍给原点全部时段的平方积分上界
$$
       \sum_{j\in I_*}\mathbb E\int_0^{e_j}
             \sum_k\lambda_k |K_{T q_j k}|^2\,ds
                                    \lesssim_\eta \tau Y ,           \tag{9}
$$
$e_j$ 为 $j$ 所在柱结束的时刻。整个替换没有对 $\mathcal H_{j,h_z}$ 的预测用高阶矩或额外的空间一致性。

## 收回两枚开关

$c_{Tj}$ 的漂移绝对积分均值至多 $C\tau b$，用 (4) 和初始协方差全盒行和。其鞅二次变差就是 (9) 的被积量。因此按目标平均，由 Doob 和 Markov，直到自己的柱测完以前，任一开关协方差曾低于其初值一半的目标期望比例至多 $C_\eta\tau$。另一方面
$$
    \mathbb E\int\sum_k\lambda_k c_{Pk}c_{Qk}\,ds
                        \le \operatorname{Cov}_\nu(P,Q)\lesssim D
$$
由两开关后验协方差的非负性。先固定充分小的 $\tau>0$，再固定充分大的 $L$，则在 $I_*$ 的全部活跃时段上，$d_k>L$ 或至少一份开关响应低于初值一半的平均比例小于 $1/2$。在余下部分，积分下界为 $c n(\tau/(L Y)) b^2$。故 $D$ 有一致正下界，证毕。
