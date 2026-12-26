# 小时间圈同时占两片的质量可以任意小

**条件定理，研究推导待复核。** 取三维最近邻 XY 在 $\beta_\chi$ 的零场自由态。固定一只宏观立方盒 $D$，$D_R=RD\cap\mathbb Z^3$。考察两份真空的[单层配对](../current/background.md#只删一个角层)，各点的 $\alpha$ 配对和余量按参数全一分单位时间。写 $T_i(\Gamma)$ 为一条 $\alpha$ 圈在 $i$ 用掉的时间，$T_i^0$ 为余量。只用真空初态，尚未执行删除。记 $X_R$ 为全格普通点积盒和，$a_R=X_R/R^3$，置
$$
        l_\Gamma(A)=\frac1{X_R}\sum_{i\in A}T_i(\Gamma),\qquad
        l_\Gamma=l_\Gamma(D_R),\qquad l_i^0=T_i^0/X_R .
$$

假定这一列磁场在上述盒单位下有四点 Wick 极限，且定标二点平方在每只固定盒有界，
$$
       \sup_R\frac1{R^3}\sum_{j\in Q_{M R}}
                        (G(j)/a_R)^2<\infty
             \qquad (M<\infty).                                    \tag{1}
$$
允许二点的平方在原点有接触质量。任选两个格点集 $U_R,V_R\subset D_R$，可随 $R$ 改变，只须彼此相距至少 $cR$、$c>0$ 固定。则对每个 $\epsilon>0$，存在 $\delta,\eta>0$、$B<\infty$，在一切充分大 $R$ 上有
$$
  \boxed{\quad
     \Pr\left\{
        \sum_{\Gamma:l_\Gamma\le\delta}
                         l_\Gamma(U_R)l_\Gamma(V_R)\le\epsilon,\quad
                  \sum_\Gamma l_\Gamma^2\le B\right\}\ge\eta .
         \quad}                                                     \tag{2}
$$
可用足够大的有限自由盒，在每个尺度先取穷竭下极限。这里是**有正概率**，没有断言期望趋零。$\eta$ 可依赖 $\epsilon$。若平方质量在原点也一致可积，(2) 的第一项可加强为 $\sum_{\Gamma:l_\Gamma\le\delta}l_\Gamma^2\le\epsilon$。

## 交叠的特征函数

取两份独立磁场，记实坐标为 $X_i,Y_i$ 和 $X_i',Y_i'$。对固定格上子盒 $A$ 写
$$
             W_R(A)=X_R^{-1}\sum_{i\in A}(X_iX_i'-Y_iY_i').
$$
这里带点名的 $X_i$ 是第一分量。由于单点读数是 $\cos 2\alpha_i$，按[共同重图的实色时间](component.md#共同重图)只保留 $\alpha$ 层的配对即可得联合分布
$$
       W_R(A)\ \stackrel{\rm law}=
             \sum_\Gamma \xi_\Gamma l_\Gamma(A)
                      +\sum_{i\in A} b_i l_i^0 .
$$
给定全部无色圈与时间，各 $\xi_\Gamma$ 为独立公平符号，$b_i$ 独立服从 $[-1,1]$ 的反正弦律且独立于符号。确实另一层的圈求和与均匀定向给出相同权，$T_i^0$ 留给两实色的差正是 $b_iT_i^0$。特别
$$
       \mathbb E\,e^{it W_R(D_R)}
        =\mathbb E\prod_\Gamma\cos(t l_\Gamma)
                           \prod_{i\in D_R} J_0(t l_i^0),           \tag{3}
$$
$J_0$ 为普通零阶 Bessel 函数。

任取子列，按[纯交叠的矩极限](../recurrent/bubble.md#没有外腿的重叠矩)及 (1) 可再选子列，使在有限个宏观子盒上 $W_R$ 联合收敛至
$$
             W=Z_1 Z_1'-Z_2 Z_2' + \sigma\,\mathcal W .
$$
四个 $Z$ 是独立同分布的实高斯场，协方差为单色磁场极限核 $C$，各个乘积由二阶均方定义，$\mathcal W$ 为独立标准实白噪声。$\sigma^2$ 是两份单色平方接触质量之和。亦有任意固定阶矩收敛。子盒取半开边界，以便分片，格点取整差由 (1) 及平移不变性忽略。

$C$ 限制到 $D$ 是 Hilbert–Schmidt 算子，记非零特征值为 $\lambda_j$。上式中 $Z_1 Z_1'(D)$ 指在 $D$ 上积分两场的乘积，可用正交基写为 $\sum_j\lambda_j g_j g'_j$，两列都是独立标准实高斯。故
$$
       \phi(t)=\mathbb E e^{itW(D)}
          =e^{-t^2\sigma^2 |D|/2}
                         \prod_j(1+t^2\lambda_j^2)^{-1}>0,\quad
       -\log\phi(t)=t^2\sigma^2 |D|/2+o(t^2)\qquad(t\to\infty).
                                                                    \tag{4}
$$
最后一步用 $\log(1+t^2\lambda_j^2)/t^2\le\lambda_j^2$ 及支配收敛。这也给固定盒极限的矩确定性，因为在原点附近有真指数矩。

## 留下白接触的费用

固定 $t>0$，设 $\delta=1/t$。定义
$$
       B_\delta=\sum_{l_\Gamma\le\delta} l_\Gamma^2
                                  +\frac12\sum_{i\in D_R}(l_i^0)^2.
$$
对任意 $|u|\le1$，$|\cos u|\le e^{-u^2/2}$ 且 $|J_0(u)|\le e^{-u^2/4}$，后式也由交错级数的前三项得到。$X_R\to\infty$，故 (3) 右边的绝对值至多为 $\mathbb E e^{-t^2 B_\delta/2}$。记 $b=\sigma^2|D|$，按 (4) 先取足够大的固定 $t$ 使 $\phi(t)>2 e^{-t^2(b+\epsilon)/2}$。得到
$$
                  \liminf_R\Pr(B_\delta\le b+\epsilon)
                                  \ge\phi(t)/2>0 .                  \tag{5}
$$
若 $b=0$，已有小圈平方和所需的正概率。又 $\mathbb E\sum_\Gamma l_\Gamma^2\le\mathbb E W_R(D_R)^2=O_D(1)$，故总量的限制可用 Markov 不等式补上。

若 $b>0$，把 $D$ 分成网格小盒 $C$，边长至多 $h$。以 $C_R$ 表其格点。先送 $R$ 再送 $h\downarrow0$，有
$$
               \sum_C W_R(C_R)^2\longrightarrow b
                                    \quad\text{二阶均方}.           \tag{6}
$$
确实极限中白噪声部分的平方和均值为 $b$，方差为 $2\sigma^4\sum_C |C|^2$。二次场部分的平方和均值为 $2\sum_C\int_{C^2} C(x,y)^2\,dx\,dy$，这里积分中的 $C(x,y)$ 表协方差核；由局部可积性趋零。二次高斯读数的四阶范数至多为二阶范数的常数倍，可由 Wick 或超可积性得出，故这部分平方和在二阶均方下也趋零。交叉项用 Cauchy 即可。所有有限格点估计只在固定划分上传递。相同证明还给
$$
                 \sum_C\mathbb E W_R(C_R)^4\longrightarrow0 .
$$

将 (6) 左侧先给定无色圈与时间取条件均值，仍有相同集中，即
$$
       \sum_{\Gamma,C} l_\Gamma(C_R)^2
                          +\frac12\sum_{i\in D_R}(l_i^0)^2
                    \longrightarrow b .
$$
可删去这里面 $l_\Gamma>\delta$ 的圈。事实上由条件符号的四阶展开，
$\mathbb E\sum_{\Gamma,C}l_\Gamma(C_R)^4\le\sum_C\mathbb E W_R(C_R)^4$，故最大一项趋零。大圈的总时间至多 $\delta^{-1}\sum l_\Gamma^2$，依概率紧。两者相乘知这些圈的胞内平方和依概率趋零。

取 $\sqrt3 h<c$。在 $B_\delta$ 中对每条小圈的时间平方展开，胞内项与余量至少为 $b-\epsilon$ 的概率在上述顺序下趋一，胞间项至少有 $2\sum_{l_\Gamma\le\delta}l_\Gamma(U_R)l_\Gamma(V_R)$，因为两片不能落在同一胞。与 (5) 合用，先固定一次足够细的划分就得到 (2)，最后同样加上总量限制。

上述论证在任一子列均能取再列。若一致的 (2) 失败，可对 $\delta=\eta=1/n,B=n$ 选坏子列，违背再列结论。用有限自由盒时，对每个固定 $R$ 只需逼近固定盒里的磁矩及特征函数，右边无色圈仍在实际有限盒抽取，故可沿足够快的穷竭作同样的反证。
