# 交替圈多给一种颜色的代价

**研究推导，待复核。** 这里把[颜色谱](shape.md)与[交替圈](../trace/blocks.md#交替圈)相连。改动的只是闭合两层配对后，每条交替圈可选的颜色数。已积分进链权的单层内圈权与各点径向因子全部保留原值。增加颜色所得的量不等于物理 $O(N+1)$ 模型的配分函数。

## 配对矩阵

先固定任意 $N\ge2$ 和偶数 $n=2q>0$。对位置表 $I$，用非负配对权 $h_I(\pi)$ 表示颜色矩。记 $K_c=|\mathcal C(\pi,\pi')|$ 为两配对组成的交替圈总数，长度二的也计入。对正整数 $p$ 定义
$$
    A_p(n)=\sum_{I,\pi,\pi'}h_I(\pi)h_I(\pi')p^{K_c}.
$$
有 $A_N(n)=\|G_n\|_{\rm F}^2=\mathbb E W^n$，对 $p>N$ 有
$$
       A_p(n)/A_N(n)
          =\mathbb E_{\rm loop}[(p/N)^{K_c}\mid n].
$$
以下假定分母非零。

配对空间取各完美配对为标准正交基。$L_p$ 将配对送到 $p$ 色的 Kronecker 配对张量，则 $L_p^*L_p$ 的矩阵元为 $p^{K_c}$。用 [Collins–Matsumoto，(3.6)、(4.6) 和 §4 的球函数投影公式](https://arxiv.org/pdf/0903.5143#page=10)，该矩阵的谱分解为
$$
     L_p^*L_p=\sum_{\alpha\vdash q} C_p(\alpha)F_{2\alpha},
     \qquad
     C_p(\alpha)=\prod_{i\ge1}\prod_{j=1}^{\alpha_i}(p+2j-i-1).
                                                                    \tag{1}
$$
$F_{2\alpha}$ 是配对空间上标签置换群 $S_n$ 的 $2\alpha$ 型正交投影，$2\alpha$ 表示每行加倍。为核对归一化，该文把配对写成超八面体群的陪集，(4.6) 中 $f^{2\alpha}\omega^\alpha/(2q)!$ 正是该陪集空间的类型投影元，只有偶行类型。$C_p$ 在行数超过 $p$ 时为零，否则为正。

因 $L_N$ 与标签置换交织，若
$$
      w_n(\lambda)=\|G_n E_\lambda\|_{\rm F}^2/\|G_n\|_{\rm F}^2 ,
$$
则 $w_n$ 只在至多 $N$ 行的偶行图上非零，且
$$
     A_N(n) w_n(2\alpha)=C_N(\alpha)\sum_I\|F_{2\alpha} h_I\|^2 .
$$
故有有限图下界
$$
 \boxed{\quad
 \mathbb E_{\rm loop}[(p/N)^{K_c}\mid n]
       \ \ge\ \sum_{\lambda} w_n(\lambda)
                      \frac{C_p(\lambda/2)}{C_N(\lambda/2)}
       \ \asymp_{N,p}\ \sum_{\lambda} w_n(\lambda)
                         \prod_{i=1}^N(1+\lambda_i)^{(p-N)/2}.
 \quad}                                                            \tag{2}
$$
求和只在 $w_n$ 支持上。最后的比较逐行取对数，$\sum_{j=1}^a \log(1+(p-N)/(N+2j-i-1))=\tfrac{p-N}2\log(1+a)+O_{N,p}(1)$。特别 $p=N+2$ 时比值精确等于 $\prod_{i=1}^N(1+\lambda_i/(N-i+1))$。

(2) 中间的量还等于在所有给出相同 $N$ 色张量的**实系数**配对展开中，$A_p/A_N$ 的最小值。因 (1) 只须抛去所有超过 $N$ 行的类型，其他类型已被 $L_Nh_I$ 唯一确定。这个最小值不必由非负链权达到，绝不能把它当作原圈律的等式。

## 少量总圈的充分条件

以下恢复[颜色谱](shape.md)的全部极限假设。置 $r=3$（$N=3$）或 $r=2$（$N=4$）。在每个固定 $0<a<A<\infty$ 上，若对某个整数 $p>N$ 有
$$
  \boxed{\quad
    \tau^{r(p-N)/2}
      \mathbb E_{\rm loop}\big[(p/N)^{K_c}
                          \mathbf1_{\{a\le\tau n\le A\}}\big]\to0 ,
  \quad}                                                           \tag{3}
$$
则[精确压力主项](../planes/pressure.md#只需余迹在极点尺度下消失)成立。特别 $p=N+1$ 时，条件是下列上界在这些总次数区间的平均下成立，
$$
 \begin{array}{c|c}
 N=3&\mathbb E_{\rm loop}[(4/3)^{K_c}\mid a\le\tau n\le A]
                            =o(\eta^{-3})\\
 N=4&\mathbb E_{\rm loop}[(5/4)^{K_c}\mid a\le\tau n\le A]
                            =o(\eta^{-2}).
 \end{array}
$$
区间条件概率的分母有一致正底，因为主项的 $S$ 密度严格正。即使只有第一行大，(2) 在 $p=N+1$ 时也要求此期望至少为常数乘 $\eta^{-1}$。

事实上由 (2) 保留前 $r$ 行，再用[联合极限 (3)](shape.md#两份杨图)，沿任一联合收敛子列，(3) 左边的下极限至少为
$$
   \frac{c_{N,p}}{\mu(1)}
       \int_{a\le S\le A}
           (\theta_1(T)\cdots\theta_r(T))^{(p-N)/2}\,d\rho ,
$$
其中 $\theta_i$ 表降序特征值。边界无原子由[两块密度](../planes/pressure.md#两块的联合密度比较)可知。右侧在区间有额外质量时严格正，这就证明充分性。任一非负配对表示达到 (3) 都足够。

在 $N=3$ 时若允许 (2) 的最小实系数代价 $M_p(n)$，则有精确极限
$$
 \lim_R\tau^{3(p-3)/2}
       \mathbb E_{\rm loop}\big[M_p(n)\mathbf1_{\{a\le\tau n\le A\}}\big]
  =\prod_{i=1}^3\left[
     \frac{\Gamma((4-i)/2)}{2^{(p-3)/2}\Gamma((p+1-i)/2)}\right]
        \frac{\int_{a\le S\le A}(\det T)^{(p-3)/2}\,d\rho}{\mu(1)} .
                                                                    \tag{4}
$$
这里仍沿联合收敛子列。逐行写成 Gamma 函数比即可，行长趋于无穷时用 Stirling 公式，缩放后趋零的行由 (2) 的逐行界控制。区间内乘积缩放后有界，得 (4)。于是对此最小代价，(3) 在三分量下也是必要条件。

## 与同圈概率的差别

上批检验[两枚标签同圈](../trace/blocks.md#同圈概率的上下界)，需要达到精确的极限常数，短圈的影响随总长度占比变小。(3) 只检验总圈数的一个指数矩，允许一段不同的增长幂，但对短圈与罕见的多圈事件同样敏感。没有从单层点积 Wick 比较得到 (3)，因为当颜色数超过 $N$，(1) 会读到原 $N$ 色张量完全看不见的类型。这个问题即使在计算 $p=N+1$ 时也存在。
