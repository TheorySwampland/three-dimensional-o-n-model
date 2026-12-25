# 四分量中固定阶的酉群积分

**研究推导，待复核。** 沿用[三角坐标](triangular.md)的有限连通复矩阵情形。这里积分掉所有复制行。第 $r$ 阶只需每个原点上一个 $r$ 阶正定 Hermite 矩阵及一个 $r+2$ 阶特殊酉阵。所得正定矩阵的密度有显式公式，无须再在复制数上选子列。也得到四分量原配分的一个积分式。

## 记号和结论

取 $r\ge1,\ p=r+2$。有向键权记作 $c_{ij}=J_{ij}p_{ij}/2$，即 $c_{ij}+c_{ji}=J_{ij}/2$，仍要求正边的两个方向均严格正。固定锚点 $o$，$A_o=I_r$，$A_i\succ0$，$i\ne o$。每个 $e_i$ 是去掉 $o$ 后的标准坐标列，$e_o=0$。对 $p$ 阶矩阵表 $B$，写
$$
 \begin{aligned}
   L(A,B)&=\sum_{i\to j} c_{ij}(e_i-e_j)(e_i-e_j)^{\mathsf T}
                                     \otimes A_j\otimes B_i,\\
   \Psi(A,B)&=\det L(A,B)\,
           \exp\left(\sum_{i\to j}c_{ij}\operatorname{tr} B_i B_j^{-1}\right).
 \end{aligned}
$$
所有酉群上的 Haar 测度取概率归一。以 $\partial$ 记[整数表](imbalance.md)，$b=\partial-r e_o$。定义
$$
 \begin{aligned}
    I_b(A)&=\int_{U(p)^V}\Psi(A,U)
                          \prod_i(\det U_i)^{-r-b_i}\,dU_i,\\
    I(A)&=\int_{SU(p)^V}\Psi\left(A,
                         ((\det A_i)^{-1/p}U_i)_i\right)\prod_i dU_i .
 \end{aligned}                                                       \tag{1}
$$
则 $I_b(A),I(A)$ 均为**非负实数**。设 $dA$ 表示全部非根点上平坦 Hermite 测度的乘积。对[锚点联合律](imbalance.md#选择独立的方向)有
$$
 \boxed{\quad
  \nu_r^o(dA,b)=C_r
      \exp\left[-\sum_{i\to j}c_{ij}\operatorname{tr} A_i^{-1}A_j\right]
         I_b(A)\prod_{i\ne o}(\det A_i)^{-2r-2-b_i}\,dA ,
        \quad}                                                       \tag{2}
$$
$C_r$ 为共同的正归一常数。放开全部 $b$ 后，
$$
 \boxed{\quad
  \nu_r^o(dA)=C_r
      \exp\left[-\sum_{i\to j}c_{ij}\operatorname{tr} A_i^{-1}A_j\right]
         I(A)\prod_{i\ne o}(\det A_i)^{-r-2}\,dA .
        \quad}                                                       \tag{3}
$$
积分号内可以有复相位。$I(A)$ 的正性在此由 $I_b$ 得出，$I_b$ 的正性来自高斯行列式矩。二者不要求图二部。由共同右乘可在 (3) 令 $U_o=I_p$。另外 (1) 的 $I_b$ 在共同右乘任意 $U(p)$ 元素时，被积式不变，因为 $\sum b_i=-r$。

## 一个有限高斯恒等式

令 $Y$ 为 $k$ 阶复方阵，列相互独立。标签 $i$ 的 $n_i$ 列是中心标准复高斯经过协方差 $C_i\succeq0$ 的平方根作用所得。标准复高斯实、虚部独立，方差均为 $1/2$。$Z_i$ 是相互独立的 $p$ 阶标准复高斯方阵，与 $Y$ 独立。则任意正整数 $p$ 有
$$
 \boxed{\quad
    \mathbb E|\det Y|^{2p}
       =\mathbb E\left[\det\left(\sum_i C_i\otimes Z_i\right)
                                  \prod_i\overline{\det Z_i}^{\,n_i}\right].
       \quad}                                                       \tag{4}
$$

说明微分形式。若 $M$ 为可逆的 $kp$ 阶矩阵，$C\succeq0$ 为 $k$ 阶，$y$ 是协方差 $C$ 的复高斯列，则
$$
 \left.\det(\partial_Z)\det(M+C\otimes Z)\right|_{Z=0}
   = \mathbb E_y [t^p]\,\det(M+t\,yy^*\otimes I_p).                 \tag{5}
$$
这里 $\partial_Z$ 的各元是相应矩阵元上的复多项式偏导。先取 $C=I_k$，写 $M^{-1}$ 为 $p\times p$ 个 $k$ 阶块 $H_{ab}$，只对 $M$ 的行列作固定的共同重排。右侧除以 $\det M$ 等于 $\mathbb E_y\det(y^*H_{ab}y)_{ab}$。展开行列式和高斯矩给出
$$
   \sum_{\sigma,\pi\in\mathfrak S_p}\operatorname{sgn}(\sigma)
      \sum_{u_1,\ldots,u_p=1}^{k}
                     \prod_{a=1}^p(H_{a,\sigma(a)})_{u_a,u_{\pi(a)}} .
                                                                    \tag{6}
$$
左侧先对 $Z_{a,\tau(a)}$ 各微分一次，得到
$\sum_{u_1,\ldots,u_p}\det[(H_{\tau(a),b})_{u_a,u_b}]_{a,b}$，由取 $p$ 个秩一增量的混合系数即可。乘 $\operatorname{sgn}\tau$ 再展开行列式，求和得 (6)，因为行重排为 $\tau(a)$ 后的列号及其附带的 $u$ 下标是两个独立置换，符号等于列号置换的符号。一般正定 $C$ 只需先作固定合同，退化情况及奇异 $M$ 由多项式连续性得到。

用不同 $Z$ 先逐列处理，用 (5) 及满次齐性，得到所有列的 $\det\partial_Z$ 作用在对应矩阵和的行列式上，等于
$$
          \mathbb E [t_1^p\cdots t_k^p]\,
                       \det\left(\sum_l t_l y_l y_l^*\otimes I_p\right)
                    =\mathbb E|\det Y|^{2p}.
$$
同标签的微分可合并成 $(\det\partial_{Z_i})^{n_i}$，因为原行列式只读同标签的 $Z$ 之和。最后用复高斯单项式的阶乘范数，即得 (4)。

## 在复制模型中积分

使用[给定核空间的密度](nonnull.md#给定核空间的密度)，固定 $b_i=n_i-m$。由[特殊协方差的首项](triangular.md#特殊行空间的首项)，特殊行可直接用关联坐标及 (5) 所引的列。记 $h=r(V-1)$，把特殊行处的 $m^{-1/2}$ 提出，给行列式矩因子 $m^{-hp}$。另有[合同因子 (6)](triangular.md#合同的体积因子)的第 $p$ 次幂。普通行仍按原条件高斯律。于是 (4) 中的整块行列式成为
$$
       \det L(A,Z)\prod_j
                \det\left(\sum_i W_{ij}Z_i\right)^{m-r}.
                                                                    \tag{7}
$$
$W_{ij}=c_{ij}/m$（正邻点），$W_{ii}=1-\sum_j J_{ij}/(4m)$，缺边可加 $m^{-3V-3}$。

将 $Z_i=\sqrt m\,T_i$ 代入 (4) 与 (7)，并按每点 $|\det Z_i|^{2m}$ 重权。提出的共同矩为
$$
             d_m^V,\qquad
       d_m=\prod_{a=1}^p(a)_m=\prod_{a=1}^m(a)_p .
$$
等号两边均由复高斯列正交化得到。除 $d_m^V$、$m^{-hp}$ 和合同因子外，还须提出 $m^{-pr}$，因为 $T$ 及其共轭的总次数分别都比 $pmV$ 少 $pr$。余下的期望为
$$
 \mathbb E\left[
    \det L(A,T)
    \prod_j (\det T_j)^{-r}\overline{\det T_j}^{\,b_j}
           \det\left(I+\sum_i(W_{ij}-\delta_{ij})T_j^{-1}T_i
                                                        \right)^{m-r}\right].
                                                                    \tag{8}
$$
重权后的 $T_i$ 相互独立，并依分布趋于独立 Haar 酉阵。确实其正部的平方等于 $(m+p)\times p$ 标准复高斯阵的归一到 $m$ 的 Gram 阵，直接由[Gram 密度](nonnull.md#给定核空间的密度)可得。酉部为独立 Haar。归一的 Gram 阵趋于单位阵。

为在 (8) 取极限，须排除 $T_j$ 在奇异集附近的贡献。这里保留合并前的幂次。置 $D_j=\sum_i W_{ij}T_i$，$R=\sum_i\|T_i\|_{\rm HS}^2$，$\Sigma=\sum_i \log|\det T_i|$，原平坦积分的指数主项为
$$
                 m\left[-R+\Sigma+\sum_j\log|\det D_j|\right].
$$
取绝对值后，用 $m-r$ 倍的这个主项，再乘 $e^{-rR}$、$\prod_j|\det T_j|^{r+b_j}$ 及 $|\det L(A,T)|$。若 $r+b_j<0$，改取 $m-K$ 倍主项，$K$ 固定且大于 $r,\max_j|b_j|$，剩余的 $\det T,\det D$ 都取非负整数次幂。余项在 $A$ 的任意紧集上有可积的高斯多项式控制。主项括号在 $R$ 大时至多 $-R/2$，因为 $W$ 一致有界。在固定紧集上，若某个 $T_j$ 趋于奇异，该括号趋于负无穷。其余点上极限为 $-R+2\Sigma$，最大值 $-pV$，仅在各 $T_j$ 都是酉阵时取得。于是任意固定酉群邻域以外有严格的指数损失。归一分母用酉群的小邻域即有 $\exp(-mpV-o(m))$ 下界。因此可在可逆的固定紧邻域内按 (8) 取极限，其余贡献一致趋于零。由此 (8) 趋于
$$
                  e^{-\frac p4\sum_j\sum_i J_{ji}}\ I_b(A).          \tag{9}
$$
收敛在 $A$ 的紧集一致。特别 $I_b(A)\ge0$，因为 (8) 来自非负矩。

## 还原两种密度

计入原高斯列数分母 $\prod_i (m+b_i)!$，($b$ 固定)，其与 $(m!)^V$ 之比为 $(1+o(1))m^{-r}$。因此与矩阵和 $b$ 均无关的尺度为
$$
         \left(\frac{d_m}{m!}\right)^V m^{-hp-(p-1)r},
$$
即[复制模型的共同尺度](nonnull.md#比较共同尺度)。再按[三角坐标的合同](triangular.md#取极限)保留各 $\det A_i$ 幂次及迹势，就得到 (2)，所有其它系数不读 $b$。此处的概率归一也可先取归一常数的子列。紧集上的密度极限及已证的边界与列数紧性确定该常数，故极限唯一。

最后设 $t_i\ne0$。在 $\int_{SU(p)^V}\Psi(A,(t_i U_i)_i)\prod dU_i$ 中展开 Laurent 级数。中心中每个 $p$ 次单位根都可被 $U_i$ 吸收，故仅出现各指数为 $p$ 的倍数的项。总指数固定为 $hp$。在单位圆上对每个 $t_i$ 取相应 Fourier 系数，正是 $I_b(A)$，其单项式为 $\prod t_i^{p(r+b_i)}$。该级数在不接触坐标零点的任何紧环域上绝对收敛，由有限行列式与指数直接可见。代入 $t_i=(\det A_i)^{-1/p}$ 得
$$
             I(A)=\sum_b I_b(A)\prod_i(\det A_i)^{-r-b_i}.
$$
代回 (2) 即是 (3)。这里原四分量两点可以取 $r=1$，任意两点在 (3) 下读 $\mathbb E A_i A_j$。一般阶数仍按[两份行列式](nonnull.md#无余项的锚点公式)读取。

## 显式归一化

在每个 Hermite 矩阵上取对角元和严格上三角元的实、虚部的 Lebesgue 乘积。令
$$
        \Gamma_r(x)=\pi^{r(r-1)/2}\prod_{i=1}^r\Gamma(x+1-i),\qquad
        L_r=\Gamma_r(r)\,r!\,(r+1)! .
$$
原球面配分取先验概率，记作 $Z_J$。则 (2)、(3) 的共同归一化为
$$
             \boxed{\qquad C_r^{-1}=L_r^{\,V-1} Z_J .\qquad}        \tag{10}
$$
特别在 $r=1$ 时，$p=3$，上式为 $2^{V-1} Z_J$。

给出常数计算。记 $\mathcal I_{m,r}$ 为复制高斯中列协方差用 $W$，有列数分母、Gram 行列式平方及锚点因子 $(\det M_o)^2$ 的总质量。先算 $r=0$，无核空间。按 (4)、(7) 至 (9) 的计算，$p=2$，特殊行为空。对 $b$ 用 Fourier 求和，得
$$
       \mathcal I_{m,0}\sim ((m+1)!)^V e^{-\sum_{ij}J_{ij}} Z_J ,
$$
此处和下式 $\sum_{ij}$ 为无向和。事实上在 $SU(2)$ 上可以把元素写成
$\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}$，$(z,w)$ 在复二维单位球面上均匀，$\operatorname{tr} U_i U_j^{-1}=2 C_{ij}$。所以 (1) 右边在 $r=0$ 正好为 $Z_J$。先固定 $b$ 的渐近可按[列数紧性](imbalance.md#让列标签带变量)放开求和，归一化律下的紧性已足够，因为任一有限个 $b$ 的未归一质量有共同尺度上的极限，且极限之和正且有限。

当 $r\ge1$ 时，设 $n=mV,\ k=n-r$。[条件核空间公式 (5)](nonnull.md#给定核空间的密度)省略的常数为
$$
                  \Gamma_r(r)\big/\Gamma_r(m)^V .
$$
确实，对均匀核空间，单纯形的密度常数为 $\Gamma_r(n)/\Gamma_r(m)^V$。用各块复 Gram 阵的独立高斯表示，平坦测度下 $\int_{H\succ0}e^{-\operatorname{tr}H}(\det H)^{x-r}dH=\Gamma_r(x)$，逐次用首坐标、首行和 Schur 补可得。由列空间变换另外产生的常数可把所有列协方差取为单位阵来核对。原 $n\times k$ 高斯阵的 Gram 行列式二次矩为 $n!(n+1)!/[r!(r+1)!]$，$k$ 阶标准复方阵的 Gram 行列式 $p$ 次矩为 $\prod_{a=1}^p (a)_k$。二者之比为 $\Gamma_r(r)/\Gamma_r(n)$，证得所述常数。

以 $D_r$ 记 (3) 除去 $C_r$ 后的总积分，利用
$$
          \frac{d_m}{m!\,\Gamma_r(m)}
                        \sim (m+1)!\,m^{rp}/L_r
$$
及 $hp+(p-1)r=rpV-r$，(2) 的计算给出
$$
      \mathcal I_{m,r}
       \sim ((m+1)!)^V m^r e^{-\sum_{ij}J_{ij}}
                         \frac{\Gamma_r(r)}{L_r^V}\,D_r .
$$
其中迹势前的常数为 $e^{r\sum_{ij}J_{ij}/2}$，(9) 前的因子为 $e^{-p\sum_{ij}J_{ij}/2}$。最后按[各阶总质量 (2)](../inequality/compress.md#矩阵如何压去一维)保留锚点读数。这里每列已乘 $(2m)^{1/4}$，故
$$
     \frac{\mathcal I_{m,r}}{(2m)^r\mathcal I_{m,0}}
           \longrightarrow
        \frac{\langle |z_o|^{2r}\rangle}{(r!)^2}
                     =\frac1{2^r r!(r+1)!},
             \qquad z_o=(s_o^1+\mathrm i s_o^2)/\sqrt2 .
$$
两式对照即得 (10)。
