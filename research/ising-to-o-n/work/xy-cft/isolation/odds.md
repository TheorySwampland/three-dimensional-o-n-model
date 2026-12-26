# 双侧切口只比较有界的二元概率

**条件定理，研究推导待复核。** 这是[同一场两份样本的切口](../exit/overlap.md)的有界版本。仍使用两张真实表的拼接，位置和噪声都用原值。每个位置只读一个两选一的概率，不需对数似然在混合样本上的高矩。两个半边各自匹配，跨切口的联合律并未假定匹配。

## 有限表

取正密度的两份报告律 $P,Q$，$L=\log(dQ/dP)$，$\gamma=P\otimes P$，$\tau=Q\otimes Q$，$\alpha=Q\otimes P$。记
$$
 \begin{split}
    D&=L(Y)-L(Y'),\qquad Z=2\tanh(D/2),\\
    B_i&=2\tanh\big((L(V_i^+)-L(V_i^-))/2\big),\\
    c_i&=2\tanh\big((L_i(V_i^+)-L_i(V_i^-))/2\big).
 \end{split}
$$
$V_i^\pm$ 如[单格换值](../exit/splice.md#从一个坐标到局部变量)，按固定次序将 $Y'$ 改成 $Y$。$L_i$ 只在其局部盒 $D_i$ 上比较两份边缘密度。这里 $D_i$ 包括 $i$ 的前后两侧。若 $p_i(\cdot\mid v),q_i(\cdot\mid v)$ 是给定相同拼接表其余局部数据 $v$ 的单点条件密度，取
$$
       \pi_i=
       \frac{q_i(Y_i\mid v)p_i(Y_i'\mid v)}
          {q_i(Y_i\mid v)p_i(Y_i'\mid v)+
                   q_i(Y_i'\mid v)p_i(Y_i\mid v)} .
$$
则 $c_i=4\pi_i-2$，$B_i$ 同样换成全部其它数据。差值可以用两份 Bernoulli 核的 Hellinger 距离控制。这只解释如何测量概率，并未把它当成 $\gamma$ 下已知切口的实际条件概率。

定义
$$
        s_0=\sum_i\|c_i\|_{L^2(\gamma)},\qquad
        t_0=\sum_i\|B_i-c_i\|_{L^2(\gamma)},\qquad
        u=s_0+t_0+\|Z\|_{L^2(\tau)} .
$$
假定两份整表的重叠量至少 $a>0$。可用[逐点传递重叠](../exit/overlap.md#逐点传递重叠)的定性条件，或下文的替代。令
$$
        U_i(Y)=\tfrac12\int
                 (c_i(Y,y')-c_i(y',Y))\,dP(y').
$$
对复测试 $F$ 和 $2<r\le\infty$，置 $G=F-\mathbb E_P F$，$A_r=\|G\|_{L^r(P)}+\|G\|_{L^r(Q)}$，则
$$
 \boxed{\quad
    \left|\mathbb E_Q F-\mathbb E_P F
                   -\sum_i \operatorname{Cov}_P(U_i,F)\right|
       \le C_a\left(
           t_0\|G\|_{L^2(P)}
                + A_r\, n^{1/r} u^{2-2/r}\right).
       \quad}                                                      \tag{1}
$$
$\|U_i\|_{L^p(P)}\le\|c_i\|_{L^p(\gamma)}$，且 $U_i$ 中心化并只读局部盒。

证明用有界代数。令 $w=\sum_i |B_i|$。逐项对 $\tanh$ 作加法，或直接分 $w\le1$ 和 $w>1$，有
$$
                |Z|\le w,\qquad |Z-\sum_i B_i|\le C_0 w^2 .
$$
第一式用 $\tanh$ 在正半轴的次可加性。第二式在 $w\le1$ 对每项反函数及最后的 $\tanh$ 作三阶估计即可。故 $\|Z\|_{L^2(\gamma)}\le s_0+t_0$。由[同律重叠估计](../exit/overlap.md#一个重叠量)及 $|Z|\asymp1\wedge|D|$，
$$
          H(P,Q)\lesssim_a u .
$$
这里用 $\int(1\wedge L^2)(dP+dQ)$ 控制平方根距离的平方。由交换两个表的恒等式，
$$
           \mathbb E_Q F-\mathbb E_P F
                  =\tfrac12\mathbb E_\alpha[(F(Y)-F(Y'))Z].
$$
$\|Z\|_{L^2(\alpha)}\le\|Z\|_{L^2(\gamma)}+2H(\alpha,\gamma)$。故 $|Z|\,|d\alpha-d\gamma|$ 总质量至多 $C_a u^2$，且被 $2(d\alpha+d\gamma)$ 支配。换成 $\gamma$ 的费用由 Hölder 为 $O_a(A_r u^{2-2/r})$。在 $\gamma$ 下，$Z-\sum B_i$ 的一阶范数至多 $C_0(s_0+t_0)^2$，绝对值至多 $2+2n$。插值后给 (1) 第二项。$\sum(B_i-c_i)$ 直接用 Cauchy 给第一项。对余下 $c_i$ 交换两表积分，即得 $U_i$。

若允许在 $\alpha$ 下也估计整条 $Z$ 的二阶范数，则把 $u$ 最后一项换成 $\|Z\|_{L^2(\alpha)}$，可去掉重叠条件。因为
$$
 H^2(Q,P)\le H^2(\alpha,P\otimes Q)\le\tfrac12\mathbb E_\alpha Z^2 .
$$
此版本只要求一条跨场的**整表**概率，没有在跨场混合数据上逐点取局部误差。

## 格胞参数

采用[远区取高能截止](../exit/far.md)及[短核的近二阶范数](short.md#局部信号只需任意略高于二阶的范数)。允许把 $K,k$ 改为 $6<K<7$、$k=7$，选择
$$
       6+6\gamma_0+2\sigma<K,\quad
       \sigma+(3+\eta)\kappa<\eta,\quad
        0\le\beta_0<3\gamma_0/K .
$$
$\epsilon=d^{1/K},\ L=\epsilon^{-\gamma_0}$，$M=\lceil\epsilon^{-\kappa}\rceil$，且在插值表加入能量直至 $b$，$\gamma_0(b-3)>4$。以网格平移旋转的期望记 $\mathbb E_*$。以下三项足够：
$$
 \begin{aligned}
      &\mathbb E_*\frac1n\sum_i
                       \mathbb E_\gamma |c_i|^2
                           \le C d^2\epsilon^{-2\sigma},\\
      &\mathbb E_* t_0^2\le C d^{2-\beta_0},\qquad
        \mathbb E_*\mathbb E_\tau Z^2\le C d^{1+\delta}
                                 \quad(\delta>0).
 \end{aligned}                                                       \tag{2}
$$
仍需统一的初始重叠下界，或采用上述 $\alpha$ 版本并在 (2) 最后一项作相同替换。还可以完全用逐点读数控制最后一项，因为对任意实验都有 $\|Z\|_2\le\sum_i\|c_i\|_2+\sum_i\|B_i-c_i\|_2$。

确实，$n\lesssim\epsilon^{-3-3\gamma_0}$，所以 $s_0^2$ 的平均至多 $C n_{\max}^2 d^2\epsilon^{-2\sigma}=O(d^{1+\delta'})$，某个 $\delta'>0$。用[平移平均后的方差](average.md#平移被低谱消去的读数)，(1) 第一项至多 $C L^{-3/2}d^{1-\beta_0/2}$。取 $r$ 充分大，末项仍有严格增益。局部项 $c_i$ 绝对值至多二，可按[平均短条件的使用](short.md#平均短条件的使用)直接取得任意略高于二阶的 $L^p$ 界。字典序切口在各内部点的相对几何相同，故可原样使用局部噪声消去和空间积分。再生误差改用七阶，远区仍用 (3) 的指数 $b$。于是得到[实际固定场的幂次余量](countable.md#物理误差给出的双尺度余量)，以及在相同的三点检测条件下的可数性。

此处一阶积分只在 $P\otimes P$ 下取值，另一份的作用只在控制重叠与整体二阶费用。仍须证明二元概率对局部盒外数据的稳定性及短盒内两份模型的比较。单有同一份全报告的匹配条件互信息界不能直接替代它们。
