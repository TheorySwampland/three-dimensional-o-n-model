# 用游程的总位移估计初始角核的交换子

**研究推导，待复核。** 这里只需[另一条桥上的游程](../returnpath/initial.md#在另一条桥上选一条游程)中的逐图比较。给定初始平面振幅，固定一条实际路径，在它的去重迹上读磁核。下述算子不等式不要求另一个样本有近跨度的大跳。

## 总位移

在有限零场铁磁圆周图上，边耦合有上界。记初始平方半径为 $a\in[0,1]^\Lambda$，$G_a(i,j)$ 是含实际半径的复一荷二点。在点集 $V\subset\Lambda$ 给定扣量后的表 $0\le b\le a$，只要求 $b=a$ 于 $V^c$。典型选择是无根圈 $P$ 的真迹和 $b=a-T(P)$。在 $V$ 上取矩阵
$$
    \mathcal A_{ij}=G_a(i,j),\qquad
    \mathcal M_{ij}=\mathbf1_{\{i\sim j\}}+
                   \sum_{u\sim i,\ v\sim j} G_b(u,v).
$$
$d$ 为 $V$ 上任意非负伪距离，$\odot$ 表逐项乘积。逐个矩阵元有
$$
    \boxed{\quad d\odot\mathcal A
            \le C\,\mathcal A(d\odot\mathcal M)\mathcal A .\quad}    \tag{1}
$$
特别地对实函数 $\psi$，取 $d(i,j)=|\psi_i-\psi_j|$，初图交换子满足
$$
    \|[\operatorname{diag}\psi,\mathcal A]\|_{\rm op}
      \le C\|\mathcal A\|_{\rm op}^2
                        \|d\odot\mathcal M\|_{\rm op}.
$$

固定 $i,j\in V$，在 $a$ 表的 $i\to j$ 角桥上列出全部接触 $V$ 的步位置，含起终点和重复访问。同一次停留仅列一次。相邻两次接触的位置记为 $k,l$。三角不等式给 $d(i,j)\le\sum d(k,l)$。相邻接触只隔一步时将该步删掉，保留两边的全部停留。放开两边后按余弦 Ginibre 及显式半径，积分至多为 $C\mathcal A_{ik}\mathcal A_{lj}$。若相隔至少两步，删掉该段首末步，先读中间一段，其两端为 $u\sim k,v\sim l$，允许 $u=v$ 且此段为零步。所有中段停留均在 $V^c$。给定中段后，前后两臂的积分仍以上式控制。按[互离的配分比](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)，中段在 $a$ 上的密度逐项不超过它在 $b$ 上的密度，放开限制即得 $G_b(u,v)$。无论哪一种，给出有序分段就能接回原步列及标记的那次游程，故对所有相邻接触求和并不另付步数。这证明 (1)。交换子结论直接对左右测试向量取逐项绝对值。

## 两处初图磁响应

给定非负窗 $w$，在 $V$ 上写
$$
    L_i=G_a(i,w),\qquad
    B_k=w_k+\sum_{u\sim k}G_b(u,w),\qquad U=\sum_{k\in V}B_k^2,
        \qquad \ell=\|\mathcal A\|_{\rm op}.
$$
由[首次接触 (6)](../duplicate/root.md#从整圈的首次接触到旋转流)有 $L\le C\mathcal A B$。若非负表 $K$ 只在 $d(i,j)\ge1$ 的点对上有值，则
$$
 \boxed{
 \begin{aligned}
  \sum_{i,j\in V} K_{ij}L_i L_j
       \le C\ell^2\|K\|_{\rm HS}
          \left[
           \left(\sum_{d(k,l)\ge1/3}B_k^2 B_l^2\right)^{1/2}
              +\ell U\|d\odot\mathcal M\|_{\rm op}\right].
 \end{aligned}}                                                       \tag{2}
$$
确实把 $\mathcal A_{ik}B_k\mathcal A_{jl}B_l$ 按是否有 $d(i,k)\ge1/3$ 或 $d(j,l)\ge1/3$ 分开。有任一条件成立时，相应的 $\mathcal A$ 因子可换成 $3(d\odot\mathcal A)$，用 (1)，其余按算子范数即可。若两个距离都小于 $1/3$，则 $d(k,l)\ge1/3$。以 $C$ 表仅在这些允许的 $k,l$ 上保留的 $B_kB_l$ 表，此项至多为常数倍的
$$
          \|K\|_{\rm HS}\|\mathcal A C\mathcal A\|_{\rm HS}
                      \le \ell^2\|K\|_{\rm HS}\|C\|_{\rm HS}.
$$
在 (2) 的首项可只取那些存在 $K_{ij}>0$ 且 $d(i,k),d(j,l)<1/3$ 的 $k,l$。第二项也可分别保留被分档的两根 $B$ 的二范数的乘积。

例如在最大模距离 $r\le|i-j|<2r$、$i\in F$ 的一档，取 $d(x,y)=\min(1,|x-y|/r)$。首项只需 $k\in F+Q_r$，$r/3\le |k-l|<3r$。估计 $d\odot\mathcal M$ 时还能只计有一端在 $F+Q_{4r}$ 的点对。具体地，在 $i$ 向 $k$ 的接触列上若有 $|i-k|\ge r/3$，只累计从 $i$ 到初次距 $i$ 至少 $r/3$ 的游程位移，总和仍至少 $1/3$，且每条计入的游程起点距 $i$ 小于 $r/3$。从 $j$ 开始同理。若远臂的长度下界实际是 $s\ge r$，还可只对该臂把上面的位移费用换成 $\min(1,|x-y|/s)$，此时只需一端在 $F+Q_{4s}$。所有截取均发生在放开中段限制以前。
