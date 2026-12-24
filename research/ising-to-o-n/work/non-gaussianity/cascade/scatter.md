# 每次测量只挑少数未来方块时的总费用

**研究推导，待复核。** [活跃面选集](entropy.md)固定未来目标 $j$，在测量点 $k$ 中挑选。本页改为固定当下测量点 $k$，在未读目标 $j$ 中挑选。不要求法向档 $v$ 是 $R$ 的某个固定负幂以下。各个 $k$ 可以作完全不同的选择，选出的方块允许离 $k$ 很远。

## 结论

取[开关时钟 (2)](switch.md#一份时钟)的 $p=8$ 和 $N=3,4$ 的偶周期磁化率端点 $\beta_*$，也可用该页的 XY 选择。固定 $0<\theta\le1/2$，$0<\delta<2/3$，取 $0<\eta<10^{-6}\theta\delta$，沿 $1+\eta$ 的二荷纪录。用 $z=v^\theta$，在切向平面按边长 $\lceil zR\rceil$ 划方格。在每一时刻、每个活跃点 $k$，选出至多
$$
                           L\le C z^{-2/3+\delta}
$$
枚方格，记其并为 $B_k(s)$。对于 $T=P,Q$ 两枚开关，有
$$
   \boxed{\quad
     \frac1Y\mathbb E_\nu
           \int\sum_k\lambda_k
             \sum_{\substack{j:\ s\in D(j,v)\\j'\in B_k(s)}}
                         |K_{Tq_j k}|^2\,ds
                    \lesssim_\eta \tau v^{\theta\delta/2} .
           \quad}                                                  \tag{1}
$$
这里 $D(j,v)$ 是[测量点到目标的法向档](response.md#两枚未来点)。只须证明在当前后验上选出使各时刻、每个 $k$ 的内和最大的 $L$ 枚，故可用可预测选择。也就上控先看完整报告才回选的费用。允许把方格换成任意边长至多 $C zR$ 的轴平行方块，只须覆盖以有界数枚方格。

证明把每个时间段内同一方格的全部未来点对放在一起处理。逐对用[改进的四阶漂移](drift.md)时，需要将漂移中的一项先对点对求和。对末值则采用[有号表的最大值](maximum.md)，同时控制各点对用不同符号累加的读数。

## 一段内的目标

用一个对齐 $vR$ 面时段 $D$，令 $\mathcal J$ 为 $D(j,v)$ 与 $D$ 相交的全部目标 $j$，它们在厚 $O(vR)$ 的一层内。记 $\mathcal J_a$ 为切向方格 $a$ 中的这些点。以下用
$$
       M=n b v^{1-\eta},\qquad m=b v^{-\rho-2\eta},
             \qquad u=C_0\tau v^\gamma,\qquad
                    \rho=1+\eta,\quad\gamma=1-3\eta .
$$
$u$ 为此段的时钟上界，$\tau$ 充分小。共有 $O(z^{-2})$ 格，每格至多 $C n v z^2$ 枚目标。不同 $D$ 分别起算。

用[一次平滑 (5)–(9)](response.md#两枚未来点)的开关版本，不过每格内再将目标分成边长 $\max(1,\lfloor R v^A\rfloor)$ 的小立方体，每小立方体中的 $j$ 共用一枚代表位置 $j_*$ 的平滑 $A_{j_*}$，下文简写为 $A_j$。这里 $A$ 为足够大的固定整数。小立方体若只有一枚格点，就照用原平滑。对每个 $j$ 仍有
$$
 \begin{aligned}
   \mathbb E\int_{D\cap D(j,v)}\sum_k\lambda_k
             |K_{T q_j k}-K_{T A_j k}|^2\,ds
                     &\lesssim\tau b^2 v^{10},\\
    |K_{T A_j k}|&\lesssim m v^{-\eta} c_{Tk}+|e_{jk}|,\qquad
    \mathbb E\int_D\sum_k\lambda_k |e_{jk}|^2 ds
                     \lesssim\tau b^2 v^{10}.
 \end{aligned}                                                      \tag{2}
$$
第一式中多出的误差可在真实自旋过去上先把 $q_j$ 移到 $q_{j_*}$。在需移动时，$D\cap D(j,v)$ 的末面与两点仍隔至少 $vR/2$。由[反射差分](../discovery/tilt/leg.md#普通点的高阶预测和差分)在二荷上的同一证明，给定该面的过去后，两点预测之差的二阶范数至多 $C b v^{-\rho}v^{A-1}$。只须对单位步用联合谱锥，再沿路径求和。任意高固定阶可先用二荷单点预测的 $C_p b v^{-\rho}$，插值得预定有限阶上 $O(bv^{30})$，取 $A$ 足够大即可。代表点平滑误差仍按[单点投影 (8)](response.md#两个不同半径的平滑误差)使用，余下步骤见[开关替换](switch.md#深点换成一个开关)。第二式只用固定读数的高矩和[截断](response.md#截断一枚未来点)，不要求在整个 $D$ 上都留有空带。

记 $H_a=\sum_{j\in\mathcal J_a}\overline A_j$，上横线表示平滑核改用绝对权。则
$$
        \|H_a\|_{p,\nu}\lesssim_p M z,\qquad
        \sum_a\mathbb E\int_D\sum_k\lambda_k c_{H_a k}^2\,ds
                                               \lesssim u M^2 .
                                                                     \tag{3}
$$
重复代表位置后每个原始点的绝对权之和仍有界。因为平滑半径是 $c v^{1+\eta} R$ 量级，大于需移动的距离，故某一位置所收各项来自至多 $C n v^{3+3\eta}$ 枚点，每项至多 $C/(n v^{3+3\eta})$。半径不足常数时无需移动，照用原平移核。$H_a$ 的支撑在略扩的方块内，故[薄层和](../discovery/tilt/thin.md#薄层和变测度)给第一式。第二式用[顺序时钟](../discovery/tilt/clock.md#伴随估计)后对 $a$ 求和。

## 单对的漂移保留下降积分

固定 $j,l\in\mathcal J_a$，令 $Q_1=A_j,\ Q_2=A_l$，以 $\mathcal T$ 记[交换量 (2)](exchange.md#交换量)，并设
$$
  C_*=\operatorname{Cov}_0(\overline Q_1,\overline Q_2),\qquad
  D_{jl}=\mathbb E\int_D\sum_k\lambda_k
                          c_{\overline Q_1 k}c_{\overline Q_2 k}\,ds .
$$
给定任意可预测 $0\le x_k\le1$，取 $W_s$ 为在 $D$ 上逐时按
$x_k\operatorname{sgn}\mathcal T(T,q_k;Q_1,Q_2)$ 累加的振幅和，末值为 $W$。则
$$
 \begin{aligned}
  &\mathbb E\int_D\sum_k x_k|\mathcal T(T,q_k;Q_1,Q_2)|\,ds\\
  &\quad\le\mathbb E|\mathcal T_{\mathrm{end}(D)}(T,W;Q_1,Q_2)|\\
  &\qquad\quad + C_\eta M v^{-40\eta}
                   \left(u C_*+D_{jl}+ b\sqrt{C_*}+b^2\right).
 \end{aligned}                                                      \tag{4}
$$
说明从[漂移九项 (3)](drift.md#一对浅点上的漂移)得到 (4) 需要保留的量。用于已累加读数的切向宽度始终取一，开关尺度为一。

* $2C_{Q_1Q_2}c_T c_W$ 保留平方积分中的 $u$，得 $C_\eta u M v^{-2\eta}(C_*+b^2)$。$2C_{TW}c_{Q_1}c_{Q_2}$ 用同一页的截断，但[协方差下降 (4)](drift.md#不含四阶量的五项)在最后一步只用到 $D_{jl}$，得 $C_\eta M v^{-2\eta}(D_{jl}+b^2)$。
* $K_{TW}K_{Q_1Q_2}$ 在取 Young 以前为 $C_\eta u M m v^{-2\eta}(\sqrt{C_*}+m v^5)$，用 $um\lesssim b v^{-6\eta}$ 即可。另两项均已是 $O_\eta(M b^2 v^{-13\eta})$。
* 带 $c_{Q_1}$ 或 $c_{Q_2}$ 的两项按[第二个累加量 (5)–(7)](drift.md#附有一枚固定读数协方差的三项)计算，末值保留 (7) 右边的积分，同级求和后至多 $D_{jl}$，其余用 $u^2m^2\lesssim b^2 v^{-12\eta}$。带 $c_T$ 的一项，右兄弟段占比为 $r$ 时，第二个读数及其绝对权版本在任意固定阶上的中心化界为 $C_p(\tau b/Y)M r^{1-\eta}\lesssim C_p u r^{1-\eta}$，因 $\lambda_k c_{Tk}\le\tau b/Y$。故用 $Z_{\overline Q_1,\overline Q_2}$ 支付的末值项可保留 $u$。这三项中再次微分的漂移均按原有 $u^2$ 界。
* 带 $c_W$ 的一项按[整面绝对和 (8)](drift.md#带有已经累加的系数)至多 $C_\eta u M v^{-40\eta}(C_*+b^2)$。

这就给出 (4)。特别在对方格内全部点对求和后，$D_{jl}$ 这一项按 (3) 有一个 $u$，不必先对单对付出 $C_*$。

## 所有有号表同时处理

在 (4) 中取
$$
      x_k=\omega_k^{7/8}\mathbf1_{\{a\text{ 被 }k\text{ 选中}\}},
                  \qquad\omega_k=Y\lambda_k/\tau .
$$
同一格内 $W=W_{a,jl}$ 仅有代表点对数那么多种有号表，至多 $C v^{-6A}$ 种。取段末的两个独立后验副本。由交换后的[无序对上界 (3)](exchange.md#交换量)，$|T^+|\le2$，故同一格的末值绝对和在期望下至多
$$
          2\mathbb E\left[
               Z_{H_a,H_a} \max_{j,l\in\mathcal J_a}|W_{a,jl}^+|
                      \right].
$$
这里 $W^+=W+W^*-2\widehat W$，且各无序对密度相加恰为 $Z_{H_a,H_a}$。由条件 Jensen 及 (3)，$\|Z_{H_a,H_a}\|_2\lesssim M^2z^2$。对各格用 Cauchy 和[最大值 (2)](maximum.md#多组重叠选择)，末值部分合计至多
$$
                   C_\eta M^3 z\sqrt{L\log(2/v)} .
$$
若逐点对在 $W$ 上先取高矩，不能直接得到这里的 $\sqrt L$ 及 $z$。

写 $J_D$ 为 (4) 左侧先对每格内所有有序点对、再对各格求和。所用点对数至多 $C n^2 v^2 z^2$，且
$\sum C_*=\sum_a\operatorname{Var}_0 H_a\lesssim M^2$。故 $b\sum\sqrt{C_*}\lesssim M^2 z$。由 (3)、(4) 以及 $u\lesssim z$ 得
$$
                      J_D\lesssim_\eta M^3 v^{-41\eta}z\sqrt L .
                                                                    \tag{5}
$$

## 回到平方变差

对固定活跃 $k$，在所选各格内用[交换后的 Cauchy (4)](exchange.md#交换量)，再对至多 $L$ 格用 Cauchy。允许把每个格内的点放大到整个 $\mathcal J_a$。乘上 $\omega_k^{7/8}$ 后对 $D$ 积分，由 $\mathbb E\int_D\sum_k c_{Tk}\,ds\lesssim n b v\le M$ 和 (5) 得
$$
    \mathbb E\int_D\sum_k\omega_k^{7/8}
       \sum_{a\text{ 被 }k\text{ 选中}}\sum_{j\in\mathcal J_a}
                      |K_{T A_j k}|\,ds
        \lesssim (L M J_D)^{1/2}
        \lesssim_\eta M^2 v^{-21\eta} z^{1/2} L^{3/4}.
$$
回到所需目标的时段，按 (2) 及 $\lambda_k c_{Tk}\le (\tau b/Y)\omega_k^{7/8}$，在误差平方积分以外乘上 $C(\tau b/Y)m v^{-\eta}$。再对 $O(1/v)$ 段相加，除以 $Y$，每个目标的误差只涉及有界多段。所得上界为
$$
        C_\eta\tau\left(v^{10}
                  +v^{-30\eta}z^{1/2} L^{3/4}\right).
$$
因 $z^{1/2}L^{3/4}\lesssim z^{3\delta/4}$，即得 (1)。特别在[必要开关检验 (3)](switch.md#一份时钟)中可同时要求，每个活跃点删去费用最大的 $L$ 枚未来方格后，剩余测量对于几乎每个未来目标仍有规定的平方变差。
