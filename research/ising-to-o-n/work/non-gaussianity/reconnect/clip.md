# 用有号二次式的下尾完成三分量的混合取等

**研究推导，待复核。** 用[两条近臂的外逃](../replica/escape.md#结论)和[只扣双前缀的圆周半径](virtual.md#可见读数的积分)的假设，取 $N=3$。即三维最近邻零场单位球面，偶周期磁化率端点，W，磁盒和上指数二，$r\ll t\ll s$，$s g_s/(r g_r)\to1$，$c_t/c_r$ 有正下界。内端用含[近胞选择](cell.md#内端的选择)的共同回归列，外端 $s$ 是可积二荷牛顿纪录。先送偶周期热力学体积。

## 结论

按[三尺度记号](tower.md#记号与结论)，
$$
   \boxed{\qquad
      \frac{B_4(h_r,h_t,h_s^2)}{\sigma_r}
                         =M_3(r,t)q_{ts}+o(1).
     \qquad}                                                       \tag{1}
$$
$N=4$ 时另有[两根真实横轴的证明](../replica/fourcolor.md#结论)。这里只在两臂的末图读取一根真实横轴。所用估计量可取负值，向双弱端传递时仅用一个事件的概率。

## 有号二次式的截断

取前页 $A_I^*,L_I,J_I$，保留 $D,\eta,\delta$ 的次序。给定整条原桥、$Y$ 的全部绝对值和符号 Ising 的 Fortuin–Kasteleyn 开边表。此后各块取独立等概符号。$A_I^*$ 是这些符号的至多二次多项式，其单项式系数非负，因 $V_i^I$ 只用 $T^I,|Y|$ 且非负。因此它的条件均值非负。

对任意至多二次的独立等概符号多项式 $B$，若 $\mathbb E B\ge0$，则对任意 $b\ge0$，
$$
                  \mathbb E B\ \ge\
                       b\big(1-324\,\Pr(B<b)\big).                  \tag{2}
$$
事实上令 $U=B-\mathbb E B$。按最后一个符号写 $A+\epsilon C$，四阶矩展开及 Cauchy 给
$\|A+\epsilon C\|_4^2\le\|A\|_4^2+3\|C\|_4^2$。递推到常数，各平方自由单项式的系数平方至多乘九，故 $\|U\|_4\le3\|U\|_2$。插值得 $\mathbb E U_-=\tfrac12\mathbb E|U|\ge\|U\|_2/18$。若 $\mathbb E B<b$ 且 $U$ 非恒零，由 Cauchy 得 $\Pr(B<b)\ge \Pr(U<0)\ge1/324$，其余情形直接成立。

取[单轴参考预测](../replica/oneaxis.md#结论)中 $\kappa$ 存在的子列，写 $c=\kappa/(2\sqrt2)$，固定 $0<\epsilon<c$。对各段用 (2)，取 $b=(c-\epsilon)L_I$，再由[双前缀的一次上界 (2)](virtual.md#可见读数的积分)，
$$
 \begin{aligned}
      \|\nu_4^{WW}\|+o(1)
       &\ge \int\sum_I J_I A_I^*\,d\widehat\mu_{WW}\\
       &\ge (c-\epsilon)\left(\int L\,d\mu_{WW}
                                  -324\,E_{WW}\right),\\
      E_{HH}
       &=\int\sum_I L_I\,
           \mathbf1_{\{J_I=0\}\,\cup\,\{A_I^*<(c-\epsilon)L_I\}}
                                                \,d\widehat\mu_{HH}.
 \end{aligned}                                                      \tag{3}
$$
$L=\sum_I L_I$。这里只在有限图上对整份开边表条件化。$E_{HH}$ 的读数本身无需这些开边，允许随格距变化。

## 在普通桥上估计失败的质量

按 $L_I$ 取一枚时间标记，向两头各读到首次出大盒，便得到整段 $I$，包括检验 $J_I$ 所需的两端时间。其余资料只需末图 $tQ_1$ 上的 $Y$。故由[两臂前缀支配 (1)](../replica/threeprefix.md#末端和已读资料)的 $m=2$ 情形，
$$
                   E_{WW}\le C E_{ff}+o(1),                         \tag{4}
$$
其中 $f=[f_D]_t$ 用[参考外窗](../replica/retreat.md#目标与缺口)。确切地，在每一根 $i$ 应用该页估计，按 $v(i/t)/(t^3 b_t)$ 相加。常数不依赖 $D,\eta,\delta$，不需要把 $A_I^*$ 本身作为有界测量。

若普通桥只有一段进入 $tQ_1$，则只有这一段能贡献，且 $L_I=L$。在该小盒内有 $T^I=T$，故 $A_I^*$ 正是[参考桥上的自由盒有号估计量](../replica/oneaxis.md#只读自由盒与固定分块) $A_1$。这部分第二个坏事件的质量至多为
$$
                        \epsilon^{-1}\int|A_1-cL|\,d\widehat\mu_{ff}.
$$
对每个固定 $D$，由该文 (1) 及参考桥总质量有界，先送格距再令 $\eta\downarrow0$，这项消失。若至少有两段进入小盒，按[普通桥取点后的再访估计](../replica/retreat.md#只看一段的局部上界)，$L$ 加权的质量上极限至多为 $C/D$。在这些路径上不需要估计增大半径后的负值。

最后，在 $L_I>0$ 的每个段上，从两端到首次进入 $tQ_{1/2}$ 以前都须穿过 $2\le |x|\le3$ 的环带。对固定 $D$，由[参考桥的一致曲线极限](../saturation/zero.md#牛顿平台)，令 $\delta\downarrow0$ 时 $J_I=0$ 的总标记质量上极限消失。事实上若某一次穿越在 $w$ 上的时间小于 $\delta$，则在半径 $9/4$ 到 $11/4$ 之间，存在一次距离有固定正下界、时间至多 $C\delta$ 的移动。线性插值与停留位置的偏差至多一个格距，故由紧性排除此事，再用 $L$ 的二阶界即可。

综上，(3)、(4) 给出
$$
   \liminf_{\eta\downarrow0}\liminf_{\rm 格距}
       \left(\|\nu_4^{WW}\|-(c-\epsilon)\int L\,d\mu_{WW}\right)
                  \ge -C/D .
$$
这里在格距极限后还可先送 $\delta\downarrow0$，因为该项只涉及参考桥的环带时间。送 $D\to\infty$ 和 $\epsilon\downarrow0$，由[双弱一访](../arrival/ratio.md#结论)和[前缀页的单位换算](../replica/retreat.md#目标与缺口)即得 (1) 的下界。上界已由[外逃估计 (2)](../replica/escape.md#结论)给出。任取子列都可再取 $\kappa$ 及 $q_{ts}$ 有极限的子列，故 (1) 不需要预先指定它们的极限。
