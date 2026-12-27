# 磁点位移和能量壳层的同时平方和

研究推导，待复核。沿用[两距离圆周平均](circle.md)的混合零场偶周期极限。对每一对磁点 $0,x$ 记 $d=1\vee |x|_\infty$，最近邻键 $e$ 到两点的最小最大范数距离加一记为 $r$。对二进 $t\ge1$，记
$$
   T_t(x)=\sum_{e:\ t\le r<2t}
       \left|\operatorname{Cov}(s_0\cdot s_x,E_e)\right|,\qquad
             T(x)=\sum_t T_t(x).
$$
取[真键预测界](../targetclock/energy.md#保留平方和的逐点估计)中的 $B(t)$，取 $\sigma=4$，允许兼顾有限种固定倍数的距离，置 $b_t=t^{3/2} B(t)>0$。则有
$$
 \boxed{\quad
      \sum_{t\le L}\frac{T_t(x)^2}{b_t^2}\lesssim f_d^2 X_L,
       \qquad
      \sum_{x\in Q_D}\sum_{t\le L}\frac{T_t(x)^2}{b_t^2}
                      \lesssim X_D X_L .
 \quad}                                                             \tag{1}
$$
两个半径 $D,L\ge1$ 相互独立。这里每个磁点对、每个壳都可单独选真键符号。

## 两段求和

取固定充分大的 $C_*$。在 $t\le C_* d$，离键较远的磁点距离与 $d$ 可比。由[两距离 (1)](circle.md)逐键相加，
$$
     T_t(x)/b_t\lesssim f_d\left[t^{3/2} f_t+
                    w(\max(1,d/t))\sqrt{X_t}\right].
$$
实际两根腿的长度相差固定倍数只使 $w$ 改变固定倍数。键与磁点相接时可单独投影远腿。第一项平方按[轴向尺度 (1)](axis.md)可和至 $X_L$，第二项用 $X_t\le X_L$ 和 $\sum_j w(2^j)^2<\infty$。

在 $t>C_* d$，用[远部两份真实谱 (3)–(4)](../thresholdshell/whole.md#远部保留两份真实谱)的单壳论证，
$$
              T_t(x)/b_t\lesssim f_d\, t^{3/2} f_t .
$$
这里只在分离的磁点对和镜像之间用四点收缩，不需要磁化率有限。对 $t$ 加总得 (1) 首式。再用 $\sum_{x\in Q_D}f_d^2\lesssim X_D$ 得第二式。

## 可和点的全格真键响应

令 $s=\sum_x G(x)<\infty$，$H=1+p''(\beta)$。此时有[空间混合](../response/summable.md)和 $\sum_t b_t^2\lesssim H$。在 (1) 中用 Cauchy 即得任意非负表 $u_t$ 的
$$
 \begin{aligned}
     \sum_{t\le L}u_t T_t(x)
        &\lesssim f_d\sqrt{X_L}\left(\sum_{t\le L}u_t^2 b_t^2\right)^{1/2},\\
     \sum_{x\in Q_D}\left(\sum_{t\le L}u_t T_t(x)\right)^2
        &\lesssim X_D X_L\sum_{t\le L}u_t^2 b_t^2 .
 \end{aligned}                                                       \tag{2}
$$
例如取全格、$u_t=1$，
$$
 \boxed{\qquad T(x)\lesssim f_d\sqrt{Hs},\qquad
                  \sum_x T(x)^2\lesssim H s^2 .\qquad}              \tag{3}
$$
与[逐键绝对和 (1)](../thresholdshell/whole.md#结论)相比，位移平方和只付同温比热。原稿近部逐点的 $\sqrt{G(x)}$ 仍有独立价值，此处 $f_d$ 未必与它可比。

## 零磁化发散点

只要混合、$X_d\to\infty$ 且零场立方能量的体积归一方差有界，就有
$$
              \sum_{t\le C_*d} T_t(x)=o(f_d\sqrt{X_d})
                                        \qquad(d\to\infty).          \tag{4}
$$
确实在这些条件下[能量平方和 (2)](../targetclock/energy.md#保留平方和的逐点估计)仍有限。固定 $L$，前 $L$ 内的壳用 $O_L(f_d)$，其余用 (2) 和 $X_{C_*d}\lesssim X_d$，再令 $L\to\infty$。故[磁腿之间的绝对和](../targetclock/energy.md#在磁腿之间求绝对值和)的小阶结论已可不设 $X_t$ 向较小尺度的严格幂衰减。这里仍未对发散点的无穷远部求和。
