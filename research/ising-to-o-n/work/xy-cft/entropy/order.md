# 随机排序对多荷矩的逐点收费

三维零场自由 XY。取 $z_i=\exp(\mathrm i\theta_i)$，$G(i,j)=\mathbb E z_i\bar z_j$。本页先设在边长 $l$ 的盒中
$$
                 G(i,j)\le C(1+|i-j|_\infty)^{-p},
                      \qquad 1<p<3/2 .                              \tag{1}
$$
在 $\beta_\chi$ 的[非零全格距极限](../normalization.md)下，按[严格端点](../endpoint/strict.md)，$p$ 可任意接近 $2\Delta$ 且略小。**不设标准柱曲率上界。**

取 $k$ 份独立样本、固定非零整数 $m_1,\dots,m_k$，记 $h=\sum_j |m_j|$。设 $B$ 为该盒内任意点集，$|c_i|\le1$ 确定，令
$$
                F=\sum_{i\in B} c_i\prod_{j=1}^k (z_i^{(j)})^{m_j}.
$$
对任意 $\alpha<\min(h/2,3/(2p))$、$\alpha>0$，有
$$
 \boxed{\qquad
     \|F\|_n \le C_{\alpha,\boldsymbol m}\,
        l^3\log^{C_{\boldsymbol m}}(2l)
         \min\{1,(n/l^p)^\alpha\},\qquad n\ge1 .
          \qquad}                                                   \tag{2}
$$
当 $h\ge3$ 可取 $\alpha>1$。还可直接取 $\alpha=\min(h/2,3\vartheta/p)$，任意 $0<\vartheta<1/2$。同一结论允许每个点的荷表在有限表族内选择，要求各分量绝对值有固定上界，总绝对值至少 $h$。不同样本可以有不同的自由铁磁边，只需 (1) 对它们均适用。

## 只抽取小行和的标签

先取一份样本，给定位置表 $x_1,\ldots,x_n$，位置允许重复。各槽荷为 $a_i$，$|a_i|\le M$。令
$$
             R_i=\sum_{j\ne i}(1+|x_i-x_j|_\infty)^{-p}.
$$
有
$$
       0\le\mathbb E\prod_i z_{x_i}^{a_i}
              \le\prod_i\min(1,C M R_i)^{|a_i|/2}.                   \tag{3}
$$
总荷非零时左端为零。否则对每个正荷且 $CMR_i<1$ 的槽，按[带标签复 Wick 的首腿分解](../../loop/overlap.md#极点以内)依次抽出它的每一条正腿。每步向仍在的负腿求和，费用至多 $CMR_i$，因为负腿总在别的槽上，每槽至多 $M$ 条。所有这些腿抽完以后，余下的完整关联只用模至多一。交换正负重复证明，再取两界的几何平均即得 (3)。若两个不同槽同址，相应的 $R_i$ 已至少为一。

取偶数 $n$，展开 $|F|^n$ 并对每份样本用 (3)。把各位置独立均匀放在含 $B$ 的整个盒，所需上界除去 $(C l^3)^n$ 至多是
$$
               \mathbb E_{\rm pos}
                 \prod_{i=1}^n\min(1,C' R_i)^{h/2}.                  \tag{4}
$$
把盒取成整边长 $l$ 的格点立方体。只须考虑 $2\le n\le l^p$。

## 早邻居的数目

对每个槽任意指定半径 $1\le r_i\le C l$ 和整数 $1\le k_i\le n$。记 $E$ 为每个槽的半径 $r_i$ 内至少还有 $k_i$ 个其它槽的事件。则
$$
 \boxed{\qquad
  \Pr_{\rm pos}(E)
     \le C_\vartheta 2^n
       \prod_i \min\left(1,\frac{C n r_i^3}{k_i l^3}\right)^\vartheta ,
       \qquad 0<\vartheta<1/2 .\qquad}                               \tag{5}
$$

给定满足 $E$ 的位置表，再给所有槽取均匀随机全序。对每个 $i$ 预选其中 $k_i$ 个邻居。$i$ 在它和这些邻居之间的相对次序均匀，故至少以概率 $1/2$ 有不少于 $k_i/2$ 个邻居在前。称此时 $i$ 成功。令
$$
       w_i=\left[\log\left(\frac{k_i l^3}{C n r_i^3}\right)\right]_+ .
$$
成功槽权重的期望至少是总权重的一半，又至多总权重。故以仅依赖 $\vartheta$ 的正概率有成功槽权重至少为总权重的 $\vartheta$ 倍。

现在固定全序及任一满足该权重要求的候选成功集合。按序逐个投放位置。给定过去，当前槽的早邻居数的条件期望至多 $C_0 n r_i^3/l^3$。所以达到 $k_i/2$ 个的条件概率至多 $e^{-w_i}$，取 $C\ge2C_0$。相乘、对候选集合求和再平均全序，即得 (5)。各槽的球可任意嵌套，未假设邻居事件独立。

## 行和的取值

令 $N_i(r)$ 为 $i$ 的半径 $r$ 内其它槽数。每个 $R_i$ 都至多为 $C\log(2l)$ 乘 $r^{-p}N_i(r)$ 在二进半径 $1\le r\le C l$ 上的最大值。对每个槽选达到最大值的档，把 $N_i(r)$ 向下取到二次幂 $k$。每槽的选择数至多 $C\log^2(2l)$。由 (4)、(5)，取 $n$ 次根后，除常数和对数幂外只须控制

$$
       \sup_{r,k} \min(1,k r^{-p})^{h/2}
                \min\left(1,\frac{n r^3}{k l^3}\right)^\vartheta .
$$

记 $x=\min(1,k r^{-p})$，$y=\min(1,n r^3/(k l^3))$。因 $k\le n$ 且 $p<3$，有
$$
        x\,y^{p/3}
           \le k^{1-p/3}n^{p/3} l^{-p}\le n l^{-p}.
$$
故上式至多 $(n/l^p)^{\min(h/2,3\vartheta/p)}$。这证明 (2)。其余 $n$ 向上取偶数或直接用模上界。

## 向较高阶接力

现在取三维自由 XY 在 $\beta_\chi$ 的全格距前提，$l\asymp L$，$c_a=L^3 b(a)^2=L^{3-2\Delta+o(1)}$。对固定 $h\ge3$ 及上述 $F$，存在 $\epsilon>0$ 使
$$
       \boxed{\qquad
           \|F/c_a\|_n\le C n L^{-\epsilon}\qquad(n\ge1).
             \qquad}                                                \tag{6}
$$
即 $L^\epsilon F/c_a$ 在一个固定邻域有绝对指数矩。

这里需要一项很弱的全对齐一臂界 $W_s\le C s^{-b_0}$，某个 $b_0>0$ 即可。它由[软场一臂 (1)](../charge/soft.md)、端角曲率 $\mathcal T_s=O(s)$ 和 $2\Delta>1$ 得到。因[全对齐高谐波比较](harmonic.md#偶点的真角密度)，给定所有样本半径 $s$ 盒外后，每点被加项的条件均值模至多 $C s^{-h b_0}$。取 $s=\lfloor L^{1/4}\rfloor$，按边长 $s$ 小格着色，在各色内给定扩张小格的共同外部，如[局部和 (1)](harmonic.md#一个局部和的引理)。每格原始和减去该条件均值后，条件独立、有界，故
$$
              \|F/L^3\|_n
                \le C L^{-h b_0/4}+C\sqrt n\,L^{-9/8}.              \tag{7}
$$

写 $p_0=2\Delta$。取充分小的 $\delta>0$，在 $L^{p_0-\delta}\le n\le L^{p_0+\delta}$ 时 (7) 的右侧至多 $C L^{-2\delta}$，因 $p_0<3/2$。除以 $n c_a/L^3$ 后节省严格正幂。更高阶仅用 $|F|\le C L^3$。对 $n\le L^{p_0-\delta}$，取 $1<\alpha<\min(h/2,3/(2p_0))$，再取 $p<p_0$ 充分近，使 $\alpha(p_0-p)<\delta(\alpha-1)/2$。代入 (2)，
$$
             \frac{\|F\|_n}{n c_a}
              \le C L^{\alpha(p_0-p)-\delta(\alpha-1)+o(1)} .
$$
这补足低阶，得 (6)。这里较小 $n$ 的节省来自随机排序，只有中间区间才使用弱一臂。
