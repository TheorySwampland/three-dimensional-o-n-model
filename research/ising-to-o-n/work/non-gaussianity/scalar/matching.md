# 一轴时间误差只读覆盖全部其余轴的空间模匹配

**研究推导，待复核。** 用[空间模](mode.md)的 $N\ge3$、W、可积纪录、$K-2\alpha^2G^2=0$，仍令 $p=N-1$，$a_i=u\lambda_i$。只要 $a_1<1$。本页给出依赖时间窗谱的误差界，特别控制第一项可能不等的时间矩。$g,h$ 为非负光滑紧支磁窗，记
$$
     M=G(g,h),\quad M_u=G_u(g,h),\quad
     M_u^*=\lim_R \int e^{-uL(v)}d\mu_{gh}.
$$
下文一直在共同子列上，$L=L(v)$ 为实际桥的时间，不是删圈量。以 $\mu$ 表其未归一极限测度，$\mu(1)=M$。可只讨论 $M>0$。

## 一个可求的匹配概率

取独立的 Bernoulli 变量，索引为 $p$ 行和所有正谱列。每一行中第 $i$ 列成功的概率为
$$
                     d_i=1-\sqrt{1-a_i^2}.
$$
记 $\pi_p$ 为成功位置中存在覆盖全部 $p$ 行、每行对应互异列的匹配的概率。因 $\sum_i d_i<\infty$，成功位置几乎处处有限。令
$$
 \begin{aligned}
        B_u^2&=\pi_p\prod_i(1-a_i^2)^{-p/2},\\
        \pi_p&\le p!\,e_p(d_1,d_2,\ldots),\qquad
        e_p(x)=\sum_{i_1<\cdots<i_p}\prod_{j=1}^p x_{i_j}.
 \end{aligned}
$$
第二行只是对每份匹配相加。则有
$$
       \|D_u-1\|_{L^2(\mathcal G_u)}\le B_u .                         \tag{1}
$$
对普通桥，另有
$$
 \boxed{\qquad
       |M_u^*-M_u|
            \le B_u\left(
               u^2 M^{3/2}\mu(L^4)^{1/2}
                 \left[\frac{Z(2u)}{Z(u)^2}\right]^{p/2}
                         -(M-M_u)^2\right)^{1/2}.
      \qquad}                                                        \tag{2}
$$
$Z$ 是[空间模 (4)](mode.md#磁轴与空间模组成的矩阵)的一轴高斯归一因子，$\mu(L^4)$ 有界由[固定阶圈与开路](damped.md#绝对矩的半径)。右边的 $B_u$ 是 $O_v(u^{N-1})$，根号另给一阶。对固定 $v$ 的整份磁密度另有[不要求余核消失的 $O_v(u^N)$ 界](../exceptional/density.md)，这里保留了谱形状。

取 $M_u=\int e^{-uL}d\mu_{\rm ref}$ 的参考时间规范，或直接用 $\mu_{\rm ref}(L^k)=(-1)^k\partial_u^k M_u|_{u=0}$ 定义参考矩。则第一项可能的差满足
$$
 \boxed{\quad
 \frac{|\mu(L^N)-\mu_{\rm ref}(L^N)|}{N!}
    \le \left(M\mu(L^2)-\mu(L)^2\right)^{1/2}
                  \left(\frac{p!}{2^p}
                          e_p(\lambda_1^2,\lambda_2^2,\ldots)\right)^{1/2}.
       \quad}                                                        \tag{3}
$$
一、二阶矩都已有参考值，故右边只需 $G,\alpha,v,g,h$。

## 余轴磁场上的真实条件读数

在原图开一条普通桥，在扣掉该桥全部时间的末图读 $p$ 个其余轴的磁场 $X=(Y_j)_{j>1}$。沿子列取 $L,X$ 的共同极限。忘掉 $L$ 时，$X$ 边缘恰是
$M\Gamma_0$，这里 $\Gamma_b=\mathcal G_b^{\otimes p}$。因为给定这批轴后普通桥可以在剩余的一根轴上读，放开路径时正是第一轴两端磁读数与 $X$ 测试的物理矩。用[单轴删圈的正核](../twoplane/tilt.md#横向分量逐点不动)或直接按正交分色消掉圈表，对任意 $u$ 也有
$$
        A_u(X):=M\,\mathbb E[e^{-uL}\mid X]
           =\mathbb E_{\rm 删后}[Y_1(g)Y_1(h)\mid X].
                                                                    \tag{4}
$$
第一个条件期望对上述联合测度除以 $M$ 后取。第二个在只给第一轴施加时间势 $uv$ 的律下取，条件变量仍有 $\Gamma_0$ 律。具体可在两端均为磁多项式测试时，将第一轴开链上所有停留多乘 $e^{-uL}$，其余轴的坐标不动。固定次数用磁高矩通过格距极限，未读第一轴的边缘高斯，故按多项式稠密性得有界测试。由此 $0\le A_u\le M$。有限或可数个 $u$ 可先共同取列，(4) 左端则一直用同一份 $L,X$。

现在用[一轴平方耦合](../exceptional/balance.md#用未改动的轴得到旋转不变律)的 $\mathbb P_u$。这次换权只读 $X$，其边缘变成 $\Gamma_u$，故 (4) 右端仍是同一份条件期望，$\Gamma_u(A_u)=M_u$。另有 $\Gamma_0(A_u)=M_u^*$。

## 消去不含匹配的项

在 $\Gamma_u$ 下，令 $W_{ji}$ 为[逐模因子](mode.md#磁轴与空间模组成的矩阵)，取 $b=u$，置 $W=\prod_{j>1,i} W_{ji}$，即 $d\Gamma_0/d\Gamma_u$。展开
$$
      W=\sum_E W_E,\qquad
         W_E=\prod_{(j,i)\in E}(W_{ji}-1).
$$
$\Gamma_u$ 下各项正交，$E$ 遍历有限位置集，空集给一。因 $a_1<1$，该式在二阶均方收敛，且
$$
        \|W_E\|_2^2=\prod_{(j,i)\in E}
                            \left[(1-a_i^2)^{-1/2}-1\right] .
$$
若非空 $E$ 不含覆盖全部行的匹配，则任何矩阵只支在 $E$ 上时秩都小于 $p$，因为所有 $p$ 阶子式的每一项都为零。故由[低秩磁窗](mode.md#磁轴与空间模组成的矩阵)，在 $\mathbb P_u$ 中给定整个第一轴时，这些位置仍是相互独立的标准正态坐标。于是 $\mathbb E_u[W_E\mid Y_1]=0$。

把含匹配的项之和记作 $W_{\rm m}$。按上式范数的乘积，$\|W_{\rm m}\|_2=B_u$，因为将所有项的范数平方按总和归一恰给上述独立 Bernoulli 律。由
$D_u-1=\mathbb E_u[W_{\rm m}\mid Y_1]$
和条件 Jensen 得到 (1)。用 (4) 则有
$$
      M_u^*-M_u
                 =\Gamma_u\big[(A_u-M_u)W_{\rm m}\big].
                                                                    \tag{5}
$$
$\Gamma_u$ 下 $A_u$ 的方差等于
$\Gamma_u[(M-A_u)^2]-(M-M_u)^2$。由 $M-A_u\le u M\mathbb E[L\mid X]$，第一项至多
$$
       u^2\|d\Gamma_u/d\Gamma_0\|_2
               \left(\Gamma_0[(M\mathbb E[L\mid X])^4]\right)^{1/2}
           \le u^2\left[\frac{Z(2u)}{Z(u)^2}\right]^{p/2}
                             M^{3/2}\mu(L^4)^{1/2}.
$$
这给 (2)。

## 最低阶

取 $u\downarrow0$。由有限四阶矩和高斯密度的二阶收敛，
$$
      \frac{\operatorname{Var}_{\Gamma_u}(A_u)}{u^2}
          \longrightarrow
                \operatorname{Var}_{\Gamma_0}
                            (M\mathbb E[L\mid X])
                       \le M\mu(L^2)-\mu(L)^2 .
$$
同时 $d_i/u^2\le\lambda_i^2$，逐个趋于 $\lambda_i^2/2$。由匹配上界得到
$$
            \limsup_{u\downarrow0} B_u^2/u^{2p}
                        \le (p!/2^p)e_p(\lambda_1^2,\lambda_2^2,\ldots).
$$
将两式用于 (5)。由真实时间的各阶矩界和带势高斯核的导数逐阶取数即得 (3)；低于 $N$ 的各阶也直接相等。在此计算中只须选一列 $u\downarrow0$。尚未排除含匹配的完整 $N$ 轴项。
