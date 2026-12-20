# 扩散后的磁窗由初始磁场决定

在[象限角扩散](diffusion.md)的零场、纯态设定下，取 $R=2^n$，并令
$$
       F_R(f)=R^{-5/2}\sum_x f(x/R)r_x,\qquad
       X_R(u,f)=P_{uR^2}F_R(f),\qquad r_x=-\cos(2t_x).
$$
$u>0$ 固定，$f$ 取实光滑紧支函数或有界半开长方体的指示。记 $F$ 为 $F_R$ 的全尺度高斯磁场极限，见[单点多项式](../../embedding/polynomial.md#联合长波极限)。这里 $F$ 可用全部有理长方体窗生成。

**定理。** 给定可数个 $(u,f)$，存在共同子列 $R\to\infty$，沿其任意再取的联合分布极限中，所有 $X(u,f)$ 都对 $F$ 可测。因此由[扩散 (3)](diffusion.md)，对任意给定的可数个 $\epsilon>0$ 和光滑紧支 $f$，也可使
$$
                   I_{\epsilon,R}\widehat J_R(f)
$$
的全部联合极限对 $F$ 可测。这里只需一列尺度。该结论不要求先验的动力学高斯性，也不需要证明与步长平方对应的时间以外没有更慢的过程。

## 一、一个大立方体上的短时差

令 $Q_b=[-b,b)^3$，在 $b$ 为整数时其格点数为 $(2b)^3$。取
$$
  W_n(u,l)=(2^{l+1})^{-3}
       \|(1-P_{uR^2})F_R(\mathbf1_{Q_{2^l}})\|_2^2 ,
                                  \qquad R=2^n .
$$
对任意整数 $l_0\ge1$、$L,N\ge1$，
$$
    \boxed{\qquad
    \frac1N\sum_{n=1}^N\frac1L\sum_{l=l_0}^{l_0+L-1}W_n(u,l)
                 \le C u (N^{-1}+L^{-1}) .
    \qquad}                                                        \tag{1}
$$
确实，[全部起点的梯度](diffusion.md#二全部起点的梯度)给实空间核
$$
 A_s(x)=\langle D r_0,D P_s r_x\rangle\ge0,\qquad
       \sum_x A_s(x)\le\mu g_0^2=:C_0 .
$$
对于整数 $b\ge1$ 记
$$
    w_b(x)=\prod_{i=1}^3 (1-|x_i|/(2b))_+,\qquad
    H(s,b)=\sum_x w_b(x)A_s(x).
$$
$H$ 等于 $Q_b$ 上未归一化的和在 $P_{s/2}$ 后的梯度平方范数，再除以格点数。因此 $H(s,b)\in[0,C_0]$，在 $s$ 中不增，在 $b$ 中不减。后者用了实空间逐项正号。

将 $(1-e^{-uR^2 x})^2$ 写成两个指数之差对时间的积分，由谱定理得
$$
  W_n(u,l)=\int_0^u
    \big[H(4^n s,2^{n+l})-H(4^n(s+u),2^{n+l})\big]\,ds .
$$
固定 $0<s\le u$，取 $k=\lceil\log_4(1+u/s)\rceil$。令
$B(n,l)=H(4^n s,2^{n+l})$。被积函数至多
$$
      B(n,l)-B(n+k,l-k).
$$
求和的两个整数矩形平移 $(k,-k)$，重叠部分相消，平均后至多 $C_0 k(N^{-1}+L^{-1})$。这里 $n+k+l-k=n+l$ 仍对应整数盒。用 $\int_0^u k\,ds\le C u$ 即得 (1)。

## 二、后验正关联和尺度选取

对整数 $a\ge1$，独立记录
$$
     Y^{(a)}_x=2^{3a}R^{-1}r_x+Z_x,\qquad x\in RQ_{2^a},
$$
其中 $Z_x$ 独立标准正态，和原态无关。设
$$
    V_n(u,f;a)=\mathbb E\operatorname{Var}\big(X_R(u,f)\mid Y^{(a)}\big).
$$
对每个固定记录值，似然是有限多个严格正的连续单点权之积。[扩散的保序性质](diffusion.md#一角律的有限边缘)给 $\operatorname{Cov}(P_{uR^2}r_i,P_{uR^2}r_j\mid Y^{(a)})\ge0$。因此只要 $\operatorname{supp} f\subset Q_{2^l}$ 和 $l\le a$，就有
$$
 \begin{aligned}
 V_n(u,f;a)
    &\le\|f\|_\infty^2 V_n(u,\mathbf1_{Q_{2^l}};a)\\
    &\le\|f\|_\infty^2(2^{l+1})^3
                          \big[W_n(u,l)+2^{-6a}\big].             \tag{2}
 \end{aligned}
$$
第二行直接用 $2^{-3a}R^{-3/2}\sum_{RQ_{2^l}}Y_x^{(a)}$ 作估计，误差是第一节的差与独立噪声之和。特别注意 (2) 中的体积因子。

为了消去体积因子，把 $Q_{2^l}$ 分割成不交的平移小盒。固定一个含 $f$ 支撑的半开盒 $Q_b$，$b$ 取二次幂，$2^l\ge b$。记这些小盒为 $z+Q_b$，$z$ 为整数向量。由后验正关联和第一行的同一比较，
$$
     \sum_z V_n(u,f(\,\cdot-z);a)
                   \le \|f\|_\infty^2 V_n(u,\mathbf1_{Q_{2^l}};a).
$$
每项都至少为 $V_n(u,f;a+1)$。确实平移回原点，记录域 $Q_{2^a}-z$ 在 $Q_{2^{a+1}}$ 内，记录强度也较小，原记录可由较大记录再加独立噪声得到。因此除以小盒数，
$$
       V_n(u,f;a+1)\le
            \|f\|_\infty^2(2b)^3[W_n(u,l)+2^{-6a}] .              \tag{3}
$$
用 (1) 平均 $l=\log_2 b,\ldots,a$（取 $b\ge2$）及 $n=1,\ldots,N$，得到
$$
         \lim_{a\to\infty}\limsup_{N\to\infty}
           \frac1N\sum_{n=1}^N V_n(u,f;a)=0 .                     \tag{4}
$$

对所有给定的可数个 $(u,f)$ 及 $a$ 作同时选择。每个坐标 $V_n(u,f;a)$ 有与 $n,a$ 无关的上界，因为半群二阶收缩，且[单点多项式的次高斯界](../../embedding/polynomial.md)控制 $F_R(f)$。把这些数组视作可数个紧区间之积中的点，对 $n=1,\ldots,N$ 的经验概率取一个弱聚点。其几乎每个数组 $v$ 都满足各坐标组随 $a$ 不增。由 (4)，还同时有 $\lim_{a\to\infty}v(u,f;a)=0$。取支撑中这样一点，每个邻域有无穷多个 $n$ 的数组落入。故有共同子列使
$$
            \lim_{a\to\infty}\lim_{n\to\infty}
                         V_n(u,f;a)=0                              \tag{5}
$$
对全部给定测试成立，内极限沿该子列。

## 三、从全部噪声记录到初始磁场

固定 $a$ 和一个测试 $(u,f)$，再取任意联合收敛子列，记 $X_n=X_R(u,f)$。有
$$
       \mathbb E\operatorname{Var}(X\mid F)
                       \le \liminf_n V_n(u,f;a).                   \tag{6}
$$
给出细节以处理微观记录个数趋于无穷的问题。对 $Q=Q_{2^a}$，写 $Z$ 为全体噪声，$t=2^{3a}$，$B_x=R^{-1}r_x$，$Y=tB+Z$。令 $P_j^{\rm box}$ 为投影到 $Q$ 内边长 $2^{-j}$ 的二进盒上分别为常数的向量空间，以下简记 $P_j$，$Q_j=1-P_j$。这里的 $P_j$ 不是角扩散半群。置 $Y_j=tP_j B+Z$。对于任意实随机变量 $U_n$，只依赖原自旋且 $|U_n|\le1$，有
$$
  \lim_{j\to\infty}\limsup_n\sup_{|b|\le1}
        |\mathbb E U_n[b(Y)-b(Y_j)]|=0.                            \tag{7}
$$

这是[带噪声秩论证](../../embedding/association/rank.md#高频观测的消去)中的高频消去。具体地，$B$ 有次高斯上界矩阵 $K=C R^{-2}(-\Delta_{\rm lat})^{-1}$ 限制到该盒，允许任意实系数。对应的常值小格积分核在 $Q^2$ 上二阶收敛到常数乘 $|x-y|^{-1}$，用格林渐近和格点上界即可。因此 $\|K\|_{\rm HS}$ 一致有界，且 $\|Q_j K Q_j\|_{\rm HS}$ 在先送 $n$ 再送 $j$ 时趋零。对 $B$ 的独立副本 $B'$，任意正交投影 $P$ 及 $|s|\,\|P K P\|_{\rm op}<1$，两次次高斯估计和一次高斯线性化给
$$
  \mathbb E e^{s\langle P B,P B'\rangle}
           \le\det(1-s^2(P K P)^2)^{-1/2},\qquad
  \mathbb E\langle P B,P B'\rangle^2\le\|P K P\|_{\rm HS}^2 .
$$
选固定 $j_0$ 使大 $n$ 时 $4t^2\|Q_{j_0}K Q_{j_0}\|_{\rm op}<1/2$。于是 (i) 对 $j\ge j_0$，$e^{t^2\langle(P_j-P_{j_0})B,B'\rangle}$ 有统一二阶矩，(ii) 在上述二重极限中 $e^{t^2\langle Q_j B,B'\rangle}-1$ 在二阶均方趋零。

先在 $U_n$ 上加限制 $\|P_{j_0}B\|\le M$，其补事件概率由有限秩及次高斯界一致趋零。对加限制后的 $U_n$，相对于标准高斯密度写两种记录的似然，以 Cauchy 消去 $b$。左侧绝对值的平方至多为
$$
 \mathbb E U_n U'_n e^{t^2\langle P_j B,B'\rangle}
                     (e^{t^2\langle Q_j B,B'\rangle}-1),
$$
因为两个线性高斯似然的乘积积分为其均值内积的指数。用 $e^{t^2 M^2}$ 控制第 $j_0$ 层，余下用 (i)、(ii) 和 Cauchy。最后放开限制即得 (7)。

先把 $X_n$ 截断到 $[-M,M]$，记为 $X_n^M$。预测它的最小均方误差可以只对 $[-M,M]$ 值的估计函数取下确界。展开平方，对线性项、平方项分别用 (7)，故换成 $Y_j$ 时最小均方误差的差在二重极限中为零。固定 $j$，$Y_j$ 只需保留正交投影到小盒常数空间的有限维部分。以单位盒指示为基，信号坐标正是各个磁窗乘固定归一化常数。因此该有限维试验的最小均方误差收敛到极限试验的相应值。具体说，把噪声对任一有界估计函数和它的平方积分，得到信号的有界 Lipschitz 函数，常数在所有这些估计函数上一致。用信号的紧性、紧集上的有限网和联合弱收敛，风险收敛对估计函数一致。极限试验只读 $F$ 的有限个窗再加独立噪声，故该误差至少为 $\mathbb E\operatorname{Var}(X^M\mid F)$。

最后，半群的四阶收缩和 $F_R(f)$ 的次高斯估计给出 $\sup_n\mathbb E X_n^4<\infty$。任一记录的最小均方误差的平方根在替换目标时至多变化目标二阶距离，故送 $M\to\infty$ 得 (6)。结合 (5) 证明定理。
