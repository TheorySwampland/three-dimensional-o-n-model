# 由一份带噪磁迹读出振幅的精确临界条件

**研究推导，待复核。** 取[任意观测测度](measure.md)的三维最近邻自由 XY 非高斯伸缩协变极限，二点无接触，$1<q=2\Delta<3/2$。设 $\mu$ 为紧支有限正测度，$I_q(\mu)<\infty$，在其上读取
$$
                Y(f)=W(f)+\tau\Phi^1(f\mu),\qquad \tau\ge0 ,
$$
只用第一色即可。以所有有界可测实窗为指标，亦可只取一套递增二进格胞的指标。则有二择。

* 若 $I_{2q}(\mu)<\infty$，一切有限振幅的律互相等价，且相对于彼此的密度有所有有限正阶和负阶矩。
* 若 $I_{2q}(\mu)=\infty$，存在同一个不依赖 $\tau$ 的可测统计量 $S$，使 $S(Y)=\tau$ 几乎必然。因此任意两个不同振幅的律互相奇异，包括与纯噪声的比较。

第一项由[任意观测测度 (1)](measure.md)及 Hölder，在单色上取投影。第二项只用纯幂二点、单色 Wick 和 $2q<3$，无需非高斯性。特别是体积白噪声与平面白噪声处在不同侧。对有内点的有界平面片上面积测度，$q<2$ 但 $2q>2$，故任意有限振幅已能从**一份**单色报告几乎必然读出。这里辨认的是模型的乘数，未恢复未加噪声的磁迹。

## 把测度降到有界算子

若 $I_{2q}(\mu)=\infty$，可取 $0\le w\le1$，使 $\lambda=w\mu$ 满足
$$
           I_{2q}(\lambda)=\infty,\qquad
             K(x,y)=|x-y|^{-q}\text{ 在 } L^2(\lambda)
                                       \text{ 上是有界算子}.         \tag{1}
$$
先取递增集合 $A_l=\{x:\int K(x,y)d\mu(y)\le l\}$。它们覆盖几乎处处，若某个 $\mu|_{A_l}$ 已有无穷平方能量，取其即可，行和有界。以下假定每个这样的限制都有有限平方能量。

对任意有限能量的两份测度，核 $K^2=|x-y|^{-2q}$ 所定的互能量满足 Cauchy 不等式。事实上该核是正高斯核 $e^{-t|x-y|^2}$ 的正积分，每个高斯核半正定，再按 $t$ 用 Cauchy 即得。由此，删去任意 $A_l$ 后余部仍有无穷平方能量。依次取不交的差集 $D_j=A_{l_{j+1}}\setminus A_{l_j}$，使
$$
                     1\le E_j=I_{2q}(\mu|_{D_j})<\infty .
$$
置 $\lambda_j=E_j^{-1/2}\mu|_{D_j}$。这些测度的平方能量为一，总质量趋零。对于固定 $i$，
$$
                    \iint K^2\,d\lambda_i d\lambda_j\longrightarrow0 .
$$
确实将 $K^2$ 的高斯积分截到 $t\le T$ 时核有界，余部按同一正积分的 Cauchy 不等式，借固定 $\lambda_i$ 的能量尾一致控制。

故可选无限子列使所有不同编号间的互能量之和有限。取该子列的 $\lambda_j$ 之和为 $\lambda$，不交性给 $0\le\lambda\le\mu$。每个对角块的 $K$ 是 Hilbert–Schmidt 范数一的算子，故对角块之直和算子范数至多一。非对角部分的 Hilbert–Schmidt 范数平方就是上述互能量和。于是有 (1)。

## 一个确定的二次量

在 $L^2(\lambda)$ 上取一列递增有限格胞表，格胞用归一指示 $f_i$，忽略零质量项。令
$$
         C_{ij}=\iint f_i(x)K(x,y) f_j(y)\,d\lambda(x)d\lambda(y),
                 \qquad N_{ij}=\int w^2 f_i f_j\,d\mu .
$$
各表有 $\|C\|\le\|K\|$，$C$ 逐项非负且半正定，$0\le N\le I$。当格胞变细时 $\operatorname{Tr}C^2\to\infty$，因为该量正是 $K$ 在乘积格胞分割上的条件均值的平方积分。$K$ 可积但平方不可积，按鞅收敛和 Fatou 即得。

记录向量 $Z_i=Y(w f_i)$，其噪声协方差为 $N$，信号的协方差为 $\tau^2 C$。取
$$
                   Q=Z^\top C Z-\operatorname{Tr}(CN).
$$
由独立噪声、[同色 Wick](../../os/cluster.md#分量不等式)以及所有窗和 $C_{ij}$ 的非负性，
$$
     E Q=\tau^2\operatorname{Tr} C^2,\qquad
     \operatorname{Var} Q
       \le 2\operatorname{Tr}(C N C N)
             +4\tau^2\operatorname{Tr}(C^3 N)
             +2\tau^4\operatorname{Tr}(C^4)
       \le C_\tau\operatorname{Tr} C^2 .
$$
最后的常数可依赖 (1)。第一项是纯高斯部分，第二项来自一次交叉项，第三项在真信号四阶中扣除其均值平方后只留两种高斯交叉配对。所有磁窗可用正卷积逼近，因 $I_q(\mu)<\infty$。

取确定的细分子列使 $\operatorname{Tr} C^2\ge 2^j$。Chebyshev 和可和性给
$Q/\operatorname{Tr} C^2\to\tau^2$ 几乎必然。取非负平方根即得 $S$。所需的可数枚 $w f_i$ 也能按原 $\mu$ 的格胞简单窗逼近，因它们各自有界，逐点几乎处处收敛时噪声及磁信号分别由 $\mu$ 和 $K\,d\mu\,d\mu$ 的支配收敛控制。取两部分误差平方和均可和的确定子列，故不需要知道 $\tau$。
