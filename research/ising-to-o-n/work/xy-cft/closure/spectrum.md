# 有界谱中的磁块完全由解析漂移读取

**原格推导，待复核。** C154 取 [C147 (1)–(4)](curve.md#有界谱和读数) 以及 [C153 (1)–(2)](jacobian.md#两种导数精度) 的同一批实际中心，仍可用 [C149 的高点](crest.md#结论)。$B=4\pi\mathcal C$，$a=|e_i|$，$y_0=\lim e_i/a$。写
$$
       M=P_0P_{\rm m},\qquad K=P_{\rm m}D_0P_{\rm m},\qquad
       \xi_i=\mathcal J^{-1}x_i^\sharp,\qquad
       g(\xi)=\ell^{-1}\mathcal J^{-1}f(\mathcal J\xi).
$$
$M$ 是正交投影，$K$ 仅在 $M S$ 上非零。将 $M,K$ 视为磁空间上的矩阵。写 $D_f$ 如 C153。下文的 $\operatorname{sym}$ 用基点的真实二点内积。

## 结论

可从同一实解析芽读取
$$
 \boxed{\begin{aligned}
        &\frac{g(\xi_i)}{a^2}\longrightarrow
                         -\tfrac12 P_{\rm m}B(y_0)y_0,\\
        &\text{$D_f(x_i^\sharp)/a$ 的有界谱投影及其压缩}
                                   \longrightarrow (M,K),\\
        &D^2 g(0)[u,v]=P_{\rm m}B(u)v
                                 \qquad(u,v\in S_{\rm m}).
 \end{aligned}}                                                     \tag{1}
$$
与 C147 配合，完整有界谱的两行已知
$$
         P_{\rm m}D_0 P_{\rm m}=K,\qquad
         P_{\rm m}D_0 P_{\rm x}=-M B(y_0)P_0P_{\rm x}.
$$
未假定 $D_*(t_i)/a$ 在余部有共同上盖。

令 $M_i$ 为第二行的有界谱投影，$L_i^f=O^\mathsf T G(x_i^\sharp)^{1/2}\mathcal J\to1$。则对 $h\in M S$ 在任一固定紧集一致有
$$
  \boxed{\quad
       \frac{g(\xi_i+a (L_i^f)^{-1} M_i h)}{a^2}
         \longrightarrow -\tfrac12 P_{\rm m}B(y_0)y_0
                         -K h+\tfrac12 P_{\rm m}B(h)h .
      \quad}                                                        \tag{2}
$$
对同一弧上任一 $z$ 及其报告时刻 $j$，写 $h(z)=P_{\rm m}X(z)$。实际位移还满足
$$
 \boxed{\quad
    \frac{D_f(x_i^\sharp)L_i^f(\xi_j-\xi_i)}{a^2}
          \longrightarrow \tfrac12 P_{\rm m}
          \big(B(y(z))y(z)-B(y_0)y_0+B(h(z))h(z)\big).
     \quad}                                                         \tag{3}
$$
这个式子保留全部磁输出，包括出现在无界谱上的项。若先用 $\xi_j-\xi_i=a h(z)+o(a)$ 在左边代入，可能丢掉这些项。

## 先分开两种谱压缩

对固定维数实对称矩阵 $A_i$，某一子列上都可用谱框架将本征值分成有界者和模趋无穷者，有界本征值及其对应的压缩矩阵均收敛。若其有界谱投影及压缩分别趋于 $P,A$，则
$$
        P S=\{\lim z_i: z_i\text{ 收敛且 } \sup|A_i z_i|<\infty\}.
$$
且对其中两列 $z_i,w_i$，$\langle w_i,A_i z_i\rangle\to\langle w,A z\rangle$。这两点只用无界谱分量由最小本征值模的倒数控制，反向直接取各自有界谱投影。

第一步，用在中心 [Ga16](../gas/matrix.md#从有限倍率读回矩阵) 及 [Ga20](../gas/slot.md#选与模板图正交的代表) 的同一图标架
$$
                    U_i=\begin{pmatrix}1&C_i\\B_i&1\end{pmatrix}.
$$
$\|B_i\|+\|C_i\|\le C_\epsilon d^{\gamma-\epsilon}$，和张量 $B$ 分开。在 $U_i^{-1}(D_*/a)U_i$ 两份交叉块都有共同界。其磁对角块为 $D_{\rm m}/a+o(1)$。确实原矩阵的交叉块按 [Ac14](../activation/block.md#对真实列和换算的结论) 为 $O(d^{\gamma-\epsilon})$，这里指除以 $a$ 以前。对角块的变换差至少包含两份近半阶，除以 $a$ 后仍趋零。

若磁向量 $z_i$ 趋于 $z$ 且 $D_{\rm m}z_i/a$ 有界，则 $D_* U_i(z_i,0)/a$ 有界，故 $z\in M S$。反向对任一 $z\in M S$ 取完整有界谱的投影列，再作 $U_i^{-1}$ 换基，磁分量仍趋于 $z$，非磁分量趋零。由图内交叉块有界得磁分量被 $D_{\rm m}/a$ 作用以后仍有界。故 $D_{\rm m}/a$ 的有界谱投影必趋于 $M$。用两份磁向量的图提升和上述双线性极限，得对应压缩矩阵为 $K$。可先逐个更小子列取谱框架，所得两项均已唯一确定。

第二步应用 [C153 (2)](jacobian.md#两种导数精度)。对有界列 $z_i$，
$$
       D_f(x_i^\sharp) z_i/a \text{ 有界}
            \quad\Longleftrightarrow\quad
       D_{\rm m} U_{t_i} z_i/a \text{ 有界}.
$$
反向只须用 $U_{t_i}^{-1}$ 的共同界吸收一项 $o(1)|D_f z_i|/a$。在有界时两向量相差 $o(1)$，$U_{t_i}\to1$，与第一步的 $U_i$ 是两份不同的换基。因此同样由双线性极限给 (1) 第二行。第一行为 [C140 (1)](static.md#完整矩阵作用在真实列上)。最后一行由[磁柱漂移的二次项](../transport/order.md#显式的有限阶判别)极化得到，$F-f\in\mathfrak m(h)$ 且 $(h)\subset\mathfrak m^2$，故解析替代保留这一阶。

## 在同一磁梯度上展开

由 [解析配对 (1)](../transport/force.md#解析替代与相对配对)，$|\operatorname{skew}(G Df)|\le C |f|$，所以
$$
       Dg(\xi_i)=-(L_i^f)^{-1}D_f(x_i^\sharp)L_i^f+O(a^2).
$$
在 (2) 直接用普通二阶 Taylor，投影后的线性项由 (1) 第二行给出。又 $\xi_j-\xi_i=a h(z)+o(a)$，在 (3) 中只将它代入二次项，两个端点的 $g/a^2$ 用各自 (1) 第一行的同一证明，得所列等式。最后 $M$ 作用于 (3) 后恢复 [C147 (3)](curve.md#有界谱和读数) 的磁部分。这里使用有界谱投影本身也收敛，因而可在已知整份输出有界后作投影。
