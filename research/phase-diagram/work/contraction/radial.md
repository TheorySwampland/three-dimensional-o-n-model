# 非齐次秩一链的两端径向协方差

研究推导，待复核。用[秩一层间作用的双份分配](rank.md#固定两份次数之和)，直接在有限链上比较两端。层内图、层间强度、聚合权均可随位置改变。

## 结论

任意整数 $N\ge2$，将有限零场球面铁磁图分为非空的层 $0,\ldots,L$。每层取一个非负非零权表，按它加权求和记为 $S_j\in\mathbb R^N$。层内作用任意铁磁。各层间只有
$$
                 \sum_{j=1}^{L} J_j S_{j-1}\cdot S_j,\qquad J_j>0.
$$
中间层的两侧用的是同一个 $S_j$。写 $X_j=|S_j|^2$，$\omega_j=S_j/|S_j|$，并置
$$
                 H_2(x,y)=\frac{N(x\cdot y)^2-1}{N-1}
                            \qquad(|x|=|y|=1).
$$
对全链的均值，有
$$
 \boxed{\quad
  0\le\operatorname{Cov}(X_0,X_L)
         <\frac{2}{N+2}\left\langle X_0 X_L H_2(\omega_0,\omega_L)
                                                            \right\rangle .
              \quad}                                                \tag{1}
$$
等价地，对于两根正交的单位向量 $e,f$，
$$
            \operatorname{Cov}((e\cdot S_0)^2,(f\cdot S_L)^2)<0 .
$$
确实对共同旋转取平均，后一协方差为 (1) 的左侧减右侧再除以 $N^2$，用球面二、四阶矩即得。后一式只对应 (1) 的严格上界。常数 $2/(N+2)$ 对单层已不能减小，取越来越多独立单位自旋的等权和，径向四阶矩比趋于高斯值。

还有
$$
   \operatorname{Cov}(X_0,X_L)
                <\frac2N\langle S_0\cdot S_L\rangle^2 .             \tag{2}
$$
事实上对于 $G_{uv}=\langle s_u^1s_v^1\rangle$，
$W_{ui|vj}=\langle s_u^1s_i^1 s_v^2s_j^2\rangle$，用[任意分量两条交叉配对的半正定比较 (1)](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)。在 $u,v$ 处加权 $S_0$ 的非负表，在 $i,j$ 处取 $S_L$ 的表作二次型，得到
$$
   \frac{\langle X_0 X_L H_2(\omega_0,\omega_L)\rangle}{N(N+2)}
         =\left\langle S_0^1S_0^2 S_L^1 S_L^2\right\rangle
         \le\frac{\langle S_0\cdot S_L\rangle^2}{N^2}.
$$
代入即得。这里仅覆盖所述秩一链的两端，并没有得到[任意两张权表的锐界](../../../ising-to-o-n/work/dimer-hit/amplification.md#等价定理)。

## 端点系数

令 $\alpha=N/2$。在每层的单独先验下写 $M_u=\mathbb E X^u$，$d_u=M_u/(\alpha)_u$。按[单层矩](rank.md#单层矩与两个矩阵)，$M$ 对数凸而 $d$ 严格对数凹。即使每层只有一个受权点也成立，此时 $M$ 只需非严格对数凸。$L=0$ 时 (1) 就是 $d_2<d_1^2$，下设 $L\ge1$。

令 $Z$ 为全链配分，单层先验已归一。比较
$$
   Z^2\operatorname{Cov}(X_0,X_L),\qquad
   Z^2\langle X_0X_L H_2(\omega_0,\omega_L)\rangle .
$$
第一项写成两份独立链在左右两端各作径向平方差的乘积积分的一半。第二项第一份传二阶角谐波并在两端各乘 $X$，第二份无插入。球面上取正交归一的二阶谐波基，相应再生核除以维数即 $H_2$，故只须按单个归一谐波的径向转移计算。

给每边取两份次数 $u,w$，$n=u+w$。本边在标量中给
$c_u c_w$，在传二阶角时另乘 $u/(\alpha+u)$，其中
$c_u=(J^2/4)^u/(u!(\alpha)_u)$，见[两个矩阵](rank.md#单层矩与两个矩阵)。在端点，除去共同的 $(\alpha)_u(\alpha)_w$ 后，两项依次给
$$
 \begin{aligned}
    (2u-n) H_n(u)&=(\alpha+u)d_{u+1}d_w
                                      -(\alpha+w)d_u d_{w+1},\\
    (\alpha+u)G_n(u)&=(\alpha+u)d_{u+1}d_w .
 \end{aligned}
$$
由两种对数次序，$H_n$ 对称，$G_n$ 满足[右半段次序 (4)](rank.md#二阶角消息的次序)，且在 $u>w$ 时
$$
                    0\le H_n(u)<G_n(u) .
$$
对中点任意取 $H_n(n/2)$，乘 $2u-n$ 后均为零。任何边上 $n=0$ 时，两种传递均为零。

固定所有边的总次数，按从左至右的顺序依次传递这两个系数。每次合并一条边和下一层再除以下一份共同的 $(\alpha)_v(\alpha)_z$，正好给[递推 (3)](rank.md#固定两份次数之和)内同一个 $n$ 的一项。$G$ 仍满足右半段次序。由该处 $u,n-u$ 合并后的非负性，可先将 $H_n$ 放大到 $G_n(\max(u,n-u))$，再用[均值比较 (6)](rank.md#外积的严格上解)，故始终有 $0\le H_n(u)\le G_n(u)$ 在 $u>n/2$。计算只用下一层自身的两种对数次序，不要求各层相同。

## 最后一条边

从左、右两端得到的系数分别加上标 $-,+$。对最后一条边的固定总次数 $n>0$，写
$$
         p(u)=\binom nu\frac{(\alpha)_u(\alpha)_{n-u}}{(2\alpha)_n}.
$$
略去公共正倍率，所求两个量依次为
$$
       \tfrac12\mathbb E_p[(2u-n)^2 H_n^-(u)H_n^+(u)],\qquad
       \mathbb E_p[u(\alpha+u)G_n^-(u)G_n^+(u)] .
$$
第一项非负。将两边的函数乘积都换成
$$
         g(u)=G_n^-(\max(u,n-u))G_n^+(\max(u,n-u)).
$$
这只会放大第一项、减小第二项，在第一项由右端点的严格比较实际为严格放大。$g$ 严格正、对称，随 $|u-n/2|$ 不增。以 $g$ 加权后的方差因此不超过
$$
         \operatorname{Var}_p(u)=\frac{n(2\alpha+n)}{4(2\alpha+1)} .
$$
在任意这样的对称加权律下，两表达式之比是
$2\operatorname{Var}(u)/[(n/2)(\alpha+n/2)+\operatorname{Var}(u)]$。代入上界即得比值至多 $1/(\alpha+1)$。逐表求和证明 (1)。实际得到了每个非零次数组的比较，包括任意固定各边次数后重新作非负加权。

还可允许多个额外分支，只要将每个分支并入与它相接的层后仍满足原来的链条件。特别地，若层图是一棵树且每层所有出边都使用同一个聚合自旋，则任取两层，沿唯一道路并入其余分支，即有 (1) 与 (2)。
