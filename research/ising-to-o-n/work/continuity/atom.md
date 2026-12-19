# 周期绕数在有序区的原子尺度

三维最近邻铁磁 XY，取边长 $n\ge4$ 的偶数立方环面，零场。令 $W_n$ 为[一个方向的净绕数](winding.md)，$p_q=\Pr(W_n=q)$，$z_x=e^{i\theta_x}$。设 $M_j=n^{-2}\sum_{x_1=j}z_x$ 是一层磁化平均，$U_n=\mathbb E|M_0|^2$。本页先给一项所有 $\beta>0$ 的有限体积比较，再用[无限体积分类](state.md)给出有序区的精确量级。

## 结论

有绝对常数 $c>0$ 使
$$
 1+\operatorname{Var}W_n\ge c\beta n U_n.                       \tag{1}
$$
若 $m=m(\beta)>0$，则对充分大的偶数 $n$ 有
$$
 \boxed{\qquad
 \sum_{q\in\mathbb Z}(\sqrt{p_{q+1}}-\sqrt{p_q})^2
       \le \frac{C}{\beta n m^2},\qquad
 p_0\asymp_\beta n^{-1/2},\qquad
 \operatorname{Var} W_n\asymp_\beta n .\qquad}                  \tag{2}
$$
对某个 $c_\beta>0$，还在 $|q|\le c_\beta\sqrt n$ 一致有 $p_q\asymp_\beta n^{-1/2}$。结合[刚度阈值](onset.md)，每个固定 $\beta$ 满足
$$
 \begin{aligned}
 m=0 &\ \Longleftrightarrow\ \sqrt n\, p_0\to\infty
       \ \Longleftrightarrow\ \operatorname{Var} W_n/n\to0,\\
 m>0 &\ \Longleftrightarrow\ \limsup\sqrt n\,p_0<\infty
       \ \Longleftrightarrow\ \liminf \operatorname{Var}W_n/n>0 .
 \end{aligned}                                                 \tag{3}
$$
这里不主张 $n^{-1/2}W_n$ 在有序相已经证明为高斯极限。在 $\beta_\chi$，(3) 与 $p_0$ 有统一正下界仍相距甚远。

## 层间振荡与任意一荷乘算子

使用偶周期环面的[高斯支配，Biskup 定理 4.6](https://www.math.ucla.edu/~biskup/PDFs/papers/Prague-School.pdf#page=40)。写 $L$ 为无权图 Laplace 矩阵，二次型是每条无向边计一次的差平方和。在指数 $-\beta\sum_{\{x,y\}}|s_x-s_y|^2/2$ 中平移自旋差，取平移为 $-\beta^{-1}L^{-1}f$，得对每个零和二分量场
$$
 \mathbb E\exp\{\textstyle\sum f_x\cdot s_x\}
 \le\exp\{\langle f,L^{-1}f\rangle/(2\beta)\}.                 \tag{4}
$$
特别
$$
 \mathbb E|M_0-M_1|^2\le 2/(\beta n^2),\qquad
 \mathbb E|M_0-\bar M|^2\le 2/(\beta n),\quad
 \bar M=n^{-1}\sum_j M_j .                                    \tag{5}
$$
第一式可沿 $n^2$ 根竖键各送 $n^{-2}$ 单位流，第二式沿每条时间链向各层均摊，流的绝对值不超过 $n^{-2}$。这些流的平方和支配对应 $L^{-1}$ 二次型。两式的实分量还各有 (4) 所给的次高斯尾。

令 $K$ 是转移算子，以 $k_l>0$ 和 $q_l\in\mathbb Z$ 记它与整体电荷的共同本征值，含重数。置 $a_l=k_l^n/\operatorname{Tr}K^n$。取任何模至多一、荷一的层函数 $F$，其乘算子仍记为 $F$，$F_{il}$ 只在 $q_i=q_l+1$ 时可能非零。定义
$$
 b_q=\sum_{l:q_l=q}a_l (F^*F)_{ll},\qquad
 0\le b_q\le p_q,\quad \sum b_q=\mathbb E|F|^2 .
$$
对每个 $q$，在 $q_l=q,\ q_i=q+1$ 的矩阵元上比较两个向量 $\sqrt{a_i}|F_{il}|,\sqrt{a_l}|F_{il}|$。由 $FF^*=F^*F$，二者的范数是 $\sqrt{b_{q+1}},\sqrt{b_q}$。故
$$
 \sum_q(\sqrt{b_{q+1}}-\sqrt{b_q})^2
 \le\sum_{il}(\sqrt{a_i}-\sqrt{a_l})^2|F_{il}|^2
 \le C n\,\mathbb E|F(\omega_1)-F(\omega_0)|^2 .               \tag{6}
$$
最后一项中 $\omega_j$ 是层自旋。在迹中展开右边的期望，矩阵元所乘的系数为
$$
 (k_i-k_l)(k_i^{n-1}-k_l^{n-1})/\operatorname{Tr}K^n.
$$
较小本征值除以较大者为 $r$，则 $(1-r^{n/2})^2\le(n/2)(1-r)(1-r^{n-1})$，即得 (6)。所有求和使用正迹或非负实和。

取 $F=M_0/\max(|M_0|,\delta)$，$0<\delta\le1$，它是层平均除以 $\delta$ 后到闭单位圆盘的正交投影。故
$$
 \sum_q(\sqrt{b_{q+1}}-\sqrt{b_q})^2\le C/(\beta n\delta^2),\qquad
 \sum_q(p_q-b_q)\le\Pr(|M_0|<\delta).                          \tag{7}
$$
先令 $\delta^2=U_n/2$。[逐颜色 Wick 界](../os/cluster.md)给 $\mathbb E|M_0|^4\le C U_n^2$，故 $\sum b_q\ge c_0>0$。由第一式及 Cauchy–Schwarz，
$$
 \sup_q b_q\le\sum_q |b_q-b_{q-1}|
         \le C(\beta n U_n)^{-1/2}.
$$
在 $|q|\le 1+\sqrt{2\operatorname{Var}W_n/c_0}$ 内至少有 $c_0/2$ 的 $b$ 质量，因其余由 $p$ 的二阶矩控制。这给出 (1)。

## 层磁化离零

下面固定 $m>0$。我们先证
$$
 \Pr(|M_0|\le m/4)\le C_\beta e^{-c_\beta n} .                \tag{8}
$$
在环面上对每个点取边长 $\ell$ 的立方平均 $A_\ell(x)$，$\ell$ 先固定。令
$$
 D_\ell=n^{-3}\sum_x|A_\ell(x)|^2,\qquad
 D_\ell-|\bar M|^2=n^{-3}\sum_x|A_\ell(x)-\bar M|^2 .
$$

**固定盒的总读数。** 对每个固定 $\ell$，
$$
 \Pr(D_\ell\le 3m^2/4)\le e^{-c_{\beta,\ell} n^3}
 \quad(n\ \text{充分大}).                                  \tag{9}
$$
若不然，取一列使事件概率至少 $e^{-o(n^3)}$，在此事件上条件化。条件律平移不变，取一个局部弱极限。它必为原温度的 Gibbs 态。为说明这一点，固定有限集 $D$ 和有界连续柱函数 $H$，令 $\gamma_D H$ 为在 $D$ 内依邻近边界重抽后的条件均值。$H-\gamma_D H$ 的所有平移的经验均值在原律下有体积阶指数集中。确实把平移分成固定数目的类，使同类的支持连同 $D$ 及其邻居互不相交。给定同类全部 $D$ 的外部，各项条件独立、有界、均值零。条件指数矩和有限类的 Hölder 即给上述集中。故条件律下同一经验均值仍趋零，用平移不变性和局部弱收敛即得极限满足 DLR 方程。按[平移不变态分类](state.md)，任一这样的极限给出的 $\mathbb E|A_\ell(0)|^2$ 至少为 $m^2$，因为每个齐向分量的磁化模长相同。与条件律中的上界矛盾。

**粗平均的非零频率。** 记 $B$ 为 $s\mapsto (A_\ell(x)-\bar M)_x$ 的线性算子。令 $T=\beta^{-1} B L^{-1}B^*$，按两个实分量作用。则
$$
 \|T\|\le C_\beta n^2,\qquad
 \limsup_{n\to\infty} n^{-3}\operatorname{tr}T\le C_\beta/\ell .
$$
第一项看 $L$ 的首个正本征值。第二项按频率求和，除原点外的被积函数由 $C_\beta/|k|^2$ 控制，$|k|\le\eta$ 的归一化格点和至多 $C_\beta\eta$。取 Riemann 极限后，在 $|k|\le1/\ell$ 直接积分，其余用 $\ell^2$ 乘平均核 Fourier 平方积分 $O(\ell^{-3})$。据 (4) 用独立标准高斯向量对 $\sqrt{2t}Bs$ 作指数积分，得
$$
 \log\mathbb E e^{t\|Bs\|^2}\le
 -\tfrac12\log\det(I-2tT)\le 2t\operatorname{tr}T
 \quad\text{若 }2t\|T\|\le1/2 .
$$
取 $\ell$ 足够大，使 $2\operatorname{tr}T\le n^3 m^2/4$ 对充分大的 $n$ 成立。取 $t=c_\beta/n^2$，即知 $D_\ell-|\bar M|^2>m^2/2$ 的概率至多 $e^{-c'_\beta n}$。结合 (9)，得到 $|\bar M|\ge m/2$ 的指数高概率估计。由 (5) 的次高斯尾，推出 (8)。

## 从矩阵元到原子

在 (7) 取 $\delta=m/4$。由于
$\sum_q(\sqrt{p_q}-\sqrt{b_q})^2\le\sum_q(p_q-b_q)$，(8) 得出 (2) 第一项。再对 $\sqrt{p_q}$ 应用上面的 Cauchy–Schwarz 求和得 $\sup_q p_q\le C/(\sqrt{\beta n}\,m)$。由[实相位的正性](winding.md#定义与判据)有 $p_0=\sup p_q$，又 $\operatorname{Var}W_n\le\beta n$，只需将扭角平均分给 $n$ 层，在二阶导数中丢掉非负角流方差。Chebyshev 给 $p_0\ge c/(1+\sqrt{\operatorname{Var}W_n})$，与原子上界结合即得 (2) 中余下两项。最后
$$
 |\sqrt{p_q}-\sqrt{p_0}|\le
 C\sqrt{|q|/(\beta n m^2)}
$$
说明 $|q|\le c_\beta\sqrt n$ 时仍有同阶下界。

以上方法用到了层平均的荷一乘法、谱迹中相邻荷的差以及零和测试的高斯支配。临界时若直接代入 $U_n=O(1/n)$，(1) 已没有增长，更不能借 (7) 从另一方向限制绕数。因此不能把有序区的论证直接当作临界原子下界。
