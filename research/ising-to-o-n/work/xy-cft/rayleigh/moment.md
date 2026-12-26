# 减去二点配对后的一槽空间差分与逆二点

**原格定理，研究推导待复核。** 在[三次读数](first.md)的零场临界自由 XY，取 $S_i=s_i/\sqrt{X_R}$，仍用实分量盒和。不要求 W。$D=Q_{C_0R}$，指标含位置和两色。令 $\Sigma_D$ 为 $S|_D$ 的真实协方差。以下范数对全部位置、颜色按计数测度求平方和。使用[配对消去](../../os/cluster.md)、[真外部的空间格差](../channel/mesoscopic.md#完整真角外部的任意阶)和[原格有号源的真二阶估计](../smoothing/signed.md#真二阶估计)。

## 结论

记 $M_p=E S^{\otimes p}$。用同一零场二点 $\Sigma$ 减去高斯配对，记
$$
    B_p=D_u^p\left.E\exp\big(u\cdot S-u^{\mathsf T}\Sigma u/2\big)
                                                 \right|_{u=0},
     \qquad
    K_p=D_u^p\left.\log E e^{u\cdot S}\right|_{u=0}.
$$
先在全格计算每一有限组坐标，随后按图表取限制。$\Delta_h$ 表将第一槽的位置沿一根坐标轴平移整数 $h$ 后减原值。给 $1<\alpha<3/2$，有常数 $C$，对所有 $p\ge4$、$1\le h\le R$ 同时满足
$$
 \boxed{\begin{aligned}
       \|B_p\|_{D^p}
           +R\|\Delta_1 B_p\|_{D^p}
           +(R/h)^\alpha\|\Delta_h^2 B_p\|_{D^p}
                                    &\le C^p\sqrt{p!},\\
       \|(\Sigma_D^{-1/2}\otimes I^{\otimes(p-1)}) B_p|_{D^p}\|
                                    &\le C^p\sqrt{p!}.
 \end{aligned}}                                                     \tag{1}
$$
逆矩阵只作用在一槽。将 $B_p$ 换成连通累积量 $K_p$，两处右端换为 $C^p p!$。$B_2=0$，对未减去原二点的 $K_2$ 不作断言。奇数阶恒为零。

## 避开一条指定配对边

由[严格尺度比 (1)](../twoleg/design.md#单步的原格输入)，有一个 $q<3/2$，对固定倍扩大盒内任意两点，
$$
      |\Sigma_{ij}|\le A_{ij}
         :=C R^{-3}\left(\frac R{1+|i-j|_\infty}\right)^q,
                 \qquad \sup_i\sum_j A_{ij}^2\le C R^{-3}.         \tag{2}
$$
位置记号略去颜色。特别每一份 Wick 配对积的平方和范数至多 $C^p$，故
$\|M_p\|,\|B_p\|\le C^p\sqrt{p!}$。对 $B_p$，每份完整配对至多再选 $2^{p/2}$ 种内部扣去的边。

任意指定标签 $1,j$，有更细的逐项界
$$
     |B_p(i_1,\ldots,i_p)|
       \le 2^{p/2}\sum_{\mathcal P:\,(1,j)\notin\mathcal P}
                    \prod_{(a,b)\in\mathcal P} A_{i_ai_b}.          \tag{3}
$$
确实将指数的二次项展开为部分配对。若 $1,j$ 已有一个与其它标签配对，直接对余矩用 Wick。若两个都未配，则将把它们互配的另一项一起计算，留下
$\operatorname{Cov}(S_{i_1}S_{i_j},\prod_{\rm 余} S_i)$。按[两组标签的协方差 (1)](../../os/cluster.md#结论)，只剩 $1,j$ 不互配的完整配对。每个结果仍只用挑选哪些边来自二次项，故计数如上。

令 $E_r$ 表第一槽到其它某一槽的距离至多 $r$，$1\le r\le C R$。平方求和时固定这两槽的位置，由 (3) 它们的配偶互异且都未定。两条配对边各可用 (2) 的平方行和，其余配对各付常数。所定两位置至多 $C R^3 r^3$ 种，再对 $j$ 求和，得
$$
              \|\mathbf1_{E_r} B_p\|
                          \le C^p\sqrt{p!}\,(r/R)^{3/2}.            \tag{4}
$$
即使其它位置与第一槽同时碰撞，右侧仍然成立。这里不需要对偶然很近的两个其它标签收取同一最小距离代价。

## 第一槽外部统一用一张表

固定大整数 $k$，先取 $r\ge C_k h$。对第一槽位置 $i$，给定距它至少 $r$ 的全部真角，记为 $\mathcal A_i$。有
$$
    \|E[\Delta_h^k S_i\mid\mathcal A_i]\|_2
         \le C_k(a_r/\sqrt{X_R})(h/r)^k
         \le C_k R^{-3/2}(R/r)^{q/2}(h/r)^k .                       \tag{5}
$$
首项是[完整真角外部 (4)](../channel/mesoscopic.md#完整真角外部的任意阶)的一荷单站版本，将长差写成逐步格差。说明原格单位的用法。该证明在本处只需单站反射范数 $t_l(s_i^a)\le C a_l$，它直接是反射两点的平方根。将[单镜到壳的求和](../channel/spacing.md#只按二幂求和一次)用于单站有号读数，再用[位置平均与卷积](../channel/power.md#同时使用低阶大矩和高阶小矩)。该处以固定幂比较上下半径的步骤，只用 $a_l/a_r\le C(r/l)^{q/2}$ 与 $q/2<3$，也可直接保留 $a_l/a_1$ 作各尺度单位。此比值由 (2) 的同一尺度输入给出，故无须假设正规变化。后一个不等式用 $X_R=R^3 a_R^2$。

对其余 $p-1$ 个坐标取 $D$ 中距 $i$ 超过 $r$ 的部分，合成信号向量 $V$。任意真实二阶读数 $U$ 有
$$
       \|E[U V^{\otimes j}]\|^2
           \le\|U\|_2^2\|E V^{\otimes 2j}\|_{\rm HS}
           \le C^{2j} j!\,\|U\|_2^2 .
$$
第一式在有序张量空间先用二阶矩算子范数再用 Hilbert–Schmidt 范数上盖，第二式用 (2) 和 $\sqrt{(2j)!}\le 2^j j!$。把 $U$ 取为 (5) 的条件均值，再对 $i$ 求和，得
$$
      \|\mathbf1_{E_r^c}\Delta_h^k M_p\|
          \le C_k^p\sqrt{p!}\,(R/r)^{q/2}(h/r)^k .
$$
该式也用于 $M_2$。故左边可将 $M_p$ 换成 $B_p$。确实在每份部分配对中，第一槽或落在余矩中，或落在一条被扣的二点中。其所在因子用此式，其余二点用 (2)，未带差分的余矩用零阶上界。对扣去 $a$ 条二点的选择，阶乘因子满足
$$
    \frac{p!}{2^a a!(p-2a)!}\sqrt{(p-2a)!}
       =\sqrt{p!}\,\sqrt{\binom p{2a}}\,
                    \frac{\sqrt{(2a)!}}{2^a a!}
       \le 2^{p/2}\sqrt{p!}.
$$
因此所有项仍在同阶上盖内。

## 从高阶差降到一阶

近处用 (4)，平移第一槽至多 $kh$ 后，只须将 $r$ 扩到 $r+kh$。合并得
$$
   \|\Delta_h^k B_p\|\le C_k^p\sqrt{p!}
        \left((r/R)^{3/2} + (R/r)^{q/2}(h/r)^k\right).
$$
取 $\lambda<1$ 充分靠近一，使 $3\lambda/2>\alpha$，再取 $k$ 充分大使
$k(1-\lambda)-\lambda q/2>\alpha$。取 $r$ 为 $C_k R(h/R)^\lambda$ 向上取整。若 $r>R$ 则直接用零阶界并改常数。于是 $k$ 阶差的上盖是 $C_\alpha^p\sqrt{p!}(h/R)^\alpha$。

由 $\Delta_{2h}=2\Delta_h+\Delta_h^2$，对 $j=k-1,\ldots,1$ 逐级使用
$$
   \|\Delta_h^j B_p\|\le
       2^{-j}\|\Delta_{2h}^j B_p\|
           +C_j\sum_{l=j+1}^{2j}\|\Delta_h^l B_p\|.
$$
高于 $k$ 的项由 $k$ 阶差在固定倍扩大盒上控制。按 $h,2h,\ldots$ 到 $R$ 求和，$j\ge2$ 时保留 $\alpha$，$j=1$ 时保留一次幂，得 (1) 第一行。

对第一槽乘一枚 $Q_{C_0R}$ 上为一、支于两倍盒、格差至多 $C/R$ 的截断，记所得延拓为 $F$。由[真实频率比较 (4)](../smoothing/signed.md#真二阶估计)，全格协方差乘子的倒数至多 $C(1+R^2|p'|^2)$，这里 $p'$ 是格频率。各其余槽先固定，按对偶公式
$$
   \langle B,\Sigma_D^{-1} B\rangle
     =\sup_{\operatorname{supp}w\subset D}
           \big(2\Re\langle F,w\rangle-\langle w,\Sigma w\rangle\big)
       \le C\big(\|F\|^2+R^2\|\nabla_{\rm 格}F\|^2\big).
$$
$\Sigma_D$ 正定也由同一频率下界可知。对其余槽求和即得 (1) 第二行。

最后，对 $p\ge4$，$K_p$ 来自 $\log(1+\sum_{j\ge4}B_j[u^{\otimes j}]/j!)$。对每个有序分块，只有含第一槽的块承担差分或逆二点，其余块用零阶界。对固定有序块大小 $p_1,\ldots,p_l$，位置选择数 $p!/\prod_i p_i!$，乘 $\prod_i\sqrt{p_i!}$ 后至多 $p!$。块大小的合成数至多 $2^p$，故只需改常数并把 $\sqrt{p!}$ 换成 $p!$。

## 三次读数与大窗配对

对同一盒中任意系数的次数至多三的多项式 $P(S)$ 和任意实单位向量 $b$，
$$
      \boxed{\quad
       |E[(b\cdot S)P(S)]|
          \le C\left(\|E\nabla P(S)\|+
                 (E\|\nabla^2 P(S)\|_{\rm HS}^2)^{1/2}\right).
      \quad}                                                       \tag{6}
$$
常数与多项式的系数、位置数及 $R$ 无关。确实四点的配对展开给
$$
    E[(b\cdot S)P(S)]
             = b^{\mathsf T}\Sigma_D E\nabla P(S)
                          +\tfrac16 K_4[b,\nabla^3 P].
$$
第一项用 (2) 控制算子范数。第二项在三阶导数的一槽插入 $\Sigma_D^{1/2}$，在对应的 $K_4$ 一槽插入 $\Sigma_D^{-1/2}$，用 (1) 和 Cauchy。又 $\nabla^2 P(S)=\nabla^2 P(0)+\nabla^3 P[S]$，其平方均值正好控制所需的 $\Sigma_D^{1/2}$ 张量范数。

因此[一阶能量消失的三次读数](first.md)只要与一枚磁大窗的配对有正下界，二阶导数范数就不能同时消失。这里还未将 (6) 延至任意次数，也未对读取额外真角后按条件选取系数的多项式使用无条件的 $K_4$。
