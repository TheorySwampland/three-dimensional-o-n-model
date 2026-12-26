# 两次尺度求和给全部半径的流下界

**原格推导，待复核。** 三维最近邻余弦 XY，全格零场自由态。前两节允许 $0<\beta\le\beta_\chi$，同一次尺度比较固定温度。最后取 $\beta=\beta_\chi$。沿[单键约定](strip.md)及[谱记号](selection.md)，置
$$
 W_R=R^4 N(R),\quad
 Z_R=1+\sum_{l=1}^R l g(l),\quad
 V_R=\log(2+R g(R) Z_R),\quad
 A_R=2+\sup_{r\le R}X_r/r^{3/2}.
$$
$Z_R$ 只在本页指磁轴值的和。$D_R,J_R$ 为[单键判据](strip.md)的两个对数平均。临界点对全部充分大整数 $R$ 有
$$
 \boxed{\begin{aligned}
 R^4\min\{N(R),U(R)\}
    &\ge c e^{-C\sqrt{V_R}}
          \big[1+\min\{D_R+J_R,\ Y_R\}\big]^{-C} \\
    &\ge c'\exp[-C'\sqrt{\log A_R}]
      \ge c''\exp[-C''\sqrt{\log R}].
 \end{aligned}}                                                       \tag{1}
$$
与[原有全半径下界](../../../ising-to-o-n/work/ward/peak.md#结论)及[按历史磁和计费的下界](../../../ising-to-o-n/work/non-gaussianity/contact/sum.md)相比，这里根号中只须一次对数。估计 (1) 尚有次幂损失。若 $Y_R$ 有界，单独保留 $V_R$ 也能用。这一条只计算当前及向外半径所需的磁下降，与[向内对数对数判据](majorant.md)可择优使用。

## 从一枚法向键控制外面全部频率

对 $s\ge R$，
$$
 \boxed{\qquad
 Y_s\le C (R/s)Y_R
               + C(s/R)^3 Y_R^{1/3} W_R^{2/3}.
 \qquad}                                                            \tag{2}
$$
这是[无穷端质量逃逸](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#逃逸的精确判据)的一向、带显式距离代价的估计，不取连续谱极限。

给出证明。以第 $0$ 方向为时间，$p=(p_1,p_2)$ 为横频。按[法向 Fourier 系数](../../../ising-to-o-n/work/infrared/decay.md#一条直线足够)，几乎处处有
$$
 \widehat K_{00}(\omega,p)=\sum_{n\in\mathbb Z}c_n(p)e^{\mathrm i n\omega},
 \quad c_{-n}=c_n\ge0,\quad
 F(p)=\widehat K_{00}(0,p)=\sum_n c_n(p),
 \qquad \int c_n(p)\frac{d^2p}{(2\pi)^2}=N(n)\quad(n\ge1).
$$
$F$ 在正象限按两坐标分别不减。取 $\omega=1/(2R)$，对 $|n|\le R$ 用 $1-\cos(n\omega)<1/2$，吸收到左边，得
$$
              F(p)\le 2\widehat K_{00}(\omega,p)
                                 +8\sum_{n>R} c_n(p).
$$
在 $p\in[1/s,2/s]^2$ 上平均。左边至少 $b(s)-(2-2\cos(1/s))$，左侧的轴值用离零连续代表。第一项由横向性与半正定性给
$$
 \widehat K_{00}(\omega,p)
       \le C(R/s)^2\|\widehat K(\omega,p)\|
       \le C'(R/s)^2 b(R),
$$
最后用[乘子界 (11)](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)。第二项的平均至多 $Cs^2\sum_{n>R}N(n)$。用单调性与[单键上界 (8)](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)，
$$
 N(n)\le\min\left\{W_R/R^4,\ C b(n)/n^3\right\}
       \le\min\left\{W_R/R^4,\ C Y_R/(R n^3)\right\} .
$$
在两项相等处分段求和，或以从零开始的积分放大，得 $\sum_{n>R}N(n)\le C R^{-3}Y_R^{1/3} W_R^{2/3}$。附加的 $2-2\cos(1/s)$ 也被 $C(R/s)^2 b(R)$ 控制。乘以 $s$ 即得 (2)。所用单轴到全频、再到点态的界对调温采用共同常数，见[调温的归纳](heating.md#二次型比较给逐温度的紧性)。

## 过小的法向键需要多次磁下降

令 $H=\log^+(1/W_R)$，只讨论 $H$ 充分大。取固定小的 $a>0$，例如 $a=1/64$。在
$$
                r_k=2^k R,\qquad aH\le k\log 2\le 2aH
$$
内有 $W_{r_k}\le e^{-H/2}$，步数 $\gtrsim H$。令 $T=2^{\lceil 2aH/\log 2\rceil+3}R$。以下给出两个分别成立的结论，
$$
 H^2\le C\left(1+\log\frac{g(R)}{g(T)}
                           + e^{-aH}(D_R+J_R)\right),                \tag{3}
$$
$$
 H\le C\log(2+Y_R)\quad\text{或}\quad
 H^2\le C\left(1+\log\frac{g(R)}{g(T)}\right).                        \tag{4}
$$

**沿单键求和。** 由[两方向延拓 (1)](strip.md#同步移位沿两个方向的复延拓给单键流下界)，
$D_{r_k}+J_{r_k}\gtrsim H$。对 $J_{r_k}$ 中 $l\le R$ 的项总贡献正好 $2^{-k}J_R$。对 $R<l<2R$ 用 $U(l)\le U(R)$，且 $\log(1+R^4 U(R))\lesssim1+J_R$，这是保留 $J_R$ 后半段即得。$l\ge2R$ 时，用[两方向比较 (5)](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)有 $U(l)\le C N(R)$。故
$$
              J_{r_k}\le C2^{-k}(1+J_R)+C e^{-H/2}.
$$
再以 $v_l=\log(g(l)/g(l+1))\ge0$ 写
$$
              D_{r_k}=2^{-k}D_R+
                                \sum_{R\le l<r_k}\frac{l}{r_k}v_l .
$$
每个给定 $l$ 的权重在所有 $k$ 上之和至多二。求和得 (3)。

**沿频率求和。** 若 $\log(2+Y_R)\le aH/4$，(2) 给 $Y_{r_k}\le e^{-aH/2}$，只需 $H$ 充分大。而[六片相位及双反射 (1)](../current/rectangle.md#六片与四个像)给
$$
           Y_{r_k}\gtrsim [g(3r_k)/g(r_k/8)]^4.
$$
确实真空窗方差由[乘子界](heating.md#二次型比较给逐温度的紧性)在当前温度至多为 $C Y_{r_k}$，而这里 $k\ge4$，半径可被十六整除。于是每步都迫使 $\log(g(r_k/8)/g(3r_k))\gtrsim H$。各段在 $[R,T]$ 内，重叠有界，故得 (4)。

## 临界结论

现在固定 $\beta_\chi$。[临界反射下界 (2)](../../../ising-to-o-n/work/os/reflection.md#核心尺度关系)给 $Tg(T)Z_T\gtrsim1$，且 $Z_T\le C(T/R)^2 Z_R$，由 $g$ 不增可见。因此
$$
          \log\frac{g(R)}{g(T)}\le C+V_R+3\log(T/R)\le C'(1+V_R+H).
$$
在 (3) 中若 $H\ge a^{-1}\log(2+D_R+J_R)$，最后一项至多为一。与 (4) 分别结合，得到
$$
         H\le C\sqrt{V_R}+
                     C\log(2+\min\{D_R+J_R,Y_R\}).
$$
切向键再用[法向受切向控制](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)，证明 (1) 的第一行。

最后 $g(l)\lesssim A_R l^{-3/2}$ 对 $1\le l\le R$ 成立，故 $V_R\le C\log A_R$，$Z_R\lesssim A_R\sqrt R$。临界反射下界给 $g(R)\gtrsim1/(A_R R^{3/2})$，从而 $D_R\lesssim\log A_R$。又 $J_R\lesssim\log(2+Y_R)$，据[角流振幅上界 (1)](../../../ising-to-o-n/work/non-gaussianity/angular/amplitude.md#角流谱的八次幂上界及荷二根的必要条件)得 $Y_R\lesssim A_R^8$。于是 (1) 的第一行至少为 $c'\exp[-C'\sqrt{\log A_R}]$。最后用[滑动红外界](../../../ising-to-o-n/work/infrared/scale.md#结论与临界点)的 $A_R\lesssim\sqrt R$。

(3)、(4) 在调温时仍有效，临界反射下界不可自动带到热态。若热列另有向外磁比较，可以在这两式里直接代入。
