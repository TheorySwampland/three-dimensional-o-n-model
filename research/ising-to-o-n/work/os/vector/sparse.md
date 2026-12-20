# 局部纵轴权的远距离剪切不等式

采用[横向向量空间](vector.md)中的三维有序纯态，$N\ge5$。记 $K_{ij}=\nu(Y_iY_j)$，$K=K_{00}>0$。固定有限种读数
$$
       U_\alpha^Y=Y_{j_\alpha}P_\alpha(X),\qquad
       U_\alpha^Z=Z_{j_\alpha}P_\alpha(X),
$$
其中 $P_\alpha$ 是 $j_\alpha$ 附近固定窗的纵轴多项式，可为常数。下标包含任意平移位置。在一列有限实权 $w_\alpha$ 下，记 $U^Y=\sum_\alpha w_\alpha U_\alpha^Y$，$U^Z$ 类似。设
$$
 \begin{gathered}
       \min_{w_\alpha\ne0}|j_\alpha|\to\infty,\qquad
       T=\sum_\alpha |w_\alpha|K_{0j_\alpha}=O(1),\\
       \max_\alpha |w_\alpha|K_{0j_\alpha}=o(1).
 \end{gathered}                                                       \tag{1}
$$
重复标签只按固定有限种计数。则
$$
 \boxed{\quad
    \nu(Y_0 Z_0 U^Y U^Z)+
       \frac{\operatorname{Cov}(X_0,Y_0 U^Y)^2}{2K}
       \ \le\ \nu(Y_0 U^Y)^2+o(1).
 \quad}                                                               \tag{2}
$$
没有要求各个平移位置的距离彼此可比。特别适用于若干组 $R^{-2}f(i/R)$ 权的任意固定线性组合，各组可用不同趋于无穷的尺度。在此应用中可以保留靠近零的权，只需先去掉一个缓慢增长的小球。下述逐项界使这一修改代价趋零。

## 逐项控制与随机选点

令 $k_\alpha=K_{0j_\alpha}$。给定除 $Y,Z$ 外的全部分量及其绝对值，两符号系在正场逼近上是独立的零场 Ising。因此可将任意 $P_\alpha$ 在相应有符号积分中换成绝对值上界，得
$$
 \begin{split}
 |\nu(Y_0 U_\alpha^Y)|+
   |\operatorname{Cov}(X_0,Y_0 U_\alpha^Y)|&\le C k_\alpha,\\
 |\nu(Y_0 Z_0 U_\alpha^Y U_\beta^Z)|
                        &\le 2 C k_\alpha k_\beta ,
 \end{split}                                                         \tag{3}
$$
第二项还用了[剪切矩阵](ray.md#剪切矩阵)。由正的横向振幅和[二点逐点收敛](vertex.md#三点函数的形状)，在原态下
$K_{ij}\asymp(1+|i-j|)^{-1}$。短距离的严格正性也可直接保留一条有限的完成路径。

若 $T\to0$，式 (2) 立即成立。否则可沿需要检验的子列设其一致离零。固定整数 $n\ge2$，按概率 $|w_\alpha|k_\alpha/T$ 独立选 $n$ 个标签。记选出的点为 $j_a$，将相应 $k_\alpha,P_\alpha$ 简写为 $k_a,P_a$，取
$$
             d_a=\frac{T\operatorname{sgn} w_\alpha}{n k_a}.
$$
每一项 $d_a U_\alpha^Y$ 的选点期望为 $U^Y/n$。由 (1)，当 $n$ 固定时，可以要求任意两个选点之间的距离趋于无穷大，只损失趋零的概率。以下先在这些分离的点位上证明
$$
 \nu(Y_0 Z_0 \widetilde U^Y\widetilde U^Z)+
       \frac{\operatorname{Cov}(X_0,Y_0\widetilde U^Y)^2}{2K}
      \le \nu(Y_0\widetilde U^Y)^2+C T^2/n+o_n(1),                  \tag{4}
$$
其中 $\widetilde U$ 为按 $d_a$ 求和的读数，$o_n(1)$ 先在 $n$ 固定时趋零，$C$ 则与 $n$ 无关。再按标签取期望，由 (3)，每个二次式的对角项至多 $C T^2/n$，非对角项恰给原二次式乘 $1-1/n$。坏点位的代价也由 (3) 控制。最后送 $n\to\infty$ 即得 (2)。

## 纵轴的有限观测

固定分离的一组点。给定自旋，在各个选点窗独立记录有限多个符号，允许重复位置。位于 $z$ 的符号 $\epsilon$ 概率为
$(1+\delta\epsilon X_z)/2$，$0<\delta<1$ 固定。可选只依赖其窗记录的有界实数 $h_a$，使
$$
                        \mathbb E(h_a\mid s)=P_a(X).
$$
确实各次幂用对应个数的独立符号乘积，再以 $\delta$ 的相应次幂除即可，线性组合处理多项式。各 $|h_a|$ 由固定的有限种读数一致控制。写 $\mu$ 为全部记录后的自旋律，$K^\mu$ 为其横向核。因各个似然是严格正、仅在 $X$ 坐标上的仿射权，乘积对数凹，[剪切的二次比较](deficit.md#同一个平方根控制两个偏差)仍逐记录成立。令 $b_a=d_a h_a$、
$Y_b=\sum_a b_a Y_{j_a}$，$Z_b$ 同例，得
$$
      \mu(Y_0 Z_0Y_b Z_b)
     +\frac{\operatorname{Cov}_{\mu}(X_0,Y_0Y_b)^2}
                     {2K_{00}^\mu}
               \le \left(\sum_a b_a K^\mu_{0j_a}\right)^2 .           \tag{5}
$$
特别地未在微观图上把 $Y_iP(X)$ 当成线性场使用。

对第一项平均，非对角项正好给原律的对应项，因不同记录条件独立。对角项用有界 $h_a$、给定横向符号之外变量后的非负性和 (3)，代价为 $O(T^2/n)$。对第二项用加权 Cauchy，并且 $\mathbb E K_{00}^\mu=K$。下文将证明
$$
 \begin{split}
 \mathbb E\operatorname{Cov}_{\mu}(X_0,Y_0Y_b)
                      &=\operatorname{Cov}(X_0,Y_0\widetilde U^Y)+o_n(1),\\
 \mathbb E\left(\sum_a b_a K^\mu_{0j_a}\right)^2
                      &=\nu(Y_0\widetilde U^Y)^2+O(T^2/n)+o_n(1).
 \end{split}                                                         \tag{6}
$$
这就得到 (4)。

## 远点的相对误差

记 $\mu_a$ 为只保留第 $a$ 个窗的记录所得的后验。对每个固定 $n$，一致于所有记录有
$$
           K^\mu_{0j_a}= K^{\mu_a}_{0j_a}+o_n(k_a).                    \tag{7}
$$
事实上任意子集的仿射权已使各横向核至多为原核乘 $C_n$，用给定横向绝对值与其余投影后的符号正性即可。现在只增加另一个窗内的一个仿射因子。按[三点比较 (1)](escape.md#逐点的响应界)，该改动使目标二点改变至多
$$
                C_n\sqrt{k_a K_{0z}K_{zj_a}} .
$$
该比较允许此前的对数凹纵轴权，因它只用一次附加的横轴仿射因子。除以 $k_a$ 后，平方受
$$
           C_n\frac{1+|j_a|}{(1+|z|)(1+|z-j_a|)}
             \le C_n\left(\frac1{1+|z|}+\frac1{1+|z-j_a|}\right)
$$
控制，故趋零。逐次增加这些因子即得 (7)。

同样 $\mu(X_0)=m+o_n(1)$，可逐步用普通协方差支配。取平均时
$\mathbb E\mu(X_0 Y_0 Y_b)=\nu(X_0Y_0\widetilde U^Y)$，
$\mathbb E\mu(Y_0Y_b)=\nu(Y_0\widetilde U^Y)$，而
$\mathbb E|\mu(Y_0Y_b)|\le CT$，证明 (6) 首式。对第二式先用 (7) 换成各自 $\mu_a$。各
$h_a K^{\mu_a}_{0j_a}/k_a$ 有与 $n$ 无关的统一界。不同窗的函数经观测平均后只涉及原态下两窗的相关，依[最大相关](../../continuity/maximal.md)趋于乘积。一次平均恰为
$\nu(Y_0 U_\alpha^Y)/k_a$。对角项和乘积中相应的对角和至多 $C T^2/n$，即得 (6) 第二式。

因此在远距的两条外腿上可以同时加入有符号、带任意局部纵轴多项式的读数，同时保留原来的常数一剪切二次型。这是大尺度结论；有限间距时 (7) 的相对误差不再可忽略。
