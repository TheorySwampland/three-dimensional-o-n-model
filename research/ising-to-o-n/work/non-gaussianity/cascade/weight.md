# 一次均值很小的协方差与第二个可预测读数

**研究推导，待复核。** 继续[一份后验](response.md#设置)。本页改进[整段对偶上界](../discovery/tilt/adjoint.md)中含两次时钟的误差，并给出在同一份历史上累加第二个线性量的办法。它们将用于[四阶量的漂移](drift.md)。

## 只按初值支付

以下 $0<v\le1$ 是一份外部尺度参数，$0<\eta<1/1000$ 固定。取一个时钟上界 $0<u\le1$ 的时间段 $[a,b_*]$，即满足[伴随估计 (1)](../discovery/tilt/clock.md#伴随估计)。取振幅的两个线性读数 $P,Q$，系数在段首已知，可为有号。记 $\overline P,\overline Q$ 是系数改为绝对值的两份读数，$\widehat{\phantom P}$ 表后验均值。令
$$
       C_s=\operatorname{Cov}_s(P,Q),\qquad
       C^+_s=\operatorname{Cov}_s(\overline P,\overline Q),\qquad
       c_0=\mathbb E C^+_a .
$$
则 $|C_s|\le C^+_s$，$C^+$ 是非负超鞅。若按段首后验各自减去均值后，$P,\overline P$ 在任意固定阶下的无条件范数均至多 $C_p m_P$，并对 $Q,\overline Q$ 有相应的 $m_Q$，置 $M=m_P m_Q$，则
$$
 \boxed{\quad
     \mathbb E\int_a^{b_*}\sum_k\lambda_k K_{PQk}^2\,ds
          \lesssim_\eta u M v^{-4\eta}
                                (c_0+ M v^{10}) .
       \quad}                                                       \tag{1}
$$
这里 $K_{PQk}=\operatorname{cum}_s(P,Q,q_k)$。尤其当 $c_0\ll uM$ 时无需另加 $u^2M^2$。$v^{10}$ 可换成预先固定的任意高次幂。证明中的数值只为给出一组可用选择。

### 两组起始历史

两份读数各按其尺度归一，先设 $m_P=m_Q=1$，$c_0$ 也按此规范。记
$$
       A_s=\int_a^s\sum_k\lambda_k K_{PQk}^2\,dr.
$$
[整段对偶 (1)](../discovery/tilt/adjoint.md#条件上界)在本设置下给
$$
    \mathbb E[A_{b_*}-A_s\mid\mathcal F_s]
                \lesssim u(K C_s^+ + T_s)+u^2 F_s^2G_s^2 .          \tag{2}
$$
具体地，段末两副本取无序对时，以 $Z^+$ 表 $\Delta\overline P\,\Delta\overline Q/2$ 的非负条件均值。$T_s=\mathbb E[(Z^+)^2\mathbf1_{Z^+>K}\mid\mathcal F_s]$。在给出的坐标外还有未启用的振幅时，可同时把它们的无序对也给出。这样 $\Delta P\Delta Q/2$ 的投影绝对值至多 $Z^+$，且 $\mathbb E[Z^+\mid\mathcal F_s]\le C_s^+$。这就是所引证明中需要的改变。$F_s,G_s$ 取段首已中心化的两读数在 $s$ 时的后验四阶范数；可以在段首历史给定以后使用该证明，故系数允许依赖该历史。对 $C^+$ 自身同样有 (2)。

取 $K=v^{-\eta}$，则 $T_s$ 的时间上确界在任意固定阶下是 $O(v^{100})$，$F_s,G_s$ 的时间上确界有界，均由固定高阶矩、Markov 和 Doob 得到。在 $B=\{C_a^+>u\}$ 上，取 $s=a$ 的 (2)。第一项至多 $C u(v^{-\eta} c_0+v^{100})$。在第二项将 $F_a^2 G_a^2$ 截到 $v^{-\eta}$，余下部分同样是任意固定高次小量，再用 $u\Pr(B)\le c_0$，即得 $B$ 上的 (1)。

在 $B^c$ 上，令 $H_p=\|\mathbf1_{B^c}\sup C_s^+\|_p$。因 $B$ 段首已知，[从条件上界到高矩](../discovery/tilt/adjoint.md#整段高矩)同样适用于乘上 $\mathbf1_{B^c}$ 的协方差超鞅。其向上增量由鞅部分控制，于是对每个固定 $p>2$，
$$
        H_p\lesssim_p u+\sqrt{u v^{-\eta} H_p}
                               +\sqrt u\, v^{50},
         \qquad H_p\lesssim_p u v^{-\eta}+\sqrt u\,v^{50}.
$$
若 $u<v^{60}$，这直接给 $H_2^2\lesssim u v^{10}$。若 $u\ge v^{60}$，按 $u v^{-2\eta}$ 截断 $C_{b_*}^+$，尾部平方先在 $B^c$ 上用充分高固定阶的 $H_p$ 控制。结合 $\mathbb E C_{b_*}^+\le c_0$ 得
$$
       \mathbb E[\mathbf1_{B^c} C_{b_*}^2]
                   \lesssim u(v^{-2\eta}c_0+v^{10}) .
$$

对 $C_s^2$ 用 Itô，只余漂移积分的绝对值。记 $V(P)=(\int\sum_k\lambda_k c_{Pk}^2)^{1/2}$，$V(Q)$ 同理。该项至多
$$
                       2\mathbb E[\sup C_s^+\, V(P)V(Q)] .
$$
有 $\mathbb E\sup C_s^+\lesssim_\eta v^{-\eta}(c_0+v^{20})$。确实在 $[v^{30},v^{-30}]$ 用超鞅弱一次界 $c_0/x$ 积分，两头用有界高矩和概率至多一。又 $V(P)V(Q)/u$ 有固定高矩，由[高阶时钟](../discovery/tilt/leg.md#一段时钟的高阶估计)。将此比值截到 $v^{-\eta}$，尾部用 Hölder 和更高的固定阶，得到所需上界。回到原来规范即得 (1)。

## 一段中的浅点与有符号累加

以下采用[四阶交换](exchange.md)的 $t,v$，切向半径 $zR$ 只要求 $v\le z\lesssim1$。$D$ 限在一段对齐的 $vR$ 个面上。若原区间越过边界，先分成有界多个这样的段。记 $H_D$ 为这段内、所用切向方块中全部可观测信号的和，$W_s$ 为[有符号累加 (3)](response.md#一段内的平方积分)，并写
$$
        M=n b v^{1-\eta}z,\qquad u=C_0\tau v^\gamma,\qquad
        m=bv^{-\rho-2\eta},\quad m_i=bt^{-\rho}v^{-2\eta}.
$$
这里 $M$ 重新表示段内有符号和的尺度。$C_0$ 为固定时钟常数，取 $\tau$ 充分小。令 $U$ 为一枚浅点平均 $A_l$。则
$$
     \boxed{\quad
       \mathbb E\int_D\sum_k\lambda_k |K_{W_s U k}|^2\,ds
                 \lesssim_\eta u M^2 m^2 v^{-4\eta}\, v/z .
           \quad}                                                   \tag{3}
$$

证明给出子段所用时钟。长 $h$ 的子段，$r=h/(vR)\le1$，有时钟 $u_h\lesssim u r^\gamma$。当 $h\ge1$，用有界个长度 $O(h)$ 的对齐块；当 $h<1$，在至多两张面上用 $\chi=1/h$，则上界为 $C\tau R^{-\gamma}h$。以下可把整段补成 $vR$ 个单位时段，未用的部分令符号为零，应用于每组左右兄弟段时也可以直接对齐。若要将某个读数的极大值跨越有界个子段，用三角不等式即可。

在每一对左右兄弟段 $L,B$ 上，长均为 $h$，记 $W_L$ 为已经确定的左段累加。右段用 (1)，相应的两尺度为 $C M r^{1-\eta}$ 和 $m$，这是[有符号累加](response.md#一段内的平方积分)的中心化界。$\overline W_L$ 只需把积分以后的系数取绝对值，仍由同一个无序对比较控制。且在同一级上
$$
 \begin{aligned}
   \sum_L\mathbb E\operatorname{Cov}_{\rm end(L)}
                             (\overline W_L,\overline U)
         &\le \operatorname{Cov}_0(H_D,\overline U)
            \lesssim Y v^{1-2\eta}\lesssim Mm\,v/z .
 \end{aligned}
$$
首步先按每点在 $L$ 的启用时长放大绝对系数，再用各原图协方差的超鞅性质；同级的启用时长逐点之和至多为一。第二步用[薄层行和](exchange.md#合并)。对同一级右段平方积分求和，(1) 的两项分别含 $r^{\gamma+1-\eta}$ 和 $r^{\gamma+1-2\eta}$，后者已付出 $r^{-1}$ 个右段。开根逐级求和，再用 $v^{10}\lesssim v/z$ 即得 (3)。

## 用当前协方差作第二个系数

给定一枚深点或浅点平均 $A$，也允许其绝对权平均。按其位置分别取 $m_A=m_i$ 或 $m$。在任意子段 $B\subset D$ 上定义
$$
          V_s^A=\int_{B\cap[0,s]}
                  \sum_{k\in J_y\cap B'}\lambda_k c_{Ak} q_k\,dy .
                                                                   \tag{4}
$$
$B'$ 表所用切向方块或其中任一预定子集。下文也允许只在所用区域内给系数乘任意可预测、模至多一的因子。用 $\overline V^A$ 表将系数逐时换成绝对值所得的读数。若 $B$ 长 $h$，$r=h/(vR)$，以 $V_B^A$ 表末值，则对某固定 $\xi=\xi(\eta)>0$，
$$
 \boxed{\begin{aligned}
    \|V_B^A-\widehat{V_B^A}_{\rm end(B)}\|_2
         &\lesssim u r^\gamma m_A ,\\
    \|V_B^A-\widehat{V_B^A}_{\rm end(B)}\|_{2+\xi}
         &\lesssim_\eta u r^\gamma m_A v^{-\eta}.
 \end{aligned}}                                                     \tag{5}
$$
对 $\overline V^A$ 亦然。首式用[伴随估计](../discovery/tilt/clock.md#伴随估计)，以可预测系数 $\sqrt{\lambda_k}c_{Ak}$ 测试 $q_k-\widehat q_k$ 的积分。将 $V_B^A$ 减去积分中按**各时刻**代入 $\widehat q_k$ 的那一项，二阶范数至多
$$
       C\sqrt{u r^\gamma}
               \left(\mathbb E\int_B\sum_k\lambda_k c_{Ak}^2\right)^{1/2}
                  \lesssim u r^\gamma m_A .
$$
再改减去段末条件均值，只会减小二范数。对任一固定高阶，按[速率 (1)](response.md#设置)和两份平滑核的最大权，$|\lambda_k c_{Ak}|\lesssim \tau/(n v^{3+3\eta})$。因此用有符号和的中心化界，任一固定阶范数至多
$$
       C_p \frac{\tau}{n v^{3+3\eta}} M r^{1-\eta}
                       \lesssim_p u r^\gamma m_A v^{-4}.
$$
这里用 $m_A\ge b$ 和 $r^{1-\eta}\le r^\gamma$。与二阶插值就得 (5)。后面还要用到在 $A$ 是深点时的固定高阶改进
$$
    \|V_B^A-\widehat{V_B^A}_{\rm end(B)}\|_p
              \lesssim_p t^{-3} v^{-4\eta}m_A\,r^{1-\eta}.
                                                                   \tag{6}
$$
只须在上一行把速率上界改成 $C\tau/(n t^3 v^{3\eta})$ 即可。

## 第二个读数进入漂移时

在 $B$ 内考虑[四阶交换量的漂移](exchange.md#每一对浅点上先对活跃点取绝对和)，四个槽中有三枚在 $B$ 起点确定、段首中心化以后任意固定阶范数分别至多 $C_p L_1,C_p L_2,C_p L_3$，另一枚为 (4) 的 $V_s^A$。则除去系数本身的微分，四阶量漂移的绝对积分均值至多
$$
                  C_\eta\, u^2 r^{2\gamma} v^{-\eta}
                                   m_A L_1 L_2 L_3 .               \tag{7}
$$
这是[平方积分估计](response.md#一段内的平方积分)的小改动。先将第四槽换成一枚同样在段首确定、中心化后仅有 $2+\xi$ 阶界 $L$ 的读数。任何含该读数的累积量，其时间极大值或平方积分根只在 $2+\xi'$ 阶取范数，$0<\xi'<\xi$。将它按含 $q_k$ 的一块展开，若该读数在协方差中，直接在介于两阶之间的阶数用[高阶时钟](../discovery/tilt/leg.md#一段时钟的高阶估计)，若在后验均值中则相同阶数用 Doob。其它因子用充分高的固定阶。故此槽仍可按 $L$ 的一次幂支付。每个漂移乘积只含这一枚低阶读数，取 Hölder 时其它因子总可用充分高的固定阶。

对逐时形成的 (4) 再在 $B$ 中分左右兄弟段，每个左段按 (5) 的第二行取 $L$。若所用左段占 $B$ 的比例是 $s'$，则这一界还有 $(s')^\gamma$ 的因子，足以在同一级支付平方积分开根的 $(s')^{-1/2}$，对时间极大值也够。相加后用
$L=C_\eta u r^\gamma m_A v^{-\eta}$，漂移另外支付一次 $u r^\gamma$，得 (7)。这里 (4) 的系数虽也含有未知后验量，其对时间的积分仍是可预测累加，(5) 已包括这一费用。
