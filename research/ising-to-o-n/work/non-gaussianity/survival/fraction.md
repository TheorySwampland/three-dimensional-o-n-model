# 任意分数染色的标量检验

**研究推导，待复核。** 这里给[条件 XY 圈保留率](../insert/compensation.md#仅在条件-xy-图中读一个正概率)一个统一检验，不要求角矩增长、格点指数可积或标记数上界。对任意图列、任意两份条件圈律都可使用。先记一份圈上的非负读数为 $\ell_\gamma$，只要求 $\sum_\gamma\ell_\gamma^2<\infty$ 几乎处处。实际用法为 $\ell_\gamma=\sum_i v_iT^\gamma_i$，$v_i\ge0$，$T^\gamma$ 为实际时间表。

独立地给每圈一枚 Bernoulli$(p)$ 符号 $\xi_\gamma$，定义
$$
     Z_p=\sum_\gamma(\xi_\gamma-p)\ell_\gamma,\qquad
     R(u,c)=\mathbb E \prod_\gamma
            [c e^{-(c-1)u\ell_\gamma}-(c-1)e^{-cu\ell_\gamma}]
                   \quad(c>1,\ u>0).
$$
$Z_p$ 用给定圈后的二阶收敛。$p$ 是任意实概率，不用把它解释为整数个自旋轴的维数比。$p=1/2$ 时 $2Z_p$ 是条件角图的平方差。以下 $\Delta$ 表两份律之差。

## 只需原点旁一小片特征函数

若在 $(0,1)$ 中某个非空开区间的所有 $p$ 以及 $t>0$ 中某个非空开区间的所有 $t$ 有
$$
           \Delta\,\mathbb E e^{\mathrm i t Z_p}\to0 ,
                                                                    \tag{1}
$$
则对任意固定 $c>1$、$u>0$，
$$
                      \boxed{\quad \Delta R(u,c)\to0 .\quad}          \tag{2}
$$
(1) 只须在该矩形上依 Lebesgue 测度趋零。(2) 在 $c,u$ 的紧子集上一致。对随机环境中的两份条件律，若把 (1) 换成同时对环境和参数依测度收敛，(2) 也在环境中依测度收敛。环境可用总质量一致有界的非负权，特别是[两份表的有序耦合](../insert/order.md#双副本内的有序耦合)中的 $m$ 权。确实若失败，按 (1) 有界将参数取平均，再从失败的环境中逐图选取平均误差趋零的确定性一列即可。

### 两个复参数

令
$$
     \Psi(a,b;x)=\frac{a e^{-bx}-b e^{-ax}}{a-b},
                         \qquad x\ge0 .
$$
相同参数处按连续延拓，其值为 $(1+ax)e^{-ax}$。对所有 $x\ge0$ 有
$$
  \boxed{\qquad
     |\Psi(a,b;x)|\le1\qquad
        (\Re a,\Re b\ge0,\quad\Im a\ge0,\ \Im b\le0).
       \qquad}                                                      \tag{3}
$$
在两条实正轴上，$\Psi$ 从一递减到零。在 $a=\mathrm i y,\ b=-\mathrm i z$、$y,z>0$ 时，它是两个模一复数的凸组合。若 $a=\mathrm i y,\ b=B>0$，直接平方，所需的不等式为 $B\sin(yx)\le y\sinh(Bx)$。另一条混合边界同理；零参数处直接取极限。

依次对两个象限用最大模原理。固定另一变量时，在所用闭象限内函数有界，因为参数差为零处可去，而趋于无穷时分母与大参数同阶。可将上象限变量 $a$ 映为 $a^2$、下象限变量 $b$ 映为 $-b^2$，再把上半平面送入单位圆盘。对有界全纯函数由圆周平均及支配收敛即可略去无穷处对应的一个边界点。这证明 (3)。

另外，在每对正实参数 $(a_0,b_0)$ 的某个复开邻域内，(3) 也对全部 $x\ge0$ 成立。小 $x$ 用
$\Psi=1-abx^2/2+O(x^3)$
且 $\Re(ab)>0$，大 $x$ 用
$$
        \Psi(a,b;x)=e^{-ax}
              +a x\int_0^1 e^{-((1-r)a+rb)x}\,dr ,
$$
中间紧段上在实点严格小于一。故
$$
                  H(a,b)=\mathbb E\prod_\gamma\Psi(a,b;\ell_\gamma)
$$
在两开象限之积及以上开邻域内全纯有界，且在所需各边界上连续。无穷乘积对每份样本按二阶可和性局部一致收敛，取期望仅用一致界一。

### 从边界到内部

当 $a=\mathrm i y,\ b=-\mathrm i z$，$y,z>0$ 时，
$$
           H(\mathrm i y,-\mathrm i z)=
               \mathbb E e^{\mathrm i(y+z) Z_{y/(y+z)}} .
$$
故可选正轴内的两个非退化紧区间 $I,J$，使 $\Delta H$ 在这片虚边界上绝对值的二重积分趋零。对于两个开象限中的固定 $a,b$，分别记对应虚边界段的调和测度为 $\omega_a(I),\omega_b(J)>0$。由 $\log(|\Delta H|/2)$ 分别次调和、全边界至多零，依次取两次圆周平均并用 Jensen，
$$
      \frac{|\Delta H(a,b)|}{2}
         \le
       \left(
       \frac{\int_{I\times J}|\Delta H(\mathrm i y,-\mathrm i z)|
                           d\omega_a(y)\,d\omega_b(z)}
                      {2\omega_a(I)\omega_b(J)}
       \right)^{\omega_a(I)\omega_b(J)} .
$$
可先将对数从下方截于 $-M$，最后送 $M\to\infty$。调和测度在所取紧区间有有界密度，故内部差趋零。由每个正实点附近的一致全纯界及恒等定理，收敛延伸到正实点，且在紧集上一致。例如用两变量 Cauchy 估计抽一致收敛子列，每个局部极限在邻域与象限之积相交的开集为零。取 $a=cu,\ b=(c-1)u$ 得 (2)。

## 凸序的充分条件

在同一份标记权下，若对上述开区间内每个 $p$，两份 $Z_p$ 在凸序下可比，同时
$$
                \left|\Delta\,\mathbb E\sum_\gamma\ell_\gamma^2\right|
                           \longrightarrow0 ,
$$
则 (1) 成立。事实上两份均值都是零，二阶矩为 $p(1-p)\mathbb E\sum\ell_\gamma^2$。给任意相位 $\theta$，$t^2 x^2/2\pm\cos(tx+\theta)$ 都凸，所以
$$
       \big|\Delta\,\mathbb E e^{\mathrm i tZ_p}\big|
          \le\tfrac12t^2p(1-p)
                          \left|\Delta\,\mathbb E\sum_\gamma\ell_\gamma^2\right|.
                                                                    \tag{4}
$$
对随机表不需要在全部环境中同时可比，只需在趋于全质量的部分成立。

比较有序振幅 $a^+\ge a^-$ 时，两份图可各点都用共同的 $d_i=v_i a_i^-$。具体地先比较
$\ell_\gamma^\pm=\sum_i d_i T_i^\gamma/a_i^\pm$。
对这些时间，(4) 右边的二阶差由[同圈概率 (2)](../insert/point.md#只按圈号分组)及单调性控制到 $J_2(a^+)-J_2(a^-)$。最后在大表按[共同标记 (3)](../insert/point.md#只在较小图的点集上比较)恢复 $v_i a_i^+$ 即可。故对三、四分量，若能在给定有序耦合下证明该凸序比较，便得到所需保留率条件，且结论适用于全部固定剂量。

[割边比较](bridge.md)已有直接估计。一般 XY 图上此处没有证明任意分数的凸序。(1) 只在 $p=1/2$ 上成立时尚不能使用上述边界延拓。
