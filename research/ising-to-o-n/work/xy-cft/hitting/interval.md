# 相邻比值聚点的零维和整段二择

**原格等价判据，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。下面只用一份原格正场，第一色轴上相邻采样点磁化的比值，取所有子列极限，不保留位置、次序、密度或间隔。尺度取 $e^{\lambda n}$，$\lambda\in[\log 2,\log 3]$。在 W 失败时为排除稀疏过渡恰好避开全部采样点，以下结论用几乎处处的 $\lambda$。没有证明实际序列的聚点集无内点。

## 原格布置和结论

采用[一份整数布置](range.md#一份整数布置)的两整数 $D,L$ 和全部点表，仅把 $N=2^n$ 与场强 $2^{-2n}$ 换为
$$
                         N_n=\lfloor e^{\lambda n}\rfloor ,
                    \qquad H=N_n^{-2}
$$
于第 $n$ 层各指定盒。中心及半宽各自取最近整数。$D$ 充分大、再 $L$ 充分大即可，对 $\lambda$ 一致。记 $z_n=N_ne_1$，
$$
             t_n=\frac{\langle X_{z_n}\rangle_H}
                             {\langle X_{z_{n+1}}\rangle_H},\qquad
             E_\lambda=\{x>1:\exists n_i\to\infty,\ t_{n_i}\to x\}.
$$
则有以下二择。

* 若 W 成立，对每个 $\lambda$，$E_\lambda$ 非空紧，**上盒维数为零**。
* 若 W 失败，对几乎处处的 $\lambda$，$E_\lambda$ **包含非退化闭区间**。

因此只要一组正测度的 $\lambda$ 有聚点集无内点，就得 W。也可以用稠密 $G_\delta$ 意义的典型 $\lambda$，故一组非贫的 $\lambda$ 已足够。特别地不要求把起点改到任意晚做平均，亦不要求任何一个聚点有保证的重现速度。

## 指定相位的所有磁聚点

记 $K$ 为全部方差单位的零场磁聚点，$F$ 为其中的伸缩不动场。用[连续时间参数](../comparison/fixed.md#移动长窗内的原格场) $Y_s$ 表格距 $e^{-s}$ 的场律。每份磁聚点在考察比值时可改用实色轴二点单位 $A_N$，因为沿每列[分离二点](../aperture/cube.md#固定精度的极限)都有良定义的正极限。

取 $P\in K$，$\omega\in\mathbb Z_2$。对每个相对层 $p\in\mathbb Z$，以 $e^{\lambda p}$ 为长度单位，以 $\omega+p$ 选取[第 $p$ 层的布置](range.md#每层读数的极限)。以 $V_{P,\lambda}(\omega)$ 表在这些正向硬钉下两探针 $e_1,e^\lambda e_1$ 的磁化之比。先截于有限层，按[任意磁聚点的钉扎](slide.md#任意磁聚点)用同一 $A_N$ 读两个位置，再向两端穷尽。未要求 $P$ 在伸缩下不变。于是
$$
    \left.
    \begin{gathered}
      n\to\infty,\quad Y_{\lambda n}\to P,\qquad
          n\to\omega\ \text{于 }\mathbb Z_2
    \end{gathered}
    \right\}\quad\Longrightarrow\quad
                      t_n\to V_{P,\lambda}(\omega).                \tag{1}
$$
确实这就是[相位传递 (2)](range.md#每层读数的极限)。把原格距半径取整只改 $o(1)$ 的时间。两探针在同一物理坐标下，固定层 $p$ 的 $N_n^3 A_{N_n} N_{n+p}^{-2}\to\infty$。因此固定布置的钉扎结论逐项适用。第零层和第一层的变动项仍由[一盒上界 (3)](ambient.md#按相对尺度估计共同背景)控制，取赋值 $j$ 后是 $C^{1+k_j}2^{-(3\alpha-2\beta)g(j)}$，其中 $1/2<\alpha\le\beta<3/4$ 为轴幂。其他层与两探针互离，尾部仍至多 $Ce^{-c|p|}$，均匀于 $\lambda$。由固定两盒的上下界，偶相位的值大于二，奇相位的小于 $1/2$，实际读数最终亦如此。

在 $P,Q\in F$ 上，[读回每一表](range.md#从实数集合读回每一表)的证明逐字给
$$
 V_{Q,\lambda}(2\mathbb Z_2)\subseteq V_{P,\lambda}(2\mathbb Z_2)
                              \quad\Longrightarrow\quad P=Q.       \tag{2}
$$
说明尺度变动的影响。两个探针的距离不再为一，而在 $[1,2]$。在[比值交错和 (2)](quotient.md#布置和结论)中，远探针仍有共同固定半径的无源盒，[远探针的各次项](quotient.md#远探针的各次项)及首项的系数均不变，分母使用新位置的实际值。各非零偶层离两探针均有正比例间隔，(3) 的 $2^{-h|p|}$ 改为 $e^{-\lambda h|p|}$。因此单向包含证明中所有常数皆可共用。

## 上盒维数

固定 $P$。对精度 $2^{-m}$，先只取 $|p|\le C m$，再将所有赋值 $j>B\sqrt m$ 的层上附加的 (1) 小盒删去，保留前两种固定盒。$B,C$ 充分大时总误差小于 $2^{-m}$。事实上除第零、第一层外，每层小盒即使在一般聚点上亦按前述单盒上界及两点幂给
$$
                       C(1+k_j)2^{-3\alpha g(j)}e^{-c|p|},
$$
第零、第一层用 (1) 后的估计。

取最小整数 $b$ 使 $2^b>2Cm+1$，按相位模 $2^{2b}$ 分组。与[小区间覆盖 (9)](range.md#在单向包含下认出最小值)相同，剩余的至多一层还须选择赋值 $j\le B\sqrt m$ 及至多 $\sqrt j$ 个二进位。因此对每份 $P$，
$$
    N\big(V_{P,\lambda}(2\mathbb Z_2),2^{-m}\big)
                 \le C(1+m)^C\exp(Cm^{1/4}),                        \tag{3}
$$
$N$ 是以指定半径的区间覆盖的最小数。W 时只有一份 $P$，(1) 和相位紧性即得第一项结论。

## 几乎每份采样读到全部磁聚点

对于几乎处处的 $\lambda$，有
$$
        \left\{\lim_i(Y_{\lambda n_i},n_i):n_i\to\infty\right\}
                                  =K\times\mathbb Z_2,             \tag{4}
$$
其中整数第二坐标取二进整数群拓扑。在一份稠密 $G_\delta$ 参数集上也有 (4)。

为证，在 $K$ 中取可数稠密集。对其中每个 $P$ 固定一列 $s_i\to\infty$，$s_{i+1}-s_i\ge1$，使 $Y_{s_i}\to P$。固定 $m\ge1$，写 $v=1/\lambda$。对几乎所有 $v$，序列 $s_i v/2^m\bmod1$ 均匀分布。事实上对每个非零整数 $a$，在当前 $v$ 区间上
$$
       \int\left|\frac1M\sum_{i=1}^M
                   e^{2\pi\mathrm i a s_i v/2^m}\right|^2dv
            \le C_{a,m}\frac{\log(2M)}M .
$$
直接积分，每个异指标至多付 $C_{a,m}/|i-i'|$。取 $M$ 为完全平方数，这些界可和，几乎处处的收敛再由相邻平方数之比趋一传至全列。用有限三角多项式逼近连续函数即得均匀分布。若只需每一开弧被访问无穷次，则逐开弧及逐尾段的条件都是开稠密，因 $s_i\to\infty$。这给出后一种参数集。

对所有稠密点和 $m$ 同时取上述结论。给定 $\omega$，在第 $m$ 步令 $s_i v/2^m$ 的模一位置距 $(\omega\bmod 2^m)/2^m$ 小于 $2^{-m}/m$。总可取更晚的 $i$。则有正整数 $n\equiv\omega\bmod 2^m$ 使 $|s_i-\lambda n|\le\lambda/m$。由[精确换元 (2)](../normalization.md#标度和指数)及紧性，$Y_{\lambda n}$ 与 $Y_{s_i}$ 的距离趋零。故 (4) 左边包含所选稠密集与 $\mathbb Z_2$ 的积，再用聚点集闭性即得 (4)。

## 从连续时间取到区间

固定一份满足 (4) 的 $\lambda$。考虑三项序列 $(Y_{\lambda n},n,t_n)$ 的聚点集。它紧，由 (1) 和 (4) 知恰为 $V_{P,\lambda}(\omega)$ 在 $K\times\mathbb Z_2$ 上的图。因值域有紧上盖，该函数连续，且
$$
                     E_\lambda=V_{\cdot,\lambda}
                                           (K\times 2\mathbb Z_2).
$$
若 W 失败，按[长窗只需辨认不动场](../comparison/order.md#长窗只需辨认不动场)，有不同的 $P,Q\in F$。由 (2)，存在一枚固定偶相位 $\omega$ 使 $V_{P,\lambda}(\omega)\ne V_{Q,\lambda}(\omega)$。而 $K$ 连通，因是[连续时间轨道](../normalization.md#只需要哪一种唯一性)各尾部闭包的递减交。固定相位下连续实值函数在这两点之间取遍全部中间值，这些值都大于一，即得第二项结论。

若已经知道全部聚点都伸缩不动，则不需排除任何 $\lambda$。事实上这时 $K=F$，每个点都在[任意长窗口](../comparison/fixed.md#移动长窗内的原格场)出现，故 (4) 对所有固定正步长成立。一般情形中，(4) 保留了不在不动场集内的过渡聚点。没有假设 $F$ 本身连通。
