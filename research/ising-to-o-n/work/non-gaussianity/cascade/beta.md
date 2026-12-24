# 同一磁窗开桥后的精确半径分布

**研究推导，待复核。** 在[共用终窗](remaining.md#记号与结论)的有限图上，若起窗也都为 $f$，则 $k$ 条桥后的磁窗半径的平方是一次确定加权再乘独立 Beta 变量。这一公式没有用磁高斯假设、二荷尺度或极限过程。以下用实际自旋，单个实轴方差可以不定为一。

## 加权与独立乘子

用 $R_0=|M|$，$a=N/2$，$k\ge1$。记 $R_k$ 为将 $R_0$ 的分布按 $R_0^{2k}$ 加权后归一得到的随机变量。取与它独立的 $B\sim\operatorname{Beta}(a,k)$，即在 $(0,1)$ 上的密度正比于 $x^{a-1}(1-x)^{k-1}$。则
$$
          \boxed{\qquad
                   |Y|^2\ \overset{\rm law}= B R_k^2 .
              \qquad}                                              \tag{1}
$$
左边先按 $k$ 条指定普通桥的归一测度抽取真实路径和停留时间，再在余图按实际半径抽磁窗。方向在整体混合律中均匀且独立于长度。(1) 不宣称乘子独立于实际路径。

记 $(a)_n=a(a+1)\cdots(a+n-1)$，$(a)_0=1$，置
$$
     d_n=\frac{\mathbb E R_0^{2n}}{2^n(a)_n}
          =\frac{\mathbb E(M^1)^{2n}}{(2n-1)!!}.
$$
第二式由旋转不变性得到。指定 $n$ 条 $(f,f)$ 桥的[复腿质量](../traceaxis/active.md#普通链的绝对时间)恰为 $2^n d_n$。事实上 $\mathbb E |z_f|^{2n}$ 有 $n!$ 种相同配对，而平面投影的 $2n$ 阶矩为总半径相应矩乘 $n!/(a)_n$，$N=2$ 也成立。读完 $k$ 条再读额外 $l$ 条，配分比逐次相消，所以
$$
      \mathbb E_k |Y|^{2l}
             =2^l(a)_l\,\frac{d_{k+l}}{d_k}
             =\frac{(a)_l}{(a+k)_l}
                    \frac{\mathbb E R_0^{2k+2l}}{\mathbb E R_0^{2k}} .
$$
右边是 (1) 所给的 $l$ 阶矩。固定图上所有半径有界，矩决定分布。

## 余图方差的倒数

对 $0<\delta<N$ 有
$$
          \mathbb E_k |Y|^{-\delta}
           = \frac{\Gamma(a-\delta/2)\Gamma(a+k)}
                   {\Gamma(a)\Gamma(a+k-\delta/2)}
                  \frac{\mathbb E R_0^{2k-\delta}}{\mathbb E R_0^{2k}}.
                                                                      \tag{2}
$$
取非零窗，原窗长度等于零的概率为零，由有限图对球面乘积测度绝对连续即可。即使右边无穷，(2) 仍以非负积分成立。特别 $1\le l\le k$ 且 $2l<N$ 时，
$$
     \mathbb E_k |Y|^{-2l}
                =\frac{\Gamma(a-l)}{2^l\Gamma(a)}
                                         \frac{d_{k-l}}{d_k},
      \qquad
     \mathbb E_k S(q)^{-l}
              \le\frac{N^l\Gamma(a-l)}{2^l\Gamma(a)}\,
                                         \frac{d_{k-l}}{d_k}.
$$
因此 $N\ge3$ 时一次倒数已有
$$
            \mathbb E_k S(q)^{-1}
                          \le\frac{N}{N-2}\,\frac{d_{k-1}}{d_k}.
$$
若原单轴方差为一，则 $d_{k-1}/d_k\le (N+2k-2)/N$，由 $\mathbb E R_0^{2k}\ge\mathbb E R_0^{2k-2}\,\mathbb E R_0^2$。如果 $k$ 条桥的两端窗各自逐项被 $C f$ 支配，以上倒数的**未归一**积分至多为同窗情形的 $C^{2k}$ 倍，因为各份指定桥的端点权逐项比较，不改给定路径后的余图。起窗任意远时则用[不依赖桥质量的较小负矩](remaining.md)。

## 一根起点与磁窗方向的配对

对任一非负窗 $g$，记 $X=\sum_i g_i s_i$，$G=\mathbb E X^1 M^1>0$，令 $\mathbb E_{g,f}$ 表一条 $(g,f)$ 桥及其余图的归一测度。则
$$
       \boxed{\qquad
        \mathbb E\frac{X\cdot M}{|M|^\alpha}
                         =(N-\alpha)G\,\mathbb E_{g,f}|Y|^{-\alpha}.
                   \qquad}                                        \tag{3}
$$
这里 $0<\alpha<N$。固定有限图左边绝对可积。确实先给定除一枚非零磁端以外的全部自旋。余下一枚方向的条件密度有界，而要求 $|M|\le u$ 把这一方向限制在球面上直径 $O(u)$ 的区域，故小球概率为 $O(u^{N-1})$。该上界的常数允许依赖图和窗。

事实上对任意光滑实函数 $\phi$ 和每一轴 $j$ 有
$$
                   \mathbb E X^j\phi(M)=G\,\mathbb E_{g,f}
                                                        \partial_j\phi(Y).
$$
先对多项式把 $X^j$ 这一腿指定连到哪一枚同色 $M^j$，余图上的其余腿保持原样，实腿桥质量是 $G$，见[单桥与实场](../saturation/all.md#在每个格点用同一份差)。多项式及其一阶导数在有界盒内同时逼近即得。取 $\phi_j(m)=m^j(|m|^2+\epsilon)^{-\alpha/2}$ 再求和，右边被积函数为
$$
                 (N-\alpha)(|Y|^2+\epsilon)^{-\alpha/2}
                   +\alpha\epsilon (|Y|^2+\epsilon)^{-1-\alpha/2}.
$$
第一项单调趋向所需读数，给出右边负矩的有限性。两项都可由该负矩支配，于是送 $\epsilon$ 到零即得 (3)。当 $\alpha=1$，按[终窗方差上界](remaining.md#记号与结论)缩放，特别有
$$
                \mathbb E [X\cdot M/|M|]
                               \ge\frac{N-1}{\sqrt{N\mathbb E(M^1)^2}}\,G .
$$
这里允许 $g,f$ 支撑不交。所用是指定正端与相反磁端的普通桥，没将余图平均和给定路径的角平均互换。
