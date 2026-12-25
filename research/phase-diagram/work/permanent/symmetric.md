# 对称逆 $M$ 矩阵的标记数可为参数的任意固定倍

研究推导，待复核。[一般逆矩阵的临界阶](excess.md)由有向反例卡在 $\alpha+O(1)$。在对称情形，这里把临界阶的下界推过所有线性函数。还给出两个任意对称方向的相对估计。

## 结论

设 $D$ 为实对称正定 $M$ 矩阵，$A=D^{-1}$，$S$ 为 $s$ 个标记，取实 $\alpha\ge2$。用[标记配分](bridge.md#陈述)
$$
     Z_S=(\det D)^{-\alpha}\operatorname{per}_\alpha(A_{S,S}).
$$
写 $\nabla_{ij}$ 为从 $D$ 中减去 $t E^{ij}$ 的导数，其中 $E^{ij}=(e_i e_j^{\mathsf T}+e_j e_i^{\mathsf T})/2$，即对称化的方向。所有端点允许重合或位于标记中。定义正定鞍点 $G$ 为
$$
           G^{-1}=D-\operatorname{diag}
                      \left(\frac{\mathbf1_{x\in S}}{\alpha G_{xx}}\right).
                                                                        \tag{1}
$$

**定理。** 对任意固定 $K\ge1$，若 $s\le K\alpha$，则一致有
$$
 \boxed{\begin{aligned}
   \alpha^{-1}\nabla_{ij}\log Z_S
     &=G_{ij}\big(1+O_K(1/\alpha)\big),\\
   \alpha^{-1}\nabla_{ij}\nabla_{kl}\log Z_S
     &=(\nabla_{kl}G_{ij})\big(1+O_K(1/\alpha)\big),\\
   c_K (G_{ik}G_{jl}+G_{il}G_{jk})
     &\le \nabla_{kl}G_{ij}
             \le (G_{ik}G_{jl}+G_{il}G_{jk})/2 .
 \end{aligned}}                                                       \tag{2}
$$
常数只依赖 $K$，$c_K>0$。特别地，$\alpha\ge\alpha_0(K)$ 时任意两对称方向有正关联。全矩阵大小不限。对 $i,j\notin S$ 且 $i\ne j$ 有
$$
    \boxed{\qquad
        p_{S+i+j}p_S-p_{S+i}p_{S+j}
               \ge c'_K\alpha\,G_{ij}^2 p_S^2 ,
           \qquad p_T=\operatorname{per}_\alpha(A_{T,T}).
           \qquad}                                                   \tag{3}
$$
这用[两条边的导数](bridge.md#两条有向边)即可。因而对称逆 $M$ 矩阵的全体主 $\alpha$ 积和式对数超模所需的统一阈值至多为 $o(n)$，其中 $n$ 为阶数。允许任意重复标记，按总次数计入 $s$。重复时可用同一点的不同高斯副本标签并加独立微小方差，再取极限。具体地，复制的矩阵 $A$ 为 $P A P^{\mathsf T}$，$P$ 每行只有一个一，其余为零。加 $\epsilon I$ 后的逆由 Woodbury 公式非对角非正。原矩阵 $G$ 的对应鞍点可直接在 (1) 右端放入重数，或用下文的变分解在复制极限辨认。

若 $N=2\alpha$ 为整数，(2) 第二式是把 $N$ 份协方差为 $A$ 的独立高斯向量按标记处的行平方长度加权后，任意两行内积与另两行内积的协方差估计。按[球面与积和式的等价](../../../ising-to-o-n/work/continuity/permanent.md#等价定理)，要达到固定 $N$、任意图的球面两键比较，还需要允许 $s/\alpha$ 无界。此处未得该极限。

## 鞍点与中心化

在正定锥上最大化
$$
       \log\det G-\operatorname{tr}(DG)
                      +\alpha^{-1}\sum_{x\in S}\log G_{xx}.
$$
严格凹，靠近奇异边界或无穷远趋于负无穷，驻点即 (1)，因而 $G$ 本身仍是对称逆 $M$ 矩阵。由负定二次微分，解在 $D$ 附近解析。对 $G$ 的行列作正对角合同、对 $D$ 作反向合同，(2) 中每个端点的尺度因子在两侧相同。以下在基点令 $G_{xx}=1$，微分时不保持这个条件。

记 $\widehat G_{ij}=G_{ij}/\sqrt{G_{ii}G_{jj}}$。有恒等式
$$
       Z_S=(\det G)^\alpha (\alpha/e)^s
                        \left(\prod_{x\in S}G_{xx}\right)
                                  \mathcal W(\widehat G_{S,S}),       \tag{4}
$$
其中 $\mathcal W$ 见[中心化的因子](tilt.md#中心化的因子)。事实上在 $\det(G^{-1}-\operatorname{diag}(t_x/(\alpha G_{xx})))^{-\alpha}$ 中每个标记求一次 $t_x$ 导数再放 $t_x=-1$，其余不放变量。由 (1) 及[带标记的迹展开 (5)](tilt.md#展开为链和圈)，所得正是 $Z_S/\prod_{x\in S}(\alpha G_{xx})$。提出 $\det G$ 即得 (4)。

对 (4) 取对数。前三个因子的对数和的一阶导数恰为 $\alpha G_{ij}$，这是因为微分 (1) 时对角修正与 $\sum_x\log G_{xx}$ 的导数相消。只保留 $S$ 及指定端点时，(1) 对原方程的变化恰为[参数核 (1)](distance.md#待估计的导数)，用两次求逆之差可知。故由[远距离误差 (2)](distance.md#待估计的导数)，末因子的对数在一、二阶分别只贡献
$$
          O_K(G_{ij}),\qquad O_K(G_{ik}G_{jl}+G_{il}G_{jk}).
$$
只需给鞍点本身一个下界。

## 逐步加入对角约束

写 $V=G^{\circ2}$，$x_{ab}(r)=G_{ra}G_{rb}$，$P$ 为到标记集的对角投影。$V$ 是对称逆 $M$ 矩阵，各 $m_{ab}=V^{-1}x_{ab}$ 逐项非负。可用[逐项平方的证明](../../../ising-to-o-n/work/dimer-hit/cubic/saddle.md#逐项平方保逆-m-矩阵)，后一点直接由两列势的几何平均仍为势。置
$$
  V_u=(V^{-1}+u P)^{-1},\quad x_{ab}^u=V_u m_{ab},\qquad
  F(u)=F(0)-m_{ij}^{\mathsf T}(V-V_u)m_{kl},\quad
  F(0)=(G_{ik}G_{jl}+G_{il}G_{jk})/2.
$$
由 (1) 的对角微分，$\nabla_{kl}G_{rr}$ 的向量为 $(I+VP/\alpha)^{-1}x_{kl}$，所以
$$
         \nabla_{kl}G_{ij}=F(1/\alpha),\qquad
              -F'(u)=\sum_{r\in S} x_{ij}^u(r)x_{kl}^u(r)\ge0.       \tag{5}
$$
对 $u\ge0$ 总有 $F(u)\ge0$。确实可丢弃 $m_{ij}^{\mathsf T} V_u m_{kl}$，余项用 Cauchy 不等式
$$
     \sum_r m_{kl}(r)G_{ir}G_{jr}
        \le\sqrt{G_{ik}G_{il}G_{jk}G_{jl}}\le F(0)
$$
控制，因为 $V m_{kl}=x_{kl}$。

各 $x_{ab}^u$ 逐项递减，且至少为 $e^{-su}x_{ab}$。对后一界用
$$
     -\frac{d}{du}x_{ab}^u(i)=\sum_{r\in S}(V_u)_{ir}x_{ab}^u(r)
                          \le s x_{ab}^u(i).
$$
确实 $V_u$ 仍为逆 $M$ 矩阵，$(V_u)_{ir}(V_u)_{rj}\le(V_u)_{rr}(V_u)_{ij}$，$(V_u)_{rr}\le1$，再对 $m_{ab}$ 加权即可。

若 $-F'(0)\le\alpha F(0)/2$，则 $F(1/\alpha)\ge F(0)/2$。否则由 (5)，
$$
    F(1/\alpha)\ge F(1/\alpha)-F(2/\alpha)
               \ge e^{-4K}(-F'(0))/\alpha
               \ge e^{-4K}F(0)/2 .
$$
这给 (2) 末行和第二行的相对误差。即便两种交叉乘积都很小，也不损失额外因子。

## 极限说明

$A$ 有零项时可先微减 $D$ 的非对角，再取连续极限。对重复标记的前述复制极限，可等价地把鞍点基准方程写为 $G=A+A\,\operatorname{diag}(\mathbf1_S/(\alpha G_{xx}))G$。复制同一点时，$\epsilon=0$ 的解取 $P G_* P^{\mathsf T}$，其中 $G_*$ 是在原图把 $\mathbf1_S$ 改为重数后的正定鞍点。该解附近对角未知量的隐式方程非退化，归一化后导数为 $I+V_{S,S}/\alpha$，见[小行和扰动](distance.md#小行和扰动下的解析性)。求逆所用的 $I-A\,\operatorname{diag}(\mathbf1_S/(\alpha G_{xx}))$ 也可逆，非零谱部分由原图方程控制。故正 $\epsilon$ 的解及导数向此处收敛，(2)–(3) 同样有效。
