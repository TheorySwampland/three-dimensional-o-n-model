# 每个保留点只读一枚颜色位

**研究推导，待复核。** 用[两个独立输入](twin.md)的有限图假设、记号及[报告前的标记](latent.md)。设 $|q_i|\le1$，$Y\sum_i w_i^2\le1$，$Y>0$。读数均作一次，下面的标签检验不需要连续的高斯报告，也不使用准备判别的点自身的报告。

## 固定的删失试验

取 $0<T\le\min(1,Y)$，固定 $0<\delta\le1/(2\sqrt2)$。对各点独立地以概率 $p=T/Y$ 保留。给定两输入的真实和 $U=q^+$，每个保留点独立抽一枚 $\pm1$ 值
$$
                 \Pr\{\xi_i=\pm1\mid U\}
                         =\frac{1\pm\delta U_i}{2}.
$$
任取预先给定的全序。对每个 $i$ 存在只看严格在 $i$ 以前的保留点及其位的判别。令 $r_i(u)$ 为输入确定为 $u$ 时选标号 $F$ 的概率，包含对保留位置的平均。则
$$
    \boxed{\qquad
      \sum_i w_i\left[
            \int(1-r_i)d\nu_i^F+\int r_i d\nu_i^G\right]
                         \le C_\delta\sqrt{D/T+T} .
            \qquad}                                                 \tag{1}
$$
可以在同一份保留位置及颜色位上作全部判别。还允许各个目标使用不同的预定次序，只要逐一计算时不把不同试验的总误差界拼成同一份；(1) 的和指一份共同次序。

在零场球面先验中，$q_i=|P_A s_i|^2-d/N$。这枚位可以在[无色圈的独立染色](../amplitude/sparse.md#给定无色圈的独立染色)中直接实现。在两份样本中等概地选一份，再在该点的所有接合及余量中按各自的 Dirichlet 份额选一项。若选中圈，令 $C_i$ 为该圈颜色在 $A$ 内的指示。若选中余量，按该点的 Beta 比例抽出相同含义的指示。以均值 $\sqrt2\,\delta(C_i-d/N)$ 独立抽一枚符号。条件于全部已染色的圈和份额，积分本次的复制选择、接合选择及符号噪声后，均值即为 $\delta U_i$。这里给出的是原输入和报告的联合律，并未将标记倾斜后的输入律当作无色圈的原律。

## 逐点过滤

以当前历史计算 $R,a_i^B,v_i^B$，见[和与差](twin.md#先验与试验)。轮到 $i$ 时**先**用 $a_i^F,a_i^G$ 较大者判别，平局独立公平选择。然后以
$$
     p_i=T\gamma_i,\qquad
      \gamma_i=\frac{w_i}{(Rw)_i+a_i^F+a_i^G+Yw_i}
$$
的概率取得该点的新位。因为 $p_i\le p$，只须在该点被保留时再以 $p_i/p$ 的概率使用。历史不收入被放弃的位。

在给定一条历史后，后验新增的因子是已经读出的 $1+\delta\xi_i(q_i+q'_i)/\sqrt2$ 的乘积。对数是和的凹函数，翻转第二份坐标后混合偏导非负。故 $(q,-q')$ 仍有格条件，后验仍交换对称。原页 (2)、(5) 及对差矩的非负鞅性都成立。

写 $\mathbb E_i$ 为读第 $i$ 位**以前**的后验均值，$m_i=\mathbb E_i U_i$。对任意两份原读数 $L,M$，其后验均值鞅在本步的条件交叉变差为
$$
         d_i\operatorname{Cov}_i(L,U_i)
                         \operatorname{Cov}_i(M,U_i),
               \qquad d_i=\frac{\delta^2 T\gamma_i}{1-\delta^2m_i^2}.
                                                                    \tag{2}
$$
事实上若读得 $\xi_i$，第一枚均值的增量为 $\delta\xi_i\operatorname{Cov}_i(L,U_i)/(1+\delta\xi_i m_i)$，未读则不变。两枚相乘平均即给上式。特别 $d_i\asymp_\delta T\gamma_i$。

用 (2) 对全部点相加，按[对差重合费用](twin.md#对差梯度的重合费用)的交换论证，
$$
                          \sum_i\mathbb E d_i v_i^F v_i^G\le2D .
$$
对 $B=F,G$ 之一，按[各点的停止时刻](prefixmark.md#一点一份时钟)的同一计算，有
$$
 \begin{aligned}
    0\le\sum_i w_i\mathbb E(a_i^B-v_i^B)
      &=\sum_j\mathbb E d_j v_j^B
                     \sum_{i\succ j}w_i\operatorname{Cov}_j(U_j,U_i)\\
      &\le C T\sum_j\mathbb E\gamma_j a_j^B(Rw)_j
                    \le C T\operatorname{Cov}(B,H).
 \end{aligned}
$$
每个 $a_i^B,v_i^B$ 都在其自身步骤开始时读。两次替换用 $d_i a_i^B\le C T w_i$，故
$$
           \sum_i\mathbb E\gamma_i a_i^F a_i^G
                                        \lesssim_\delta D/T+T .
$$
再由 $\mathbb E\sum_i w_i^2/\gamma_i\le C$ 及 Cauchy 给出 $\mathbb E\sum_i w_i\min(a_i^F,a_i^G)$ 的所需上界。用给定真实和以后的潜在表示，就得到 (1)。

另有 $\operatorname{Var} r_i(U)\le C_\delta T$。确实对任意实的原读数 $P$，完整历史的后验均值方差是 $\sum_j\mathbb E d_j\operatorname{Cov}_j(P,U_j)^2$。对偶性给它至多 $C_\delta T\operatorname{Var}P$。具体对任意本步以前已知的 $x_j$ 展开
$$
                   \mathbb E\left(\sum_j x_j\sqrt{d_j}
                                         (U_j-m_j)\right)^2 .
$$
在 $j\prec k$ 的项先条件到 $k$ 步以前，协方差绝对值至多 $R_{jk}$。系数的绝对值用
$C_\delta T(x_j^2\gamma_j w_k/w_j+x_k^2\gamma_k w_j/w_k)$ 上控。前一项再条件回 $j$，$R_{jk}$ 为鞅。相加并计入同点即给 $C_\delta T\sum_j\mathbb E x_j^2$。这证了后验均值界，按[真实输入的检验](latent.md#有间距的两套集合)取对偶就给出 $r_i$ 的方差界。

## 多重差分和远对

每个 $r_i$ 在真实信号上是逐坐标至多一次的多项式。固定 $u$ 在允许的信号立方体内，令
$$
           s_j=\mathbf1_{\{j\ {\rm 保留}\}}
                       \frac{\delta\xi_j}{1+\delta\xi_j u_j}.
$$
未保留时取零。给定 $u$，这些分数独立、均值为零，二阶矩为 $p\delta^2/(1-\delta^2 u_j^2)$，一次绝对矩为 $p\delta$。真实的筛选和判别都是原始位及独立随机数的函数。对不同位置的集合 $E$，置 $\partial_E=\prod_{j\in E}\partial_{u_j}$。直接微分这份乘积概率，$\partial_E r_i$ 等于判别指示乘 $\prod_{j\in E}s_j$ 的期望，故对 $k\ge1$，
$$
       \boxed{\begin{aligned}
            |\partial_E r_i|&\le (p\delta)^k\qquad (|E|=k),\\
            \sum_{|E|=k}|\partial_E r_i|^2
                         &\le \left(\frac{p\delta^2}{1-2\delta^2}\right)^k .
       \end{aligned}}                                               \tag{3}
$$
第二行用各个集合的乘积相互正交及 Bessel。导数不再依赖 $E$ 中的输入，若 $E$ 含 $j\succeq i$ 则为零。

应用于[径向散度](divergence.md)的零场同窗几何。取 $T=C_* D\le Y$，$C_*$ 足够大。若 $\sum_i w_i h_i$ 有固定正下界且 $D$ 足够小，则
$$
       \sum_i w_i\mathbb E\sum_{j\prec i}Z_{ij}(U)\partial_j r_i(U)
                                                   \gtrsim1 .       \tag{4}
$$
这是 (1) 与该页 (2) 的直接结论。在该页 (7) 的附加条件下，$|i-j|_\infty\le L$ 的绝对费用至多 $C D L^3 g_r/(Y b_r)$，由 (3) 第一行和逐项上界即可。故每当 $D L^3 g_r/(Y b_r)$ 充分小时，按 (3) 第二行，
$$
    \sum_i w_i\mathbb E
        \left(\sum_{\substack{j\prec i\\ |i-j|_\infty>L}}
                     \left|\mathbb E[Z_{ij}(U)\mid U_k,\ k\prec i,\ k\ne j]\right|^2
              \right)^{1/2}\gtrsim\sqrt{Y/D}.
$$
条件内可以同时去掉 $i,j$，因为判别发生在本点被读以前，而导数已经去掉第 $j$ 位。这比一般光滑判别的近对删除多一份 $\sqrt{D/Y}$ 的系数。
