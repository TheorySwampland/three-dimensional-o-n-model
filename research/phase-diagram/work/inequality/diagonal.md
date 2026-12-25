# 同时增加对角时的逐项比较

研究推导，待复核。这里给出[独立噪声](noise.md)中一个无阶数限制的正号范围。方法直接用置换圈，控制每一次删去指标时平均固定点数的损失。另说明一种按列逐系数的加强，即使限定在对角占优的秩一和上也不成立。

## 条件

任取 $\alpha>0$，$A$ 为实对称逐项非负的 $n$ 阶矩阵，对角为正，$D=\operatorname{diag}(A_{ii})$。写
$$
     p(A)=\operatorname{per}_{\alpha} A,\qquad
     Q_{ij}(A)=\partial_{A_{ij}}\log p(A).
$$
按有向元素微分，然后取对称阵。令 $K=D^{-1/2} A D^{-1/2}-I$，只计非对角。对每个 $i$，取全部经过 $i$ 的有向简单圈 $C$，长 $\ell(C)\ge2$，以 $i$ 为起点，二圈只有一种。设
$$
        \eta=\max_i\sum_{C\ni i}
                 (\ell(C)-1)\alpha^{1-\ell(C)}
                             \prod_{uv\in C}K_{uv}\ \le 1.          \tag{1}
$$
这里不要求正定性。则任意 $i,j$，
$$
 \boxed{\qquad
      -\partial_D Q_{ij}(A)
           \ \ge\ \frac{1-\eta}{1+\eta}
                        (1+\operatorname{dist}_K(i,j))Q_{ij}(A).
               \qquad}                                              \tag{2}
$$
不同分支的两点读为零。特别地，所有 $Q_{ij}(A+tD)$ 都随 $t\ge0$ 非增。在 $A$ 各对角相同时，这给出[独立噪声的倒数和](noise.md#温度从噪声中产生)在该范围内的单调性，取 $\alpha=N/2$ 即可。

一个可直接检查的充分条件为
$$
                 \rho(K)\le \inf_{\ell\ge2}
                      \left(\frac{\alpha^{\ell-1}}{\ell-1}\right)^{1/\ell}.
                                                                    \tag{3}
$$
在 $N\ge3$ 时这包括全部普通对角占优阵，且常数有严格余量。确实 $(\ell-1)(2/3)^{\ell-1}\le8/9$。各分支选正 Perron 列，作相应对角相似变换，把 $K$ 除以该分支的谱半径变成随机转移矩阵。闭圈上的对角因子相消，各简单圈的随机路权之和至多一，因为相应的首次回返事件不交。于是 (3) 给出 (1)。

这个条件还不能代入物理极限。(3) 用在[复制指标](noise.md#温度从噪声中产生)的 $U+wI$ 上时，若 $w>0$，$\rho(K)$ 在 $m\to\infty$ 时趋于 $1/w$。产生非零球面半径的区间却是 $w<1/\alpha$。

## 删去一点

同时作正对角合同变换后，只须对 $A=I+K$ 及 $D=I$ 证明 (2)。矩阵 $Q$ 的两侧都只乘相同的端点因子。对指标集 $S$，令
$$
     p_S=\operatorname{per}_{\alpha}(A_{S,S}),\qquad
      h_S=\partial_I \log p_S,\qquad
      \Delta_i(S)=h_S-h_{S-i}.
$$
$\partial_I$ 在当前点只微分各对角元；$h_\varnothing=0$。置换按 $\alpha^{\#\text{圈}}\prod A_{j,\pi(j)}$ 取概率，$h_S$ 正是固定点数的期望。记 $P_i$ 为 $i$ 固定的概率，$P_C$ 为其圈是 $C$ 的概率。那么
$$
 \frac{P_C}{P_i}=
   \frac{p_{S-C}}{p_{S-i}}\prod_{uv\in C} K_{uv}
      \le\alpha^{1-\ell(C)}\prod_{uv\in C} K_{uv}.
$$
因为在 $S-C$ 的任意置换上，可以把 $C$ 除 $i$ 外的每一点都固定。由 (1)，$\sum_C(\ell(C)-1)P_C\le\eta P_i$，所以 $P_i\ge1/(1+\eta)$。

按 $i$ 的圈条件化得到
$$
            \Delta_i(S)=P_i-
                  \sum_C P_C(h_{S-i}-h_{S-C}).
$$
归纳假设在全部真子集上 $0\le\Delta_j\le1$，则括号在 $0$ 与 $\ell(C)-1$ 之间。故
$$
                    \frac{1-\eta}{1+\eta}
              \le(1-\eta)P_i\le\Delta_i(S)\le P_i\le1 .              \tag{4}
$$
由单点情形开始，归纳闭合。

## 移去一条路径

对 $Q_{ij}$ 在置换式中切断有向弧 $i\to j$，余下它所在圈的一段从 $j$ 至 $i$ 的简单路。于是
$$
    Q_{ij}(A_{S,S})=\frac{\alpha}{p_S}
             \sum_{\gamma:j\to i}
                       \left(\prod_{e\in\gamma} K_e\right)p_{S-\gamma}.
$$
$i=j$ 时路径为单点。对 $I$ 微分不会碰路径上的边，负导数只给每项乘 $h_S-h_{S-\gamma}$。逐点用 (4) 即得 (2)。沿 $A+tD$ 正向，归一后的 $K$ 变为 $K/(1+t)$，可逐点应用同一比较。

## 秩一和上的逐系数障碍

对 $\alpha=N/2\ge1$，考虑多项式
$$
             L=(\partial_I p)(\partial_E p)-p\,\partial_I\partial_E p,
                 \qquad E=\mathbf1\mathbf1^{\mathsf T}.
$$
即 $-p^2\partial_I\partial_E\log p$。即使在
$$
           A=\sum_{j=1}^{k} t_j(e_0+e_j)(e_0+e_j)^{\mathsf T},
                    \qquad t_j\ge0
$$
上，$L$ 也不能一般地按 $t_j$ 的每个单项式取非负号。事实上在这个中心点和 $k$ 个叶点组成的星形图上，
$$
 \boxed{\quad
 \frac{[\prod_j t_j^2] L}{\alpha^{2k+1}}=
 (\alpha-k)(1+k^2/\alpha^2)
       +\frac{2(\alpha+1)(k+\alpha-2)k}{\alpha^2}
       +\frac{(\alpha+1)^2 k}{\alpha}.
     \quad}                                                        \tag{5}
$$
对每个固定 $\alpha$，$k$ 充分大时为负。例如 $\alpha=1$ 时 $k=5$ 已经给 $-4$。此处各对角元不同，而且 (2) 在这族阵上控制的是沿 $D$ 的导数。

为证 (5)，令 $t_j>0$，取独立 $N$ 维中心高斯 $G_j$，各坐标方差 $t_j$。中心向量为 $\sum_j G_j$。给每行加共同均值 $y$，写 $z=|y|^2/2$，还给每行独立加方差 $s$。积分掉后者，读数为
$$
    F(z,s)=\mathbb E\left(\alpha s+\frac12|y+\textstyle\sum G_j|^2\right)
                        \prod_j\left(\alpha s+\frac12|G_j+y|^2\right).
$$
令 $h_j=\alpha(t_j+s)+z$。各叶按其因子重权时，
$$
      \mathbb E_{\rm 叶}G_j=t_j y/h_j,\qquad
      \mathbb E_{\rm 叶}|G_j|^2/2=\alpha t_j+\alpha t_j^2/h_j .
$$
展开中心平方，故 $F=(\prod h_j)Y$，其中
$$
      Y=\alpha s+\alpha\sum_j(t_j+t_j^2/h_j)
          +z\left[\left(1+\sum_j t_j/h_j\right)^2
                                    -\sum_j t_j^2/h_j^2\right].
$$
在 $s=z=0$，置 $T=\sum t_j,\ V=\sum 1/t_j,\ W=\sum 1/t_j^2$。于是
$$
      Y=(\alpha+1)T,\quad Y_s=\alpha-k,\quad Y_z=1+k^2/\alpha^2,
                         \quad Y_{sz}= -2(k+\alpha-2)V/\alpha^2 .
$$
由 (1) 中积和式的方向微分关系，亦见[共同噪声](noise.md#温度从噪声中产生)，得
$$
        L/(\alpha\prod_j h_j^2)
            =Y_sY_z-Y Y_{sz}+Y^2 W/\alpha .
$$
在右侧分别取 $TV,T^2W$ 的常数项均给 $k$，从而得到 (5)。这里完整多项式代入正数后仍非负；例如 $TV\ge k^2,\ T^2W\ge k^3$，代回便足够。这个例子只排除了把每一列指示向量的权独立展开。若改为整张随机划分上的公共权，某些不同支持的项须一起求和。
