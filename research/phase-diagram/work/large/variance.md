# 在实际 Gram 均值处计算线性和二次读数的方差

研究推导，待复核。本页配合[零频率的逐键响应](zero.md)，用于顶点数可以随分量数线性增长的有限图。这里不作大分量展开。

设 $n$ 个单位自旋在 $\mathbb R^N$ 中，$N\ge 4n+8$，零场，对数密度是点积的任意实线性组合。写
$$
    X_{ij}=s_i\cdot s_j,\quad g=\mathbb E X,\quad
                       Y=g^{-1/2}Xg^{-1/2}.
$$
$X,g$ 都正定，前者几乎处处。对称矩阵的内积用 $\operatorname{tr}(AB)$，记 Hilbert–Schmidt 范数为 $\|\cdot\|_2$，算子范数加下标 $\mathrm{op}$。常数均为绝对常数。

## 相对均值的界

有
$$
 \boxed{\begin{gathered}
         \mathbb E\|Y\|_{\rm op}^4\le C ,\\
    \operatorname{Var}(F(X))\le C N^{-1}
                   \mathbb E\big[\|Y\|_{\rm op}^2
                   \|g^{1/2}(\partial F)g^{1/2}\|_2^2\big],          \tag{1}\\
    \|\operatorname{tr}A(X-g)\|_{L^4}
                    \le C N^{-1/2}\|g^{1/2}A g^{1/2}\|_2 .
 \end{gathered}}
$$
第二行只需多项式 $F$，$\partial F$ 可取任一对称梯度，允许加对角阵。最后一行 $A$ 为实对称阵。

[Gram 密度及 Brascamp–Lieb 方差不等式](boundary.md#小盒中的方差)在这里直接用在整个有限图上。$X$ 在正定、对角全一的切片上密度正比于
$$
           (\det X)^d e^{\operatorname{tr}J X},
                   \qquad d=(N-n-1)/2.
$$
负对数的二次微分是 $d\operatorname{tr}(X^{-1}H X^{-1}H)$，$H$ 是任意零对角对称变分。对逆二次型取上界时可允许 $H$ 为所有对称阵，因此
$$
 \operatorname{Var}(F(X))\le d^{-1}\mathbb E\operatorname{tr}
                                (X(\partial F)X(\partial F)).
$$
代入 $X=g^{1/2}Yg^{1/2}$ 得 (1) 第二行。先取 $F=\operatorname{tr}A X$，再取其中心化后的平方。用 Cauchy 及第一行，可得中心四阶矩 $B$ 满足
$$
    B\le C N^{-2}\|g^{1/2}Ag^{1/2}\|_2^4+
              C N^{-1}\sqrt B\,\|g^{1/2}Ag^{1/2}\|_2^2 ,
$$
即第三行。

## 算子范数的四次矩

固定单位向量 $v$，$T=v^{\mathsf T}Yv$ 为正常数一或有均值一的连续分布。后一种情形其密度有形式 $t^d f(t)$，其中 $f$ 在正半轴对数凹。先作正交变换使 $T$ 为 $Y$ 的第一对角元，再将行列式除以这个条目。所得函数的对数为
$$
        \log\det\big(Y_{22}-Y_{21}Y_{12}/T\big)
$$
这里用第一行列及余下整体作分块。括号在正定锥上按矩阵序凹，由二次型除以正变量的凸性可知。故此对数凹，再加上密度的线性指数，限制到原仿射切片，用 Prékopa 定理积分掉其余坐标，即得所说形式。

因此 $T$ 按凸序受形状和速率均为 $d+1$ 的 Gamma 变量控制。事实上两密度之比对数凹，第一密度超过第二密度的部分只在一个区间。质量和一阶矩相同，除去相等的情形，可在两交点处作任一凸函数的割线，相减即得比较。点质量情形由 Jensen 即得。取指数函数，用 Chernoff 界得到
$$
       \Pr(T>a)\le e^{-(d+1)(a-1-\log a)}\qquad(a>1).
$$
单位球面取至多 $9^n$ 点的 $1/4$ 网格，$Y$ 的算子范数至多为网上最大二次型的二倍。故以绝对大常数为起点，尾至多 $C e^{-c N a}$，给出 (1) 第一行。

## 两列读数之积

设对称矩阵族 $D_i,E_i$，写
$$
 \begin{aligned}
    U_i&=\operatorname{tr}D_i(X-g),&
    V_i&=\operatorname{tr}E_i(X-g),\\
    D_i^*&=g^{1/2}D_i g^{1/2},&
    E_i^*&=g^{1/2}E_i g^{1/2}.
 \end{aligned}
$$
令 $D$ 和 $E$ 这两个字母在本节单独用时表示相应的 Gram 阵，
$D_{ij}=\operatorname{tr}D_i^*D_j^*$，$E_{ij}=\operatorname{tr}E_i^* E_j^*$。则
$$
        \boxed{\quad
           \operatorname{Var}\left(\sum_i U_i V_i\right)
                           \le C N^{-2}\operatorname{tr}(D E) .
                   \quad}                                           \tag{2}
$$
用 (1) 时，梯度项的平方至多
$2V^{\mathsf T}D V+2U^{\mathsf T}E U$。将第一项中的 $D$ 正交分解，用 (1) 末行逐个方向控制 $V$ 的四次矩，再用三角不等式，得
$$
            \|V^{\mathsf T} D V\|_{L^2}
                    \le (C/N)\operatorname{tr}(D E).
$$
另一项对称，乘上 $\|Y\|_{\rm op}^2$ 后用 Cauchy 即得 (2)。特别是若 $E$ 的算子范数一致有界，只需付 $D$ 的迹。该计算在 $D,E$ 的指标数很大时也不单独乘以指标数。
