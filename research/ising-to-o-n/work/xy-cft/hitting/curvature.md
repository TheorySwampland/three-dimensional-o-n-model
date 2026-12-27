# 三球面上任意正窗的体积、曲率及共同常数

**伸缩不动磁聚点上的推导，待复核。** 沿用[三球面强场展开](sphere.md)的 $P,h,d=3-h,\nu=1/d,c_P,B_P,\mathcal F(P)$。$a$ 为单位圆三球面 $S^3$ 上严格正的光滑标量，$d\sigma$ 为球面体积元，令
$$
           F_P(T,a)=\log E_P e^{T\widehat X(a)},\qquad
           g_a=a^{2\nu}g_{S^3}.
$$
这里全程只加第一色。则
$$
 \boxed{\begin{aligned}
     F_P(T,a)
          &=c_P\,T^{3\nu}\operatorname{Vol}(g_a)
             -\frac{B_P}{6}\,T^\nu
                       \int_{S^3}\operatorname{Scal}(g_a)\,dV_{g_a}\\
          &\quad+\mathcal F(P)+O_a(T^{-\nu}).
 \end{aligned}}                                                     \tag{1}
$$
常数项与整份 $a$ 无关。等价地，两个系数分别使用
$$
      \int a^{3\nu}\,d\sigma,\qquad
      \int\left(a^\nu+\frac43|\nabla(a^{\nu/2})|^2\right)d\sigma ,
$$
后一个是 (1) 中的总标量曲率除以六，由三维共形 Laplace 算子的换元及球面分部积分即得。也有任意多阶展开，除常数项外只用 $(3-2k)\nu$ 次幂。相应余项对不动场和具有共同正下界、固定各阶导数上界的窗族一致。

## 一枚点的右光滑展开

在每个被测点 $z$ 取立体坐标 $q(0)=z$，$w(x)=(1+|x|^2/4)^{-1}$。欧氏源为 $T A(x)$，其中
$$
              A(x)=w(x)^d a(q(x)).
$$
写 $\epsilon=T^{-\nu}$，以 $m_{T,a}(z)$ 为球面上的均值密度。按[在一枚点换单位](sphere.md#用球面齐次性固定一枚点)，有
$$
          T^{-h\nu}m_{T,a}(z)
                   =\mathfrak m_{A(\epsilon\cdot)}(0).              \tag{2}
$$
这里只用立体坐标及伸缩，不要求加场后旋转不变。右边在 $\epsilon=0$ 有光滑延拓，其奇次导数全零。

说明为何[曲率零处的证明](sphere.md#在曲率零处的全部阶)仍适用。$\chi_R$ 为原点半径 $R$ 球的指示。先将 $A(\epsilon x)$ 乘 $\chi_R$，$|\epsilon| R\le c$ 时在整球共同有上下界，故截断误差仍为 $C e^{-c'R}$。固定阶 $\partial_\epsilon^j$ 的源导数截于此球后，其一阶和上确界范数至多 $C_j R^{3+j}$，未截时至多 $C_j|\epsilon|^{-3-j}$，因为
$$
         |\nabla^j A(x)|\le C_j (1+|x|)^{-2d-j}.
$$
因此该文 (5)–(8) 的有限差商、二倍半径比较及对数截断仍成立，只把 $s$ 换为 $\epsilon$ 并用 $|\epsilon| R\le c$。有限球上把 $x$ 换成 $-x$ 不改原点读数，所以奇次系数为零。此证明对将 $a$ 再作有界族的保向共形变换、同时带上源权的情形也一致。

## 去掉源的一阶项

以 $A_0=A(0)=a(z)$，施一次固定原点、导数为恒等的特殊共形变换
$$
      \kappa_b(x)=\frac{x-b|x|^2}{1-2b\cdot x+|b|^2|x|^2},
           \qquad \ell_b(x)=(1-2b\cdot x+|b|^2|x|^2)^{-1}.
$$
把 $A$ 换成 $\widetilde A=\ell_b^d A\circ\kappa_b$，不改 (2) 的值。确实在伸缩前用球面场的共形性，点权为一。变换的极点在三球面坐标下是普通点，$b$ 有界时变后仍是具有共同界的球面正窗。取 $b=-\nu\nabla\log A(0)/2$，则 $\nabla\widetilde A(0)=0$。由
$$
        \Delta(\ell_b^{1/2} f\circ\kappa_b)
                 =\ell_b^{5/2}(\Delta f)\circ\kappa_b
$$
取 $f=A^{\nu/2}$，或直接二阶求导，得
$$
 \begin{aligned}
       \Delta\widetilde A(0)
          &=\Delta A(0)+(\nu/2-1)\frac{|\nabla A(0)|^2}{A_0}\\
          &=\Delta_{S^3} a(z)-\frac{3d}{2}a(z)
                            +(\nu/2-1)\frac{|\nabla a(z)|^2}{a(z)} .
 \end{aligned}                                                       \tag{3}
$$
Laplace 算子取二次偏导之和。以后只须计算线性响应，避免了两个一阶梯度插入时的整空间三点积分。

齐次强度 $A_0$ 的原点磁化为 $3\nu c_P A_0^{3\nu-1}$。纵向连通二点的二阶空间矩按伸缩为
$$
       \int_{\mathbb R^3}|x|^2 G^\parallel_{P,A_0}(0,x)\,dx
              =4\nu^2 B_P A_0^{\nu-2}.
$$
后式由[两个发散系数](sphere.md#两个发散系数及有限部)及 $-(5-2h)\nu=\nu-2$。对截断源 $\chi_R\widetilde A(\epsilon x)$ 在零处取 $\epsilon^2$ 的系数。一次源变分为零，二次变分是 $\tfrac12 x^{\mathsf T}\nabla^2\widetilde A(0)x$ 的插入。按旋转对称、指数尾及 (2) 的系数收敛，送 $R\to\infty$ 得
$$
    T^{-h\nu}m_{T,a}(z)=3\nu c_P a^{3\nu-1}
         +T^{-2\nu}\frac{2\nu^2 B_P}{3}
                         a^{\nu-2}\Delta\widetilde A(0)
         +O_a(T^{-4\nu}).                                          \tag{4}
$$

## 在正窗间积分

对球面窗作方向导数，
$$
          \partial_v F_P(T,a)=T\int v(z)m_{T,a}(z)\,d\sigma(z).
$$
代入 (3)–(4)，利用 $1+h\nu=3\nu$ 及分部积分即得
$$
 \partial_v F_P(T,a)=
        \partial_v\left[
         c_P T^{3\nu}\int a^{3\nu}\,d\sigma
        -B_P T^\nu\int
             \left(a^\nu+\frac{\nu^2}{3}a^{\nu-2}|\nabla a|^2\right)d\sigma
                    \right]
        +O_a(T^{-\nu}\|v\|_1).
$$
沿连接 $1$ 与 $a$ 的线段积分，右边的误差仍为 $O_a(T^{-\nu})$，故由[常数窗的有限部 (1)](sphere.md#结论)得到 (1)。同理保留 (2) 的任意多阶，再逐项沿线段积分，给出全阶结论。拉回欧氏测试不需要给磁场的配分另乘一个度量归一化因子。因此这里只认定了同一概率律下的常数对所有正窗不变，尚未由此确定不同 $P$ 的常数关系。
