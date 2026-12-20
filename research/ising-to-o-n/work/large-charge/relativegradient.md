# 任意方向的相对二点差分与远端有效半径

**研究稿，待复核。** 取三维最近邻铁磁 XY，零场，自由盒先穷竭，$\beta=\beta_\chi$。记 $G(x)=\langle s_0\cdot s_x\rangle$，$g(n)=G(ne_1)$，$|x|=|x|_\infty$，$Q_n=\{x:|x|\le n\}$。不假设四点 Wick 分解、二点倍增或幂律。置
$$
       h_n=1+\log\frac{g(\lfloor n/4\rfloor)}{g(6n)}
               \qquad(n\ge1).
$$
则 $1\le h_n\le C\log(2+n)$，并且
$$
 \boxed{\quad
    |\log G(x)-\log G(y)|\le C h_n^2\,|x-y|/n
   \quad (x,y\in b+Q_{\lfloor n/4\rfloor},\ |b|=n).
 \quad}                                                             \tag{1}
$$
特别地，任一方向，$|v|=o(n/\log^2 n)$ 时 $G(b+v)/G(b)\to1$。若 $G(b)\ge\kappa X_n/n^3$，$X_n=\sum_{Q_n}G$，由轴向对数凸性 $h_n\le C_\kappa$。常数对位置与方向一致。

这给[独立重配链 (1)](densityfree.md)中新的可用半径。该文两条独立单荷加真空重配链从同一个原点出发，端点为 $b,c$，在 $Q_R$ 共同访问 $N_R$ 个不同点。记 $\mathcal B_R=\sum_{Q_R}G^2$。现在可取
$$
 \begin{gathered}
    L_b=c_0 |b|/h_{|b|}^2,\quad L_\infty=\infty,\quad
    1\le R\le\min(L_b,L_c),\quad 0<t\le1/2,\\
    \Pr\{N_R\le t\mathcal B_R\}\le C/\log(1/t),\qquad
    \Pr\{N_R\ge t^{-1}\mathcal B_R\}\le C t^2 .                     \tag{2}
 \end{gathered}
$$
这里 $c_0>0$ 足够小。先前半径正比于 $|b|G(b)/g(\lfloor |b|/4\rfloor)$。新的统一保证是端距除以至多对数平方，两个版本可按端点各自择优。

## 一侧有界的插值

用[坐标单调性、位置比较及临界下界](../infrared/scale.md)，逐坐标增加绝对值不会增加 $G$，且 $G(x)\ge g(|x|_1)\gtrsim(1+|x|)^{-2}$。这已证明 $h_n$ 的对数上界。若 $G(b)\ge\kappa X_n/n^3$，则 $g(\lfloor n/4\rfloor)\le C X_n/n^3\le C_\kappa g(n)$，凸函数 $\log g$ 后续割线斜率不减，故 $g(6n)\gtrsim_\kappa g(n)$。

取 $3n/4\le |u|\le5n/4$ 的格点，取任一坐标单位向量 $e$ 的符号使 $|u_j+t e_j|$ 对 $t\ge0$ 逐坐标不减。选达到最大坐标的方向为时间并翻正，以 $s=|u|$ 记时间坐标，$w$ 记横向坐标。在[联合谱锥 (1)](../ward/flux/cone.md)中取单点自旋的谱测度 $\nu$，按点积归一。令
$$
    F(z)=\int e^{-sE+\mathrm i p\cdot w}
            \exp\big[z(-e_{\rm time}E+\mathrm i p\cdot e_\perp)\big]
           \,d\nu(E,p).
$$
零转移谱点的被积函数取零。$|p|_\infty\le C E$ 保证存在模型常数 $\rho>0$，在 $|z|\le 2\rho n$ 的邻域内 $F$ 解析，且
$$
 |F(z)|\le g(\lfloor n/4\rfloor)=:U,\qquad
 F(k)=G(u+ke)\le G(u)\quad(0\le k\le \rho n,\ k\in\mathbb Z).
$$
第一界用时间指数扣除复位移后尚余至少 $n/4$。第二界只在整数点使用。令 $m=\lfloor\rho n\rfloor$，取 $d=\lceil C_1 h_n\rceil$，截取 $F$ 在零的 $d$ 次 Taylor 多项式 $P$。Cauchy 估计和几何级数给
$$
 \sup_{[0,m]}|F-P|\le C U 2^{-d},\qquad
 \sup_{[0,m]}|F'-P'|\le C(d+1)U2^{-d}/n.
$$
取固定 $C_1$ 充分大，两式右端分别不超过 $g(6n)$ 和 $g(6n)/n$。因此格点上 $|P(k)|\le2G(u)$。

为说明从格点转至实区间的代价，任意次数不超过 $d$ 的复多项式在 $[-1,1]$ 右端有 $|P'(1)|\le d^2\sup|P|$。确实，以 $\cos(j\pi/d)$ 为节点，Lagrange 基函数在 $1$ 的导数符号为 $(-1)^j$，由乘积式直接可见。绝对值和因而等于插值数据 $(-1)^j$ 对应的多项式在 $1$ 的导数，即 $\cos(d\arccos x)$ 在 $1$ 的导数 $d^2$。左端由反射。在 $[0,m]$ 内任一点取其作为端点的较长子区间，得到
$$
  \sup_{[0,m]}|P'|\le(4d^2/m)\sup_{[0,m]}|P|.
$$
对充分大的 $n$，$4d^2/m\le 1/2$。取最近整数点比较可得 $\sup_{[0,m]}|P|\le4G(u)$。连同导数余项，得
$$
     |G(u+e)-G(u)|\le C h_n^2 G(u)/n .
$$
既然 $h_n^2/n\to0$，取对数即得一步界。任一盒内邻边均可从绝对坐标较小的一侧应用，连接 $x,y$ 的坐标路留在原盒，步数至多 $3|x-y|$。有限多个小 $n$ 用严格正性吸收。这证明 (1)。

## 共同访问

在 $|x|,|y|\le4L_b$ 时，用 (1) 并取 $c_0$ 足够小，$w_b(x)=G(b-x)/G(b)$ 满足
$$
        1/2\le w_b(x)\le2,\qquad
        |w_b(x)-w_b(y)|\le C |x-y|/L_b .
$$
这恰是[重配链跨壳协方差 (4)](densityfree.md)对每个端点唯一需要的移动界。该文 (5)–(8) 的近壳二访、远壳平移后减乘积及按泡图对数增量加权均原样适用，给出 (2)。若某端另用该文的旧半径，仍有相同的两条移动界。

临界性用于把 $h_n$ 控制在对数级，从而能在同一个实区间上吸收多项式的格点误差。解析性本身只给绝对误差。此处在向外的整段上使用单调性，再以多项式的端点导数控制第一步，故避免了把绝对误差除以可能很小的斜向值。
