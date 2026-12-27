# 圆周短图上的有号交叉项

**研究推导，待复核。** 在[有号检验](eight.md#结论)中，若交叉项 $S(f,h;f,h)\ge0$ 对任意实窗 $f$ 和正窗 $h$ 成立，就足以排除能量型。本文给一个零场铁磁圆周图，使这条更强的符号不成立。特别是将其它分量冻结后逐张用圆周图，并不能仅靠这个符号。这里没有否定三维临界态中可能的符号，也未否定上述检验真正需要的较弱下界。

## 结论

令 $L\ge5$ 为固定整数，取有 $2L$ 条边的圈，按 $0,\ldots,2L-1$ 编号。$z_j=e^{\mathrm i\theta_j}$ 为单位圆周自旋，邻边权重 $e^{J\cos(\theta_i-\theta_j)}$。记
$$
 \begin{gathered}
    h=\delta_0+\delta_L,\qquad
    f=\delta_1+\delta_{L-1}-\delta_{L+1}-\delta_{2L-1},\\
    G(f,g)=\langle z_f\bar z_g\rangle,\qquad
    B(f,h;f,h)=\tfrac12\left(
       G(f,f)G(h,h)+G(f,h)^2-\langle |z_f|^2|z_h|^2\rangle\right).
 \end{gathered}
$$
这里 $B$ 是[正交配对](../traceaxis/exchange.md#正交亏损的符号)的 $S$ 的四倍。则
$$
   \boxed{\quad
    B(f,h;f,h)=-\frac1{J^3}
             \left[\frac{(L-2)^2}{2L}-\frac12\right]+O_L(J^{-4}) .
            \quad}                                                 \tag{1}
$$
因此在 $J$ 充分大时左边严格为负。同时 $B(f,f;h,h)>0$ 且量级为 $J^{-1}$。

## 高斯项

由两条半圈互换的反射性，$G(f,h)=0$。因 $|z_h|^2=2+2\cos(\theta_0-\theta_L)$，所求 $B$ 是
$\operatorname{Cov}(|z_f|^2,\cos(\theta_0-\theta_L))$ 的相反数。

取掉共同角度，在常量的正交补上作 $\theta=J^{-1/2}X$。主项为中心高斯，协方差 $V$ 是图 Laplace 矩阵在这个正交补上的逆，补常向量为零。写
$$
   b=\delta_0-\delta_L,\qquad u=V b,\quad v=V f,\quad
   R_{ij}=V_{ii}+V_{jj}-2V_{ij}.
$$
在这个高斯律下所求协方差恰为
$$
      \sum_{i,j} f_i f_j e^{-(R_{ij}+R_{0L})/(2J)}
                     \left(\cosh((u_i-u_j)/J)-1\right).
$$
在两条半圈上用从 $0$ 往 $L$ 的相同坐标 $k$。$u_k=L/4-k/2$ 在两条上相同，$v$ 在相应内点分别恒为 $1,-1$，端点均为零，直接取图 Laplace 即可。因而 $\sum f_i u_i^m=0$ 对所有 $m\ge0$ 都成立，二次系数消失。三次系数为
$$
     -\tfrac14\sum_{i,j} f_i f_j R_{ij}(u_i-u_j)^2
                =\langle f u^2,V f\rangle-\langle f u,V(f u)\rangle
                =\frac{(L-2)^2}{2L}.                                \tag{2}
$$
最后一步在反射奇函数上 $V$ 就是两条链各自的 Dirichlet 逆，
$D_{ij}=\min(i,j)(L-\max(i,j))/L$。在一条链上，$u_1=-u_{L-1}=(L-2)/4$，故两项之差为 $4u_1^2 D_{1,L-1}$，两条相加即得。

## 角势的四次修正

写 $\nabla_e$ 为沿任一定向的边差。高斯权的首阶修正因子为
$$
    1+\frac1J\big(P-\mathbb E P\big),\qquad
                  P=\frac1{24}\sum_e(\nabla_e X)^4 .
$$
这里期望指上节的高斯积分。在模去整体转动后的紧空间中只有一个能量极小点。其固定小邻域外有指数小的余项，内部用线性坐标的常 Jacobian，在 $|X|\le J^{1/10}$ 泰勒展开，余下的部分由统一高斯尾控制。因此以上密度余项乘任意固定多项式后积分是 $O_L(J^{-2})$。在协方差中两个观测可分别用 $|z_f|^2$ 与 $\cos(\theta_0-\theta_L)-1$，都从 $J^{-1}$ 开始，故只需上述修正。

令 $U=f\cdot X,\ W=b\cdot X$，这是两个正交高斯变量。两个观测的首项分别是 $U^2/J,-W^2/(2J)$。对任意高斯线性形式 $D$，按配对
$$
 \mathbb E[(U^2-\mathbb E U^2)(W^2-\mathbb E W^2)D^4]
                 =24(\mathbb E UD)^2(\mathbb E WD)^2.
$$
所以 (2) 所得的三次系数要另加
$$
               -\tfrac12\sum_e (\nabla_e v)^2(\nabla_e u)^2
                        =-\tfrac12
$$
因为只有四条贴端边，$|\nabla_e u|=1/2$ 在每条边上都成立。代回协方差得 (1)。最后 $z_f=\mathrm i U/\sqrt J+O_L(|X|^2/J)$，$z_h=2+O_L(|X|/\sqrt J)$，同样计算即有
$B(f,f;h,h)=-\tfrac12\langle z_f^2\bar z_h^2\rangle\sim2\mathbb E U^2/J$。
