# 同时反号得到任意有限内部图的正核

研究推导，待复核。取三维最近邻 XY，$0<\beta\le\beta_c$，$\pi$ 为自由参考态，$\eta$ 是任意 Gibbs 态。记 $z_i=e^{\mathrm i\theta_i}$，对有限集 $D$ 写
$$
       H_D=\beta\!\sum_{\substack{i\in D,\ j\notin D\\i\sim j}} C_{ij},
          \qquad P_\eta(D)=\eta(e^{-H_D}),\qquad
          C_{ij}=\Re\bar z_i z_j .
$$
只删穿边时内部恰为自由态，故
$$
         P_\eta(D)=P_\pi(D)L_\eta(D)
$$
其中 $L_\eta$ 是[删去所有接触边的配分比](../interface/flow.md#结论)，随 $D$ 增大而不减，且 $L_\eta\ge1$。用 $G_D$ 表示在 $D$ 诱导图上的自由点积二点。

## 整组酉算子

在 $L^2(\eta)$ 上令 $\sigma_A$ 将 $A$ 内所有自旋同时反号，定义
$$
        U_A f=e^{-H_A}\,(f\circ\sigma_A).
$$
这是有限集合按对称差组成的群的酉表示。事实上反号使每个穿边的指数变号，Gibbs 更新给出密度比 $e^{-2H_A}$。两个正平方根按密度比的链式相乘，且反号变换本身按对称差相乘，所以 $U_A^*=U_A$ 和 $U_A U_B=U_{A\triangle B}$。

给定任意互不相交的有限集 $S,U$，$S$ 是要同时测试的点集。对 $i\in S$、$A\subset U$ 用向量
$$
                  v_{i,A}=U_{A\cup\{i\}}z_i.
$$
由上式及删去穿边后的自由核，
$$
  \boxed{\quad
      \langle v_{i,A},v_{j,B}\rangle=
       \begin{cases}
          P_\eta(A\triangle B),&i=j,\\
          -P_\eta(D) G_D(i,j),&i\ne j,\quad
                     D=(A\triangle B)\cup\{i,j\} .
       \end{cases}
        \quad}                                                       \tag{1}
$$
同点时 $i$ 不在对称差中。异点时 $i,j$ 都在 $D$，对第二根腿反号给负号，其余正取 $D$ 内的自由相关。这一步没有对 $D^c$ 的自旋作任何要求。

## 求和及保留参考核

取 $w(A)=\prod_{x\in A}w_x$，$0\le w_x\le1$。令对称矩阵 $K^\eta$ 的对角为零，异点项为
$$
    K^\eta_{ij}=
        \frac{\sum_{A\subset U} w(A)\,
             P_\eta(A\cup\{i,j\}) G_{A\cup\{i,j\}}(i,j)}
             {\sum_{A\subset U}w(A)P_\eta(A)} .
$$
则有
$$
     \boxed{\quad
            I-K^\eta\succeq0,\qquad
            K^\eta_{ij}\ge K^\pi_{ij}\ge0 .
           \quad}                                                   \tag{2}
$$
第一式取 $c(A)=\prod_{x\in A} c_x$，$2c_x/(1+c_x^2)=w_x$，$0\le c_x\le1$。对每个 $i$ 将 (1) 中向量按 $c(A)$ 相加，再除以共同的长度。内积求和时
$\sum_{B\subset U}c(B)c(B\triangle A)=w(A)\prod_{x\in U}(1+c_x^2)$，得到 $I-K^\eta$。

为得第二式，在 $U$ 的子集上取正比于 $w(A)P_\pi(A)$ 的概率 $\mu$。 它满足 FKG 格条件。在包含 $U\cup S$ 的自由有限盒 $\Lambda$ 上，$P_\pi(A)$ 要换成
$$
                         Z_A Z_{\Lambda\setminus A}/Z_\Lambda.
$$
$Z_A$ 是自由配分。$\log Z_A$ 对加入一个新点的增量随 $A$ 增大而不减，因可将新增点的边一起从零加到原值，各边上的余弦读数随其余边强和原点集不减。故两份对数都是超模函数。极限保留，零权位置可以固定不选。于是
$$
            F_{ij}(A)=
           \frac{P_\pi(A\cup\{i,j\})}{P_\pi(A)}
                              G_{A\cup\{i,j\}}(i,j)
$$
不减，前一个因子由超模性，后一个由自由图 Ginibre。由 $L=L_\eta$ 的单调性和 FKG，得到
$$
  K^\eta_{ij}
    =\frac{\mu[F_{ij}(A)L(A\cup\{i,j\})]}{\mu L(A)}
    \ge K^\pi_{ij}
       + \frac{\mu[F_{ij}(A)(L(A\cup\{i,j\})-L(A))]}{\mu L(A)} .      \tag{3}
$$
因而也有
$$
       \sup_{u\ne0}\frac{(u,K^\eta u)}{\|u\|_2^2}\le1
$$
且左边至少为相应的参考值，可以只用非负列检验。

最简单的情形 $U=\varnothing$ 对每个格点都有单位对角，每条邻边放
$$
                  K^\eta_{ij}=I_1(\beta)\,\eta\exp
                            \left[-\beta\sum_{e\cap\{i,j\}\ne\varnothing}
                                                   C_e\right].
$$
这由 $Z_{\{i,j\}} G_{\{i,j\}}=I_1(\beta)$ 得到。和[只在一侧构造的核](../interface/vacancy.md)不同，此处既可同时测试全部点，也可给任意不相邻点添入有限内部图。

(2) 还可以按任意一组固定字符作 Fourier 分解。对 $\chi(A)=(-1)^{|A\cap T|}$，$T\subset U$，将上面 $w(A)$ 换成 $\chi(A)$，取 $c(A)=\chi(A)$，仍得第一行半正定，分母取正时才作归一。此时不用 (2) 第二行。也不要求内部图是格点最近邻以外的独立复制品。

这里尚无使 (2) 在参考图上饱和的选择，更没有由 (3) 推出 $L_\eta\equiv1$。对所有 $w_x$ 用同一数大于一不能直接沿用 (1) 的求和，因为同一向量与其平移的相关系数至多为一。
