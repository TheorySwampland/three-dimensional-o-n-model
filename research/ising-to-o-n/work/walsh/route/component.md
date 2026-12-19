# 球面分量与 Ising 的短桥检验

[两层短桥证明](bridge.md)中消圈和局部插边部分对任意整数 $N\ge1$ 都成立。这里说明能从中推出何种自旋关联比较，以及 Ising 中的直接证明。仍取有限图、零外场、自由边界和四个不同外端。

## 球面的一层比较

设 $S_x\in S^{N-1}$，$X_x=\sqrt N S_x$，Gibbs 指数为 $\sum_e J_e S_u\cdot S_v$。当 $N\ge2$，配对 $i=ab|cd$ 的分量权为
$$
M_i=\langle X_a^1 X_b^1 X_c^2 X_d^2\rangle.
$$
另两种权按外端置换。若配对 $i$ 的两条简单路不可能顶点不交，则
$$
0\le M_i\le\min(M_j,M_k).                                       \tag{1}
$$
若改为任意两条这样的路距离都不超过 $r$，且最大度 $d$、$0<J_-\le J_e\le J_+$ 与 $r$ 固定，则
$$
M_i\le C(N,d,J_-,J_+,r)\min(M_j,M_k).                           \tag{2}
$$
例如，对固定厚度矩形薄层上交错的边界投影适用 (2)。$M_i$ 是异分量的实际四点矩，此处没有将它与两点乘积混同。

**证明。** 在标号多重图上按边展开，取边权 $(J_e/N)^{m_e}/m_e!$。顶点处 $2k$ 个分量的矩是所有满足同色相配的局部配对数除以
$$
D_N(k)=\prod_{h=0}^{k-1}(1+2h/N).
$$
这由标准 $N$ 维高斯的半径与方向独立、径向 $2k$ 阶矩和 Wick 公式得到。闭圈的颜色可任选，每圈权 $N$。异分量外腿强制连法 $i$，因此把该连法总权除以配分函数即 $M_i$。若四腿分量相同，三种连法均可，所得四点矩为 $M_1+M_2+M_3$。消圈换尾不改变闭圈及各点的度数，故[不交路缺失时的保权单射](erasure.md)给出 (1)。

固定两条消圈简路 $P,Q$。按[消圈后剩下的配对](bridge.md)中相同的形式幂级数，普通无向闭圈权 $N$ 对应 $\det(I-B)^{-N/2}$，两条有方向开迹仍各给一个行列式比值。余图每个无向圈的权因此为
$$
N+2\mathbf1_{L\cap P\ne\varnothing}+2\mathbf1_{L\cap Q\ne\varnothing}.
$$
在要求第一条消圈路避开第二条整迹时，只保留两条不交简路，每个余圈权改为 $N+2\mathbf1_{L\cap(P\cup Q)\ne\varnothing}$。

设 $A(M)$ 是固定这两条简路的配对权，含顶点分母，不含边权。$m_e\ge4$ 时，同样删去两条指定余边并修复局部配对，给出
$$
A(M)\le6N^2(N+4)^2 A(M-2e).
$$
确实下降阶乘比至多 $6$，每个端点的逆像数除以分母之比至多 $(2k-1)/(1+2(k-1)/N)\le N$，被改变的旧圈至多两个，任何新圈权至少为一。因此条件于这两路有
$$
\Pr(m_e\ge L)\le \frac{6N^2(N+4)^2(J_+/N)^2}{L(L-1)},\qquad L\ge4.
$$
选择固定的 $L$ 控制靠近短桥的 $d(r+1)$ 条邻边，仍至少保留一半质量。对这层开迹执行[短桥换尾](bridge.md)的第一层操作。每条新增双边的比值至少为 $(J_-/N)^2/((L+1)(L+2))$，每个增加的半度令顶点分母至多乘 $1+2(dL+6)/N$，总共增加不超过 $2r$ 个半度。逆像数仍至多 $r+1$。由两种第二迹方向分别得到两个比较，证明 (2)。

在 $N=1$ 时上述一层配对公式仍对带标签连法的权成立，但这时没有两个不同分量。对 $N>2$，这里未建立 [XY 两副本定向恒等式](../../switch/identity.md)中把四阶亏损写成两层配对分歧的方法，因而 (2) 不直接给出一般 $O(N)$ 的负累积量下界。

## Ising 的直接回验

记 $G_{uv}=\langle\sigma_u\sigma_v\rangle$，$P_i=G_{ab}G_{cd}$，$K=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)$。对上述距离条件，Ising 有更直接的结论，
$$
2(1-\operatorname{sech}^2 J_-)^r P_i\le K\le 2P_i.             \tag{3}
$$
这里只需耦合下界。若两路不能顶点不交，则 $K=2P_i$。

按 [Ising I 的 `deficit_eq`](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Pairing.lean#L53)，在两份独立、源分别为 $ab,cd$ 的随机流中，$K=2 P_i$ 乘以两对端点在并图中相连的概率。其[事件定义](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Trial.lean#L30)只检查 $c$ 是否在 $a$ 的并图分支。源扇区质量为零时，未归一化式直接给出 $K=0$。

若 $P_i>0$，固定两流各自所有边的奇偶性。奇边各自含所需的一条简单路，按固定规则选定。这两路若相交则已连通。否则由距离条件选一条不超过 $r$ 的桥，仅依赖奇偶性。条件于奇偶性后边重数独立，偶边在单流中空置的概率为 $1/\cosh J_e$，奇边必占据。这也直接见于[三态边权](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Basic.lean)。所以在并图中每条桥边有至少 $1-\operatorname{sech}^2 J_-$ 的条件占据概率，逐边相乘即得 (3)。XY 中固定两条简路不保留这种边独立性，条件重数尾界和短桥换尾承担了相应的工作。
