# 普通盒和边界幂下的定量余项

这是[三荷边界幂 (2)](third-boundary.md#结论)在不要求二荷尺度合格时的定量形式。仍为三维最近邻零场铁磁 XY 自由立方盒极限，固定 $\beta_\chi\le\beta\le\beta_m$。设
$$
 r_n=2^n,\quad D_n=r_n^{-3/2}X_{r_n},\quad
 L_n=2+n+\max_{0\le l\le2n}D_l,\quad
 V_n=r_n^3\sqrt{k_3(r_n)g(r_n)} .
$$

## 结论

若 $\limsup_R \log_R X_R\le3/2$，则存在有限常数 $C$ 使
$$
                    \boxed{\qquad
                     \sum_{n\ge1} L_n^C V_n=\infty .
                    \qquad}                                         \tag{1}
$$
特别地，只假设 $X_R\lesssim R^{3/2}(\log R)^p$，$p\ge0$，就有某个有限 $q$ 使
$$
                     \limsup_R R^6(\log R)^q k_3(R)g(R)=\infty.
$$
这里既不要求 $G$ 的双边对数幂，也不要求 $K$ 的任何初始估计。若普通及二荷本身有边界对数幂，可用[有限窗口 (2)](third-window.md#有限窗口)中的显式次数。下文用 $C$ 表示可逐步调大的固定有限数。

## 一个前缀内的代价

有 $L_n=2^{o(n)}$。对 $0\le l\le2n$，
$$
             L_n^{-C}\le r_l^{3/2}g(r_l)\le C L_n .
$$
上界用 $g(r_l)\lesssim X_{r_l}/r_l^3$。故 $\sum_{j\le r_l}j g(j)\lesssim L_n r_l^{1/2}$，由[镜面折叠下界 (1)](../../xy-threshold/mirror.md#定理)得下界。于是 $D_l\gtrsim L_n^{-C}$。$A\le G,\ K\le G^2$ 给出
$$
             \alpha_l=r_l^{3/2} A(r_l e_1)\le C L_n,\qquad
             w_l=r_l^3 k_2(r_l)\le C L_n^2 .
$$

对每个 $n\le l\le 3n/2$，在 $[l,l+C\log L_n]$ 内有 $2^{j/4}D_j$ 的一次历史纪录。确实 $D_j$ 的上述两侧界控制了越过原纪录所需的步数。对该纪录 $j$ 应用[跨壳比较 (1)](transit.md#结论)，从固定尺度 $10$ 跳到 $j$，得
$$
                  \alpha_j\ge L_n^{-C}.
$$
这里 $j\le7n/4$ 对充分大 $n$ 成立，比较中的加权平方和在 $2n$ 以前至多为 $C n L_n^2$。在 $2n$ 以后用 $\alpha_k^2+w_k\le 2^{o(k)}$ 和距 $j$ 至少 $k/8$ 的几何衰减，和有界。又 $g(r_j)\asymp X_{r_j}/r_j^3$ 由磁纪录成立。由 $A$ 的轴向单调性得到 $\alpha_l\ge L_n^{-C}$。

由[近腿估计 (1)](residence-power.md#结论)，
$\max_{h\le l}2^{-(l-h)/4}\sqrt{w_h}\ge L_n^{-C}$。故存在 $l-C_0\log L_n\le h\le l$ 使 $w_h\ge L_n^{-C}$，其中 $C_0$ 固定，与 $l,n$ 无关。取 $l=n+4+\lceil C_0\log L_n\rceil$，则 $n+4\le h\le n+C\log L_n$。对 $k_2$ 及 $A$ 用位置比较，得到在 $r_n\le|i|\le2r_n$ 上
$$
           r_n^{3/2}A(i),\ r_n^{3/2}G(i),\ r_n^3 K(i)
                                  \ \in [L_n^{-C},L_n^C].            \tag{2}
$$
同一估计也适用于距离是固定倍数的点，常数可依赖所用倍数。

## 向外传递

取 $\lambda_2(i)=a_{3o-2i}/K(i)$。由[固定阶增量 (3)](third-boundary.md#固定阶增量的一次比较)及其后同一壳的有限段转向，对 $r_n\le |i|,|j|\le 2r_n$ 有
$$
             |\lambda_2(i)-\lambda_2(j)|
                          \le C L_n^C V_{n-b}                       \tag{3}
$$
其中 $b$ 是固定正整数。事实上每段的反射给
$c(3o-2i-j)^2\le C k_3(r_{n-b})r_n^{-9/2}L_n^C$。还需乘 $A(j)/(K(i)K(j))\le C r_n^{9/2}L_n^C$，合并并用 $g(r_{n-b})\gtrsim r_n^{-3/2}L_n^{-C}$ 即得 (3)。

沿 $i,2i,4i,\ldots$ 求和，因 $\lambda_2$ 远处消失，再用 (2) 得
$$
      \sum_{r_n\le|i|<2r_n}\frac{a_{3o-2i}}{t(i)}
                    \le C L_n^C \sum_{m\ge n} L_m^C V_{m-b},
                       \qquad t(i)=A(i)/G(i).
$$
左侧对充分大 $n$ 的和发散，由[三荷同点发散 (1)](third-diagonal.md#结论)即得。右边交换求和次序，$\sum_{n\le m} L_n^C\lesssim L_m^{C+1}$。又 $L_m\lesssim_b L_{m-b}$，因为[两尺度界](../../infrared/sharpness/extension.md)使每次 $D$ 的增幅有固定上界。放大一次常数即得 (1)。

在所述普通盒和的对数假设下，$L_n\le C(1+n)^{1+p}$。于是存在有限 $q'$ 使 $\sum_n n^{q'} V_n=\infty$，特别 $\limsup_n n^{q'+2} V_n=\infty$。平方即可。
