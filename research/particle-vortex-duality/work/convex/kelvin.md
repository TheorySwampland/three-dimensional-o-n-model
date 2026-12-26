# 球平均磁通的三次项与球外场

**研究定理，推导待复核。** 取[大球经验率](ball.md)的 $a,g,a_D,g_D,E_\pm$。与[切向圆环实验](../match/ring.md)不同，球指标乘固定方向在边界有非零法向分量，需计算外部磁通。可直接用一份连续真空，取任一单位向量 $n$，先在每个 $h$ 送 $R\to\infty$，再令 $h\downarrow0$。

## 结论

设 $a_0>0,\ c_0=4/(27a_0^2)$。有等价关系
$$
     \boxed{\qquad
         g(h)\sim c_0 h^3
              \quad\Longleftrightarrow\quad
         g_D(h)=\lim_{R\to\infty}
            \frac{\log E\exp(h J(n\mathbf1_{RD}))}{|RD|}
                    \sim \frac{c_0}4 h^3 .
        \qquad}                                                     \tag{1}
$$
等价地，$a(b)\sim a_0 b^{3/2}$ 当且仅当 $a_D(b)\sim 2a_0 b^{3/2}$。此时还对任意 $I(\nu)<\infty$ 且 $|B_\nu|=b$ 有
$$
              I_D(\nu)-I(\nu)=(a_0+o(1))b^{3/2},                   \tag{2}
$$
误差对 $\nu$ 一致。特别所有给定密度切态的球内代价与全周期代价之比趋于二。在 (1)、(2) 中，左、右两边都保留固定的同一质量，未在临界点另选真空。

## 反演和两面估计

记 $f(b)=b^{-3/2}a(b)$，$l_b=\inf_{0<s\le b} f(s)$，$M_b=\sup_{0<s\le b}f(s)$。则
$$
       l_{3b}
         \le \frac{E_-(b)}{b^{3/2}}
         \le \frac{E_+(b)}{b^{3/2}}
         \le \int_0^\infty \tfrac34 e^{-3u/4} f(be^{-u})\,du .        \tag{3}
$$
上界用[球面反演场 (6)](ball.md#两种球外回流)，令 $u=4\log r$。下界作势
$$
        V_K(x)=(n\cdot x)\min\{1,|x|^{-2}\}.
$$
梯度平方可积，球外 $|\nabla V_K|=r^{-2}$，且 $\int_{D^c}r^{-6}\,dx=\omega$。对球内平均为 $bn$ 的全空间无散场 $v\in L^2$ 有
$$
                 -\int_{D^c}\nabla V_K\cdot v=\omega b ,
$$
直接截断势即可，截断误差的梯度二阶范数为 $O(R^{-1/2})$。对任意 $s\ge0,r\ge1$，
$$
        a(s)\ge l_{3b}\big(\tfrac32 b^{1/2}r^{-2}s
                                      -\tfrac12 b^{3/2}r^{-6}\big).
$$
在 $s\le3b$ 用 $s^{3/2}$ 在 $b r^{-4}$ 处的切线，在 $s\ge3b$ 用 $a(s)/s\ge l_{3b}\sqrt{3b}$。代入 $s=|v|$ 积分即证 (3)。

由[球内外比较 (5)](ball.md#只指定球平均磁通)，可在 (3) 的中间放入 $b^{-3/2}(I_D(\nu)-I(\nu))$ 或
$$
                   d(b)-f(b),\qquad d(b)=b^{-3/2}a_D(b).
$$
故 $f\to a_0$ 给出正向及 (2)。两种压强与两种费用的渐近通过一维共轭互换，见[小量共轭](../current/concentric.md#远壳的两种读数)。反向还须防止内部与外部的比值振荡后相消。

## 反向与定量误差

设 $d(b)$ 在零附近有界。由 $a(b)\le a_D(b)\le4a(b)$，$f$ 在同一范围内有界。又因凸性，$b a'_+(b)\le a(2b)$，故 $f$ 在对数坐标有统一 Lipschitz 常数。记 $\Delta_b=M_b-l_b$。存在 $c>0$ 使对一切充分小的 $b$
$$
   \begin{aligned}
       \sup_{0<s\le b}d(s)&\ge M_b+l_{3b},\\
       \inf_{0<s\le b}d(s)&\le l_b+M_b-c \Delta_b^2 .
   \end{aligned}                                                     \tag{4}
$$
第一行由 (3)。对第二行，取 $s\le b$ 使 $f(s)$ 逼近 $l_b$。若 $\Delta_b>0$，则 $0\le u\le c_1 \Delta_b$ 时 $f(se^{-u})\le M_b-\Delta_b/2$，其余处至多 $M_b$。所用指数权在此区间的质量至少为 $c_2 \Delta_b$，得所需改进。$\Delta_b=0$ 时直接成立。

若 $d(b)\to2a_0$，(4) 即迫使 $\lim_{b\downarrow0}\Delta_b=0$，因 $l_b,l_{3b}$ 同极限。故 $f\to a_0$，证明 (1)。

还有以下反演误差。令 $E(b)=\sup_{0<s\le b}|d(s)-2a_0|$，则对任意整数 $k\ge2$，
$$
          \sup_{0<s\le b3^{-k}}|f(s)-a_0|
                           \le C\big(\sqrt{E(b)}+1/k\big).          \tag{5}
$$
确实置 $b_j=b3^{-j}$，$x_j=(a_0-l_{b_j})_+$，$E=E(b)$。两行 (4) 相减，并单用其中第二行，给
$$
          l_{b_j}-l_{b_{j-1}}\ge c\Delta_{b_j}^2-2E,
                     \qquad
          \Delta_{b_j}\ge2x_j-E .
$$
所以若 $x_j\ge C_3\sqrt E$ 且 $x_j>0$，有 $x_{j-1}\ge x_j+c'x_j^2$。由于 $x_j$ 有界，取倒数即得 $1/x_j-1/x_{j-1}\ge c''>0$。$x_j$ 不增，故 $x_j\le C(\sqrt E+1/j)$。再用第一行 (4) 得 $M_{b_j}-a_0\le E+x_{j-1}$，证明 (5)。
