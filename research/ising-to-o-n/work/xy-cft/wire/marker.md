# 场端之间的一条路消耗的任意磁矩

**有限图推导，待复核。** 铁磁 XY，非负纵场 $h$。用[实色横路](../arm/vacuum.md#记号与抽路)的振幅约定。$X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，$z_i=X_i+\mathrm iY_i$，记
$$
 K(i,j)=\langle Y_iY_j\rangle_h,\qquad
 m_i=\langle X_i\rangle_h=K(i,h),\qquad
 d\mu=d\mu_{hh,h}.
$$
路的两端按**有序**纵场标签选取，$\mu(1)=h\cdot m$。把这条路读完，余振幅记为 $p_i\in[0,1]$，边、场及读数都带相应的振幅。用上标 $p$ 指这张余图。

## 逐个标签的费用

取任意 $n$ 枚有标号的普通腿，表 $P=(i_j,\sigma_j)_{1\le j\le n}$，$\sigma_j=\pm1$，位置可重复。记
$$
 C(P)=\left\langle\prod_{j=1}^n(X_{i_j}+\mathrm i\sigma_j Y_{i_j})\right\rangle_h .
$$
在该磁矩的实色展开里，显式腿互配时须异号，权二，显式腿接到场时权一。以 $B(P)$ 记按**直接接场的显式腿数**乘权以后的磁矩，同样只除真空配分。则
$$
 \boxed{\quad
  0\le\int[C(P)-C^p(P)]\,d\mu
       =B(P)-h\cdot\nabla_h C(P)\le B(P)\le n C(P).
 \quad}                                                          \tag{1}
$$
若 $P$ 全同号，$B(P)=nC(P)$。尤其写 $G(i,j)=C(i-j)$、$M(i,j)=C(i+j)$，有
$$
 \begin{aligned}
  \int(m_i-m_i^p)\,d\mu &=m_i-h\cdot\nabla_h m_i,\\
  \int(G(i,j)-G^p(i,j))\,d\mu &=2M(i,j)-h\cdot\nabla_h G(i,j).
 \end{aligned}                                                     \tag{2}
$$
第二式对 $i=j$ 也成立，此时 $G^p(i,i)=p_i^2$。两处 $G$ 都是**带场复点积**。

事实上，无场图加共同自由点代替纵场。每份磁矩用共同点的反号补齐。Ginibre 给出增场导数非负及 $C^p(P)\le C(P)$，点振幅在外腿上的乘子也只减。另一方面在 $C(P)$ 的未归一积分中标记一枚场腿，除原配分，得到 $\langle X_h \prod_j z_{i_j}^{\sigma_j}\rangle_h$。若它直接接到显式腿，贡献 $B(P)$。否则按其直接配偶再选一枚场腿，把这对的实色路改成横向路再抽掉，这两枚场腿的有序选择恰消去相应阶乘，贡献 $\int C^p(P)d\mu$。余下显式腿的配对不受限制，由[带场的复腿抽取](../amplitude/source.md#把二荷窗的矩带入正场)或逐项的振幅积分可知余表读数就是 $C^p(P)$。减去归一分母的导数 $(h\cdot m)C(P)$ 即得 (1)。一正一负的两个显式腿只有都接场的项贡献 $B$，把两腿改成同号后恰是这部分，故有 (2)。

可以换为任意子测度，只保留上界。还可将 $p$ 换成整条路读完前出现的**任一**余振幅表，乃至在给定整条路以后选任意 $p'\ge p$。这是逐样本的 Ginibre 单调性。

## 用一个正窗同时控制全部磁矩

令 $f_i\ge0$，$X_f=\sum f_i X_i$，$A=\sum f_i m_i$，$V=\langle X_f^2\rangle_0$ 用撤场值。取 $t\ge0$。由 (1) 对 $X_f^n$ 的逐项上界，
$$
 \begin{aligned}
 0\le\int \left[\langle e^{tX_f}\rangle_h
              -\langle e^{t X_f^p}\rangle_{p,h}\right]d\mu
 &\le t\partial_t\langle e^{t X_f}\rangle_h\\
 &\le(tA+t^2V)\exp(tA+t^2V/2).
 \end{aligned}                                                     \tag{3}
$$
末步用[正场响应](../../lee/response.md#正场与分离源)中 $m(h+tf)\le m(h)+tK_0 f$ 并积分。左边方括号内每一阶、每个荷表的差都非负。若把各项中每个位置的权从 $f_i$ 换成模至多 $f_i$ 的任意系数，正负荷各自换，差的逐项绝对值之和仍可由原式控制。因而可在读完整条路以后同时检查所有这些测试。这里没有把条件在已读路径上的真自旋律当成余图真空律。

例如三维自由临界图上 $f$ 为边长 $s$ 的体窗均匀概率，$a_s^2$ 为全格零场轴向复二点，假设[非零全格距极限](../normalization.md)且 $A\lesssim a_s$。对每个固定 $c$，取 $t=c/a_s$，右边有统一常数。该结论也可用在面窗，因为 $2\Delta<2$。若有一份路的子测度质量趋于无穷，则按它归一后，上述全部矩的差趋于零。与[两层的硬端损失](../arm/hard.md)相比，这里对单个混号磁词保留了接场腿数，亦可用在重合点。
