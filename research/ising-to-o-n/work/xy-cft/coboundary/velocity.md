# 外楔交的速度一次项必须有单向偏差

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的磁场极限，假设无接触的纯幂二点，$1/2<\Delta<1$，不要求高阶尺度律。用[光面抛物线的能量二次式 (5)](../action/speed.md#抛物线)及[过去锥角差](multiplier.md)。只需外楔交的速度一次项在一枚磁点的光向平移上取到相应的几何值，不要求外楔交等于内部截锥。

## 符号与结论

用 $u=t+x,\ v=t-x,\ y=x_2$，$P=P_u$，$T(a)=e^{iaP}$。这里 $H$ 仍记物理时间能量，取单位向量
$$
                  \xi=\frac{e^{-H}\phi^1(0)\Omega}
                              {\|e^{-H}\phi^1(0)\Omega\|}.
$$
令 $\widehat Q=P_{y^2}$ 为[抛物线外楔交](../action/moment.md)的正生成元，$L$ 为
$$
          P[e^{-is\widehat Q}\eta]
                      =P[\eta]+s L[\eta]+s^2\widehat Q[\eta]             \tag{1}
$$
中的一次项。若磁场非共形，则
$$
 \boxed{\quad
    \limsup_{a\to+\infty}\big(L[T(a)\xi]-a\Delta\big)
           \le -\frac{J^-(\xi)}{2\pi}<0,\qquad
    \liminf_{a\to-\infty}\big(L[T(a)\xi]-a\Delta\big)
           \ge \frac{J^-(\xi)}{2\pi}>0 .
 \quad}                                                              \tag{2}
$$
允许整锥角差为无穷。特别地，若 $L[T(a)\xi]-a\Delta$ 与 $a$ 无关，或两端有相同的有限长段平均极限，就得到共形。所需的比较仅在这条轨道上，还没有将 (1) 的一次项与物理伸缩识别。

## 三个正生成元

以 $Q$ 记[全体内部磁词](order.md)的正生成元，$Q_1$ 记仅取一次的正生成元。对于 $F_d=\{0<u<d,\ v<-y^2/(d-u)\}$，有
$$
  E_1(F_d)\subset E(F_d)\subset \widehat E(F_d)\subset E(W).
$$
$W=\{u>0,v<0\}$，中间较大的实空间来自全部相切楔形代数之交，最后的包含用零斜率切楔。因楔形模生成元在一次空间上等于推进，故在[一次生成元的测试域](parabola.md#一次生成元)上有
$$
            0\le\widehat Q[\eta]\le Q[\eta]\le Q_1[\eta] .             \tag{3}
$$
确实，图预解式分别给每一份模对数正负部分的顺序，有限性由两端控制，再用 $d$ 倍的楔形与各截锥形式之差即可。也适用于 $\eta=T(a)\xi$，见[单点高斯的定义域](heat.md#一次的基准值)。

由 (1) 关于全实 $s$ 非负，
$$
             |L[\eta]|^2\le 4P[\eta]\widehat Q[\eta].                 \tag{4}
$$
这里实际上只需此不等式。

## 共同平移的两端

对一次向量有
$$
             Q_1[T(a)\xi]=Q_1[\xi]+a^2 P[\xi],
                \qquad P[\xi]=Q_1[\xi]=\Delta/2.                      \tag{5}
$$
在 $p=P_v,\ k,\ m$ 坐标中，$T(a)$ 乘 $e^{ia(k^2+m^2)/(4p)}$。代入[一次梯度平方](parabola.md#结论)，因热高斯为实，交叉项为零，二次项正是 $P[\xi]$。两项的固定数值由 $\|\xi\|=1$、时间尺度律和反射对称性得到。

写 $A(a)=L[T(a)\xi]-2aP[\xi]$。结合 (3)–(5) 得
$$
 \begin{aligned}
   0\le(Q_1-Q)[T(a)\xi]
      &\le (Q_1-\widehat Q)[T(a)\xi]\\
      &\le Q_1[\xi]-aA(a)-\frac{A(a)^2}{4P[\xi]} .                    \tag{6}
 \end{aligned}
$$
这里 $Q_1-Q$ 仅指两份数值形式相减。对 $a>0$，第一行左边除以 $a$，正是将 $F_a$ 的尖端平移到零后的两图正差积分除以 $2\pi$。平移后的 $F_a$ 递增穷尽整过去锥，图投影强收敛。由 Fatou，
$$
          \liminf_{a\to+\infty}
               \frac{(Q_1-Q)[T(a)\xi]}{a}
                         \ge\frac{J^-(\xi)}{2\pi}.
$$
若非共形，该量由[全质量正下界](multiplier.md#从一段模时间传到全部质量)严格为正。另一方面 $J_W$ 为楔形模共轭，固定 $\xi$，将 $T(a)$ 换为 $T(-a)$。它与 $Q,Q_1$ 对易，由[实投影的半侧关系](real.md#压缩实投影)得到。因此左端数值形式是 $a$ 的偶函数，负向也有同一严格下界。代回 (6) 即得 (2)。
