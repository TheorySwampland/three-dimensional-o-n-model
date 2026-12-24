# 一座固定比例格盒的局部信息条件

**研究推导，待复核。** 由[逐级反射](fold.md)及三轴的立方体次序，得到一条三、四分量非高斯性的充分条件。它只需一座立方体及同心的固定比例外壳，不需对一个越来越扁的长方体作估计。这里证明充分性，尚未证明该条件。

## 结论

在三维最近邻铁磁单位球面 $N=3,4$ 的[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 取全格态 $\mu$。XY 也可用[开关试验](switch.md)中的自由磁化率端点选择。取轴向格盒 $D$，每边 $d$ 枚格点，$d$ 为二的幂。$S_D$ 表同心格盒 $D^+$ 最外一层的全部真自旋，$D^+$ 边长为 $b_0d$，$b_0$ 是固定的充分大奇数。置
$$
    z_i=s_i^1+\mathrm i s_i^2,\qquad
    Y_d^*=\sum_{|i|_\infty\le d}\mathbb E_\mu z_0^2\bar z_i^2 .
$$
第一块振幅 $q_i$ 取[两开关定义](switch.md#两个相反方向的开关)。固定 $\tau_*>0$，给出独立标准高斯报告
$$
              O_i=\sqrt{\tau_*/Y_d^*}\ q_i+Z_i,\qquad i\in D .
$$
记 $(O_D,S_D)$ 的联合分布为 $P_d$。假设存在某固定 $p>6$ 及每个 $d$ 上两个概率的乘积 $Q_d$，使
$$
       \boxed{\qquad
              P_d\ll Q_d,\qquad
              \sup_d\int \left(\log_+\frac{dP_d}{dQ_d}\right)^p
                                   \,dP_d<\infty .
                      \qquad}                                       \tag{1}
$$
则对某个 $\eta_0>0$，每个 $0<\eta\le\eta_0$ 的二荷纪录上均有 $\liminf D_{\rm mag}>0$，$D_{\rm mag}$ 为开关试验的磁四阶亏损。特别若 $R^3 b_R$ 的时间上增长指数为二，则 (1) 排除 W。若直接对内盒真自旋与 $S_D$ 的联合律有 (1)，由[参考律与真自旋版本](packing.md#参考律及真自旋版本)，它也是充分条件。这里只须一个固定 $b_0$。大小有界的 $d$ 在 (1) 中自动满足，用真实边缘作参考即可，由有限集合密度的上下界。

## 统一剂量和几何

取[逐级反射](fold.md#设置)中的参数，使该文 (1) 成立，另要求
$$
      3-(5/2+\theta)\rho-\eta>0,\qquad
                 \gamma=1-3\eta>2\theta\rho ,\qquad \rho=1+\eta.
                                                                    \tag{2}
$$
这可以做到，因为 $\theta<1/2$ 且 $\eta$ 可取充分小。取 $b=b_R,\ n=R^3,\ Y=n b^2$。量 $Y_d^*$ 为二荷核的盒和。取任意固定 $C_*$，对 $d\le C_*R$ 有
$$
                 Y_d^*\lesssim_{C_*}Y .
$$
确实在 $d\le R$ 时用轴值上界、二荷纪录和 $2\rho<3$ 求和，得 $C Y(d/R)^{3-2\rho}$，其余固定倍数用轴值单调性。于是取充分小的固定 $\tau_0>0$，目标剂量 $\tau_0/Y$ 皆可从 (1) 降剂量得到，故有[单盒试验](packing.md#单盒试验)的对数矩条件。

取[角域几何](corner.md#结论)内一个固定正比例、第一坐标领先磁窗的立方体作为测量盒 $I$。可以先平移使它的低侧角为原点。根立方体取同低侧角、包含 $I$ 的最小 $a$ 次幂边长立方体，$a=2^k$ 如[逐级反射](fold.md#设置)。这里用边长 $a^J$，故最多只放大固定倍数。开关试验的初值只需在 $I$ 及其小比例加厚范围，根立方体中多出的部分并不实际测量。上文 $C_*$ 取到能容纳该固定倍数。

每一级对所有格点要求三个坐标都离所属立方体低端至少 $2h_z$，$h_z$ 与 $l_z$ 按[逐级反射](fold.md#设置)。每级删去至多 $C_a c_0 z^\kappa n$ 个位置，按级求和可先用 $c_0$ 固定充分小使总比例任意小。再作[多级填充](packing.md#多个层级上的同一批位置)的删边，取 $\epsilon_0$ 充分小。只测量两种删边后仍保留的 $I_*$，有 $|I_*|\gtrsim n$。先令 $R$ 足够大，填充所要求的最低边长即对各所需层级成立。

## 立方体时钟

按 $a^3$ 个子立方体的字典序逐级递归到单点。每枚保留点只用一个单位时段。用[角域时钟 (4)](corner.md#激活次序和时钟)，将其 $B$ 换成各级祖先立方体，具体为
$$
     \lambda_k=\frac{\tau}{Y d_k},\qquad
     d_k=1+\frac{c_{Pk}+c_{Qk}}b
            +\frac1Y\sum_{B\ni k} z_B^{-\gamma}
                                     \sum_{i\in B\cap I_*} C_{ki}.
$$
$\tau\le \tau_0/2$，只在点 $k$ 的自身时段用该速率。符号 $C_{ki}$、$c_{Tk}$ 分别是当前后验的振幅协方差和开关 $T$ 对点 $k$ 的协方差。取边长 $zR$ 的一枚较早兄弟块 $B$，以及较晚兄弟块内的目标集合 $\mathcal J$。超过 $R$ 的固定倍数档均按 $z=1$ 估计。相应参数为
$$
 \begin{gathered}
     N_0=n z^3,\qquad M=n b z^{3-\rho},\qquad
     m_0=b z^{-(1+\theta)\rho},\qquad u=\tau z^\gamma .
 \end{gathered}
$$
$B$ 和 $\mathcal J$ 均至多有 $C N_0$ 个点。先验在 $B$ 内的最大行和至多 $C Y z^{3-2\rho}$，由[开关初值](corner.md#结论)的二点上界直接求和。故 $\mathbb E d_k\lesssim1$，因为 $3-2\rho>\gamma$，每块内有参数 $u$ 的[时钟对偶](../discovery/tilt/clock.md#伴随估计)。

对 $l_z\ge1$ 取平均 $A_j=A_{j,l_z}$ 如[逐级反射](fold.md#一份读数和末次的八点)，$l_z=0$ 取 $A_j=q_j$。用上横线表绝对系数。对任意固定 $p'<\infty$，有
$$
 \begin{aligned}
       \|A_j\|_{p',\nu}+\|\overline A_j\|_{p',\nu}
                &\lesssim_{p'}m_0,\qquad
       \left\|\sum_{k\in B\cap I_*}q_k\right\|_{p',\nu}
                       \lesssim_{p'} M,\\
       \sum_{j,l\in\mathcal J}
             \operatorname{Cov}_\nu(\overline A_j,\overline A_l)
                       &\lesssim M^2 .                              \tag{3}
 \end{aligned}
$$
首式按[空间支撑](band.md#空间支撑和原时钟)沿 $l_z$ 的倍数分壳，$l_z=0$ 时直接用 $bR^\rho\gtrsim1$。第二式用[二荷盒矩](../../large-charge/tensorhardy.md#结论)及开关先验密度高矩。最后一式用绝对权在每个位置合计有界，支撑只多出 $O(h_z)$，再用同一最大行和乘 $C N_0$。常数允许依赖已固定的 $c_1$。

## 立方体的四阶费用

与[整柱并上的积分](corner.md#一条整柱并上的积分)相比，子段计数和矩幂同时改变。对相对边长 $r=a^{-j}$ 的子块，逐时有号累加在结束后的中心化 $p'$ 阶范数至多 $C_{p'} M r^{3-\rho}$，用[有号和凸比较](../discovery/tilt/clock.md#一份有符号的顺序和)。每级最多 $C_a r^{-3}$ 对兄弟子块。先加平方再开根，剩 $r^{3/2-\rho}$ 可和。在单点时段内继续二分时间，子段长给一次幂，故仍可和。于是该文在 (5) 后的逐时有号累加、后验累积量时间最大值及平方积分的同一论证适用，尺度换为这里的 $M,m_0,u$。

具体对 $j,l\in\mathcal J$ 及 $T=P,Q$，用[四阶交换 (6)](corner.md#四阶交换给出的幂)，其冻结漂移只用上段的平方积分，末值尾部只用 (3)，得
$$
  \mathbb E\int_B\sum_k |\mathcal T(T,q_k;A_j,A_l)|\,ds
       \lesssim_\eta M\left(
           z^{-\eta}\operatorname{Cov}_\nu(\overline A_j,\overline A_l)
                              + b^2 z^4+u m_0^2\right).
$$
现在
$$
        N_0^2 b^2/M^2=z^{2\rho},\qquad
           u N_0^2m_0^2/M^2=\tau z^{\gamma-2\theta\rho}.
$$
故由 (2) 对 $j,l$ 的总上界至多 $C M^3 z^{-\eta}$。再用[交换 Cauchy](exchange.md#交换量)及 $\mathbb E\int_B\sum_k c_{Tk}\,ds\lesssim N_0 b$，得
$$
       \mathbb E\int_B\sum_{j\in\mathcal J,k}|K_{T A_j k}|\,ds
                 \lesssim (N_0 b M^3 z^{-\eta})^{1/2}.
$$
$K$ 是后验三阶累积量。按[截断一枚未来点](response.md#截断一枚未来点)，在 $m_0 z^{-\eta/2}$ 截断，尾部可取任意高的固定阶。由于 $\lambda_k c_{Tk}\le\tau b/Y$，同级有 $O_a(z^{-3})$ 对块，故该级以 $Y$ 为单位的带速率平方费用至多
$$
          C\tau z^4+
          C\frac{\tau m_0 b}{Y^2}z^{-3-\eta/2}
                             (N_0 b M^3 z^{-\eta})^{1/2}
          \lesssim \tau\left(z^4+
                        z^{3-(5/2+\theta)\rho-\eta}\right).
$$
由 (2) 可和，每个目标与其余较早点恰在分开的那一级计入一次。同点激活的对角项可直接用该文的单点末级估计，或者把单点本身作为 $B=\mathcal J$，使用上式的 $z=1/R$ 和 $A_j=q_j$。

## 收回开关

用[确定报告模拟](leakage.md#用确定报告控制可预测时钟)，较早兄弟块测完时的全部历史由[逐级反射 (2)](fold.md#设置)的确定剂量报告加独立种子生成。该文的开关及真实密度已经包含于该式。因而按同一末值鞅估计，替换 $A_j$ 回 $q_j$ 所需的总费用至多
$$
                        C Y(c_1/c_0)^\alpha\sum_z z^c .
$$
这里没有使用时钟的额外小因子，$C$ 在 $c_1$ 缩小时固定。先固定足够小的 $c_1$，再取 $\tau$ 足够小，使这项及四阶费用之和小于预定的任意小常数乘 $Y$。

开关协方差的漂移绝对积分期望仍逐点至多 $C\tau b$。由其平方变差费用、时钟分母一次均值及 $|I_*|\gtrsim n$，按[收回两枚开关](corner.md#收回两枚开关)仍有正比例的活跃时段保留两份至少 $c b$ 的响应和有界的 $d_k$。故 $\operatorname{Cov}_\nu(P,Q)\gtrsim\tau>0$，得到结论。
