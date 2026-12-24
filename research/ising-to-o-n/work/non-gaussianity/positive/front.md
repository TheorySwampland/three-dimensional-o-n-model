# 留在镜面一侧的旧前缀与另一侧的真点一访

**研究推导，待复核。** 取三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态工作，先取热力学极限。沿用[远半空间](../slow/half.md)的前缀约定。这里把体积磁窗的恢复推广到一个真点与一个体积窗，尤其允许真点处有两枚同号标签。没有使用削弱半径时的耦合单调性。

## 区域和单位

取 $z=s^1+\mathrm i s^2$，$g_r=\langle z_0\bar z_{r e_1}\rangle$，$b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle$。内尺度 $r$ 是充分大的二进半径，要求可积二荷纪录
$$
                b_l\le C(r/l)^\rho b_r\quad(1\le l\le r),
                          \qquad 1<\rho<3/2 .
$$
特别 $g_l\lesssim(r/l)^\rho g_r$，$X_r=\sum_{Q_r}\langle z_0\bar z_x\rangle\asymp r^3g_r$，由[普通增长 (1)](../twoplane/regular.md#结论)的证明中 $b_r/g_r\lesssim B(l)/g_l$ 用任一 $\rho'>3/2$、$B(l)\lesssim(r/l)^\rho b_r$ 得出。记 $Q_r=[-r,r]^3\cap\mathbb Z^3$，
$$
        I_i=\delta_i/\sqrt{g_r},\qquad c=b_r/g_r,\qquad m_r=r^3 b_r .
$$
$c$ 有常数上界，未要求有固定正下界。给 $i\in Q_r$ 和任意非负格点窗 $f$，
$$
                 \operatorname{supp} f\subset Q_r,\qquad
                            \|f\|_\infty\le C_0/(r^3\sqrt{g_r}).
$$
允许把内盒放宽固定倍数。考虑下列三个读数
$$
   \Re(z_{I_i}\bar z_f),\qquad
   \frac1c\Re(z_{I_i}^2\bar z_f^2),\qquad
   \Re(z_{I_i}\bar z_{I_j})\quad(j\in Q_r,\ |j-i|_\infty\ge\eta r)
                                                                    \tag{1}
$$
其中 $\eta>0$ 固定。

记 $\mathcal H_L$ 为 $x_1\ge L$ 上全部真实自旋给出的信息，$L\ge 8r$。设
$$
                         c^{-1}\le (L/r)^{1/200}.                  \tag{2}
$$
则对 (1) 中任一 $D$ 及任意固定 $\epsilon>0,M>0$，
$$
 \boxed{\qquad
    \mathbb E\left[
         \left(|\mathbb E[D\mid\mathcal H_L]-\mathbb E D|-\epsilon\right)_+^2
              \right]\lesssim_{\epsilon,M} (r/L)^M .
       \qquad}                                                       \tag{3}
$$
常数允许依赖固定的几何和纪录常数。可用任一带号坐标轴。第三个读数与第一个读数不需 (2)。

## 三向平移与单块高矩

在 $x_1=2r$ 的反射面上，三个读数的反射范数均有常数上界。第二个用[磁窗允许经过二次标记 (1)](../offdiagonal/window.md#结论)，真点与镜像有正比例间隙，$c g_r=b_r$。其余两个用[普通标签逐对抽取](../reconnect/exchange.md#结论)，所需普通二点在上述单位下有界。

按[一轴消矩](../slow/half.md#只沿一轴消矩)选 $h$ 阶插值，记
$$
        \ell=\lfloor\sqrt{r L}\rfloor,\qquad
        k=\lfloor(L/r)^{1/100}\rfloor .
$$
只须考虑 $L/r$ 充分大。从 $[\ell,2\ell]$ 选 $hk$ 个互距至少 $c_h\ell/k$ 的整数 $m_a$，给实权 $w_a$，使
$$
           \sum_a w_a m_a^l=\mathbf1_{\{l=0\}}\quad(0\le l<h),
                                \qquad |w_a|\le C_h/k .
$$
在 $Q_{\lfloor r/4\rfloor}$ 内再取一组实权 $\nu_u$，保持总质量一，消去总次数 $1,\ldots,h-1$ 的平移矩，且 $|\nu_u|\le C_h r^{-3}$。例如在每根轴上选 $h$ 个两两分离的固定比例小段，每段各选一个格点作插值，再对所有选择均匀平均，最后取三轴的乘积。$r$ 小于仅依赖 $h$ 的固定数时也可直接取 $\delta_0$。

以 $\tau_y$ 表平移 $y$，定义
$$
         D_a=\sum_u\nu_u\,\tau_{-m_a e_1+u}D,\qquad U=\sum_a w_a D_a .
$$
与一轴消矩相同，$D-U$ 的预测范数满足
$$
        \left\|\mathbb E[D-U\mid\mathcal H_L]\right\|_2
                                \lesssim_h (\ell/L)^h .             \tag{4}
$$
这里从 $2r$ 镜面上的反射范数开始。对法向能量 $E$ 和两维横动量 $p$，联合乘子为
$$
     e^{-(L-2r)E}
     \left[1-\sum_{a,u}w_a\nu_u
             e^{-(m_a-u_1)E+\mathrm i p\cdot u_\parallel}\right].
$$
由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，$|p|\lesssim E$。指数实部非正，沿线段展开到 $h-1$ 次后各正次数全消，括号至多 $C_h(\ell E)^h$。这给出 (4)。

对任意固定 $p\ge2$，有
$$
                              \|D_a\|_p\lesssim_{h,p}1.             \tag{5}
$$
第二个读数先在偶次矩中取权的绝对值。每一项是平面标签的非负矩，所有平移后的 $f$ 可用同一非负体积窗放大。再把同块内的真点平移权用 $C_h r^{-3}$ 罩住。对每一份读数选原方向或共轭后，把各自的真点和体积窗分别合成幂，用 Hölder。真点部分用[二荷自身的高矩 (1)](../../large-charge/tensorhardy.md#结论)，因
$$
       \sum_{|x|_\infty\le C r}\langle z_0^2\bar z_x^2\rangle
                          \lesssim r^3 b_r^2,\qquad
       \left\|\frac1{r^3 b_r}\sum_{x\in Q_{2r}}z_x^2\right\|_p
                          \lesssim_p1 .
$$
第一项由向内纪录及 $2\rho<3$。体积磁窗用普通高斯矩上界。第一个读数相同，只用普通磁窗。

第三个读数在同块内有两枚同时平移的真点。沿用[点对共同平移](../summable/pair.md#三项通用估计)的配对证明。展开偶次矩后，每份平移变量有两根腿，自配的因子至多 $C_\eta g_r$。不同份相接的普通二点构成若干圈，每条边在两枚独立的均匀平移变量下，二阶范数至多 $C g_r$，由 $g_l\lesssim(r/l)^\rho g_r$ 及 $2\rho<3$。对圈作 Hilbert–Schmidt 估计，每条边都支付 $C g_r$，这给出 (5)。

## 块间的经验矩

在每个 $D_a$ 的同一项里，正负两窗间的 $V$ 有定常上界。两枚窗可为 $I_i,f$ 或 $I_i,I_j$，也可互换。不同块间的任意两窗都满足
$$
 V(P,Q)\lesssim\frac{g_{\lfloor c'_h\ell/k\rfloor}}{g_r}
             \lesssim_h r k/\ell \le (hk)^{-40}
$$
于充分大的 $L/r$，末两步用[轴值逐点比较 (6)](../../continuity/prediction.md#逐点的尺度比较)及 $k$ 的选择。给每块实权 $k w_a$，由[每块只取一次的高矩 (2)](sparse.md#每一块只取一次的高矩)和 (5)，
$$
      \|U-\mathbb E D\|_{2m}\lesssim_{m,h}
                    (kc)^{-1}+k^{-1/2}\lesssim_{m,h} k^{-1/2}.
$$
若 $c>1$，应用时把 $1/c$ 并入实权。对两个一次读数取 $c=1$。这里给 $hk$ 块而用 $k$ 归一的常数只依赖 $h$。在所需误差阈值外取 $m$ 足够大，条件 Jensen 再加 (4)，取 $h$ 足够大即得 (3)。在固定几何下以热力学上极限使用时，条件期望改用两张周期镜面。预测二阶范数由镜像平方表示，所有固定阶矩均可在充分大的周期图上使用，与[远半空间的说明](../slow/half.md#稀疏性)相同。

## 真实路径与稀少选择

取固定条数、端点为格点概率的共同扣量普通桥，未归一正测度记为 $\Pi$。桥的所有已用位置均在 $x_1>L$ 时记作 $E$，在周期图上还要求不到达周期对面。$q$ 为已扣时间后的剩余平方半径表，$\langle\cdot\rangle_q$ 表余图的真实自旋期望。由 (3)，
$$
 \boxed{\quad
   \int_E\big(|\langle D\rangle_q-\langle D\rangle|
                                  -\epsilon\big)_+\,d\Pi
                        \lesssim_{\epsilon,M}(r/L)^M .
      \quad}                                                        \tag{6}
$$
确实，给定分界整层后，未动侧条件律不变。已用一侧的路径配分比当作整层上的密度，它的二阶范数平方是原图上全部旧桥与相应镜像桥的共同质量，可用常数上控。这里用[留侧路径的反射平方](../slow/half.md#改动一侧的完整路径)，不必再留出读数以外的磁轴。对预测误差取条件 Jensen，再用 Cauchy 即得 (6)。

具体说，令 $R$ 为外部参数，允许总质量至少 $R^{-C_1}$ 的任意 $[0,1]$ 筛选。在其归一概率下，预定至多 $R^{C_1}$ 组上述几何、窗与位置，$L/r\ge R^{\epsilon_0}$，其中 $C_1,\epsilon_0>0$ 固定。每条桥可只取某个到达步以前的真实前缀，允许停点在至多 $R^{C_1}$ 枚候选点中。给定全部记录以后再选择这些前缀、探针或方向，只对所选前缀留在指定开侧的情形作断言。则对每个固定 $\epsilon>0$，存在所选记录使某一份读数误差大于 $\epsilon$ 的概率为 $O_M(R^{-M})$，$M$ 任意固定。

事实上[最后一条边拆开](../slow/energy.md#可任意选择已到达的前缀)，指定到达点前的步列就是一条终于其邻点的完整桥再乘一枚有界步权。放开筛选、去掉剩余后段，只损失筛选质量倒数及端点、探针选择的多项式因子。每份保留的完整桥可用 (6) 于阈值 $\epsilon/2$，选足够高的幂即可。允许总质量为多项式以上的非负混合筛选，只要未筛选的外部混合权之和至多为 $R$ 的固定幂。

若各原桥的两端在某个 $Q_{R^{C_2}}$ 中，$C_2$ 固定，则**不必限制前缀的到达点**，可在指定镜面上任取横向位置。确实先固定所需的误差幂 $M$。将待检验的一条桥先读，其余桥的总质量至多为一。由[六面反射的出盒界](../twoplane/cut.md#总代价)，原桥走出 $Q_{R^B}$ 的未归一质量至多 $C R^{-B}$，其中 $B>C_2+1$。这是对各面及周期对面同时使用反射，两个端点各用自身镜像的普通二点再取 Cauchy。取 $B$ 充分大使放大外部混合权及筛选分母后仍为 $O(R^{-M})$。保留部分至多有 $C R^{3B}$ 个候选点，再增大 (6) 的幂即可。这里仍使用了 $L/r\ge R^{\epsilon_0}$。

## 对任一活动端的同一张余图

现在令 $r\to\infty$，再假定 W，且所用内尺度的普通分离核趋于牛顿核。取任意一枚支在 $Q_r$ 的非负窗 $f$，有上面的高度界，且在一枚边长至少 $\delta r$ 的格盒上有 $f_x\ge\delta/(r^3\sqrt{g_r})$，$\delta>0$ 固定。写
$$
       V_q(p,f)=\langle z_p\bar z_f\rangle_q,\qquad
       \theta_i^q(p,f)=\tfrac12\langle z_i^2\bar z_p\bar z_f\rangle_q .
$$
在上节的幂次间隙和筛选下，除去概率 $O_M(R^{-M})$ 的例外，在所取同一份 $q$ 上同时有
$$
 \begin{aligned}
       V_q(i,f)&\asymp\sqrt{g_r},&
       \theta_i^q(f,f)&\asymp b_r       &&(i\in Q_r),\\
       V_q(i,j)&\asymp g_r              &&& (i,j\in Q_r,\ |i-j|_\infty\ge\eta r).
 \end{aligned}                                                       \tag{7}
$$
这里将 $r$ 的上界取为 $R$ 的固定幂，$\eta,\delta$ 为固定常数。可以同时选用固定有限组形状或多项式个满足同样条件的窗。原图上的上界由行和与[分离二荷的窗上界](../offdiagonal/window.md#结论)。下界用普通分离牛顿核及[两磁一张量的分离极限](../tensor/apply.md#结论)，在 $f$ 有正底的小盒中再选两个互相及与 $i$ 保持固定比例间隙的更小盒，只在这里求和即可。$z_i^2$ 的标定系数严格正，见[二荷余核](../plateau/selector.md#推导的两侧)。用 (6) 传到所选余图，取足够小的固定误差即得。

在 (7) 的每一份 $q$ 上，对于**任意非负活动端** $p$，包括看过 $q$ 后才选出的点，均有
$$
    \boxed{\qquad
       \int T_{Q_r}\,d\mu^q_{p,f}
                =\sum_{i\in Q_r}\theta_i^q(p,f)
                       \gtrsim m_r V_q(p,f).
           \qquad}                                                  \tag{8}
$$
这里 $T_{Q_r}$ 是实际停留时间，$\mu^q_{p,f}$ 是余图的普通桥。等式由[一次时间切口](../tensor/cut.md#原格点恒等式)得到。二荷锥的三角式给
$$
      2\theta_i^q(p,f)V_q(i,f)
                        \ge V_q(i,p)\theta_i^q(f,f).
$$
确实用[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)，令 $d=p-f V_q(i,p)/V_q(i,f)$，则 $\theta_i^q(d,d)\le0$。展开并舍去非负的 $\theta_i^q(p,p)$ 即得，$V_q(i,p)=0$ 时直接用正性。用 (7) 后，右侧每个 $V_q(i,p)$ 至少贡献常数倍 $b_r/\sqrt{g_r}$，再由 $f$ 的高度界即得 (8)。这一步没有用活动行 $V_q(i,p)$ 的密度上界。

若 $m_r=r^{2+o(1)}$，由普通红外上界 $g_r\lesssim r^{-1}$，有 $g_r/b_r\le r^{o(1)}$，故幂次间隙下 (2) 自动成立。此处仍要求所述纪录、牛顿核及留在一侧的条件。所得下界是在选出前缀以后再开的普通桥上，未要求后段还通过原先任取的筛选。
