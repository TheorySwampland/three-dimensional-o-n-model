# 用复坐标和实坐标估计任意秩的共同报告

**研究推导，待复核。** 处理[共同报告的积和式比较](../onset/score.md#单个矩阵)的一种无秩限制情形。以下只用有限维加权高斯分析。允许报告维数任意大，要求共同部分的 Gram 阵受私人常数控制。

## 结论

取 $N\ge3$、$\alpha=N/2$，$W$ 为 $l$ 行 $k$ 列实矩阵，第 $i$ 行写作 $w_i^{\mathsf T}$，令
$$
        A=WW^{\mathsf T},\qquad C=\operatorname{diag}(c_i),
                \quad c_i>0,\qquad G=A+C/\alpha .
$$
按[槽路径和 (1)](../onset/slot.md#两种开路权)，$H=H(G)$，$D=\operatorname{diag}(H_{ii})$。则
$$
    \boxed{\qquad
               A\preceq C\quad\Longrightarrow\quad
                        H^{-1}+A\succeq D^{-1}.
          \qquad}                                                  \tag{1}
$$
不要求 $k<N$。甚至可以不对 $A$ 逐项要求非负，路径和此时按实多项式理解。

以 $k$ 行 $N$ 列实高斯阵 $Y$ 为变量，原来各元独立标准。用 $\prod_i(c_i+x_i)$ 倾斜再归一，
$$
                 x_i=\tfrac12|w_i^{\mathsf T}Y|^2,\qquad
                 r_i=(c_i+x_i)^{-1}.
$$
在所得概率测度下记 $y=Y^1$ 为第一列，$F_i=r_i w_i^{\mathsf T} y$。由[高斯回归 (2)–(3)](../onset/score.md#实高斯的回归)，(1) 等价于
$$
      \min_b\mathbb E\left|\sum_i t_i F_i-b^{\mathsf T}y\right|^2
                           \le\sum_i t_i^2\mathbb E F_i^2
                    \qquad(t\in\mathbb R^l).
$$
所引等式仅用高斯积分。$H$ 正定是因为除 $F$ 的 Gram 阵外还加了严格正对角，其第 $i$ 项为 $\mathbb E r_i-\mathbb E F_i^2$，由 $\mathbb E F_i^2=\mathbb E(x_i r_i^2)/\alpha$ 即见。

更精确地，若 $A\preceq\lambda C$，$0<\lambda\le1$，置
$$
        \beta=\frac{(1+\sqrt{1-\lambda})^2}{\lambda},\qquad
        b_N=\begin{cases}
             1,&N\text{ 偶},\\
             1+1/(N+2),&N\text{ 奇}.
            \end{cases}
$$
则
$$
     \boxed{\qquad
      \min_b\mathbb E\left|\sum_i t_i F_i-b^{\mathsf T}y\right|^2
                    \le\frac{b_N}{b_N+\beta}\sum_i t_i^2\mathbb E F_i^2 .
            \qquad}                                                \tag{2}
$$
特别是 $\lambda=1$ 仍有严格比例，偶数分量至多 $1/2$，奇数分量至多 $6/11$。若 $A=0$ 结论直接成立。

## 一个带权的混合微分估计

在 $\mathbb C^m\times\mathbb R^n$ 上取密度 $e^{-V}$，$V$ 为光滑实函数。取算子列 $D_a$，依次为每个复坐标的 $\partial_{\bar z}$，以及每个实坐标的普通导数。本节的 $D$ 指微分算子。给出矩阵
$$
                 M_{ab}=D_a\bar D_b V .
$$
假设 $M\succeq0$。对复函数 $f$ 设 $f,Df$ 都在带权二次均值内，$D f$ 对任意向量 $p$ 逐点满足
$$
               |\langle p,D f\rangle|^2
                        \le B\,p^* M p
$$
其中 $B\ge0$ 可积。令 $\Pi$ 投到 $D$ 的核，则
$$
              \boxed{\qquad
                   \|f-\Pi f\|_2^2\le\int B e^{-V}.
                     \qquad}                                      \tag{3}
$$

给出证明以处理两种变量。令 $D^*p=\sum_b(-\bar D_b+\bar D_bV)p_b$，再置
$(\mathscr Cp)_{ab}=D_a p_b-D_b p_a$，$a<b$。对紧支光滑 $p$，由 $[D_a,D_b^*]=M_{ab}$ 分部积分，
$$
       \|D^*p\|_2^2+\|\mathscr C p\|_2^2
                  =\sum_{a,b}\|D_a p_b\|_2^2+\int p^* M p\,e^{-V}.
                                                                    \tag{4}
$$
以上算子均取分布意义的最大定义域，$D^*$ 也是 Hilbert 空间伴随。对 $D$ 或 $D^*,\mathscr C$ 的共同图范数都可用紧支光滑函数逼近。先用半径趋于无穷、梯度一致有界的截断，新增项收敛到零。再在固定紧集上卷积，常系数的微分部分交换，余下为光滑乘子。故 (4) 至少保留右端最后一项作为下界。

由 $\mathscr CD=0$，对任意 $p\in\operatorname{Dom}D^*$ 取到 $\ker \mathscr C$ 的正交投影 $p_0$，有 $p_0\in\operatorname{Dom} D^*$ 及 $D^*p_0=D^*p$。于是
$$
       |\langle D^*p,f\rangle|^2=|\langle p_0,Df\rangle|^2
                     \le \left(\int B e^{-V}\right)\|D^*p\|_2^2.
$$
$D^*$ 的像稠密于 $(\ker D)^\perp$，得 (3)。核中的函数与实坐标无关并在复坐标上全纯。这可在每个球内先作局部卷积，再用全纯函数的局部二次均值界取限。

## 只留下线性核

将 $Y$ 的实色两两配组为
$$
         Z^a=(Y^{2a-1}+\mathrm iY^{2a})/\sqrt2,
                   \qquad 1\le a\le \lfloor N/2\rfloor .
$$
若 $N$ 为奇数，末列记为 $u$ 并保持实坐标。写 $g_i^a=w_i^{\mathsf T} Z^a$，$h_i=w_i^{\mathsf T}u$，偶数情形所有含 $u$ 的项省略。则
$$
 \begin{aligned}
    x_i &= \sum_a|g_i^a|^2+h_i^2/2,\\
    V&=\sum_a\|Z^a\|^2+\|u\|^2/2-\sum_i\log(c_i+x_i)
                                                   +\mathrm{const},\\
    f&=\sum_i t_i r_i g_i^1.
 \end{aligned}
$$
该函数在第一复列转相位时同转一次，在其它复列转相位时不变。权重在每次相位转动下不变，且所述核空间也不变。因此 $\Pi f$ 的全纯 Taylor 展开只有关于第一列的一次项，即 $b^{\mathsf T}Z^1$。整体复共轭不变性给 $b$ 可取实列。因此 $\|f-\Pi f\|_2^2$ 正是 (2) 左边。

## 同一个梯度的两次出现

设 $U_i$ 将一列 $p$ 的每根颜色在空间上与 $w_i$ 相乘取内积，再按上面顺序合成长向量的颜色坐标，即 $(U_i p)_a=w_i^{\mathsf T}p^a$。记 $\zeta_i=(g_i^a,h_i)$。有
$$
  D x_i=U_i^*\zeta_i,\qquad
  D f=-\sum_i t_i r_i^2 g_i^1 D x_i,\qquad
  M=I-\sum_i r_i U_i^*U_i+\sum_i r_i^2 (D x_i)(D x_i)^*.
                                                                    \tag{5}
$$
第一复列在 $f$ 分子中的线性项对 $\partial_{\bar z}$ 以及末列实导数均为零。这使第二式与第三式的末项保留相同方向。

因 $A\preceq\lambda C$，有 $W^{\mathsf T}C^{-1} W\preceq\lambda I$，所以
$$
       I-\sum_i r_i U_i^*U_i
           \succeq\sum_i\left(\frac1{\lambda c_i}-r_i\right)U_i^*U_i
           \succeq\beta\sum_i x_i r_i^2 U_i^*U_i.
$$
最后一式逐个取 $x=x_i/c_i>0$，使用
$(1+x-\lambda)(1+x)/(\lambda x)\ge\beta$，在 $x_i=0$ 直接成立。令 $s_i=h_i^2/(2x_i)$，偶数情形及 $x_i=0$ 时取零。由 $\|\zeta_i\|^2=x_i(1+s_i)$，(5) 给
$$
       p^*M p\ge\sum_i r_i^2
             \left(1+\frac{\beta}{1+s_i}\right)
                        |\langle D x_i,p\rangle|^2 .
$$
故 (3) 中可取
$$
                B=\sum_i t_i^2 r_i^2 |g_i^1|^2
                                      \frac{1+s_i}{1+s_i+\beta} .
$$
逐个 $i$ 按整体旋转不变性先给定 $x_i$。$\mathbb E |g_i^1|^2 r_i^2=\mathbb E F_i^2$，且在 $|g_i^1|^2$ 的方向偏置下，若 $N$ 为奇数，则 $\mathbb E' s_i=1/(N+2)$，这是球面上两个不同坐标平方的乘积均值 $1/(N(N+2))$ 所给。零行直接忽略。因 $v\mapsto v/(v+\beta)$ 凹，Jensen 给 $\mathbb E B$ 至多为 (2) 右边，完成证明。

## 尚缺的部分

若 $W^{\mathsf T}C^{-1}W$ 有大于一的特征值，(5) 中的 $M$ 在原点已有负方向，不能直接用 (3)。当 $k<N$ 时[按整个实 Gram 阵](../onset/mode.md#gram-矩阵与节省)可处理任意强度。这里未证明任意秩与任意强度同时成立。
