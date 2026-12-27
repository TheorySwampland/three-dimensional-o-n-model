# 用真镜面控制实际入盒

**研究推导，待复核。** 采用[指定端点的真桥小盒](../onset/visit.md#远处小盒)的三维零场最近邻球面、固定有限整数 $N\ge3$、偶周期磁化率端点、原温度热力学极限及合格半径 $s,t\le R$ 和 $R$。这里允许 $3/2<\rho<3$，不用 W。端距 $s$ 可以改成两端合点，此时 $b_s=d_s=1$。记
$$
         Y=\frac{T_D}{t^3 b_t},\qquad
         \delta=\frac{b_R^2}{b_s b_t},\qquad u=\frac{b_R}{b_t}.
$$
则有
$$
     \boxed{\qquad
       c\delta u\le\mathbb E_{xx'}Y^2,\qquad
       c\delta\le\Pr_{xx'}(T_D>0)\le C b_R/b_s .
          \qquad}                                                  \tag{1}
$$
特别当 $t\asymp R$ 时，存在固定 $0<c'<C'<\infty$，
$$
       \Pr_{xx'}(T_D>0)\asymp
       \Pr_{xx'}(c'\le Y\le C')\asymp\delta,\qquad
                     \mathbb E_{xx'}Y^k\asymp_k\delta\quad(k\ge1).
$$

只须证明 (1) 最后一个上界。若 $s$ 至少是 $R$ 的小固定比例，按[合格倍数比较](../onset/pin.md#结论)右侧已有正底。否则两端间距比它们到盒的距离小充分多，可以在两端和盒之间取一张格点坐标面，使两侧到面的距离均与 $R$ 可比。具体取使 $x$ 到盒投影间隙最大的坐标，在间隙中点取整。大偶周期图上也取相对面，两面合记为 $S$，反射记 $\vartheta$。实际入盒必须触及 $S$。由[标记路的反射界 (4)](../../continuity/real-wick.md#反射图和二阶球谐)，未归一质量至多
$$
    C_N\left\langle D(x,x'):D(\vartheta x,\vartheta x')\right\rangle^{1/2},
       \quad
    D(x,x')=\tfrac12(s_xs_{x'}^\top+s_{x'}s_x^\top)
                            -\tfrac{s_x\cdot s_{x'}}N I .
$$
这用于真实普通桥，因为时间积分后恰是指定配对的开路，固定点积与磁二点只差常数。无迹对称矩阵上的不变双线性型是迹内积的常数倍，所以根号下等于正的固定常数乘
$\langle z_x z_{x'}\bar z_{\vartheta x}\bar z_{\vartheta x'}\rangle$。
取热力学上极限，用[两团逐点上界 (1)](../onset/pin.md#结论)，得到未归一质量至多 $C b_R/d_s$。除以桥质量即得结论。

最后用 $\mathbb E Y\asymp\delta$、$\mathbb E Y^k\lesssim_k\delta$ 和 Cauchy 即得 (1) 其余两式。$t\asymp R$ 时，去掉 $Y<c'$ 的一次矩损失至多 $C c'\delta$，去掉 $Y>C'$ 至多 $C\delta/C'$，故有定时概率下界。若 $t/R$ 趋零，则 (1) 中的 $u$ 也可能趋零。在 W 下，[单轴 Walsh 与小盒放大](saturation.md)对三处均有 $3/2<\rho<2$ 的宽纪录去掉这一损失。
