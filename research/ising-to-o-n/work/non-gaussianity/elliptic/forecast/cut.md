# 先前读过的位置作电网和符号图的共同边界

**研究推导，待复核。** 取[三角方程](triangle.md)的有限图和 $f>0$。给定全图振幅 $a=|Y|$，$r,Q,I$ 及空间电网矩阵 $L$ 都已确定，符号 $\sigma_i=Y_i/a_i$ 服从边强 $K_{ij}a_i a_j$ 的零场 Ising。以下先固定任意确定次序。用 $A_j$ 记 $j$ 以前读过的点集，$U_j=A_j^c$，含 $j$。对任意 $A$ 置
$$
        G^A=[L_{A^c,A^c}]^{-1},\qquad
        S^A_{ij}=\mathbb E_{\rm Ising}^{A^c,\,{\rm free}}[\sigma_i\sigma_j].
$$
两者都在 $A$ 上补零。电网中是新增接地边界，边界上的电位固定为零，不去掉相应的对角元。Ising 中则在给定振幅的图上只用诱导子图的零场符号，不带振幅。令 $u_i=w_i r_i a_i$，$w_i\ge0$ 为任意确定权。

## 逐次检验

写 $T_j$ 为 $A_j$ 上已给定真实符号的资料。在当前符号条件律上令
$$
      d_i^j=\frac{\operatorname{Cov}(\sigma_i,\sigma_j\mid a,T_j)}
                       {\sqrt{\operatorname{Var}(\sigma_j\mid a,T_j)}}.
$$
则有
$$
 \boxed{\begin{aligned}
   \frac{(\sum_i w_i\,\mathbb E I_i)^2}{N^2}
       &\le\delta\ \mathbb E\sum_{j,i,l}
                 u_i u_l\, G^{A_j}_{il}\, d_i^j d_l^j\\
       &\le\delta\ \mathbb E\sum_{j,i,l}
                 u_i u_l\, G^{A_j}_{il}\, S^{A_j}_{ij} S^{A_j}_{lj}.
 \end{aligned}}                                                     \tag{1}
$$
第一式也允许 $w$ 带号以及自适应次序。第二式只需非负权。若次序自适应，右侧仍需在相应次序的分布下求平均。固定次序时末项只用原图的振幅和一串诱导子图。第一式在非负权下不超过[只用全电网的费用](../edge.md#只检验振幅和一张有限电网)，因 $d_i^j\ge0$，且 $G^{A_j}\le G^\varnothing$ 逐项成立。

证明时，给定 $a$ 后在实际符号逐个读出的滤过上对 $c$ 和 $\sigma$ 作鞅分解。初态 $\sigma$ 条件均值为零。读 $j$ 时 $c$ 的鞅差 $z^j$ 支于 $U_j$，因读过的位置的三角系数已经确定。$\sigma$ 的鞅差则为 $d^j$ 乘同一个标准化的 $\sigma_j$ 创新。故
$$
 \begin{aligned}
   -\frac1N\sum_i w_i\,\mathbb E I_i
      &=\mathbb E\sum_i u_i c_i\sigma_i
        =\mathbb E\sum_{j,i} z_i^j u_i d_i^j
         \frac{\sigma_j-\mathbb E[\sigma_j\mid a,T_j]}
                          {\sqrt{\operatorname{Var}(\sigma_j\mid a,T_j)}},\\
     \mathbb E\sum_j(z^j)^\top L z^j
       &\le\mathbb E c^\top Lc\le\delta.
 \end{aligned}
$$
在每步的未读子空间上作 Cauchy，即得 (1) 首式。自适应时把 $j$ 理解为本步已选定的点，对每步先条件于历史，已知 $a$ 不影响选择的可预测性。

对次式，$d_i^j$ 是固定 $\sigma_j$ 为正、负后 $\sigma_i$ 均值差的一半，乘 $\sqrt{\operatorname{Var}(\sigma_j\mid a,T_j)}$。前面的均值差在去掉 $A_j$ 留下的全部外场时最大，这是 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2) 对单点的应用。固定 $j$ 的场由有限场取限。故
$0\le d_i^j\le S^{A_j}_{ij}$。再用 $G^A$ 各项非负即可。

## 随机次序的一份真实经过集合

取独立均匀随机次序，等价于每个点给一个独立均匀的 $[0,1]$ 标号，按递增序读。给定 $a$，从 $i$ 到 $l$ 取[电网链](screen.md#时间的物理单位)的归一测度 $\nu_{il}$，令 $\mathcal R$ 为该路的全部经过点，包括两端。则
$$
  \frac{(\sum_i w_i\,\mathbb E I_i)^2}{N^2}
      \le \delta\,\mathbb E\sum_{i,l}u_i u_l\,G^\varnothing_{il}
       \sum_j S^\varnothing_{ij}S^\varnothing_{lj}
                      \mathbb E_{\nu_{il}}\frac1{|\mathcal R\cup\{j\}|}.
                                                                    \tag{2}
$$
用零场 Griffiths 放大诱导子图的两份 Ising 二点，$G^{A_j}_{il}$ 只保留 $\mathcal R$ 不含已读位置的路。此事件即 $j$ 是 $\mathcal R\cup\{j\}$ 中第一个读到的位置，得到 (2)。保留两份诱导子图时，在给定 $j$ 的标号为 $p$ 后，其余点以概率 $p$ 独立成为已读点，于是还可直接对 (1) 末项作 $0\le p\le1$ 的积分。这里一个普通桥只用来确定电网导纳，$\mathcal R$ 仍是新电网链的集合。

## 每个经过集合只付一份剩余预测

还有一个不放大当前符号二点的公式。给定 $a$ 和确定次序，固定一条电网链。记 $\tau$ 为最早读到 $\mathcal R$ 中一点的步号，$M_i(\tau)$ 为在该步**读完后**对 $\sigma_i$ 的条件均值。则 (1) 首个费用恰为
$$
          \mathbb E\sum_{i,l}u_i u_l\,G^\varnothing_{il}\,
                   \mathbb E_{\nu_{il}}\mathbb E[
                      M_i(\tau)M_l(\tau)\mid a] .                    \tag{3}
$$
内层给定电网链。事实上对每条路，只保留到 $\tau$ 为止的鞅差相关和正好给 (3)。这也解释了首式与只用全电网的差。若初始真空信号小，可利用 $\tau$ 的短时上界。若到 $\tau$ 时已完整预测，则这一部分不会有额外收益。此处的鞅恒等式对自适应次序也成立，固定电网链后 $\tau$ 仍是有界停时。
