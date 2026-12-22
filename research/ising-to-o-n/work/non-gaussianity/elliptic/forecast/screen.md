# 用条件 Ising 二点决定电网的积分时长

**研究推导，待复核。** 用[逐批对偶](clock.md#先给出振幅以后的矩阵估计)的固定有限图，取 $w_i\ge0$。$D$ 是报告盒，$a$ 是全图一根横轴的绝对值，$S$ 为相应的条件零场 Ising 二点限制到 $D$，含真实振幅。矩阵 $L$ 为全图上的条件电网。记 $B_D$ 为 $I_i=Q_{ii}$ 在 $D$ 的对角阵，按零扩至全图。只使用**零场静态**条件矩。

## 一项同时保留空间和报告的检验

定义
$$
          T_{ij}=\frac{S_{ij}}{(S^2)_{ij}},\qquad
      K_{ij}(t)=w_i r_i [(L+tB_D)^{-1}]_{ij} r_j w_j,\qquad i,j\in D .
$$
有
$$
  \boxed{\quad
      \frac{(\sum_D w_i\,\mathbb E I_i)^2}{N^2}
        \le\delta\,\mathbb E\sum_{i,j\in D}
                   (S^2)_{ij}\int_0^{T_{ij}} K_{ij}(t)\,dt .
                \quad}                                             \tag{1}
$$
这里 $S^2$ 是矩阵平方。全图连通时 $S_{ij}>0$ 几乎处处，退化项也可取零。右端逐项至多为 $K_{ij}(0) S_{ij}$ 再乘 $\delta$ 后取均值，这是[只用空间电网](../edge.md#只检验振幅和一张有限电网)的费用。若保留 $f$ 在盒内的固定底和 $w$ 的确定归一化，(1) 没有未读磁腿的额外正则项。

确实，在给定 $a$ 的符号图上，任意报告数值只增加实场。因此[零场 Ising 截断比较](../../saturation/newton/sign.md#由零场二点比较全部残留剂量)给 $0\le C_{ij}(t)\le S_{ij}$。令 $F(t)=\mathbb E[m(t)m(t)^\top\mid a]$，其中 $m(t)$ 是报告均值。由[矩阵估计 (2)](clock.md#先给出振幅以后的矩阵估计)的证明
$$
        F'(t)=Z(t)=\mathbb E[C(t)^2\mid a],\qquad
        0\le F_{ij}(t)\le\min\{t(S^2)_{ij}, S_{ij}\}.
$$
第二个上界由 $F(t)=S-\mathbb E[C(t)\mid a]$。每个 $K_{ij}$ 非负不增，因为 $L+t B_D$ 是接地网络矩阵，逆阵逐项非负，微分一次插入 $-B_D$。对每个位置对将 $K_{ij}$ 与 $dF_{ij}$ 的积分分部，等价于将总质量 $S_{ij}$ 按最大密度 $(S^2)_{ij}$ 尽可能向前放。代回该页 (2) 即得 (1)。

## 时间的物理单位

在给定振幅的电网上取连续时间链，跳率为 $K^{\rm edge}_{ij}Q_{ij}$，死亡率为 $f_i r_i$，其中 $K^{\rm edge}_{ij}=J_{ij}/2$。在这条电网链上令
$$
        \Theta(s)=\int_0^s\mathbf1_{\{x(v)\in D\}}I_{x(v)}\,dv .
$$
按从 $i$ 出发、终点在 $j$ 且仍生存的路径，以 $ds$ 积分，得到质量 $(L^{-1})_{ij}$。记归一后的概率为 $\nu_{ij}$。有限图的 Feynman–Kac 公式给
$$
          \frac{(S^2)_{ij}\int_0^{T_{ij}}K_{ij}(t)\,dt}
                    {S_{ij}K_{ij}(0)}
               =\mathbb E_{\nu_{ij}}
                    \frac{1-e^{-T_{ij}\Theta}}{T_{ij}\Theta}
               \asymp\mathbb E_{\nu_{ij}}
                          \min\{1,(T_{ij}\Theta)^{-1}\}.
$$
只对分母正的项作此表示。原点连续取一。因而条件二点传得远但电网本身也走得久时可以得到更小的费用。这里的电网链由真实普通桥的平均边次数给出，不能直接用普通桥自身的布朗极限代替。

## 对角放大和位置平均

放弃边导纳，直接从[矩阵估计 (2)](clock.md#先给出振幅以后的矩阵估计)的半正定迹上界将 $L$ 换为 $\operatorname{diag}(f_i r_i)$。同一分部积分给
$$
  \frac{(\sum_D w_i\,\mathbb E I_i)^2}{N^2}
       \le \delta\sum_{i\in D} w_i^2 D_i,\qquad
   D_i=\mathbb E\left[
        \frac{r_i^2}{I_i}(S^2)_{ii}
          \log\!\left(1+\frac{I_i S_{ii}}
                                {f_i r_i(S^2)_{ii}}\right)\right].
                                                                    \tag{2}
$$
这一式允许 $w_i$ 带号。$D_i$ 至多 $2\,\mathbb E r_i/f_i$，每个 $f_i>0$。将 $w_i$ 取成 $\mathbb E I_i/D_i$ 即得
$$
                    \sum_{i\in D}\frac{(\mathbb E I_i)^2}{D_i}
                                   \le N^2\delta .
$$
在[可积纪录](../../saturation/newton/moment.md#一只盒上的范数)上，取覆盖 $D$ 和远处分离壳的光滑大窗，使 $f_i\asymp1/(n\sqrt{g_R})$ 于 $D$，$n=|D|\asymp R^3$。$\mathbb E I_i\gtrsim b_R$ 由远壳贡献。若 W，则 $D_i\le A n b_R^2$ 的点的比例至多 $C A\delta$。该式只取一个对数，且当 $r_i/I_i$ 很大时对数会自行变小。它和[先去低剂量再只用符号](../../saturation/newton/sign.md)控制的量不同，尚未排除两种量同时发散。
