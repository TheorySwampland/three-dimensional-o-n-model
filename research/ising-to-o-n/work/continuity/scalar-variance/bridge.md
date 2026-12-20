# 有界扩散能量的读数与梯度流

沿用[象限角扩散](diffusion.md)的零场纯态。记 $Y_i=e^\perp\cdot s_i$，$e^\perp=(-1,1)/\sqrt2$，
$$
  \Phi_R(g)=R^{-5/2}\sum_i g(i/R)Y_i,\qquad
  A=A_T>0,\qquad
  Z_R(f)=J_R^\nabla(f)-\frac m A\Phi_R(-\Delta f).
$$
$A$ 是[横向自旋场](../spin-wave.md)的格林系数，$\Delta$ 为连续 Laplace 算子。

**结论。** 存在一列 $R\to\infty$，对于任何依赖于象限角的 $G_R\in\operatorname{Dom}D$，只要
$$
             \sup_R\big(\|G_R\|_2+R\|D G_R\|_2\big)<\infty ,
$$
就有
$$
   \boxed{\qquad
             \nu(G_R Z_R(f))\longrightarrow0
              \qquad(f\in C_c^\infty(\mathbb R^3;\mathbb R)).
         \qquad}                                                   \tag{1}
$$
可以在所取列上再任意取子列。若另外的 $G_R$ 可由上述有界能量类在二阶范数中一致逼近，能量常数允许依赖逼近精度，则 (1) 也成立。

## 识别可测的磁场

取 $X_i=e\cdot s_i$，则 $r_i=2X_iY_i$。由[局部非标量的横向极限 (1)](../observable.md#定理)，
$$
           F_R(g)-\frac{m_r}m\Phi_R(g)\longrightarrow0
                                \quad\text{在二阶范数中}.           \tag{2}
$$
这里 $m_r=\mu(v_0g_0)>0$ 由[扩散 (8)](diffusion.md)，正是 $\nu(\partial_{\theta_0}r_0)$。本式对光滑紧支和半开立方体指示都成立。因此极限的 $F$ 与 $\Phi$ 生成相同的信息。取可数稠密的光滑紧支测试及 $\epsilon_j=2^{-j}$，使[扩散后可测性](noise.md)的结论同时生效。以下沿所得的列。

对给定测试 $f$，沿任意子列再取联合极限，包括 $G_R$、初始磁窗和
$$
             B_{R,j}=I_{\epsilon_j,R}\widehat J_R(f).
$$
二阶有界给紧性。角流有[统一的次高斯界](../decouple.md#联合极限与散度)，所用推导在固定零角边界仍成立，因为把边界视为定角标签后无偏移的 Fourier 系数仍然非负。故由条件期望和半群的收缩性，$B_{R,j}$ 关于两个指标有统一四阶界。$\Phi_R$ 同样有。和 $G_R$ 的乘积因此一致可积。各 $B_{R,j}$ 的极限 $B_j$ 对 $\Phi$ 可测，且 $\sup_j\|B_j\|_2<\infty$。

## 先取极限再撤去短时平均

对任意 $\operatorname{Dom}D$ 中的 $H_R$，谱定理及自伴性给
$$
 \big|\nu(H_R J_R^\nabla(f))-\mu(H_R B_{R,j})\big|
    \le C_f\sqrt{\epsilon_j} R\|D H_R\|_2 .                        \tag{3}
$$
取 $H_R=h(F_R(g_1),\ldots,F_R(g_l))$，其中 $h$ 有界光滑且前两阶导数有界，$g_a$ 光滑紧支。由链式法则 $R\|D H_R\|_2$ 一致有界。局部旋转分部积分直接给
$$
 \begin{aligned}
  \nu(H_R J_R^\nabla(f))
    &=\sum_a \nu\left[
       (\partial_a h)(F_R(g_1),\ldots,F_R(g_l))\,
       R^{-3}\sum_i f(i/R)g_a(i/R)\partial_{\theta_i}r_i
                         \right]\\
    &\longrightarrow m_r\sum_a
             \mathbb E[(\partial_a h)(F(g_1),\ldots,F(g_l))]
                           \int f g_a .
 \end{aligned}
$$
末步用平移遍历性对有界局部读数作加权平均。由 (2) 和 $\Phi$ 的高斯分部积分，极限是
$$
      \mathbb E\left[h(F(g_1),\ldots,F(g_l))\frac{m}{A}
                                \Phi(-\Delta f)\right].
$$
由 (3)，$j\to\infty$ 时 $B_j$ 对上述稠密测试的配对有同一极限。因 $B_j$ 本身对 $\Phi$ 可测且有一致二阶界，故在**整个联合极限空间**中
$$
                       B_j\rightharpoonup\frac m A\Phi(-\Delta f)
                                \quad\text{于 }L^2 .
$$
现在 (3) 改取 $H_R=G_R$，先送 $R$ 后送 $j$，即得 (1)。只需对可数稠密的 $f$ 作此证明，其余用[旋转得分界 (7)](diffusion.md)和 $\Phi_R$ 的格林界逼近。由 $Z_R(f)$ 一致二阶有界，最后的逼近断言也成立。

这里仅对短时平均的梯度流证明了初始磁场可测性。未假定任意有界扩散能量的读数都是磁场的函数。
