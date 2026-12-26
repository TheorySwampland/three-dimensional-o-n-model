# 从有孔图的浅层估计到所有半径的超三半下界

**研究推导，待复核。** 三维最近邻铁磁 XY，零场，$\beta_\chi$ 的全格自由态。记
$$
    G(x)=\langle s_0\cdot s_x\rangle,\qquad g(n)=G(ne_1),\qquad
    X_R=\sum_{x\in Q_R}G(x),\qquad
    a_R=X_R/R^3,\qquad D_R=X_R^2/R^3 .
$$
**结论。** 存在固定 $0<\tau<1/2$ 和 $c>0$，在每个整数半径 $R\ge1$ 都有
$$
   \boxed{\qquad X_R\ge c R^{3/2+\tau},\qquad
                D_R\ge c^2 R^{2\tau} .\qquad}                       \tag{1}
$$
因而 $p_-\ge3/2+\tau$。不取子列，不要求任何磁场聚点非高斯，也不要求各个临界点相同。

## 对倒数求和

由[有号最佳分区](kelvin/bond.md)、[加权板](kelvin/weighted.md)、[任意删图的共同浅层表](axis/hole.md)和[全部板同时停止](axis/mask.md)，
$$
    \sup_{|x|_\infty\ge R} G(x)
                \lesssim a_R R^{-\tau}\sqrt{D_R}.
$$
这里取[外壳估计 (1)](axis/mask.md)中的同一个 $\tau$。其由深层单访的幂降和浅层表的幂降确定。先固定格点半径取各辅助自由盒穷竭，所得上界的常数与 $R$ 无关。

置 $p=3/2+\tau$。在 $Q_{2R}\setminus Q_R$ 求和即得
$$
    0\le X_{2R}-X_R\lesssim R^{-p} X_R^2,\qquad
    0\le\frac1{X_R}-\frac1{X_{2R}}\lesssim R^{-p}.                   \tag{2}
$$
端点 $X_L\to\infty$，也可直接用[反射下界](../os/reflection.md)。在 $R,2R,4R,\ldots$ 相加得 $1/X_R\lesssim R^{-p}$，即 (1)。这一步只用端点磁化率发散，保留外壳估计的全部指数增益。

## 分离点与平面

还有
$$
   g(R)\gtrsim X_R^{-(3-p)/p},\quad
   \sum_{x\in Q_R}G(x)^2\gtrsim R^{2\tau},\quad
   \sum_{x\in Q_R,\ x_1=0} G(x)\gtrsim R^{p-1}.                       \tag{3}
$$
取 $L=\lceil(2X_R/c)^{1/p}\rceil$，则 $X_L\ge2X_R$，故由[位置比较](../infrared/scale.md)，
$X_R\le X_L-X_R\lesssim L^3g(R)$。第二式用 Cauchy。第三式可在平面内取一范数等于 $j\le R$ 的格点，二点至少为 $g(j)$，再用 $X_R\lesssim R\sum_{j\le R} jg(j)$。

## 历史量的范围

取 $3/2<\rho<p$，称 $j$ 是纪录，若 $X_{2^i}/X_{2^j}\le 2^{-\rho(j-i)}$ 于所有 $0\le i\le j$。令 $x_i=\log_2 X_{2^i}$。由[严格上幂](../large-charge/magneticpower.md)，取某个 $\lambda<2$ 使 $x_i\le\lambda i+O(1)$。则对任意 $0\le\theta<(p-\rho)/(\lambda-\rho)$，
$$
   \#\{j\in(\theta n,n]:j\text{ 是纪录}\}
       \ge c_\rho \big[p-\rho-\theta(\lambda-\rho)\big]n-O(1).
$$
确实 $\max_{i\le j}(x_i-\rho i)$ 从 $j=\lfloor\theta n\rfloor$ 到 $n$ 至少增加方括号乘 $n$ 减一常数，单步增加量有界，且只在纪录处增加。

(1) 比较的是 $R$ 与一格。它尚不给任意两个半径的 $X_r/X_R\lesssim(r/R)^\rho$。纪录本身可用来取得[原格二点局部强平方收敛](drift/record.md)，是否可同时要求非高斯仍要看[同列条件](slope.md)。
