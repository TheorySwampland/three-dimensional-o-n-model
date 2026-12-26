# 接线 Ising 有效耦合的逐边导数

**有限图推导，待复核。** 在任意零场铁磁 Ising 图上，将不交的两组点各接成一根 $U,V$。所有边强 $J_e$ 非负有限，重边可相加。写
$$
        r_{ab}=\langle\sigma_a\sigma_b\rangle,\qquad
        D=\operatorname{arctanh}r_{UV}
          =\tfrac12\log(Z_{++}/Z_{+-}),
$$
其中 $Z_{++},Z_{+-}$ 是只给 $U,V$ 所列符号后的未归一配分。对 $e=ij$，有
$$
 \boxed{\qquad 0\le \partial_{J_e}D
      \le M_U(i)M_V(j)+M_U(j)M_V(i)
      \le r_{Ui}r_{Vj}+r_{Uj}r_{Vi}, \qquad}                         \tag{1}
$$
其中
$$
        M_U(i)=\frac{r_{Ui}-r_{UV}r_{Vi}}{1-r_{UV}^2},\qquad
        M_V(i)=\frac{r_{Vi}-r_{UV}r_{Ui}}{1-r_{UV}^2}.
$$
特别地，$r_{UV}$ 趋于一时，末项没有 $(1-r_{UV}^2)^{-1}$ 损失。等价地，
$$
      \operatorname{Cov}(\sigma_U\sigma_V,\sigma_i\sigma_j)
            \le (1-r_{UV}^2)(r_{Ui}r_{Vj}+r_{Uj}r_{Vi}).
$$
互换两对点，还可把右边的因子 $1-r_{UV}^2$ 改成 $1-r_{ij}^2$。点可以重合，只要求两根不同。

## 重叠符号的两个域

取独立样本 $\sigma,\tau$，分别在 $U,V$ 给 $++$、$+-$。令 $S=\{x:\sigma_x=\tau_x\}$，于是 $U\in S$、$V\notin S$。给定 $S$ 后，$\sigma$ 在 $S,S^c$ 上是独立的两份 Ising，保留诱导子图，键强 $2J$，各自仅在自己的根固定正号。分界边在双份作用中消去。把 $\mathcal Z(A)$ 记作 $A$ 上诱导子图 $2J$ 的零场配分，则
$$
           \Pr(S)\ \propto\ \mathcal Z(S)\mathcal Z(S^c).
$$
每根固定正号仅多一个 $1/2$。这个权满足 FKG 格条件。确实，将所有未选点先作为孤立点，保留归一化的单点公平先验。$\log\mathcal Z$ 随每个边参数递增，混合偏导非负，由 Griffiths。于是两组点的诱导边集取并、交给出的配分乘积不小于原乘积，而点集先取并再取诱导边只会多边，交的边集相同。补集的配分权也有同样性质，根的约束保格。

记 $a_i(S)$ 为 $i\in S$ 时 $\sigma_i$ 条件均值，$i\notin S$ 时为零。$b_i(S)$ 同样取 $S^c$ 的均值，在 $S$ 上补零。两者非负。用单根钉正后的磁化等于零场到该根的二点，再用 Griffiths，$a_i$ 随 $S$ 增，$b_i$ 随 $S$ 减。故
$$
 \begin{aligned}
     \partial_{J_{ij}}D
      &=\tfrac12 E[\sigma_i\sigma_j-\tau_i\tau_j]\\
      &=E[a_i b_j+a_j b_i]
        \le E[a_i]E[b_j]+E[a_j]E[b_i].
 \end{aligned}
$$
这是 (1) 中消掉大交比的步骤。给 $S$ 时只在两端分处异域的边上有贡献，两个域内条件独立。

最后
$$
      E[a_i]=\tfrac12(E_{++}\sigma_i+E_{+-}\sigma_i)=M_U(i),\qquad
      E[b_i]=\tfrac12(E_{++}\sigma_i-E_{+-}\sigma_i)=M_V(i).
$$
这里 $E_{++}\sigma_i=(r_{Ui}+r_{Vi})/(1+r_{UV})$，$E_{+-}\sigma_i=(r_{Ui}-r_{Vi})/(1-r_{UV})$，由未固定的零场全局反号对称。Griffiths 给 $r_{Vi}\ge r_{UV}r_{Ui}$，从而 $M_U(i)\le r_{Ui}$。交换根即可。也有 $M_U(i)+M_V(i)=E_{++}\sigma_i\le1$。

## 在给定振幅的符号图上补边

给 XY 分隔带上的整份平方振幅 $d_i$。在所选轴上，取 [Ising 交比](../channel/sign.md#从单色两端到接线关联)的边强 $J_{ij}\sqrt{d_i d_j}$，以 $D(d)$ 表两沿接线后的有效耦合，$D_0(d)$ 表先删去任意一批边 $L$ 时的量。由 (1) 沿路径积分并用 Griffiths，
$$
 \boxed{\quad
       D(d)\le D_0(d)+
       \sum_{ij\in L} J_{ij}\sqrt{d_i d_j}
              \big(r_{Ui}(d)r_{Vj}(d)+r_{Uj}(d)r_{Vi}(d)\big).
       \quad}                                                       \tag{2}
$$
右边关联计算于全部补回后的同一份接线图。两项上界各自随 $d$ 递增。因此若在先前步骤已限制 $D_0(d)$，还可用一个关于 $d$ 的降事件限制所有新项，不须按 $e^{2D_0}$ 收费。即使 $L$ 含相交的边或若干互离的片也一样。

(2) 用的两个二点属于**同色**。若在 XY 中平均这份上盖，它们随 $d$ 同向变化，直接的 FKG 给乘积期望的下界。只知道两项分别有一臂的退火上界还不足以取得平方幂。还可保留 (1) 的两个不交域，但给了 $S$ 以后，域内是 $2J$ 强度，且 $S$ 的抽样依赖 $d$。
