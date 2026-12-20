# 局部鞍点响应在有界精度变化下的比较

本页给出拼合[多个强连通分量](saddle-block.md)所需的两个局部估计。$n$ 固定。允许任意正定 $G$，要求精度 $\Lambda=G^{-1}$ 非对角元为 $-J_{uv}\le0$，且
$$
                    c\le G_{ij}\le C\qquad(\text{所有 }i,j).
$$
特别允许最小特征值趋零。对角元可随参数变化，以下 $L$ 在每个参数点都指**固定该点对角元时**的鞍点响应。记
$$
 \begin{gathered}
 H_{uv}=e_u e_v^{\mathsf T}+e_v e_u^{\mathsf T},\qquad
 m_{uv}=(G^{\circ2})^{-1}(G_{\bullet u}\circ G_{\bullet v}),\\
 A_{uv}=H_{uv}-2\operatorname{diag}(m_{uv}),\qquad
 X_e=G A_e G,\qquad L_{e,uv}=(X_e)_{uv}.
 \end{gathered}
$$
一般对角和单位对角可由固定正对角共轭互换，故[鞍点公式](cubic/cross.md#对角约束与几何平均)给出
$L_{ef}=L_{fe}\ge0$，$m_e\ge0$。允许 $u=v$，此时 $A_{uu}=0$。所有 $L$ 一致有界。以下比较常数只依赖 $n,c,C$。

## 结论

对任意两个非自环点对 $e,f$，以及任意点对 $g=uv$，有
$$
 \boxed{\quad
 J_{uv} L_{e,g} L_{f,g}\lesssim L_{ef}\quad(u\ne v),\qquad
 |\partial_{\Lambda_{uv}}L_{ef}|\lesssim L_{ef}+L_{e,g} L_{f,g}.
       \quad}                                                       \tag{1}
$$
非对角精度取对称变量，求导时只改变指定的精度元，**不**对对角作补偿。对角精度微分的第二项为零。导数可在无约束的正定锥内取。

若同一底块有两个精度矩阵 $\Lambda,\Lambda'$，且
$\max_{uv}|\Lambda_{uv}-\Lambda'_{uv}|$ 足够小，则记 $D_g=|\Lambda_g-\Lambda'_g|$ 于非自环点对，有
$$
 L_{ef}(\Lambda')\lesssim
        \sum_{e=g_0,\dots,g_{\ell+1}=f}
             \prod_{j=1}^{\ell}D_{g_j}
                  \prod_{j=0}^{\ell} L_{g_j,g_{j+1}}(\Lambda).
                                                                    \tag{2}
$$
中间标签只须取互异的非自环点对。允许 $\ell=0$。这里未要求 $D_g$ 比 $J_g$ 更小。

## 平方距离与实际边

写 $f=ab,\ e=cd$，取
$$
    r_i=G_{ia}/\sqrt{G_{aa}},\qquad G=R T R,\quad R=\operatorname{diag}r,
           \qquad Q=T^{-1},\qquad K=(T^{\circ2})^{-1}T.
$$
此时 $T e_a=\mathbf1$，$Q$ 为电导 $k_{uv}=J_{uv}r_u r_v$ 的 Laplace 矩阵加 $e_a e_a^{\mathsf T}$。故[局部空间](saddle-scale.md)的各估计仍然成立，也可先把 $G$ 正对角共轭成单位对角，所得 $T,k$ 不变。特别记
$$
      q=2K e_b,\qquad h_j=T_{jc}-T_{jd},\qquad
      \rho_{uv}^2=\sum_j q_j (T_{uj}-T_{vj})^2,\qquad
                      Z_u=\sum_j K_{ju} h_j^2.
$$
这里 $Z_u$ 是标量，和[局部空间](saddle-scale.md)中的逆矩阵符号区分。由[接地式](saddle-current.md#公式)，
$$
     L_{f,uv}=r_ar_b r_u r_v\,\rho_{uv}^2/2,\qquad
     L_{e,au}=r_ar_u r_c r_d\, Z_u .                                 \tag{3}
$$
对任意固定标签 $f$，函数 $L_{f,uv}$ 与某个欧氏距离平方一致可比。因而 $L_{e,uv}\lesssim Z_u+Z_v$，且 $Z_u\lesssim Z_v+L_{e,uv}$。

由[逆矩阵的首达分解](saddle-first.md#归一化和权重)，$K_{ju} q_u\lesssim q_j$。因此
$$
              q_u Z_u\lesssim \rho_{cd}^2,\qquad
            k_{uv}\rho_{uv}^2\lesssim\min(q_u,q_v).
$$
用 (3) 即得 (1) 中实际边的估计。这也是后文将经过同一块两次的项缩短时保留所需量级的依据。

## 变动精度时的三因子

置
$$
        \mu_i=m_e(i)r_i^2/(r_c r_d),\qquad
                   B=G A_e G A_f G .
$$
由 $(T^{\circ2})\mu=T_{\bullet c}\circ T_{\bullet d}$ 和 $T e_a=\mathbf1$，$\mu$ 是概率。以下 $\mathbb E$ 表示对 $i\sim\mu$ 平均。直接计算有
$$
 \begin{aligned}
 \mathbb E T_{iu}^2&=T_{cu}T_{du},\\
 T_{cu}+T_{du}-2\mathbb E T_{iu}&= Z_u,\\
 \mathbb E (T_{iu}-T_{cu})^2&=T_{cu} Z_u,\qquad
             \mathbb E\rho_{ic}^2\lesssim \rho_{cd}^2 .
 \end{aligned}                                                       \tag{4}
$$
第二行可将 $h^{\circ2}$ 代入 $K^{\mathsf T}$。最后一项是 $\sum_j q_j T_{cj} Z_j$，用 $Kq\lesssim q$。

还需要
$$
                         Z_u\rho_{cu}^2\lesssim \rho_{cd}^2.         \tag{5}
$$
确实，对 $Z_u$ 的第 $j$ 项，用 $\rho_{cu}^2\le 2\rho_{cj}^2+2\rho_{ju}^2$。第一项用 $|h_j|\rho_{cj}\lesssim\rho_{cd}$，这是[局部电势的乘积估计 (8)](saddle-scale.md#电导逆算子的局部权)，其证明不限于实际边。第二项用同页 (7) 的 $K_{ju}\rho_{ju}^2\lesssim q_j$。求和即得 (5)。

将 $B=G A_e X_f$ 写成
$$
 \frac{2B_{uv}}{r_a r_b r_c r_d r_u r_v}
       =T_{uc}\rho_{dv}^2+T_{ud}\rho_{cv}^2
                                  -2\mathbb E T_{ui}\rho_{iv}^2 .
$$
右边等于
$$
   Z_u \rho_{cv}^2+
   T_{uc}(\rho_{dv}^2+\rho_{cv}^2-2\mathbb E\rho_{iv}^2)
               -2\mathbb E[(T_{ui}-T_{uc})(\rho_{iv}^2-\rho_{cv}^2)].
$$
中间的括号正是 $\rho_{cd}^2-2\sum_j q_j T_{vj}Z_j$，由 (4) 的两行恒等式按坐标相加得到，故绝对值为 $O(\rho_{cd}^2)$。末项利用
$|\rho_{iv}^2-\rho_{cv}^2|\le 2\rho_{cv}\rho_{ic}+\rho_{ic}^2$，对第一部分作 Cauchy 估计，第二部分只用 $T$ 有界。由 (4) 得
$$
                        |B_{uv}|\lesssim \rho_{cd}^2+Z_u\rho_{cv}^2 .
$$
若 $Z_u\lesssim Z_v$ 或 $\rho_{cv}\lesssim\rho_{cu}$，右边第二项由 (5) 控制。否则在两条三角不等式中取固定足够大的分离常数，就有 $Z_u\lesssim L_{e,uv}$ 和 $\rho_{cv}^2\lesssim L_{f,uv}$。故总有
$|B_{uv}|\lesssim L_{ef}+L_{e,uv}L_{f,uv}$。

最后 $L_{ef}=\frac12\operatorname{tr}(A_e G A_f G)$。微分落在 $A_e,A_f$ 上的项消失，因为它们只改变对角，而 $X_f,X_e$ 都是零对角。用 $dG=-G(d\Lambda)G$ 得
$$
            dL_{ef}=-\tfrac12\operatorname{tr}[(B+B^{\mathsf T})d\Lambda].
$$
这证明 (1)。

## 积分成有限路径

沿两精度的直线段，若改变量足够小，逆矩阵的所有条目仍有统一正下界和上界，直接用逆的扰动公式即可。非对角元仍非正。记 $U$ 为沿线段各 $L$ 的逐项上确界。对 (1) 积分并吸收含 $D_g U_{ef}$ 的项，得到非负矩阵的逐项比较
$$
        U\le C_1 L(\Lambda)+C_1 U\,\operatorname{diag}(D)\, U .
$$
右边作为映射，在一个固定足够大的非负矩阵球内保持该球且为压缩，取最大元范数。该球包含 $U$，因为 $G$ 的条目有界。从 $U$ 开始迭代递增，从零开始也收敛到同一个不动点。后者按次数展开，含 $\ell$ 个 $\operatorname{diag}(D)$ 的项就是 (2) 的一切长度 $\ell$ 路径，系数至多为 $C_2^{\ell+1}$，由二叉树数上界 $4^\ell$ 即知。重复的内部标签可删去其间的闭段，每删去一项多出至多 $C_3\max D_g$ 的因子，路径数量也只按固定底数指数增长。取 $\max D_g$ 充分小即可求和，得 (2)。
