# 开边运动的瞬时与累计交量下界

**研究推导，待复核。** 采用[两色运动](motion.md)的三维最近邻零场模型、周期磁化率端点 $\beta_*$、任意固定有限 $N\ge3$、W 和可积牛顿纪录。时间 $0\le t\le T$，$T>0$ 固定充分小，速度 $\Gamma_{R,t}$、极限 $\Gamma_t$ 及 $M_{a,b}=\int_a^b\Gamma_t\,dt$ 均同该页。取有内部的紧盒 $K$，与两枚磁窗 $f,g$ 的支撑都有正距。非负光滑近似单位 $\eta_l$ 的母窗在原点附近严格正，定标半径为 $l$。

## 分割形式

对 $[0,T]$ 的任意固定有限分割 $\mathcal J$，写 $M_J=M_{a,b}$ 于 $J=[a,b]$，网长为 $d$。对所有充分小的 $l>0$ 有
$$
 \boxed{\quad
        \sum_{J\in\mathcal J}
           \frac1{|J|}\mathbb E\int_K(\eta_l*M_J)^2
                     \ \gtrsim\ \frac{T^2}{T l+d\sqrt l}\ .
          \quad}                                                     \tag{1}
$$
常数不要求对不同的 $f,g,K$ 一致。特别有
$$
 \begin{aligned}
    \mathbb E\int_0^T\int_K(\eta_l*\Gamma_t)^2
                 &\gtrsim T/l,\\
    \mathbb E\int_K(\eta_l*M_{0,T})^2
                 &\gtrsim T^2/\sqrt l .
 \end{aligned}                                                       \tag{2}
$$
第一式用 $d\le T\sqrt l$ 和时间 Cauchy，第二式用单段。第一式对任一固定正长度的子时间段也成立，右边 $T$ 换成该段长度，故通过区间微分，在每个固定 $l$ 上给出几乎处处时刻的同阶下界。第二式与[累计速度的上界 (3)](motion.md#正量的交换)还没有直接冲突。

## 两份单调量

先在格点对状态定义
$$
 \begin{aligned}
       A_t(x)&=\sum_C u_C(f)u_C(\phi_{l,x}),\\
       B_t(x)&=\sum_D v_D(g)v_D(\phi_{l,x}),
 \end{aligned}
$$
用当时的块和绝对值。$u_C(f)$ 等均用 $R$ 级的普通磁单位。$\phi_{l,x}$ 是非负光滑近似单位，母窗支在固定盒上，取在足够大的中心盒内不小于一的光滑函数再归一即可。第一项随 $t$ 不减，因为绝对值增加，合并非负系数也增大乘积和。第二项同理不增。

记 $\mathbb E_\mu$ 为零场开边状态的平均。对固定 $l$，先热力学后格距，在 $x\in K,\ 0\le t\le T$ 上一致有
$$
  \begin{gathered}
       \limsup_R\mathbb E[A_t(x)^2 B_t(x)^2]\lesssim l^{-1},\\
       \limsup_R\mathbb E[A_t(x)^4+B_t(x)^4]\lesssim l^{-3/2}.
  \end{gathered}                                                     \tag{3}
$$
为证，用帽表示按块符号平均，令
$$
     H=X_R(f)Y_R(g),\quad P=X_R(\phi_{l,x})Y_R(\phi_{l,x}),
        \qquad U=X_R(f+g).
$$
则 $A B=\widehat{H P}$。时刻 $t$ 的状态密度至多 $e^{T\widehat{U^2}}$。用[奇数项的估计](motion.md#速度的空间矩)得
$$
   \mathbb E[A_t^2 B_t^2]\le
    \big\{\mathbb E_\mu[H P^3 e^{T U^2}]
                  \mathbb E_\mu[H^3 P e^{T U^2}]\big\}^{1/2}.
$$
确实 $\widehat{H P}^2\le\widehat{H P}\sqrt{\widehat{P^2}\widehat{H^2}}$，再按 Cauchy 分开并逐项合并非负系数的条件符号矩。代入磁高斯极限，第一项每轴最多一份内核 $O(l^{-1})$，第二项无内核，倾斜只添加有界秩一核。单轴的四次同法，以 $H=X_R(f), P=X_R(\phi_{l,x})$ 取 $H P^7$ 及 $H^7 P$，第一项至多三份内核。另一轴同理。每个固定 $l$ 的极限及指数截断由磁高矩和次高斯界保证。

## 真交点同时看两枚块

对所有充分小的固定 $l$，有
$$
     \liminf_R\mathbb E\int_K
             (\eta_l*\Gamma_{R,t})(x) A_t(x)B_t(x)\,dx\gtrsim l^{-1}
                                                                    \tag{4}
$$
在 $0\le t\le T$ 上一致。先取 $K$ 内部一座较小的盒 $K'$。在零时刻，$\Gamma_{R,0}(K')$ 的均值有固定正下界，二阶矩一致有界。下面只删去均值任意小的一部分。

* 先要求交点 $i/R$ 所在两枚全图块的 $u_{C_i}(f),v_{D_i}(g)$ 都大于某一固定 $\delta_0>0$。以 $X$ 为例，对于删去的部分，在[真交矩阵](sign.md#两轴的独立符号)中用 Cauchy，只需 $\mathbb E\sum_{u_C(f)\le\delta_0}u_C(f)^2$ 小。这里 $f$ 可能在 $K'$ 上消失。先用包络 $f_0$ 截去 $u_C(f_0)\le\tau$ 的部分，由[全图无尘](sign.md#任意小团簇的总贡献)得所需；其余项至多 $\delta_0^2\tau^{-2}\mathbb E\sum u_C(f_0)^2$。各项乘积的统一高矩允许 Cauchy 后插值。
* 再要求两块在 $i/R$ 附近半径 $C l$ 内的 $R$ 级磁质量都至少是 $\delta_1 l^{5/2}$。确实用 $O(l^{-3})$ 个半径 $l$ 小盒覆盖 $K'$，每盒用一份固定光滑母窗 $h$ 的平移放大。按[交点处两块的质量 (1)](joint.md#在一小盒内选交点)，每盒所删均值至多 $l^3 o_{\delta_1}(1)$，误差在先送格距、再送 $l$、最后送 $\delta_1$ 的次序中趋零。把该页的 $h_0$ 换成其支撑上的常数上界即可。因而能先固定足够小的 $\delta_1>0$ 使在全部充分小的 $l$ 上、格距上极限中，所删总量小于任意给定常数。

剩余的交量在零时刻以固定正概率超过固定正数，由统一二阶界即可。按[反密度界 (7)](rotation.md#密度及能量)，这个关于状态的事件在全部 $t$ 上仍有一致的正概率下界。对每枚保留的点及每个 $x$ 在该点的 $c l$ 邻域内，选定的 $\phi$ 母窗在所需范围有正下界，故
$$
               A_t(x),B_t(x)\ \gtrsim\
                       \delta_0\delta_1 l^{-3} l^{5/2}.
$$
取 $c$ 足够小，$\eta_l$ 在该邻域上积分有固定正下界，即得 (4)。

## 使用各段的两个端点

在 (4) 对时间积分。对于 $a\le t\le b$，有 $A_t B_t\le A_b B_a$。对全部时间段及空间和状态用带权 Cauchy，得到
$$
 \frac{T^2}{l^2}\lesssim
     \left(\sum_J |J|^{-1}
                   \mathbb E\int_K(\eta_l*M_{R,J})^2\right)
     \left(\sum_{J=[a,b]} |J|\,
                   \mathbb E\int_K A_b^2 B_a^2\right).
$$
这里先取充分大体积与格距尺度，$M_{R,J}=\int_J\Gamma_{R,t}\,dt$。第二因子逐样本用
$$
      \sum_J |J| A_b^2 B_a^2
           \le\sum_J |J| A_a^2 B_a^2
                  + d B_0^2\sum_J (A_b^2-A_a^2)
           \le\sum_J |J| A_a^2 B_a^2+d B_0^2 A_T^2 .
$$
故其上极限由 (3) 至多 $C(T/l+d/l^{3/2})$。第一个因子在每个固定的 $l$ 与分割下直接趋于 (1) 左边。确实各段的时间边界在极限中无原子，局部质量有一致高矩，卷积后平方积分用连续核和一致可积性即可取限。相除得到 (1)。对任一固定子时间段使用同一证明，常数不变。

## 由并块守恒进一步排除临界量级

在任何同一份极限上还可将第二个下界加强到
$$
          \boxed{\qquad
             \lim_{l\downarrow0}\sqrt l\,
                      \mathbb E\int_K(\eta_l*M_{0,T})^2
                           =+\infty .
             \qquad}                                                \tag{5}
$$
沿一条可能违反的尺度列取极限时，另保留首尾两时刻的全部定编号块测度。各时刻边缘的四次密度矩界足够传递[并块守恒](merge.md#排除多出的正测度)。确实可以先将末时刻密度截在常数以内再令该常数趋于无穷；被删的路径概率一致小。也可直接以 Hölder 和零场任意固定高矩作相同证明。

对每个固定 $l$，$A_0,A_T,B_0$ 在极限中仍由相应块测度的和给出。先用[小块估计](sign.md#任意小团簇的总贡献)排除尾部，固定 $l$ 时卷积窗在 $K$ 上可用共同包络，磁窗高矩保证收敛也保留各固定阶矩。于是原来单段证明中的 Cauchy 在该极限中给
$$
          T^2/l^2\lesssim
              \left(\mathbb E\int_K(\eta_l*M_{0,T})^2\right)
              \left(\mathbb E\int_K A_T^2 B_0^2\right).
$$

给最初的 $X$ 块取一枚光滑包络 $f_0$，在 $K$ 及 $f$ 支撑的共同邻域内均不小于一，按此排序。记初始块为 $\mu_c$，终态块为 $\nu_C$，归属为 $\pi(c)$。在这一区域置
$$
       H=\sum_c\nu_{\pi(c)}(f)\,\mu_c,\qquad
       H_0=\sum_c\mu_c(f_0)\,\mu_c.
$$
按守恒，$A_T(x)=H(\phi_{l,x})$。若 $\mu_c(f_0)=0$，它在所用区域没有质量，故 $H\ll H_0$。两测度在稍大紧区的质量有有限期望。以 $H^L=H\wedge(LH_0)$ 表相对于 $H_0$ 把密度截在 $L$ 后的测度。对每个固定 $L$，
$$
           \mathbb E\int_K H^L(\phi_{l,x})^2 B_0(x)^2
                                         \lesssim L^2/l
$$
由 (3) 的同刻两轴版，允许将第一根磁窗换成 $f_0$。余项 $A'=(H-H^L)(\phi_{l,x})$ 在 $\mathbb P\otimes dx|_K$ 的一次范数随 $L\to\infty$ 一致趋零。又对任意固定整数 $p>4$，按 (3) 的单轴证明取 $2p-1$ 枚内腿，
$$
            \mathbb E\int_K |A'|^p\lesssim l^{-(p-1)/2}.
$$
插值给出 $\mathbb E\int_K |A'|^4\le o_L(1)l^{-3/2}$。乘 $B_0^2$ 的费用用 Cauchy 及 (3)，先送 $l$ 到零再放开 $L$ 得
$$
                    \mathbb E\int_K A_T^2 B_0^2=o(l^{-3/2}),
$$
即证 (5)。此处不必控制归到同一终态块的初始块个数。
