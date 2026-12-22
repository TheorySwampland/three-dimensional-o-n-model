# 三分量的秩二角乘子也有正公式

**研究推导，待复核。** 在[秩二插值](rank.md)中取 $c=3/2$。该页 (2) 仍对**所有固定** $u\ge0$ 成立。证明给 $\Psi_n$ 一个显式正表示。和 $c=2$ 的 (4) 一样，它的上界一致于任意个角。

## 单位圆和单位盘

用[角乘子 (3)](rank.md#任意多个方向的角乘子)的 $L_{n,c}$。设 $A\ge |B|$，写
$$
       M=\tfrac12\begin{pmatrix} A+\Re B & \Im B\\
                                  \Im B & A-\Re B\end{pmatrix}.
$$
$\xi$ 是二维单位圆上的均匀点，$\eta$ 是二维单位盘上的面积均匀点。令 $L=\xi^{\mathsf T}M\xi$，$H=A-\eta^{\mathsf T}M\eta$。则
$$
 \boxed{\quad
     \sum_{n\ge0}u^n L_{n,3/2}(A,B)
          =\mathbb E_\xi(1+2uL)e^{uL}
                           +2u^2\det M\,\mathbb E_\eta e^{uH}.
       \quad}                                                       \tag{1}
$$
在 (3) 的代入中，$M=\sum t_i h_i h_i^{\mathsf T}$，其中 $h_i=(\cos\phi_i,\sin\phi_i)$。$L,H$ 各 $t_i$ 系数均在 $[0,1]$，且
$\det M=\sum_{i<j}t_i t_j\sin^2(\phi_i-\phi_j)$。从而
$$
                    0\le\Psi_n\le (3/2)^{-n}(1+2n+n(n-1)).
$$
于是[返回圈补偿](rank.md#返回圈补偿)中可用此界直接耦合任意固定剂量。该页 (11) 括号中的函数也可直接用 (1) 乘 $e^{-3uA/2}$ 计算。

## 证明

两边的 $u^n$ 项都属于 $A^{n-2l}(\det M)^l$ 的线性张成，因右方关于 $M$ 共轭正交不变，在其两个特征值上是对称齐次多项式。在[复高斯计算 (5)](rank.md#复高斯计算)中，取正定二阶实协方差 $K$，$V=I$。该计算给出的三角矩阵可逆，所以只须证右边的高斯期望是 $\det(I-uK)^{-3/2}$。

写复高斯为 $X+\mathrm i Y$，则 $X,Y$ 独立，协方差都是 $K/2$。$M$ 是两列 $X,Y$ 的 Gram 阵。令 $d(u)=\det(I-uK)$，由共同转动列和高斯积分，
$$
     \mathbb E(1+2uL)e^{uL}
        =(1+2u\partial_u)d(u)^{-1/2}
        =\frac{1-u^2\det K}{d(u)^{3/2}} .
$$
下面给另一个公式
$$
                   \mathbb E[2\det M\,e^{uH}]
                                      =\frac{\det K}{d(u)^{3/2}} .
$$
对 $T=XX^{\mathsf T}+YY^{\mathsf T}$，$T$ 与 $M$ 有相同特征值。由任意小实对称矩阵 $S$ 作高斯倾斜，
$$
     \mathbb E[2\det T\,e^{\operatorname{tr}(ST)}]
                 =\det K\det(I-KS)^{-2}.
$$
确实新协方差是 $(K^{-1}-S)^{-1}/2$，而两列独立中心二元向量行列式的平方均值为其共同协方差行列式的两倍。故以 $2\det T/\det K$ 倾斜以后，$T$ 具有四列独立高斯的散布矩阵 $UU^{\mathsf T}$ 的律，每列仍是协方差 $K/2$。

在列编号的四维空间取独立的均匀单位向量 $w$。给定 $U$ 后，$w^{\mathsf T}U^{\mathsf T}Uw$ 的律只用到 $UU^{\mathsf T}$ 的两个特征值，且 $w$ 的前两坐标在单位盘上均匀。后一事实可用四维标准高斯归一化，前两坐标模平方是两个独立指数变量中第一个占总量的比。因此在倾斜律下，$H$ 与 $\operatorname{tr}(U(I-ww^{\mathsf T})U^{\mathsf T})$ 同律。由列旋转，这就是三列独立高斯的平方范数和，指数矩为 $d(u)^{-3/2}$。代回即得上式和 (1)。
