# 用加噪观测控制相邻层的变化

**研究推导，待复核。** 取[整数层转移](vertical.md)的平稳柱态，$X,Y$ 为相邻两层的完整自旋，横截面为 $\Lambda$。给定独立于它们的高斯向量
$$
      Z=(Z_i)_{i\in\Lambda},\qquad Z_i\sim N(0,\beta_i^{-1} I_N)
                    \quad\text{相互独立}.
$$
对任意实平方可积整层读数 $F$，
$$
\boxed{\quad
   \mathbb E|F(X)-F(Y)|^2
     \le 2\,\mathbb E\operatorname{Var}(F(X)\mid X+Z)
     = 2\inf_g\mathbb E|F(X)-g(X+Z)|^2 .
      \quad}                                                         \tag{1}
$$
$g$ 可用全部带噪数据，也可只用一个指定局部子集给出上界。这一结论对 $N=1$ 和连续自旋相同。对无限格点零场自由 XY、任意 $\beta>0$ 亦成立。没有要求 $F$ 具有任何固定磁阶、角频率界或导数。

## 半层条件独立

设 $\xi=(X+Y+Z)/2$。按[高斯重叠](vertical.md#竖键的平移)，$(X,Y,\xi)$ 的联合密度正比于
$$
       U(x)\Omega(x)h_x(\xi)\, U(y)\Omega(y)h_y(\xi)
$$
其中 $\Omega$ 是转移顶向量，前两份基准测度是球面的均匀乘积，第三份是 Lebesgue 测度。在给定 $\xi$ 时 $X,Y$ 独立同分布，且
$$
                    X\longrightarrow\xi\longrightarrow 2\xi-Y=X+Z
$$
是 Markov 链。因此
$$
  \tfrac12\mathbb E|F(X)-F(Y)|^2
      =\mathbb E\operatorname{Var}(F(X)\mid\xi)
      \le \mathbb E\operatorname{Var}(F(X)\mid X+Z).
$$
对于无穷截面，先固定有界连续柱函数 $F,g$，把 (1) 对这一对的上界沿自由圆柱耗尽取极限，再用二次稠密性取下确界。这样无需声称无穷维 $\xi$ 条件之下的分解。选任意等距方向作时间轴时只要该方向具有同样的逐点竖键分解即可。

## 正谱的加强

在 $L^2(\operatorname{law}(X))$ 中取一步转移 $P$，即
$P F(x)=\mathbb E[F(Y)\mid X=x]$。有限截面中乘 $\Omega$ 将它送为 $A$。令
$$
      T g(x)=\mathbb E_Z g(x+Z),\qquad K=TT^*,
$$
这里 $T$ 的源空间用 $X+Z$ 的律。(1) 等价于 $K\le P$。实际上
$$
        \boxed{\qquad K\le \frac{P}{1+P-P^2}\le P .\qquad}           \tag{2}
$$
取同一份 $Z$ 平移两层，写 $g_Z(x)=g(x+Z)$。由 $2\xi-Y=X+Z$，任意 $u$ 满足
$$
\begin{aligned}
 |\langle u,Tg\rangle|^2
    &=\big|\mathbb E\big[
        \mathbb E(u(X)\mid\xi)\,\mathbb E(g(2\xi-Y)\mid\xi)
                  \big]\big|^2\\
    &\le \langle u,Pu\rangle\,
         \mathbb E[g(2\xi-Y)g(2\xi-X)]\\
    &=\langle u,Pu\rangle\,
         \mathbb E_Z\langle g_Z,Pg_Z\rangle .
\end{aligned}                                                        \tag{3}
$$
第二行再次用了条件独立同分布。这个不等式也在无穷截面由固定柱函数极限得到，只含相邻两层。$P$ 是正压缩，且
$$
  \mathbb E_Z\langle g_Z,Pg_Z\rangle
      \le \|g\|^2-\langle Tg,(1-P)Tg\rangle.
$$
用 (3) 在 $P^{1/2}u$ 上取对偶，$Tg$ 正交于 $\ker P$ 且
$$
        \|P^{-1/2}Tg\|^2+\|(1-P)^{1/2}Tg\|^2\le\|g\|^2 .
$$
因此 $(P^{-1}+1-P)^{1/2}T$ 为压缩，即得 (2)，函数演算右边在零取零。尤其对低能部分，(2) 把一步损失的系数再改善接近一倍。设已知
$\mathbb E|F(X)-g(X+Z)|^2\le\epsilon^2$，则
$$
 \int_{[0,1]}\frac{1-p^2}{1+p-p^2}\,d\nu_F(p)\le\epsilon^2,
 \qquad
     \langle Tg,(P^{-1}-P)Tg\rangle
                   \le \mathbb E\operatorname{Var}_Z g(X+Z).
                                                                         \tag{4}
$$
前式中 $\nu_F$ 为 $P$ 在 $F$ 上的谱测度，后式在 $X$ 固定时取 $Z$ 方差。$F$ 可以与 $Tg$ 完全不同。对 $m$ 个真实时间步，(1) 的右边乘 $m$ 仍然有效，因为 $1-p^m\le m(1-p)$。无穷截面可直接在圆柱上作此比较再取极限，不需把 $P^m$ 等同于极限态的第 $m$ 层转移。

## 任意阶梯度

下式给出 (4) 的一种精确用法。设 $G$ 是自旋分量上的实值有限指数和
$$
       G(x)=\sum_{a} c_a e^{i a\cdot x},\qquad
       g(x)=\sum_a c_a e^{|a|_*^2/2} e^{i a\cdot x}.
$$
于是 $Tg=G$。多指标按每个位置的每个分量取，记 $|\alpha_i|$ 为位置 $i$ 的总阶。则
$$
 \mathbb E|G(X)-G(Y)|^2
 \le \langle G,(P^{-1}-P)G\rangle
 \le \sum_{|\alpha|\ge1}
 \frac{\prod_i\beta_i^{-|\alpha_i|}}{\alpha!}\,
                 \mathbb E |\partial^\alpha G(X)|^2 .                 \tag{5}
$$
末式即高斯 Hermite 正交展开。也可把 $g$ 的两份指数相乘并对 $Z$ 积分，频率 $a,b$ 给出因子
$\exp(-\sum_i a_i\cdot b_i/\beta_i)$，扣掉两均值之积后按幂级数展开，得到 (5)。多项式也可直接对 Gaussian 卷积取有限逆热级数得到同式。

若每个实分量坐标 $j$ 的频率满足 $|a_j|\le w_j$，令
$$
      W^2=\sum_j w_j^2/\beta_{i(j)},\qquad
            M=\sup_{x\in\mathbb R^{N|\Lambda|}}|G(x)|.
$$
则 (5) 给出
$$
 \boxed{\quad
 \mathbb E|G(X)-G(Y)|^2\le
    \sum_i\beta_i^{-1}\mathbb E|\nabla_i G(X)|^2
                     + C M^2 W^4\qquad(W\le1).
 \quad}                                                             \tag{6}
$$
确实，取 Fourier 变换在 $[-1,1]$ 上为一的 Schwartz 卷积核，按 $w_j$ 缩放并在第 $j$ 个坐标上作用，则保持 $G$，每微分一次转给一个新的核，$L^1$ 代价 $C w_j$。故 $\|\partial^\alpha G\|_\infty\le M \prod_j(Cw_j)^{\alpha_j}$。二阶以上总和由 $M^2(e^{C^2W^2}-1-C^2W^2)$ 控制。(6) 中的上确界需要全部实坐标，但不用付出指数和的系数绝对和。对一般非解析 $G$，可直接在 (1) 中选择 $g$，无需逆热算子。
