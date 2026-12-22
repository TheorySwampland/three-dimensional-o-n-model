# 给定两份实际源桥的合并边数

**研究推导，待复核。** 本页为有限图恒等式。固定 [XY 角图](current.md)的平方半径及场 $tX_f$，$t>0$，$f\ge0$。独立抽两份[真实源桥簇](poisson.md#真实的源桥)，每份也补回该份自己的无场余图圈。保留每条源桥的端点配对。下面给定的 $n$ 是把这两份样本在每条原边、每条源边上用的总次数相加。区分同边的各个副本，但不保留副本属于哪一份的标签。零步圈不用原边也不用源边，不进入 $n$。此页不要求磁场 Wick。

## 合并并暂时忘掉配对

每份[角图的配对展开](../tensor/cut.md#原格点恒等式)可以同时带方向。在所有内部顶点作无向配对，若点度为 $2m$，角积分给的每一组接合权为 $1/(2^m m!)$，另乘物理半径的相应幂。无源闭圈给两种颜色，源桥给一。等价地，先把每份余弦拆成两个 Fourier 符号之一，条件于内部点流平衡；再在每点将 $m$ 个入边副本与 $m$ 个出边副本均匀相配。确实每条源桥与每条圈各可任选两个方向。源边也按一根边拆分，一条源桥多出的两种方向恰好抵消其两根外边各多拆的一份 $1/\sqrt2$。具体地，若共有 $e$ 根内边副本、$2k$ 根源边副本，则 $\sum m=e+k$，每副本的 $1/2$ 合计 $2^{-e-2k}$，乘 $2^k$ 个源桥方向正是 $\prod_i 2^{-m_i}$。这样源桥的方向在给定无向接合后独立公平，两个端符号相反。实际时间可再用与原配对相同的单纯形条件律，不影响边数和端点。

将两份独立图合并到 $n$ 后，给每个副本写所属份 $\tau_e=\pm1$ 和物理方向 $\epsilon_e=\pm1$。各边按多项式系数作任意均匀的副本编号。则
$$
           \sigma_e=\epsilon_e,\qquad
             \sigma'_e=\tau_e\epsilon_e
$$
恰是给定 $n$ 的两份独立均匀平衡方向，且 $n$ 自己就是[双角权 (1)](current.md#给定同一份边计数)。事实上两份物理图各自平衡等价于 $\sigma,\sigma'$ 同时平衡，四种选择在每根副本上的权相同。配对只在各自的原物理份内部作；不能在合并图随意把不同份的路相接，再当作原来的两份独立图。

## 端点对的条件生成式

取任意实表 $\theta$，$h=f\theta$，$A=f\theta^2$。给一条路记 $b_\gamma=\theta(\text{起点})\theta(\text{终点})$。两份样本的全部路记作 $\Gamma$。写
$$
             F_n(z)=\mathbb E\left[
                    \prod_{\gamma\in\Gamma}(1+z b_\gamma/t)
                                                     \,\middle|\,n\right].
$$
源端副本用 $b$ 编号，位置 $i_b$，$\theta_b=\theta(i_b)$。则
$$
 \boxed{\quad
      F_n(z)=\mathbb E_{\sigma\mid n}
                       \prod_b(1+\mathrm i\sqrt{z/t}\,\theta_b\sigma_b),
     \qquad
      \mathbb E\left[\sum_{\gamma\in\Gamma} b_\gamma\mid n\right]
                          =\tfrac12\sum_{b,c}P_{bc}\theta_b\theta_c .
       \quad}                                                       \tag{1}
$$
$P$ 是[源端匹配矩阵](matching.md)。第一式只须按原配对的每条路独立积分方向，第二式取一次项。此处等同的是所有路的端点乘子乘积的条件平均，未将合并 $n$ 上任选一次接合的路径次序等同于真实路的内部次序。

在当前固定角图以 $\mathcal Z(F,H)$ 记场 $X_F+Y_H$ 的配分，$\mathcal Z_0=\mathcal Z(tf,0)$。三个精确式为
$$
 \begin{aligned}
        \mathbb E_n F_n(z)
           &=\frac{\mathcal Z(tf,\sqrt{zt}\,h)^2}{\mathcal Z_0^2},\\
        \mathbb E_n F_n(z)F_n(w)
           &=\frac{\mathcal Z(tf-\sqrt{zw}A,
                              \sqrt t(\sqrt z+\sqrt w)h)}
                        {\mathcal Z_0}
             \frac{\mathcal Z(tf+\sqrt{zw}A,
                              \sqrt t(\sqrt z-\sqrt w)h)}
                        {\mathcal Z_0},\\
       \mathbb E_n\!\left[F_n(z)e^{N(r)/t}\right]
           &=\frac{\mathcal Z(tf e^{r/t},
                          \sqrt{zt}\,h e^{r/t})^2}{\mathcal Z_0^2}.
 \end{aligned}                                                       \tag{2}
$$
所有平方根都先选 $\sqrt z,\sqrt w$，并取 $\sqrt{zw}=\sqrt z\sqrt w$。第二式在 (1) 两因子上分别使用 $\sigma,\sigma'$。源端的常数、两个一次项、一次乘一次的项按[三种符号插入](matching.md#三个有限图恒等式)给两实场和两横场；横向符号可同时反号。第三式把每条源边乘 $e^{r_i/t}$，$r$ 可为复表。第一式也可在单份真实源簇上使用，此时配分比不平方。

特别地，若在 $A$ 图的所有原边上也带任意固定非负的边权乘子，(2) 只需在分子里把两份图的相应边耦合同乘它。这是保留**两份路和余圈合计的边数**时的公式，不能只按源桥自身的边数倾斜。
