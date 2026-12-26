# 一根轴检验失败时指定根上的两项增长

**研究推导，待复核。** 取[有辅助号的正场比较](insulate.md)的适用范围，包括该文末节的自由盒极限。以下用 $N\ge3$，$m_*(\beta)=0$。记
$$
 M(h)=\pi_h Y_0,\quad
 \chi=M/h,\quad
 \rho(h)=\tfrac12h^2\sum_z z_1^2T_h(z),\quad
 d=(\rho(h)/h^2)^{1/3},\quad r_z=|z-x|_\infty .
$$
$X$ 是所检验的空轴，$hY$ 为垂直正场。设 $\eta\ne\pi$。则对每个固定 $x$ 均有 $c_x>0$ 使充分小的 $h>0$ 满足
$$
 \boxed{\begin{aligned}
     \sum_{r_z\le C d\log(2/h)}T^\eta(x,z)
                      &\ge \frac{c_x}{h M(h)},\\
     \sum_z \frac{e^{-c r_z/d}}{(1+r_z)^2}T^\eta(x,z)
                      &\ge \frac{c_x}{\rho(h)} .
 \end{aligned}}                                                     \tag{1}
$$
特别，若 $\beta\notin\mathcal D_N$，则在上述范围内已有 $\eta=\pi$。在发散点若 $\eta\ne\pi$，则每个固定 $x$、每个充分大 $R$ 必有
$$
        \sum_{r_z\le R} T^\eta(x,z)\ge c_{x,p}R^p
                          \qquad\text{对每个 }p<71/45 .             \tag{2}
$$
还可保留第二条的尺度权。若 $N\ge5$，取
$$
    0<\nu<\frac{\log\lfloor N/2\rfloor}{\log(2/B_*)},
          \qquad B_*>0.50482
$$
为[多平面增压界](../centerstep/move.md)中的范围，则
$$
        \sum_{r_z\le R}\frac{T^\eta(x,z)}{(1+r_z)^2}
                                    \ge c_{x,\nu}\log^\nu R.        \tag{3}
$$
因此只要在某个固定点沿某列半径违反 (2) 或 (3)，就可识别完整的 $\eta$。这些是必要条件，尚未证明它们彼此冲突。

## 把一处的条件传给所有固定点

按[正场比较 (2)](insulate.md)的逆否命题，存在某个固定点使
$$
           h\sum_z\sqrt{T^\eta(x,z)T_h(z-x)}\ge c_x>0
$$
在所有充分小 $h$ 成立。相邻移动 $x$ 时两种核都只付固定倍。对 $T^\eta$ 可在该文切出的有限图中操作，给定垂直投影后，令 $a_i=|X_i|$，符号二点为 $G_\sigma$。对 $x'\sim x$，
$$
      G_\sigma(x',z)\ge\tanh(\beta a_x a_{x'})G_\sigma(x,z)
                      \ge c a_x a_{x'}G_\sigma(x,z).
$$
乘 $a_{x'}a_z$ 再平均即可，因给定其余垂直投影时 $a_{x'}^2$ 的均值有统一正下界，且 $G_\sigma$ 随该振幅不减。对 $T_h$ 同理，$h\le1$。故所需正下界在任一固定 $x$ 成立。

[真实二阶矩的指数尾 (5)](scale.md#截面的宽度取实际二阶矩的立方根)给
$$
           h^2\sum_z (1+r_z)^2 e^{c r_z/d} T_h(z-x)\le C\rho(h).
$$
Cauchy 即给 (1) 第二条。联合压强的[同平面下界 (1)](../rootwave/ramp.md#结论)与联合凸性给
$$
   \rho(h)\le\frac{g(2u)+P(2h)}{u^2}\qquad(u>0),                    \tag{4}
$$
其中 $P$ 为体实场增压，$g$ 为单平面化学势增压。取 $u=1$ 得 $\rho(h)\le C$ 和 $d\le C h^{-2/3}$。因此第二条左边在 $r_z>A d\log(2/h)$ 的尾至多为 $C(1+d)h^{c A}$，用到 $T^\eta\le1$。固定 $A$ 充分大，在原平方根和中这部分由同一次 Cauchy 得到 $o(1)$。对留下的和只用 $h\sum T_h=M(h)$ 得第一条。

## 取实际尺度

在 $\beta\notin\mathcal D_N$ 时，零场 $\sum T_0<\infty$，取固定壳使[横向切面 (3)](../disorder/overlap.md#正场尺度)右边的系数和在零场小于 $1/4$。由 $\pi_h\to\pi$，小正场时仍小于 $1/2$。迭代出一致指数尾，故 $d$ 有界，$\rho(h)=O(h^2)$，与 (1) 第二条矛盾。这里也只需 $\pi$ 的二点可和。

对一般情形，用[各向同性磁化上界 (2)](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)，$M(h)\le C_\alpha h^\alpha$ 对每个 $\alpha<7/135$ 的正值成立。取 $h=(A\log R/R)^{3/2}$，$A$ 固定充分大，(1) 的截断半径不超过 $R$。得任意 $p<3(1+7/135)/2=71/45$ 的 (2)。

最后 $N\ge5$ 时在 (4) 用 $u=\sqrt h$，由所引[多平面比较 (1)](../centerstep/move.md)与 $P(2h)\le2h M(2h)$ 有 $\rho(h)\le C_\nu\log^{-\nu}(2/h)$。用同一 $h$ 及 (1) 第二条，按上面的尾估计舍去盒外，再去掉权中的指数即得 (3)。
