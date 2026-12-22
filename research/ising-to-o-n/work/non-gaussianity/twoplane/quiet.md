# 自然时间剂量下逐点振幅报告的磁窗集中

**研究推导，待复核。** 三维临界零场球面模型 $N=3,4$，分成两块 $A,B$，每块维数为一或二。在 $\beta_*$ 的偶周期图上取极限。给定第一块的平方振幅 $a_i$ 后，以速率 $v_i a_i$ 逐点读[泊松报告](poisson.md)，$0\le t\le1$。报告时刻和位置全部保留。下文给出对**真空**后验的估计。其费用由实际平均时间控制，不用普通磁化率，亦不需要 W。

## 结论

$Z$ 可以是任一块的一个实分量，在另一块取 $Z'$，令 $z=Z+\mathrm iZ'$。用 $f\ge0$ 定标到 $\langle Z_f^2\rangle=1$，置
$$
       H_i=\langle z_i^2\bar z_f^2\rangle,\qquad
       D_f(v)=\sum_i v_i H_i .
$$
在边长趋于无穷的偶周期图列，只要
$$
     \|f\|_\infty+\|v\|_\infty\longrightarrow0,\qquad
                             D_f(v)=O(1),                            \tag{1}
$$
对任意固定 $m\ge1$ 和 $0\le g_1,\ldots,g_{2m}\le f$，有
$$
 \boxed{\qquad
   \left\|\sup_{0\le t\le1}
      \left|\mathbb E_t\prod_{\ell=1}^{2m}Z_{g_\ell}
                      -\left\langle\prod_{\ell=1}^{2m} Z_{g_\ell}
                                                    \right\rangle\right|
                                           \right\|_p=o(1)
                  \qquad(1\le p<\infty).
       \qquad}                                                       \tag{2}
$$
$\mathbb E_t$ 为基于报告的后验。各测试在读报告前固定，允许随图改变。对 $|g_\ell|\le C f$ 作正负拆分即可。还可在报告前给定任意增势的确定顺序，只要求最终各点的总剂量满足 (1)。因为最终后验只读累计计数和总剂量，极大估计只用这个最终后验。

具体取满足[二荷纪录](regular.md)的 $s\to\infty$，$v,f$ 支在 $Q_{Cs}$，$\|f\|_\infty\lesssim(s^3 X_s)^{-1/2}$，$\|v\|_\infty\lesssim1/m_s$，$m_s=s^3 b_s$。由[一访的盒上界 (2)](average.md#结论)，$H_i\lesssim b_s$ 于所用盒。确实把窗放大到完整盒，按[普通增长 (1)](regular.md#结论)和固定倍率比较换回归一化。$m_s\gtrsim s^{3-\rho}$ 由纪录定义。故 (1) 成立，允许先固定 $s$ 取充分大的周期盒。这包括 $m_s\ll s^{3/2}$ 和 $m_s\ll X_s$ 的情形，固定倍率段内的剂量常数可任意大。

## 一处振幅的两种极端边界

把测试所在块记作 $C$，其平方振幅为 $c_i$，即 $a_i$ 或 $1-a_i$。在任意有限图上，允许振幅律乘严格正的任意单点权之积，允许在 $C$ 块沿 $Z$ 加非负实场。给定振幅后，两块各自为 Ising 或圆周，实场可表示为与同一固定单位方向点的耦合。由 Griffiths 或角度 Ginibre，角度配分关于振幅满足 FKG 格条件，正如[零场论证](../../os/vector/cluster.md#振幅单调差与正链权)。实场边的强度为 $h_i\sqrt{c_i}$，也随 $c_i$ 递增。

固定内盒 $Q=i+Q_l$，内场和内振幅权保留。在振幅的逐点偏序上，盒内边缘满足下述比较。

* 上端取外邻的 $C$ 振幅一，方向全部锁在 $Z$ 正方向，另一块没有跨边。
* 下端取外邻的另一块振幅一，方向全部锁在该块任一共同正方向，$C$ 块没有跨边。

证明先给定全部外振幅，但不固定外方向。比较到上端时，增大所有 $C$ 跨边到外振幅一，在外点加沿 $Z$ 趋于无穷的同向场。新旧 $C$ 配分比关于内振幅递增。事实上对每一处内振幅微分，其对数导数是相邻角度边及场边的均值乘非负因子。各均值因角度 Ginibre 不减，跨边的显式系数也增大。另一块删去跨边，配分比关于其自身内振幅递减，故也关于 $c$ 递增。有限外场时先用振幅 FKG，再送外场趋于无穷，外部常数消去后得到上端。下端的比较交换两块，保持 $C$ 的内场，删去 $C$ 跨边。最后放开外振幅。该证明也允许原图已有上述某一类更远的锁定边界。

当内场与内权均为零扰动时，两个端点律下的 $\mathbb E c_i$ 之差 $\epsilon_l$ 满足
$$
                       \epsilon_l\longrightarrow0.                 \tag{3}
$$
事实上上端随盒扩大递减，下端递增，应用刚才的比较即可。每种上端自旋律的任一局部聚点为最近邻零场 Gibbs 态。把中心平移任意固定格距，放在略大和略小的同心盒之间夹逼，其 $c$ 单点均值极限仍相同。因此对聚点作空间平均，再取弱聚点，就得到有同一振幅均值的平移不变 Gibbs 态。由[平移不变态唯一性](../../continuity/sphere.md#定理)，均值只能为 $\dim C/N$。下端同理。这里没有对任意给定外方向使用振幅的偏序，也没有要求所有 Gibbs 态唯一。

## 一跳的代价

给定截至 $t$ 的计数 $K$，写后验为 $\nu$，其振幅边缘对 $c$ 满足 FKG。以下 $\nu$ 也作用在仅依赖振幅的函数上。令
$$
          F=\mathbb E\left[\prod_{\ell=1}^{2m}Z_{g_\ell}\mid c\right],
        \qquad P_h=\mathbb E[e^{h Z_f}\mid c]\quad(h\ge0),\qquad
          d_i=\operatorname{Cov}_\nu(F,c_i).
$$
$F,P_h$ 都非负递增。把 $P_1$ 按非负同轴矩展开，再用 $g_\ell\le f$，有
$$
                0\le d_i\le(2m)!\operatorname{Cov}_\nu(P_1,c_i).
$$
因为对应的差也是递增函数。另一方面，$\nu$ 乘 $P_1$ 归一化后仍是有同向实场的振幅律，故满足 FKG。$P_2/P_1$ 递增，由加大同向场及角度 Ginibre 比较配分比。于是
$$
 \operatorname{Cov}_\nu(P_2,c_i)
       \ \ge\ \frac{\nu P_2}{\nu P_1}\operatorname{Cov}_\nu(P_1,c_i)
       \ \ge\ (\nu P_1)\operatorname{Cov}_\nu(P_1,c_i).              \tag{4}
$$
末步为指数矩的 Cauchy 不等式。

若 $i+Q_l$ 内未出报告，则对 $\nu$ 和 $P_1\nu/\nu P_1$，局部振幅对数权和局部场的变化总量至多 $C_l(\|v\|_\infty+\|f\|_\infty)$。按两种极端及 (3) 比较，得到
$$
     \frac{\operatorname{Cov}_\nu(P_1,c_i)}{\nu P_1}
                \le\epsilon_l+C_l(\|v\|_\infty+\|f\|_\infty).
$$
即使有报告，左边也不超过一。故记 $E_i$ 为 $i+Q_l$ 内有报告的事件，(4) 给出
$$
   d_i^2\le C_m
          \big(\epsilon_l+C_l(\|v\|_\infty+\|f\|_\infty)+\mathbf1_{E_i}\big)
                             \operatorname{Cov}_\nu(P_2,c_i).        \tag{5}
$$

## 有报告处保留同一枚协方差

记 $R_i(K)=\operatorname{Cov}_{\nu}(P_2,c_i)\ge0$。由[泊松后验](poisson.md#每点一个计数)的移位公式，对任意 $j$，
$$
        \mathbb E[K_jR_i(K)]
             =t v_j\,\mathbb E[(\nu a_j) R_i(K+\delta_j)]
             \le t v_j\,\mathbb E R_i(K).                           \tag{6}
$$
关键是末步在每个 $K$ 上成立。把 $\nu$ 分解为乘 $a_j$ 和乘 $1-a_j$ 的两个归一化后验的混合，第一份正是 $K+\delta_j$。两份都保留 FKG，协方差非负。并且在两份间 $P_2,c_i$ 均值同向变化，由 $\nu$ 对单点 $a_j$ 或 $1-a_j$ 的正关联即可。全协方差公式给所称不等式。因此 (5) 取均值时，事件项可以按 $C_l\|v\|_\infty$ 收费，仍保留 $\mathbb E R_i(K)$，无须对全部站点作一次无权并集界。

还有
$$
        \mathbb E R_i(K)\le\operatorname{Cov}(e^{2Z_f},c_i)
                                      \lesssim H_i .                 \tag{7}
$$
首步可按报告鞅计算。$P_2$ 和 $c_i$ 的后验均值只在同一批计数跳跃，每次跳跃的两项增量符号相同，由后验 FKG 即知。因此最终两均值的协方差非负。另一证明是两个后验均值随 $K$ 同向，$K$ 本身正关联，因为给定 $a$ 后为独立泊松且各强度同向，原振幅律正关联。

末步仅用初始零场。由固定 $Z$ 的内部旋转和单位球面约束，
$$
     \operatorname{Cov}(e^{h Z_f},c_i)=
          \frac{N-\dim C}{N}\left\langle z_i^2 e^{h Z_f}\right\rangle .
$$
置 $M_j(h)=\langle z_i^j e^{h Z_f}\rangle$，$j=0,1,2$。由[逐次加腿的正实部比](../tensor/flag.md#按固定标签逐次加一条腿)，$r_j=M_j/M_{j-1}$ 在开右半平面有非负实部，且在正实轴非负。对 $0<l<h$ 用半平面 Schwarz 引理，$r_j(h)\le(h/l)r_j(l)$。相乘后送 $l\downarrow0$，
$$
                M_2(h)\le M_0(h)h^2 H_i/8 .
$$
零值可先正则化。$M_0(h)\le e^{h^2/2}$ 由[实源的一根外腿比较](../amplitude/tilt.md#一根外腿的高阶相对估计)给出。取 $h=2$ 即证 (7)。

## 积分

$\nu a_i$ 在 $\|v\|_\infty\le1$ 时一致有正下界。给定邻居自旋，单点原密度的倍率有界，$e^{-t v_i a_i}$ 也如此，$a_i^{K_i}$ 只会升高 $a_i$ 的均值。由[跳跃公式 (3)](poisson.md#两个磁窗和同一份保留量)，$F$ 的后验均值的期望平方变差为
$$
      \int_0^1\sum_i v_i\mathbb E\frac{d_i^2}{\nu a_i}\,dt
        \le C_m\big(\epsilon_l+C_l(\|f\|_\infty+\|v\|_\infty)\big)
                                                      D_f(v).       \tag{8}
$$
因此先固定 $l$ 取图列极限，再送 $l\to\infty$，极大不等式给 (2) 的二阶结论。任意固定高阶有界性由后验 Jensen、极大不等式及初始同轴矩的高斯上界得到。插值即得全部 $p$。

(8) 的收敛不含速率，不宜让 $D_f(v)$ 无界增长。对两枚很弱外腿偏置或不接报告的筛选权，(2) 本身也没有给出相对误差。
