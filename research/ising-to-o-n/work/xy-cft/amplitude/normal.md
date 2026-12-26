# 六种法向的整面小量与角流全分量点态估计

**研究推导，待复核。** 采用[触面迹零速度](speed.md)的三维最近邻临界零场自由 XY。记 $G(x)=\langle s_0\cdot s_x\rangle$，$g(r)=G(re_1)$，$X_R=\sum_{|x|_\infty\le R}G(x)$。$J_i(x)$ 是物理整数流在 $x\to x+e_i$ 上的净流，$L_{ij}(x)$ 是 $J_i(x),J_j(0)$ 的协方差。对 $r=2^j$ 写
$$
           D_r=\sup_{r\le|x|_\infty<2r}\max_{i,k}|L_{ik}(x)|.
$$
则不需任何全格距假设，有
$$
    \boxed{\qquad
       \sum_{r\le R,\ r\ {\rm 二进}} r^5 D_r=o(X_R),\qquad
                 D_R=o(X_R/R^5).
    \qquad}                                                       \tag{1}
$$
第二式可将 $D_R$ 按相同定义延至任意整数 $R$。保留第一式能在普通二点无固定幂律时避免跨壳的对数损失。

## 坐标面与对角面

令 $n$ 取带号坐标向量和两个不同带号坐标向量之和，$S=\{x:n\cdot x=0\}$，$\vartheta$ 为关于 $S$ 的反射。取
$$
          V_n=\{u=\pm e_i:n\cdot u=1\}.
$$
$J_{-e_i}(x)=-J_i(x-e_i)$。对 $n\cdot x\ge0$ 的点定义折叠向前流
$$
     A_n(x)=\sum_{u\in V_n}
                  [J_u(x)+J_{-\vartheta u}(\vartheta(x+u))].
$$
映射 $u\mapsto-\vartheta u$ 置换 $V_n$。对于 $n\cdot x=t>0$ 和 $z\in S$，取反射对称的自由盒穷竭。反射及平移不变性给
$$
  \begin{aligned}
   \mathbb E A_n(x)A_n(z)
      &=2\sum_{u,v\in V_n}
                  \mathbb E J_u(x)[J_v(z)+J_v(z-v)]\\
      &=4\,n^{\mathsf T} L(x-z)n
             +O((1+|x-z|_\infty)^{-4}).
  \end{aligned}                                                       \tag{2}
$$
第二行用[反射正则化 (3)](../../infrared/decay.md#空间正则化)的零阶谱界情形，负向边和相邻起点的改动均至多两步。

由[触面迹的短段净位移](speed.md#短段净位移)，
$$
       \sum_{n\cdot x=t}|n^{\mathsf T}L(x)n|
             =o(G(2tn/|n|_2^2)) .                                   \tag{3}
$$
说明推广中的改动。取 $n\cdot x_0=t$，在 $x_0+Q_H$ 平均 $A_n(x)$，外端配 $\sum_{z\in S} f(z) A_n(z)$，$|f|\le1$ 有限支撑。折叠图的内边正向高度增量仍为一，沿同一条触面迹累加的位移改为 $n\cdot(X_{j+1}-X_j)$。平步不贡献。切根公式在每点完全相同，所插物理源的间距变为 $2(n\cdot x)n/|n|_2^2$。两端各自反射仍只用立方对称，局部极限的和方向仍有零速度。在固定 $H$ 上用[固定平移比](../../xy-threshold/separation.md#二点的固定平移和好壳)统一所有起点。式 (2) 的误差及去掉平均的误差对 $S$ 求和至多 $C H/t^2$，由[浅层下界](../drift/shallow.md)为上述单位的小量。$x_0-z$ 随 $z$ 遍历整个 $t$ 层，于是得到 (3)。

## 先看对角元

以下尺度均可在固定常数倍之间扩大，记
$$
      D_r^*=\max_{2^{-a}r\le l\le2^a r}D_l
$$
取二进 $l\ge1$，$a$ 为足够大的固定正整数。由同一[反射差分证明](../../infrared/decay.md#空间正则化)，对 $|x|_\infty\asymp r$ 和任一坐标一步有
$$
                   |\nabla L_{ik}(x)|\le C D_r^*/r .                 \tag{4}
$$
因为反射内积中分摊平移后，所用两项反射平方的边距都介于 $cr$ 和 $Cr$。此处只需有限个固定倍率。

设 $|x|_\infty\asymp r$，$|n\cdot x|\ge c r$。改变 $n$ 的整体符号使高度为正。对 $n^{\mathsf T} L(x)n$ 在同一层、距 $x$ 不超过 $\delta r$ 的点平均。由 (3)、(4)，
$$
          |n^{\mathsf T}L(x)n|
        \le C\delta^{-2}r^{-2}\, e_r+C\delta D_r^*,
       \qquad e_r=o(g(\lfloor c' r\rfloor)).                         \tag{5}
$$
这里 $0<\delta<1/16$ 固定，$e_r$ 是所有有关法向、高度的整面绝对和最大值，用了 $G(z)\le g(|z|_\infty)$。$c'>0$ 只取决于所用固定倍率。

若 $|x_i|\ge |x|_\infty/4$，直接用 $n=e_i$。否则取 $|x_j|=|x|_\infty$，三个法向 $e_j,e_j+e_i,e_j-e_i$ 均满足条件，后两式相加再减去两倍第一式即得 $2L_{ii}(x)$。所以 (5) 控制任意对角元。对任意两枚相距 $\asymp r$ 的键，按最大分离坐标在两起点中间反射，对实角流用 Cauchy。两个反射平方分别是同方向键的关联绝对值，间距仍 $\asymp r$。相离键上实角流关联恰为相位 Hessian 的负值。故 (5) 也控制 $D_r$，只须事先把 $a$ 选得足够大。

## 求和吸收

置 $Y_N=\sum_{1\le r\le 2^N}r^5D_r$，仍在二进尺度求和。由位置比较，
$$
     \sum_{r\le R}r^3g(\lfloor c'r\rfloor)\le C X_R
$$
因为可在半径 $c'r/4$ 的一组互不相交壳上用 $G(z)\ge g(|z|_1)$。缩小 $c'$ 使所有壳在 $Q_R$ 内。因此 $\sum_{r\le R}r^3 e_r=o(X_R)$。将 (5) 从充分大半径起乘 $r^5$ 求和，得
$$
                Y_N\le C_\delta+o_\delta(X_{2^N})+C\delta Y_{N+a}.
$$
由[滑动红外](../../infrared/scale.md)，$X_{2^{N+ja}}\le C4^{ja}X_{2^N}$。又由零阶点态界 $Y_N\le C4^N$。取 $C\delta\,4^a<1/2$，迭代并用 $X_{2^N}\to\infty$ 即得 (1)。
