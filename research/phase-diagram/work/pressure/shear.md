# 沿两轴反向调温的全空间一阶响应

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，逆温在正紧集，$0\le h\le1$ 为齐次场。零场用偶周期极限。令 $v$ 为任意格向量，$d=1+|v|_\infty$，用[任意位置的磁腿](../targetclock/crossing.md)的真实点积 $G$ 及 $a_d$。记
$$
     P_v=s_0\cdot s_v,\qquad B_{12}=U_1-U_2,\qquad
     F_v=\tfrac12(\bar P_v-R_{12}\bar P_v),
$$
其中 $\bar P_v$ 为坐标符号平均，$R_{12}$ 交换两格轴，见[轴交换差 (3)](multipole.md#作用在一对磁点上)。取立方体中心在原点对称的截断区域。则
$$
 \boxed{\quad
     \sum_z|\langle F_v B_{12}(z)\rangle|
              \le C a_d\,d^{9/10}\log^{1/5}(2d).
        \quad}                                                      \tag{1}
$$
特别原来的 $P_v$ 与 $B_{12}$ 的协方差在每个这种对称截断内的和都与 $F_v$ 的相应和相同。对 $h>0$，给三向键强 $\beta+t,\beta-t,\beta$，则真实点积满足
$$
         \left|\left.\partial_t G_t(v)\right|_{t=0}\right|
                       \le C a_d d^{9/10}\log^{1/5}(2d).
                                                                    \tag{2}
$$
此导数有撤场极限，等于零场在 (1) 中去绝对值后的和。未在零场直接交换全格实调温导数和撤场极限。一般的共同升温也不满足这里用到的轴交换差恒等式。

## 一壳的两个估计

对于 $P_v$，按立方体到两点较小距离加一的二进档 $s\le C_0 d$。有
$$
  \sum_{z\text{ 在该档}}|\langle P_v B_{12}(z)\rangle|
    \lesssim
    \min\big\{s^{1/2}\sqrt{a_s a_d},
          \ a_d s^{3/2}\sqrt{1+\log_+(d/s)}\big\}.                 \tag{3}
$$
第一项用[全位置预测 (1)](../targetclock/crossing.md#从半空间预测到两根磁腿的任意位置)与五次衰减，乘该档点数即可。

为证第二项，把该档按[投影分组 (3)](../targetclock/holder.md#一张表在同一个空带内)拆成至多固定多组。每组取任意实系数 $|b_z|\le1$，写
$$
       V=\sum_z b_z B_{12}(z)=\sum_e u_e E_e,\qquad
                  \mathcal F(w)=\Big\langle P_v\exp\big(
                       \textstyle\sum_e\beta(e^{w_e}-1)E_e\big)\Big\rangle .
$$
于是 $\sum u_e^2\le C s^3$，$\langle V\rangle=0$，$\log\mathcal F$ 是凸函数。取 $0<t\le c$，由[方向差的次高斯界](../thresholdshell/contrast.md#实方向上的估计)及上述分组的二范数估计，
$$
        \mathcal F(\pm tu/\beta)
             \le C\sqrt{a_s a_d}\ e^{C t^2s^3}.
$$
余项 $\beta(e^{\pm t u_e/\beta}-1)\mp t u_e$ 在指数中只用总和界。取零点切线，$G_v=G(v)>0$，得
$$
        |\langle P_v V\rangle|
             \le \frac{G_v}t
                  \left(\log\frac{C\sqrt{a_s a_d}}{G_v}+C t^2s^3\right).
$$
由 $G_v\lesssim a_d$、$a_s/a_d\lesssim\max(1,(d/s)^3)$ 以及 $x\log(1/x)$ 在 $(0,1]$ 有界，取 $t=c s^{-3/2}\sqrt{1+\log_+(d/s)}$ 即可。若此 $t>c$，对该组直接用[指定配对单边重数](../../../ising-to-o-n/work/non-gaussianity/reconnect/edgecount.md#结论)给 $C G_v s^3$，仍足够。取各项符号得 (3)。

在 $s\le d^{3/5}\log^{-1/5}(2d)$ 求和用第二项，得到 $C a_d d^{9/10}\log^{1/5}(2d)$。大于此数用第一项及 $\sqrt{a_s/a_d}\lesssim_{C_0}(d/s)^{3/2}$，每档至多 $C a_d d^{3/2}/s$。二进相加仍是同一个界。对 $F_v$ 展开后逐方向应用即可。

## 远处与全格

当 $|z|_\infty\ge C_1 d$ 时，沿最大坐标用中间整面。由[大窗的交换差 (3)](multipole.md#作用在一对磁点上)和[立方体方向差 (1)](plaquette.md#结论)，
$$
      |\langle F_v B_{12}(z)\rangle|
               \lesssim a_d d^{5/2}|z|_\infty^{-5}.
$$
全部远处只付 $C a_d d^{1/2}$，由此证明 (1)。对称截断中，翻轴不会改变整份 $B_{12}$ 之和，交换两轴使其变号，所以可把 $P_v$ 换成 $F_v$。这里要求中心集合在三个坐标符号及该轴交换下都不变。

固定正场，原点所在的各向同性模型有[任意外界的一致指数控制](../response/reach.md)。因此一阶导数可由所有真实键上的协方差相加得到。具体地，在半径 $L=C_h\log(2/|t|)$ 的盒中固定任意外自旋，所有内键和穿边均作指定改动。Taylor 二阶余项至多 $C t^2 L^6$。零阶的边界误差和内半盒中各项导数的边界误差之和至多 $C_h L^3 e^{-c_h L}$。外半圈的各条键只需条件于原点和 $v$ 所在内盒的外部，用同一边界控制，协方差仍至多 $C_h e^{-c_h L}$。故取充分大的 $C_h$，对所有外界余项均为 $o(|t|)$。这也允许用改动后的实际外界分布。正场全格绝对求和时，全部第一方向边减去第二方向边等于全部 $B_{12}$ 求和，得到 (2)。最后对固定 $v$ 在对称投影后的级数中撤场，远处用一致可和界即得极限。
