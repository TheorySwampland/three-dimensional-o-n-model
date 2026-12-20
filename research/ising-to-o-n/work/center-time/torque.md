# 锥面上只读一条竖键的转矩

沿用[相邻锥](adjacent.md)的模型、$K=\lfloor L^\eta\rfloor$、$0<d<\eta<1$、$M=C\log^2(2L)$、$m=\lceil C_\eta\log L\log\log L\rceil$ 及递减高度。以下把单点角矩条件换成一个固定维数的读数，不再列出球谐次数。推导待复核。

## 判据

将[两端源](stepped.md#只留锥形区域)各退一格，
$$
  R_p=\frac{H^p v_{L-K-1}}{v_{L-K-1}}(X_{-K-1}),\qquad
  S_q=\frac{H^q v_{L-1}}{v_{L-1}}(X_1).
$$
零次取一。仍有 $U_{p,h}=\mathbb E(R_p\mid\mathcal F_h)$。对 $h_{k-1}$ 至 $h_k$ 间每一单步 $h\to h'$，记新露出的自旋为 $X=s_{x,t}$，旧切面上同列自旋为 $Y=s_{x,t+1}$。定义
$$
      J_{p,h,x}=
       \mathbb E\big[(R_p-U_{p,h})(Y\wedge X)\mid\mathcal F_h\big],
     \qquad (Y\wedge X)_{ab}=Y_a X_b-Y_b X_a\quad(a<b).
$$
该向量只用一条竖键的反对称二次式。$\mathcal F_h$ 及 $h_k$ 的定义见[锥形切面](stepped.md#只留锥形区域)。特别地，$Y$ 本身属于条件中。

**充分条件。** 对每个固定横向窗口，能选一个[降高顺序](adjacent.md#逐层扩大的锥)，使每个 $1\le k<K$、其中每一步以及 $p\ge1,\ q\ge0,\ p+q<m$ 都满足
$$
         \boxed{\quad
       \mathbb E[\,|S_q|\, |J_{p,h,x}|\,]\le
                 \exp[(p+q)(L^d+Mk/m)] .
         \quad}                                                       \tag{1}
$$
则普通自由柱精确中心的任一聚点沿柱方向平移不变。对三根方向都成立时，得到普通自由立方盒精确中心收敛。$C_\eta$ 与[相邻锥的判据](adjacent.md)一样取充分大。条件允许左边另乘固定多项式代价，因可把 $d$ 略增。

## 切向导数

固定一步，置 $\mathcal W$ 为旧给定域 $\mathcal F_h$ 去掉 $Y$ 的其余变量生成的域。给定 $\mathcal W$，写 $g(Y)=U_{p,h}$，$\bar g=\mathbb E(R_p\mid\mathcal W)$。在旧切面上 $Y$ 只有一个尚未给定的邻点 $X$。对单点转动 $D_{ab}=Y_a\partial_{Y_b}-Y_b\partial_{Y_a}$，
$$
                  D_{ab}g(Y)=\beta (J_{p,h,x})_{ab}.                 \tag{2}
$$
因为只须对相邻指数 $e^{\beta X\cdot Y}$ 及条件期望分母求导。所有只读给定域的权在比值中消去。$R_p$ 不读 $Y$，有限柱上导数计算可直接在条件积分内进行。特别
$\sum_{a<b}|D_{ab}g|^2=|\nabla_{S^{N-1}}g|^2$。

给定 $\mathcal W$，$Y$ 的密度有两侧固定界。故
$$
            \mathbb E[\,|g(Y)-\bar g|\mid\mathcal W\,]
               \le C\mathbb E[\,|J_{p,h,x}|\mid\mathcal W\,].         \tag{3}
$$
直接证明是先对两个独立均匀球面点的函数值之差取绝对值平均。沿它们之间长度至多 $\pi$ 的短大圆弧积分梯度；除零测的对径点外，大圆弧按相对位置取点仍均匀。故平均差至多为梯度一阶范数的 $\pi$ 倍。再用条件密度上界于两个点、下界于梯度积分，并用 (2)。

按[单点逆步](stepped.md#正交的单点增量)的记号，$d_l=\|\Pi_l[(Ca)(g-\bar g)]\|_2$。令 $d(l)$ 为 $l$ 次球谐维数。投影核的对角等于 $d(l)$，而 $Ca$ 一致有界，于是
$$
                d_l\le C \sqrt{d(l)}
                     \mathbb E[\,|J_{p,h,x}|\mid\mathcal W\,].
                                                                         \tag{4}
$$
$S_q$ 在第 $1$ 层读出，故每一步都为 $\mathcal W$ 可测。这是把右端也退一格的原因。

## 带上侧权的应用

在[相邻锥的比较](adjacent.md#本层高次部分由下一层读数控制)中将全部 $|B_q^0|$ 换成 $|S_q|$，其余不变。确实高角频尾的证明只需权为 $(\mathcal W,Y)$ 可测。两个端点上仍有
$$
       \mathbb E[|S_q|\,|U_{p,0}|]\le p!q!\, e^{3M},\qquad
       \mathbb E[|S_q|\,|U_{p,h_K}|]\le p!q!\, e^{M(K+4)} .
$$
前者在第零层和第一层用真实转移，后者用条件 Jensen 退至 $R_p$，再在 $-K-1,1$ 两层用真实转移。都对两个端向量先取绝对值，再按 $T$ 的收缩性及端部斜率估计。

因而在[该文式 (4)](adjacent.md#解出增长不等式)中，可用
$$
       \max_{h\to h'}\sum_{l\le n}\mathbb E[|S_q|d_l]
       \le C(1+n)^{C_N}
            \max_{h\to h'}\mathbb E[|S_q|\,|J_{p,h,x}|]
$$
作为低次项，由 (4) 及条件期望得到。仍取 $n=\lceil C_1 M/\log(2+M)\rceil$。多项式损失可并入该式的 $e^{C'' M}$。最后在[两层测试配对](stepped.md#与任一近处两层读数配对)中可以用 $R_p,S_q$ 代替 $B_p,B_q^0$，因为各自多走的一步将条件均值准确还原。于是原证明给出 (1) 的充分性。

这里只在每一步估计一个**条件**协方差。零场的整体正交对称性会使无条件的转矩均值为零，对 (1) 的绝对值上界没有直接帮助。

## 从下侧看同一量

还有一个不经过球谐的守恒式。给定 $\mathcal F_h$，令 $D_h=\{(x,t):t<h(x)\}$ 为下侧。对有向键 $ij$ 置
$$
        j_{ij}=\beta\,
          \mathbb E[(R_p-U_{p,h})(s_i\wedge s_j)\mid\mathcal F_h].
$$
则 $j_{ij}=-j_{ji}$，两端都已给定时为零。对每个 $i\in D_h$，
$$
               \sum_{j\sim i} j_{ij}
                    =-\mathbb E[\,D_i R_p\mid\mathcal F_h\,],         \tag{5}
$$
其中 $D_i$ 逐坐标对取与 (2) 相同的旋转。确实关于 $s_i$ 作球面积分分部，$U_{p,h}$ 只读切面，作用在局部 Gibbs 权上得到左端。$R_p$ 光滑可由在转移上保留一步作平滑得到。故 (5) 的源只在第 $-K-1$ 层。对旧切面的上述 $Y$，只有 $YX$ 这一条向下的键，流出量为 $\beta J_{p,h,x}$。整张切面的流出量和为零，因为所有下侧点同时旋转时 $R_p$ 不变。式 (5) 并未控制相反方向流量彼此抵消以前的大小。
