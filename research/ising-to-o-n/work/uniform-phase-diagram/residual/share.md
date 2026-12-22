# 有限环的两种访问和三个格向

在[有序点的布朗环汤](soup.md)中取空的普通桥表。$2\le N<\infty$，$\alpha R^2 h_R\to a\in[0,\infty)$，包括严格零场。记
$$
 a_0=\nu(X_0^2-Y_0^2)>0,\qquad
 b_x=\frac{2}{N+2n_x},\qquad p=\binom{1}{a_0/d}.
$$
$n_x$ 是点上全部配对数，含场腿。$n_x(P)$ 为闭环 $P$ 的访问数。按[两点访问](ring.md)的约定，写
$$
      v_x(P)=n_x(P)\binom{1}{b_x},\qquad
      V_P(f)=R^{-2}\sum_x f(x/R)v_x(P).
$$
记 $l_{P,j}$ 为 $l_P$ 的格边方向 $j$ 部分，$j=1,2,3$。以下为研究证明，待复核。

## 结论

对每个实光滑紧支 $f$，
$$
 \boxed{\quad
       \mathbb E\sum_P\left\{|V_P(f)-p\,l_P(f)|^2+
                        \sum_{j=1}^3|l_{P,j}(f)-l_P(f)/3|^2\right\}
                                           \longrightarrow0 .
       \quad}                                                        \tag{1}
$$
故在布朗环汤的每枚非零占用上，球面配对份额和三个格向的比例也已确定。还可读出同一有限环的两点公式
$$
 \boxed{\quad
   \frac{2}{N}R^{-1}\sum_x f(x/R)\,
             \mathbb E\sum_P v_0(P)v_x(P)^{\mathsf T}
                     \longrightarrow p p^{\mathsf T}\int f(z)G_a(z)^2\,dz .
       \quad}                                                        \tag{2}
$$
若 $N\ge3$，还有逐点取等，
$$
       \frac{2}{N}R^2 \mathbb E\sum_P v_0(P)v_{x_R}(P)^{\mathsf T}
                        \longrightarrow p p^{\mathsf T}G_a(z)^2 ,
                   \qquad x_R/R\longrightarrow z\ne0 .              \tag{3}
$$
这排除了[原下界 (1)](ring.md#定理)容许的附加正谱。两分量的 (2) 不用该下界。

## 一　只用原图一个横色

给每枚有限环独立均匀赋实色，所有红图用 $X$，固定一个横色 $Y$。先在原场图上读 $Y$。对任意一组实常数 $c_*,c_1,c_2,c_3$，取
$$
        A(P)=c_* V_P(f)_2+\sum_j c_j l_{P,j}(f),\qquad
                   c_* a_0+\tfrac d3\sum_j c_j=0 .
$$
记 $\chi_P$ 为环色。由[局部二次极限 (1)](../ordered/hessian.md)，下式中心化后在二阶均方趋零，
$$
       R^{-2}\left(c_*\sum_x f(x/R)Y_x^2
                    +\beta\sum_{b=xy} c_{j(b)} f_b Y_xY_y\right).
$$
确实一次系数为零，二次 Hessian 分别是 $2a_0 e_Y e_Y^{\mathsf T}$ 和 $2d e_Y e_Y^{\mathsf T}/3$，因而也相消。$e_Y$ 在这里是横向坐标列。

同一方差结论适用于
$$
      S_Y=c_* R^{-2}\sum_x\frac{f(x/R)}{N+2n_x}
                   +\sum_{P:\,\chi_P=Y} A(P).
$$
在[单点分份 (2)](site.md#一单点矩阵的精确展开)中，给定图和颜色的 $Y$ 单点份额的均值为 $(1+2n_{x,Y})/(N+2n_x)$，且各点的额外随机数独立，故换成条件均值只少掉 $O(R^{-1})$ 方差。键上对各 $Y$ 边强作对数微分，二阶只多出同边的 $O(R^{-1})$ 项，混合微分没有额外项。于是 $\operatorname{Var} S_Y\to0$。给定无色图，条件方差为
$$
                      \frac{N-1}{N^2}\sum_P A(P)^2 .
$$
对满足约束的有限组基向量使用这个估计，就得到 (1) 中第二坐标及方向各项。第一坐标只需把每次经过边的一半给各端，误差绝对值之和在二阶范数为 $O(R^{-1})$，由局部副本矩及中点二阶误差得到。

## 二　从窗到位置

由 (1)、[平方和及小量控制](soup.md#二没有额外的平方质量)和参考环迹公式的极化，
$$
    \frac2N\mathbb E\sum_P V_P(g)V_P(f)^{\mathsf T}
                \to p p^{\mathsf T}\iint g(y) f(x) G_a(x-y)^2\,dx\,dy.
$$
对非负窗，各矩阵元都是正测度积分，故可用紧支连续的两变量测试。令测试为 $g(y)f(x-y)$ 且 $\int g=1$，按平移不变性即得 (2)。

对 $N\ge3$，由[横向色差恒等式 (2) 和上界 (3)](ring.md#一用横向色差计访问)和该文第二节的反射差分，(3) 左侧在离零紧集局部一致相对紧。其分布极限已由 (2) 唯一确定，所以得到 (3)。该处只需 $R^2 h_R$ 有界，不需要 $\alpha R^2 h_R$ 在每一个 $R$ 都恰等于 $a$。
