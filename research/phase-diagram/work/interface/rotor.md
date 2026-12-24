# 任意 Gibbs 态的相容半角密度矩阵

**研究推导，待复核。** 取 XY 模型，任意 $\beta>0$，$\eta$ 是任意 Gibbs 态。使用[双角平方展开](../../../ising-to-o-n/work/ising-ii/prism/replica.md#表示)，不过把差角在每个有限窗外都固定到零。这样得到的一族正算子在偏迹下相容。其角坐标给原态，动量只读独立整数边流的散度。两个读数可以在不相交的点集上同时做，而且相互独立。这里没有假定 $m_*=0$。

## 核与偏迹

对有限点集 $A$，写 $p_A$ 为 $\eta$ 的角边缘相对于乘积 Haar 概率的密度，取连续版本。对 $\phi\in\mathbb T^A$ 以零延至外部，令
$$
  g_A(\phi)=\exp\!\left\{\beta\sum_{ij:\,\{i,j\}\cap A\ne\varnothing}
                                 [\cos(\phi_i-\phi_j)-1]\right\}.
$$
在 $L^2(\mathbb T^A)$ 上取核
$$
                  K_A(x,y)=p_A(x+y)\,g_A(x-y).
$$
则有
$$
      \boxed{\qquad
        K_A\succeq0,\qquad\operatorname{Tr} K_A=1,\qquad
        \operatorname{Tr}_{A\setminus B}K_A=K_B\quad(B\subseteq A).
             \qquad}                                                \tag{1}
$$
给定真实盒外角 $\tau$，在 $x,y$ 的外邻都补同一个 $\tau/2$。每条有关边的核因子除正的常数外是
$$
        \exp\{2\beta\cos(x_i-x_j)\cos(y_i-y_j)\}.
$$
因此条件核是实函数张量平方的正和，展开绝对一致收敛。积分对角得 $\int p_A(2x)dx=1$，因而为迹类。混合外角后仍然成立。取偏迹时，$A\setminus B$ 的差角都为零，和角按乘积 Haar 积分，即得 (1) 末式。换言之，若从一个更大窗开始，偏迹不会将差角改成自由外界。

## 每份动量条件都保留原角律

每条有向书写的底边取两个相互独立的 $\operatorname{Pois}(\beta/2)$，读两数之差作整数边流，不施加任何守恒条件。以 $P_A(b)$ 记在 $A$ 各点的散度分布，便有
$g_A(\phi)=\sum_b P_A(b)e^{\mathrm i b\cdot\phi}$。记
$c_\eta(q)=\eta(e^{-\mathrm i q\cdot\theta})$。在标准 Fourier 基的矩阵元为
$$
     \boxed{\qquad
         (K_A)_{m,n}
           =P_A((m+n)/2)\,c_\eta((m-n)/2),
            \qquad}                                                \tag{2}
$$
非整数输入取零。直接对两个因子展开即可。$P_A$ 没有全格散度为零的约束，也不是[带条件的中点](bridge.md#两个中点记录)。例如每对 $(b+q,b-q)$ 的二阶子式都给
$$
                |c_\eta(q)|P_A(b)
                     \le \sqrt{P_A(b+q)P_A(b-q)} .
$$
取 $b=0$ 是通常的全对齐外角比较。

在 $B\subset A$ 上测 $2x$，在 $C=A\setminus B$ 上测标准 Fourier 基编号 $b_C$。联合律正是 $p_B\otimes P_C$。确实在 $B$ 的角坐标取对角，在 $C$ 做 Fourier 变换再取对角，和角、差角的 Haar 积分分开。因而即使在极稀有的固定动量上条件化，$B$ 的角分布也不改变。

更明确地，给定 $b_C=h$ 后 $B$ 上的正矩阵仍取同一形式
$$
  K_{B\mid h}(x,y)
     = p_B(x+y)\sum_{b_B}\Pr\{b_B\mid b_C=h\}\,
                              e^{\mathrm i b_B\cdot(x-y)}.         \tag{3}
$$
这里条件律直接在那份独立边流中算。对若干不交点集依次做这种读数，可以照通常的散度条件律继续更新。多次只在已删去的点做动量选择，因此允许后续步骤依赖此前的编号。特别取 $h=0$，第二因子等于 $g_A$ 在 $C$ 先积分、再除以剩余自变量全零时的值。这给出在大窗内换成自由角传递的另一种方式。

## 逐点反射

对每个 $i$ 另取角 $a_i$，以 $R_i$ 记酉算子 $R_i f(x)=f(\ldots,a_i-x_i,\ldots)$，它实自伴、平方为一。它们的联合谱给一组随机符号 $\varepsilon_i$。对任意有限 $A$ 有
$$
       \boxed{\qquad
          \mathbb E\prod_{i\in A}\varepsilon_i
                            =P_A(0)\,p_A(a_A) .
             \qquad}                                               \tag{4}
$$
由 (1)，计算左边只须将 $K_A(x,a_A-x)$ 沿 $x$ 积分。右边的 $P_A(0)$ 是 $g_A$ 的积分。这一组符号在所有点上相容，右边保留任意指定的实际角表。在另一个不交集 $B$ 上可同时测量实际角 $\theta_B=2x_B$，有
$$
      \mathbb E\left[\prod_{i\in A}\varepsilon_i F(\theta_B)\right]
               =P_A(0)\int F(t_B)p_{A\cup B}(a_A,t_B)\,dt_B .
$$
若再在 $C$ 上给定动量 $h$，这些式子中的 $P_A(0)$ 只需换成独立边流中 $\Pr(b_A=0\mid b_C=h)$，理由是 (3)。

例如对任意 $\epsilon_i\in\{\pm1\}$，
$$
             \sum_{B\subseteq A}
                     P_B(0) p_B(a_B)\prod_{i\in B}\epsilon_i\ge0.
$$
这是指定全部反射结果的概率乘 $2^{|A|}$。它对任意实角表成立，也可用上面给定动量后的版本。这里只测量互不相交点上的不同种类数据，未将同一点的原角、反射和动量同时赋值。
