# 两个格层上的高斯切口

三维自由 XY，取 $\beta=\beta_\chi$。[有号屏蔽](../pressure/kernel.md)中的 (S) 可只检验在有噪壳中间增加**两个格层、固定单点精度**的报告时，内端后验改变多少。因而[响应积分](../pressure/response.md)上限可从无穷降为 $t+2\sqrt3\beta c_a$。两步都不假定分离核的矩界。以下为研究推导，待复核。

## 精确消边

先取任意有限图的一个割。记两侧触及割边的顶点为 $D,E$，自旋列为 $X=(s_D,s_E)$，跨边相互作用为 $s_D^* K s_E$，其中 $K$ 的元素是耦合强度，省略与自旋分量单位阵的张量积。置
$$
 \lambda_*=2\|K\|,\qquad
 G=\begin{pmatrix}
      \lambda_* I/2 & K\\ K^* & \lambda_* I/2
   \end{pmatrix},
 \qquad T=G^{1/2}.
$$
算子范数给出 $0\le G\le\lambda_* I$。在给定自旋后独立生成
$$
                       Z=TX+N,                                      \tag{1}
$$
噪声为标准实高斯。相对纯噪声的似然为
$$
           \exp\{Z^*TX-\tfrac12 X^*G X\}.
$$
二次项中的 $-s_D^* K s_E$ 恰好抵消 Gibbs 权重中的全部跨边作用。其余项分属两侧，故给定 $Z$ 后两侧独立。事先还可在两侧**分别**加任意独立局部报告，结论在给定这些报告及 $Z$ 后仍成立。有限割包围有限内域时，条件于整个外域应用同一内域 Gibbs 公式即可在无限体积成立。

另一方面，$Z$ 可从双层普通报告 $\sqrt\lambda X+N'$ 独立降级得到，只需 $\lambda\ge\lambda_*>0$。左乘 $T/\sqrt\lambda$ 后加协方差 $I-TT^*/\lambda$ 的独立高斯即可。这是线性高斯降级中实现完全消边的最小统一精度。事实上白化后的测量矩阵 $T'$ 必须满足 $0\le G'=(T')^*T'\le\lambda I$，其跨块必须为 $K$，从而
$$
             \|K\|\le \|G'-\lambda I/2\|\le\lambda/2 .
$$
跨块的必要性由两侧各改变一个自旋并作混合差分得到，单位圆之差张成全空间。一般各点精度矩阵 $D_1,D_2$ 正定时，同样的充要条件是 $2\|D_1^{-1/2} K D_2^{-1/2}\|\le1$，由合同变换即得。完全消边与降级也适用于 Ising 及一般向量点律。

立方格取 $D=J_n=\{i:\|i\|_\infty=n\}$，$E=J_{n+1}$，$n\ge1$。每个外层点至多一个内邻，每个内层点至多三个外邻，角点恰有三个，故 $\lambda_*=2\sqrt3\beta$。实际只需每条跨边 $ij$ 一个二维读数
$$
                Z_{ij}=\alpha_i s_i+(\beta/\alpha_i)s_j+N_{ij},
         \qquad \alpha_i^2=\beta/\sqrt{m_i},                         \tag{2}
$$
这里 $m_i$ 为 $i$ 的外邻数。给定 $i$ 的测量块与其转置相乘为 $\alpha_i^2\mathbf1\mathbf1^*+(\beta/\alpha_i)^2 I$，最大特征值为 $2\beta\sqrt{m_i}$，且不同 $i$ 的测量块不共用点。因此 (2) 同样可从普通报告降级。它与 (1) 分别给出两种可能的检验。

## 原格判据

取 [单端判别](../pressure/sparse.md)和[有号屏蔽](../pressure/kernel.md)的假设，含极限标度律。固定 $0<r<u<v<R$，$A$ 为 $Q_r$ 内部全自旋，$B$ 为 $Q_R$ 外部全自旋，$H$ 为 $Q_v\setminus\overline Q_u$ 的自旋。记 $a=1/L$，$c_a=b(a)^2L^3$，
$$
    Y_l(i)=l\,s_i/\sqrt{c_a}+W_l(i),\quad i\in H,
    \qquad \Pi_U=\mathcal L(A\mid U).
$$
$W$ 是独立二维 Brownian 运动族。任选 $J_n,J_{n+1}$ 同在 $H$ 内，$n$ 可随格距确定性变化。在该处增加独立噪声的报告 (1) 或 (2)。置
$$
    d_a(t,n)=\mathbb E\|\Pi_{Y_t,Z}-\Pi_{Y_t}\|_{\rm TV},
    \qquad h=t+2\sqrt3\beta c_a.
$$
有逐格不等式
$$
 \begin{aligned}
  \|\mathcal L(A,B)-\Lambda_{Y_t}(A,B)\|_{\rm TV}
   &\le \mathbb E\|\mathcal L(A,B\mid Y_t)
                   -\Pi_{Y_t}\otimes\mathcal L(B\mid Y_t)\|_{\rm TV}\\
   &\le d_a(t,n)\\
   &\le \mathbb E\|\Pi_{Y_h}-\Pi_{Y_t}\|_{\rm TV}
   \le R_a(Y_t).
 \end{aligned}                                                       \tag{3}
$$
第一步为积分收缩。第二步给定 $Y_t,Z$ 后用精确消边，替换第一因子，再将 $Z$ 积掉。第三步把 $Z$ 从 $Y_h-Y_t$ 独立降级得到，用条件平均及 $Y_h$ 对整段路径的充分性。最后一步是将给定 $H$ 的后验投影到整段路径。注意单独给出 $Y_h$ 后两侧可以仍相关，证明中降级只用于比较**内端后验增量**。

由 (3) 和[单端等价 (3)](../pressure/sparse.md#一一个贴住报告的端点)，(S) 等价于对所有半径组有
$$
             \lim_{t\to\infty}\limsup_{a\downarrow0}d_a(t,n)=0.       \tag{4}
$$
可任选一道切口，也可取所有允许切口的下确界、平均或上确界。只需充分性时，取 $t$ 的下确界即可。无需先将 $I(A:H)$ 绝对控制到常数量级。

## 有限时间响应

沿用[响应积分](../pressure/response.md)的真条件磁化 $m_l,m_l^A$。以下两种非负量中任取一种，(S) 均等价于对所有半径组有
$$
        \lim_{t\to\infty}\limsup_{a\downarrow0}\mathbb E[1\wedge V]=0.
                                                                        \tag{5}
$$
第一种取
$$
       V=\int_t^{t+2\sqrt3\beta c_a}
                 \sum_{i\in H}|m_l^A(i)-m_l(i)|^2\,\frac{dl}{c_a}.
$$
第二种在 $Y_t$ 之外只读两层，写 $Z_p=pTX+W'_p$，$0\le p\le1$，$T$ 可取 (1) 或 (2) 中的测量矩阵，$W'$ 独立。取
$$
       V=\int_0^1
        \left|T\big(\mathbb E[X\mid A,Y_t,Z_p]
               -\mathbb E[X\mid Y_t,Z_p]\big)\right|^2\,dp.           \tag{6}
$$
给定 $Y_t,Z_p$ 后，跨边强度恰为 $(1-p)K$，其余改变为单点项。故 (6) 可按一条逐渐删边的真实加场 XY 路径计算。

两种情形分别把[停时论证](../pressure/response.md#两个停时)的终点改为 $h$ 或 $1$，初始资料均为 $Y_t$。整段附加报告的终点都是充分统计量。以 $d$ 表示 (3) 中相应的后验增量，则
$$
       \tfrac18\mathbb E[1\wedge V]\le d
             \le\tfrac12\sqrt{\mathbb E[1\wedge V]}+\mathbb E[1\wedge V].
$$
代入 (3) 即得。未截断的 (6) 之期望等于 $2I(A:Z\mid Y_t)$，可作充分条件。还缺在 $t$ 与格距无关时压低这些增量的格点估计。
