# 有限图上的逆磁核和低秩块

**研究推导，待复核。** 取任意有限零场单位球面铁磁图，固定 $N\ge3$，$\alpha=N/2$，耦合 $J$ 对角为零，无向边在指数中计一次。记
$$
 C_{ij}=\langle s_i\cdot s_j\rangle,\qquad
 V=C/\alpha,\qquad
 \lambda_i=\tfrac12\sum_j J_{ij} C_{ij},\qquad
 M=V^{-1}+J/2-\operatorname{diag}(\alpha-1+\lambda_i).
$$
这是[重复槽物理极限 (7)](../nullcone/diagonal.md#至多扣去一半对角)中保留全部共同对角得到的矩阵。这里给出不需平移对称、耦合上界或有界点数的低秩判据。它与[割点上的同向耦合](../nullcone/articulation.md#物理图的割点)所处理的更强对角系数有别。

给定一组点 $D$，用 $k(D)$ 表示使
$$
              J_{ij}/2=u_i^\top u_j\qquad
                    (i\ne j,\ i,j\in D)
$$
成立的最小实向量维数，不约束各自的平方长度。以下 $k_0=\max(1,N-3)$。

## 结论

设图点集为 $\Lambda$。有两条判据。
$$
 \begin{aligned}
     k(\Lambda)&\le N-1
                         &&\Longrightarrow\quad M\succ0,\\
      k(\Lambda\setminus\{r\})&\le k_0
                         &&\Longrightarrow\quad M\succeq e_r e_r^\top .
 \end{aligned}                                                       \tag{1}
$$
第二条不限制从 $r$ 出发的边。若 $r$ 有邻边，其结论同样有严格余量。第一条例如包括任意至多 $N$ 个点的图，因为可以加适当的常对角使最小特征值达到零。

可用第二条将任意多块拼到第一条。先取满足任一条的初始图，此后每次在已有的一点 $r$ 粘上新块，交集只有 $r$，新块除 $r$ 外满足第二条的秩条件。则所得图仍有 $M\succ0$。如果初始图取单点 $o$，还保留 $M\succeq e_o e_o^\top$。

## 不走任何一步的上界

先不限制 $k$。令 $H_i=\sum_j J_{ij}s_j$，在删去 $i$ 的图上记
$$
       P_i(q)=\mathbb E_0 e^{\sqrt q\, H_i^1}
                  =\prod_j(1+\ell_{ij}q),\qquad
       \theta_{ij}=\ell_{ij}/(1+\ell_{ij}).
$$
如[邻点场的根](lattice.md#单点场的根)，所有 $\ell_{ij}\ge0$，且
$\sum_j\theta_{ij}=P_i'(1)/P_i(1)=\lambda_i$，乘积下标是根的编号。全图在点 $i$ 的单次停留再付自步禁用率 $a_i\ge0$，所得零步质量为
$$
  K_i(a_i)=\int_0^1 e^{-a_i t}(1-t)^{\alpha-1}
                   \frac{P_i(1-t)}{P_i(1)}\,dt .
$$
于是
$$
 \boxed{\quad
      \alpha-1+\lambda_i+a_i<K_i(a_i)^{-1}
                             \le \alpha+\lambda_i+a_i .
       \quad}                                                       \tag{2}
$$
左式因 $P_i(1-t)/P_i(1)=\prod_j(1-\theta_{ij} t)\le e^{-\lambda_i t}$，再用 $(1-t)^{\alpha-1}\le e^{-(\alpha-1)t}$ 并把上限放到无穷。右式因 $(1-\theta t)\ge(1-t)^\theta$ 且 $e^{-a_i t}\ge(1-t)^{a_i}$。

对第一条，令 $A=J/2+\operatorname{diag}a$，$a_i=|u_i|^2$。按[共同报告 (1)](../onset/mode.md#有限图)，从每个点单独成块开始，添加 $A$。在开路上删去全部新增步，恰好留下 $\operatorname{diag}K_i(a_i)$，因为空底图中的直接桥只有一次停留。于是
$$
        V^{-1}+A\succeq\operatorname{diag}K_i(a_i)^{-1}.
$$
这和 (2) 证明第一条，包括任意孤立点。

## 先固定一根实轴

现钉住 $s_r=e_1$，除非注明，向量和矩阵只在其余点取值。令
$$
  h_i=J_{ir},\quad m_i=C_{ir},\quad
  Q_{ij}=\operatorname{Cov}_h(s_i^1,s_j^1),\quad
  T_{ij}=\mathbb E_h(s_i^2s_j^2),\quad
  R=C_{-r,-r}-m m^\top=(N-1)T+Q.
$$
如[钉住根以后 (4)](../nullcone/articulation.md#钉住根以后)，$Th=m,\ Q\preceq T$，且
$$
 2M=\begin{pmatrix}2&0\\0&M_\perp\end{pmatrix}
       +\begin{pmatrix}m^\top\\-I\end{pmatrix}
          (N R^{-1}-T^{-1})
                    \begin{pmatrix}m&-I\end{pmatrix},
  \quad
 M_\perp=T^{-1}+J_{-r,-r}
           -\operatorname{diag}_{i\ne r}(N-2+2\lambda_i).
                                                                    \tag{3}
$$
这里只将所引计算的对角系数降低一。第二项半正定。

在 $r$ 以外各点单独成块，先给纵场 $h_i$ 再加其余作用。由[非共线场的共同报告 (1)](background.md#结论)取 $d=1,\ k\le k_0$，对横向实色使用
$$
      (2T)^{-1}+J_{-r,-r}/2+\operatorname{diag}_{i\ne r}a_i
                        \succeq\operatorname{diag}_{i\ne r}K_i(a_i)^{-1}.
$$
此处 $a_i$ 只用余点的 Gram 向量。零步积分中的配分比和未钉住时完全相同，因为只改变一点半径，按原图整体旋转仍可固定 $s_r=e_1$。故 (2) 保留包含根边在内的 $\lambda_i$，得到 $M_\perp\succ0$。若余点间全无边可取零的报告列。

因此 (3) 给出第二条。若 $h\ne0$，还有
$$
 m^\top(N R^{-1}-T^{-1})m
       \ \ge\ \tfrac1N h^\top(T-Q)h
       =\tfrac4N\sum_j\theta_{rj}^2>0 .
$$
首式把 $R=NT-(T-Q)$ 代入逆阵，保留首个修正。末式由
$h^\top Th=2\lambda_r$ 和[邻点场方差 (3)](lattice.md#单点场的根)，且非零场窗使 $P_r$ 非常数。这就排除了 $M-e_r e_r^\top$ 在根轴的零方向。

最后，若两个子图 $L,R'$ 只在 $r$ 粘合，给定根后两侧独立且各侧配分不依赖根的方向。由[物理割点的 Schur 补](../nullcone/articulation.md#物理图的割点)，各块的矩阵作零延拓后
$$
                  M=\widehat M^L+\widehat M^{R'}-e_r e_r^\top .
$$
加上第二条即得拼接结论，新增各点上严格，由 $M_\perp\succ0$ 保证。这里的低秩条件仍然是对物理图整块的要求，未将任意格面化成这类割点。
