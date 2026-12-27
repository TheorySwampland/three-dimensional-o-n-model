# 逐次数的解析高斯表示与可单独抽出的自环

**有限图及原格推导，待复核。** 对[逐次数磁矩阵](../aperture/gram.md)给出复高斯表示，允许不同次数的有号磁多项式，并给出未标点的一步递推。三维最近邻的对角自环即便只取保证正定的临界值，每个单点仍有一枚可独立抽出的固定强度 Poisson 计数。多点同时抽取的允许强度则由一张格点 Green 矩阵控制。

## 整个多项式的 Gram

取点集 $V$ 上任意实对称半正定矩阵 $A$，点场 $h_i\in\mathbb R^2$ 任意。与[自环记号](../aperture/gram.md#正定化和系数)一致，令 $p_i=\sqrt{t_i}$，$s_i=(\cos\theta_i,\sin\theta_i)$，$z_i=e^{\mathrm i\theta_i}$。写
$$
 \begin{aligned}
  H&=\sum_{i,j} A_{ij}p_i p_j s_i\cdot s_j+\sum_i p_i h_i\cdot s_i,\\
  Q^F(t)&=\int |F(p\bar z)|^2 e^H\,d\theta ,
 \end{aligned}
$$
$\theta$ 按乘积 Haar 概率积分，$F(w)=\sum_l f_l w^l$ 为任意复多项式。$F$ 的变量只取一个方向的复自旋；有限 Laurent 多项式可先乘一枚共同单项式再用此式，原式会多出确定的 $t$ 次幂。

令 $\zeta$ 为均值 $\mu_i=(h_i^1+\mathrm i h_i^2)/2$ 的复高斯向量，中心化后圆对称，协方差 $A$，即
$$
          E[(\zeta_i-\mu_i)\overline{(\zeta_j-\mu_j)}]=A_{ij},
 \qquad E[(\zeta_i-\mu_i)(\zeta_j-\mu_j)]=0 .
$$
记 $u_n=\prod_i(\zeta_i^{n_i}/n_i!)$，任何负次数使整项为零。设 $F_n=\sum_l f_l u_{n-l}$。则
$$
       \boxed{\quad
          Q^F(t)=\sum_{n\ge0} q_n^F t^n,\qquad
                     q_n^F=E|F_n|^2 .
       \quad}                                                       \tag{1}
$$
确实 $e^H=E|\exp(\sum_i\zeta_i p_i\bar z_i)|^2$。在积分内乘以 $|F|^2$ 后按角 Parseval 即得。任意有限非负 $t$ 下收敛，故系数给出多元整函数。尤其 $c_n=\|u_n\|_2^2$，上游的 $M_{ij}^n$ 是 $\langle u_{n-e_i},u_{n-e_j}\rangle$ 的实部。不同次数标记的全部复 Gram 同时正半定。

## 未标点的增次

设 $L_i$ 为乘以 $\zeta_i$，在解析多项式上对应伴随为
$$
       L_i^*=\bar\mu_i+\sum_j A_{ij}\partial_{\zeta_j},
              \qquad [L_i^*,L_j]=A_{ij}.
$$
由复高斯分部积分可得第一式，退化协方差时也可先写成独立标准高斯的线性像。如果 $F$ 未用变量 $w_i$，则 $(n_i+1)F_{n+e_i}=\zeta_i F_n$。于是
$$
 \boxed{\begin{aligned}
        (n_i+1)^2 q_{n+e_i}^F
           &=A_{ii}q_n^F+
                \big\|\bar\mu_i F_n+\textstyle\sum_j A_{ij}F_{n-e_j}\big\|_2^2,\\
      \left(\frac{(n_i+r)!}{n_i!}\right)^2q_{n+r e_i}^F
           &=
             \sum_{k=0}^r \binom rk^2 k! A_{ii}^k
                                 \|(L_i^*)^{r-k} F_n\|_2^2 .
 \end{aligned}}                                                       \tag{2}
$$
第二式是将 $(L_i^*)^r L_i^r$ 中的每份伴随向右交换所得；使用 $k$ 次标量交换子等价于两边各选 $k$ 个因子再双射配对。尤其 $F=1$ 且 $h_i=0$ 时
$$
       (n_i+1)^2 c_{n+e_i}
                      =A_{ii}c_n+\sum_{j,k} A_{ij} A_{ik}M_{jk}^n .
$$
这保留了真实有号场下邻点的完整二次型，不必将其逐项取模。

## 独立计数与条件混合

对非零 $F$，定义次数概率 $\pi^F(n)=q_n^F/Q^F(\mathbf1)$。若 $d_i\ge0$ 且 $A-\operatorname{diag}d\succeq0$，则
$$
 \boxed{\quad n\ \overset{\rm law}=\ n'+P,\qquad
              P_i\ \text{相互独立且服从 }\operatorname{Poisson}(d_i).
       \quad}                                                       \tag{3}
$$
$n'$ 与 $P$ 独立，按相同 $F,h$ 和去掉该对角后的 $A$ 计算。因为 (1) 给后者非负系数，而两份 $Q^F$ 之比正是 $\exp(\sum_i d_i t_i)$。此处允许 $F$ 使用这些点，即使再给定抽取点外的一切次数，(3) 中这些独立计数也仍留在条件律中。

对一枚未标点 $i$，$A$ 正定时还可给出条件律的其余部分。置
$$
       \sigma_i=\big((A^{-1})_{ii}\big)^{-1}.
$$
先固定 $n_{V\setminus i}$，在 (1) 内给定 $\zeta_{V\setminus i}$。此时 $\zeta_i$ 条件复高斯的方差是 $\sigma_i$，均值记作 $a$，且 $F_n=\zeta_i^{n_i} F_{n-n_i e_i}/n_i!$。将 $\zeta_i$ 积掉后，关于 $n_i$ 的生成函数除去共同因子为
$$
         e^{\sigma_i t} I_0(2|a|\sqrt t).
$$
可由 (1) 的单点版立即得到。故给定其它次数后，$n_i$ 是独立的 $\operatorname{Poisson}(\sigma_i)$ 加上一枚混合 Bessel 计数，其混合参数的律为原 $\zeta_{V\setminus i}$ 律按 $|F_{n-n_i e_i}|^2 I_0(2|a|)$ 归一重权。给定 $a$ 时余计数在 $k$ 上的权正比于 $|a|^{2k}/(k!)^2$。

## 三维原格

有限自由诱导子图上最近邻强度为 $\beta>0$，取 $A_{ii}=3\beta$，$A_{ij}=\beta/2$ 于相邻点。用 $(-1)^{x_1+x_2+x_3}$ 对角共轭后，$A$ 是 $\beta/2$ 乘取零外值的格 Laplace 正算子 $6I-\operatorname{Adj}_V$，故严格正定。对点集 $I$，在 (3) 中取 $d_i=d\mathbf1_{i\in I}$ 的充要条件是
$$
                       d\ \|(A^{-1})_{I,I}\|_{2\to2}\le1 .           \tag{4}
$$
这是用 $A^{-1/2}$ 作合同，再交换矩阵乘积的两因子。单点时 $\sigma_i\ge c\beta$，其中 $c>0$ 是绝对常数。确实由零延拓和 Fourier 变换，任意支于 $V$ 的 $u$ 满足
$$
   |u(i)|^2\le
     \left(\int_{[-\pi,\pi]^3}\frac{dk}{(2\pi)^3(6-2\sum_j\cos k_j)}\right)
                   \langle u,(6I-\operatorname{Adj}_V)u\rangle .
$$
积分在原点附近为 $O(|k|^{-2})$ 的积分，有限。由变分公式得逆矩阵对角上界。反之取整个边长 $R$ 的立方体时 (4) 至多给 $d\le C\beta R^{-2}$，用三个方向的第一正弦函数之积测试最小特征值即可。故单点统一余量不能在全盒按原强度同时分出。

这些恒等式在任意外角场下成立。它们描述给定次数及去掉自环的自由度，没有从单点独立计数推出[双路交叠](crowd.md)的小量。
