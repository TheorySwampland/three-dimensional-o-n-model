# 一根实轴也能承载全部体化学势

**研究推导，待复核。** 令 $N\ge2$ 是有限整数，在三维最近邻零场模型的偶周期长方图上，时间周期为 $T$，体积为 $V$。沿用[三分量单色圈](../../../ising-to-o-n/work/continuity/third-loop.md#一每个圈都定向)和[配对图的分色](../center/loop.md#分量次数与配对图)。这里给出对逐点半径记录一致的比较，同时保留不同颜色的不同化学势。

## 逐色定向

固定半径 $0\le r_i\le1$，取 $N$ 分量单位球面，普通无向键强 $\beta r_i r_j$。在实配对展开中，每条闭圈 $\ell$ 独立均匀选颜色 $1,\ldots,N$，再任取一个定向。记 $w_\ell$ 为时间正向步数减去反向步数，则 $w_\ell\in T\mathbb Z$。对实表 $\lambda=(\lambda_1,\dots,\lambda_N)$ 定义
$$
       B_r^{(N)}(\lambda)
        =\log\mathbb E_r\prod_\ell
              \left[\frac1N\sum_{a=1}^N
                                \cosh(\lambda_a w_\ell)\right] .
$$
记 $a_{r}^{(N)}(v)$ 为一个实际平面在所有正向时间键上施加纯虚偏移 $-\mathrm i v$ 的对数配分增量。圈上的转动收缩为迹，故
$$
                  a_r^{(N)}(v)=B_r^{(N)}(v,v,0,\ldots,0).
$$
在所有 $r$ 上一致地有
$$
      \boxed{\qquad
          \left|B_r^{(N)}(\lambda)-
                a_r^{(N)}(\|\lambda\|_\infty)\right|
                     \le C_{N,\beta}\frac VT
                     \qquad(\|\lambda\|_\infty\le1).
             \qquad}                                               \tag{1}
$$
因此在 $r_i=1$ 时先送时间周期趋于无穷，再送正方截面宽度趋于无穷，$V^{-1}B_r^{(N)}(\lambda)$ 的极限就是[单平面体增压](../../../ising-to-o-n/work/continuity/density-energy.md) $g(\|\lambda\|_\infty)$。这包括只用一个颜色。偏移完全相同的两个颜色才对应球面旋转平面，单个颜色的定义依赖配对。

设总边副本数为 $U$，$v=\|\lambda\|_\infty$。当 $w_\ell\ne0$ 时，$N$ 项的平均在 $\cosh(vw_\ell)/N$ 和 $\cosh(vw_\ell)$ 之间，否则恒等于一。非零绕圈数至多 $U/T$。在任何所用表的倾斜律下，均有
$$
                  \log\mathbb E_{\lambda,r} e^U\le C_{N,\beta} V .
$$
确实配分分母可保留空图，分子中每条圈的权至多按其长度逐步乘 $e$，连同 $e^U$ 一共只需把全部耦合放大 $e^2$ 倍。用有界实作用估计即可。把 $(\log N)/T$ 缩入指数，用对数矩母函数的凸性，得到单侧上界，再交换两份表。若 $(\log N)/T>1$，直接把每步放大倍数改为 $N e$ 即可。这给出 (1)，也允许时间上的半径任意不齐次。

## 一维与二维块

对零场 Ising 图，键强 $\beta x_i x_j$，$0\le x_i\le1$。按实指数展开取偶度无向图。给定重数，在每点独立均匀选配对。定义
$$
               b_v(x)=\log\mathbb E_x^{(1)}
                           \prod_\ell\cosh(v w_\ell).
$$
特别 $b_v(x)\ge0$。取 $N$ 维模型中的全部绝对分量表 $x^{(a)}_i=|s_i^a|$，让 $\mu$ 为其零场边缘。则
$$
         B_1^{(N)}(\lambda)=
             \log\mu\exp\left(\sum_a b_{\lambda_a}(x^{(a)})\right).
                                                                    \tag{2}
$$
下标 $1$ 表示原球面所有半径为一。更一般地，任意若干对不重叠且偏移相同的颜色可先并成一个圆周，再只读该圆周的平方半径表 $w$，相应的两项换为圆周增压 $a_v(w)=a_{\sqrt w}^{(2)}(v)$。这是给定全部块半径后各块方向独立，按[分量次数公式](../center/loop.md#分量次数与配对图)拣出一维块和二维块时得到的同一个配对律。

有一个有用的条件化形式。在一张给定平方半径 $w$ 的普通圆周上，读两根绝对坐标 $x,y$，故 $x_i^2+y_i^2=w_i$。记期望为 $E_w$。由 (1)、(2) 有
$$
      a_v(w)=\log E_w e^{b_v(x)+b_v(y)},\qquad
      0\le a_v(w)-\log E_w e^{b_v(x)}\le C_\beta V/T .              \tag{3}
$$
从而在这份分割律上按 $e^{b_v(x)}$ 归一倾斜后，另一根轴的 $b_v(y)$ 的均值至多为 $C_\beta V/T$。在未倾斜的律下有 $2E_w b_v(x)\le a_v(w)$，没有得到反向界。尤其不能将 (3) 中的对数移入期望。
