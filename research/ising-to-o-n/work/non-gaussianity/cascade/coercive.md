# 无迹 Hessian 与球面 Poisson 方程共同控制整个梯度

**研究推导，待复核。** 对[实能量的球面方程](../arrival/bochner.md)，令 $\mathcal K$ 为该页两份矩阵不能交换的平方和。以下证明，在边强行和有界且每点至少有一条固定正强邻边时，任意梯度的总能量由 $\mathcal K$ 与散度平方之和控制，常数与图的大小无关。因而若磁极点要求余项发散，$\mathcal K$ 必须和梯度总能量同阶发散。这里的常数还不能将余项直接吸收。

## 结论

有限零场铁磁单位球面图，$N\ge3$ 固定，边强 $J$ 无对角，假定
$$
            \max_i\sum_j J_{ij}\le D,\qquad
                 \min_i\max_j J_{ij}\ge d>0 .
$$
取乘积球面上的 Gibbs 概率 $\mu$ 及光滑实函数 $u$，记
$$
 \begin{gathered}
    h_i=\sum_j J_{ij}x_j,\quad
    \Pi_i=I-x_ix_i^{\mathsf T},\quad
    W_i=\nabla_i u,\qquad B_{ij}=\nabla_j W_i,\\
    \mathcal D=\mathbb E\sum_i |W_i|^2,\qquad
                 V=\mathbb E|\nabla^* W|^2 ,
 \end{gathered}
$$
$x_i$ 为单位自旋，$\nabla^*$ 为 Gibbs 内积的伴随。取全体实对称 $N$ 阶矩阵的 Frobenius 正交归一基 $\mathcal B$，置
$$
 \begin{gathered}
   R_i(Q)=\Pi_i Q\Pi_i+(x_i^{\mathsf T}Q x_i)\Pi_i,\\
   K_{ij}=\tfrac12\sum_{Q\in\mathcal B}
           \|R_i(Q)B_{ij}-B_{ij}R_j(Q)\|_{\rm F}^2,\qquad
                 \mathcal K=\mathbb E\sum_{ij}K_{ij}.
 \end{gathered}
$$
则
$$
             \boxed{\qquad \mathcal D\le C_{N,D,d}\,(V+\mathcal K).
                     \qquad}                                      \tag{1}
$$
不要求 $u$ 在共同旋转下不变，也不要求 $J$ 的每行有界个非零元。以下证明中未标注的常数只依赖 $N,D,d$。

## 点态矩阵界

写 $c=x_i\cdot x_j,\ n=N-1$。有
$$
       K_{ii}=\tfrac n2\left\|B_{ii}
                  -\frac{\operatorname{tr} B_{ii}}n I_{T_{x_i}}\right\|_{\rm F}^2,
         \qquad K_{ij}\ge\tfrac38(1-c^2)\|B_{ij}\|_{\rm F}^2 .
                                                                    \tag{2}
$$
第一式用 $B_{ii}$ 对称，$R_i$ 的标量项与它交换，再对切空间的实对称基求和。

第二式只须处理 $|c|<1$。取 $x_i,x_j$ 共同垂直空间的同一组正交单位基，维数 $r=N-2$。两个切空间各在最前方补一根向量，分别取
$$
       (x_j-cx_i)/\sqrt{1-c^2},\qquad (x_i-cx_j)/\sqrt{1-c^2}.
$$
两根内积为 $-c$。在这些基下记
$$
      B_{ij}=\begin{pmatrix}t&b^{\mathsf T}\\a&M\end{pmatrix},
       \qquad M=\lambda I+M_s+M_a ,
$$
后两项为对称无迹及反对称部分。利用
$\sum_Q Q_{ab}Q_{de}=(\delta_{ad}\delta_{be}+\delta_{ae}\delta_{bd})/2$，得
$$
    \sum_Q R_i(Q) B_{ij} R_j(Q)
       =\begin{pmatrix}
             2t-c\operatorname{tr}M/2 & b^{\mathsf T}-ca^{\mathsf T}/2\\
             a-cb/2 &(M^{\mathsf T}+(\operatorname{tr}M-ct)I)/2+c^2 M
             \end{pmatrix}.
$$
在 $K_{ij}$ 的展开中，两平方项之和为 $(N/2+1)\|B_{ij}\|_{\rm F}^2$。减去上式与 $B_{ij}$ 的内积，得到
$$
 \begin{aligned}
  K_{ij}
    &=\tfrac r2\big[(t+c\lambda)^2+3(1-c^2)\lambda^2\big]
                 +\tfrac N2(|a|^2+|b|^2)+c\,a\cdot b\\
    &\quad+\big((N+1)/2-c^2\big)\|M_s\|_{\rm F}^2
                 +\big((N+3)/2-c^2\big)\|M_a\|_{\rm F}^2 .
 \end{aligned}
$$
首个括号的二元矩阵行列式是 $3(1-c^2)$，迹至多四，且 $r\ge1$，故有 (2)。

## 抽出不读本点的一次球谐

若 (1) 不成立，取一列 $\mathcal D=1,\ V+\mathcal K\to0$。由[散度平方 (5)](../arrival/bochner.md#散度平方)，
$$
                    \mathbb E\sum_{ij}\|B_{ij}\|_{\rm F}^2\lesssim1 .
                                                                    \tag{3}
$$
确实曲率项及作用的 Hessian 项绝对值均由 $C_{N,D}\mathcal D$ 支付。设 $P_i$ 为只将 $x_i$ 按均匀球面概率积分的算子，保留全部其它坐标。给定其它坐标后的 Gibbs 密度正比于 $e^{x_i\cdot h_i}$，与均匀概率双向可比，常数至多 $e^{2D}$。定义
$$
            U_i=N P_i(x_i u)=\frac N{N-1}P_i W_i .
$$
第二式用球面线性函数的一次分部，$P_i W_i$ 是在实环境空间中积分。$x_i\cdot U_i$ 为 $u$ 在该坐标的一次球谐投影。于是
$$
   \mathbb E\sum_i\left(
           |W_i-\Pi_i U_i|^2
                 +\|B_{ii}+(x_i\cdot U_i)I_{T_{x_i}}\|_{\rm F}^2
                        \right)\longrightarrow0,\qquad
                    \mathbb E\sum_i |U_i|^2\lesssim1 .              \tag{4}
$$
具体地，在单个均匀 $n$ 维球面上，次数 $l$ 的球谐特征值为 $\lambda_l=l(l+n-1)$，由欧氏 Laplace 的极坐标式作用在齐次调和多项式得到。球面多项式按调和分解及稠密性给全部特征空间。由球面分部及 Ricci 项，对应的无迹 Hessian 平方积分是 $(n-1)\lambda_l(\lambda_l-n)/n$ 乘函数二阶范数的平方。次数至少二时，它一致控制梯度和整个 Hessian 的平方积分。各次积分正交，由 $n\ge2$、(2) 和条件密度可比性即得 (4)。

此外
$$
 \boxed{\qquad
   \sum_{i\ne j}\mathbb E(P_i\|B_{ij}\|_{\rm F})^2\to0,\quad
   \sum_{i\ne j}\mathbb E\left(\|\nabla_j U_i\|_{\rm F}^2
                              +|U_i-P_jU_i|^2\right)\to0 .
            \qquad}                                                 \tag{5}
$$
为证第一项，固定 $0<\epsilon<1$。在 $1-c^2\ge\epsilon$ 处用 (2) 和 Cauchy，在余下的小球冠先用均匀球面下其概率至多 $C\epsilon^{(N-1)/2}$，再用 Cauchy。由 (3) 得
$$
           \sum_{i\ne j}\mathbb E(P_i\|B_{ij}\|_{\rm F})^2
                \lesssim \epsilon^{-1}\mathcal K+\epsilon^{(N-1)/2}.
$$
先取列极限再送 $\epsilon\downarrow0$。第二项由 $\nabla_j U_i=\tfrac N{N-1}P_i B_{ij}$ 及 $x_j$ 上的球面 Poincaré 不等式直接得到。这里没有直接除以可能很小的 $1-c^2$。

## 撤去条件权后检验奇部分

置
$$
       D_i=(h_i\cdot x_i)\Pi_iU_i+(U_i\cdot x_i)\Pi_i h_i,\qquad
                  Y_i=e^{-h_i\cdot x_i}D_i .
$$
关于本点 $x_i$，$D_i$ 是奇函数，$\Pi_i U_i$ 是偶函数。因 $U_i,h_i$ 不读 $x_i$，
$$
       |Y_i|+\|\nabla_iY_i\|_{\rm F}\lesssim |U_i|,\qquad
       \|\nabla_jY_i\|_{\rm F}
           \lesssim \|\nabla_j U_i\|_{\rm F}+J_{ij}|U_i|
                                                     \quad(j\ne i).
$$
故 (4)、(5) 及行和上界给 $\mathbb E(\nabla^*Y)^2\lesssim1$，只须在[散度平方](../arrival/bochner.md#散度平方)中对导数积用 Cauchy。因 $V\to0$，将同一公式极化得
$$
 \begin{aligned}
 o(1)
   &=\mathbb E[(\nabla^*W)(\nabla^*Y)]\\
   &=\mathbb E\left[
       \sum_{ij}\langle B_{ij},\nabla_jY_i\rangle_{\rm F}
        +\sum_i(N-2+h_i\cdot x_i)\langle W_i,Y_i\rangle
        -\sum_{ij}J_{ij}\langle W_j,Y_i\rangle\right].
 \end{aligned}                                                      \tag{6}
$$
这里用到 $B_{ji}=B_{ij}^{\mathsf T}$。先消去跨点的两项。

* 首和中 $i\ne j$ 的部分，含 $\nabla_j U_i$ 者由 (3)、(5) 趋零。其余项总绝对均值至多
$$
        C\sum_{i\ne j}J_{ij}\mathbb E[(P_i\|B_{ij}\|_{\rm F})|U_i|]
                                \longrightarrow0 ,
$$
    用到 $U_i$ 不读本点、条件密度可比和 $\sum_{ij}J_{ij}^2\mathbb E|U_i|^2\lesssim1$。
* 最后一和中，先将 $W_j$ 换为 $\Pi_j U_j$，再将 $U_j$ 换为 $P_i U_j$，由 (4)、(5) 及有界行和，总误差趋零。现在 $\Pi_j P_i U_j$ 完全不读 $x_i$，$Y_i$ 中的指数恰好消去 $x_i$ 条件密度，奇性使积分为零。

由 (4)，其余项中的 $W_i,B_{ii}$ 可以换成 $\Pi_i U_i,\nabla_i(\Pi_i U_i)$，总误差仍趋零。对第一项在 $x_i$ 上分部积分，所得向量场为
$$
     \nabla_i^*\nabla_i(\Pi_i U_i)
                     =\Pi_i U_i+(U_i\cdot x_i)\Pi_i h_i .
$$
因为 $\nabla_i(\Pi_i U_i)=-(x_i\cdot U_i)I_{T_{x_i}}$。和 (6) 的第二项合并，乘 $Y_i$ 前恰为 $(N-1)\Pi_i U_i+D_i$。首项仍由奇性消失，因此
$$
            \sum_i\mathbb E[e^{-h_i\cdot x_i}|D_i|^2]\to0,
             \qquad \sum_i\mathbb E[|h_i|^2|U_i|^2]\to0 .           \tag{7}
$$
要得后式，在单位 $h,U$ 上积分
$|\Pi_x(h U^{\mathsf T}+U h^{\mathsf T})x|^2$。若均值为零，该对称矩阵必为标量阵，但它秩至多二，$N\ge3$，且不可能为零。由紧性给统一正下界。

最后对每点 $i$ 选 $j=j(i)$ 使 $J_{ij}\ge d$，由 (5) 在 (7) 里可将 $U_i$ 换成 $P_j U_i$。由于 $P_j |h_i|^2\ge J_{ij}^2$，条件密度可比性给出 $\sum_i\mathbb E|P_j U_i|^2\to0$。再用 (5)、(4) 得 $\mathcal D\to0$，与规范矛盾，即证 (1)。

## 在磁极点上的限制

取[磁极点的有限图](../arrival/polemode.md)，固定有限 $N\ge3$。原图是三维最近邻，选周期磁化率端点 $\beta_*$，使用 W 及所引页的可积二荷纪录。在实际使用 (1) 时只须下界 $d>0$ 与上界 $D<\infty$。最近邻正强度提供前者，后者对增加的秩一项用 $\|\ell\|_\infty\sum_i\ell_i\lesssim1/(R^3 g_R)$，由该页的窗单位及普通增长一致有界。对[球面 Poisson 方程](../arrival/bochner.md#能量与无迹张量)的磁极点方向，有 $V\to2N$，而 $\tfrac32\mathcal E-\mathcal K\to\infty$。由 (1) 及 $\mathcal E\le D\mathcal D$，于是
$$
           \mathcal D\to\infty,\qquad
                       \mathcal K\asymp\mathcal E\asymp\mathcal D .
$$
这里尚未取得 $\mathcal K\ge\tfrac32\mathcal E-O(V)$ 所需的常数。
