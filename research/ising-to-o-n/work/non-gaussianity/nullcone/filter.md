# 允许按平面振幅删去少数边的二荷频带上界

**研究推导，待复核。** 采用[二荷频带](band.md)的三维最近邻模型和零场周期极限，固定有限 $N\ge3$。这里 $z=s^1+\mathrm i s^2$。在有限偶周期图上，给定该平面外的全部投影 $\mathcal R$，平面角为边强 $\beta |z_i||z_j|$ 的铁磁 XY。给每条正向边 $e$ 一列 $0\le u_e\le1$，允许读 $\mathcal R$ 和独立辅助随机数，要求联合取样平移不变。可随测试尺度和体积选取。记
$$
 \begin{aligned}
        P&=\max_i\mathbb E(1-u_{(0,e_i)})^2,\\
        T_u(x)&=\max_{i,j}
           \mathbb E\!\left[
               u_{(0,e_i)}u_{(x,x+e_j)}
                          z_0 z_{e_i}\bar z_x\bar z_{x+e_j}\right] .
 \end{aligned}
$$
期望包括自旋与辅助随机数。$T_u(x)\ge0$，可在角积分后再取外层期望。$F(t)=\widehat K_{11}(0,t,t)$ 仍用无限体积无筛选的整数流谱。

## 结论

对任意固定 $D>3$ 和整数 $R\ge2$，
$$
 \boxed{\qquad
      F(1/R)\lesssim_D R^{-2}+
          \liminf_{L\to\infty}\left[
             P+\sum_{x\ne0}
               \min\{ |x|^2/R^2,(1+|x|/R)^{-D}\}\,T_u(x)
                           \right].
 \qquad}                                                            \tag{1}
$$
$L$ 是周期边长，取指定的热力学子列，$x$ 用最短代表。取 $u=1$ 时由[邻边移荷](band.md#四腿移到两个点)恢复先前的上界。这里可用普通磁场在该平面内的**平方半径**，亦可用正交补上任意多点的读数。不给出平面内的方位角。

## 先截取二次型再消去纵向

用边中点记号。给定 $\mathcal R$ 后整数流协方差记为 $K_{\mathcal R}$。在有限图上它满足
$$
      0\preceq K_{\mathcal R}\preceq \beta I,\qquad
       K_{\mathcal R}\nabla=0,\qquad
       K^{[L]}=\mathbb E K_{\mathcal R}.
$$
这些式子由条件净流展开、对任意边相位取二阶导数及条件流均值为零直接得到。把 $u$ 视为边对角阵，令
$$
       K'=\mathbb E\,u K_{\mathcal R}u,\qquad
       K''=\mathbb E\,(I-u) K_{\mathcal R}(I-u).
$$
于是 $K^{[L]}\preceq2K'+2 K''$，$K''\preceq\beta P I$，且两种新核平移不变。在每个非零格频率 $k$，记 $v_i=2\sin(k_i/2)$，$\Pi=v v^\mathsf T/|v|^2$。把梯度表代入二次型，$u\nabla=\nabla-(I-u)\nabla$，两次使用无散度得
$$
      \operatorname{Tr}\Pi\widehat K'
          =\operatorname{Tr}\Pi\widehat K''\le\beta P .
$$
因而
$$
      \operatorname{Tr}\widehat K^{[L]}
          \le 2\operatorname{Tr}[(I-3\Pi)\widehat K']+12\beta P .    \tag{2}
$$
这样付的是删边密度本身。若先逐项扣除完整核的行列，容易产生交叉项。这里未要求 $K'$ 自己守恒。

在 (2) 乘上[频率片 (4)](band.md#把一处频率放大成一片)所用的 $R^3\psi(Rk)$，按格频率取平均。固定 $R$，左侧在 $L\to\infty$ 后给频带积分，由局部收敛及统一算子界即可，故控制 $F(1/R)$。右侧乘子的格点 Fourier 系数是该文最后一节的 $L_{ij}(y)$ 按周期平移相加，$y$ 为边中点差。非主周期项对所有 $x$ 的绝对和为 $o_L(1)$，因 $R$ 固定且核迅速衰减。起点重合时上界 $C R^{-2}$。起点不同时有
$$
                |K'_{ij}(x)|\le C T_u(x).
$$
确实给定平面外投影后，实角流二点仍是条件 XY 两份交叉配对的差乘 $2\beta^2$，而所列四枚荷给两项之和乘四，各点的半径在两式中相同。故不必在给定振幅后把相邻点的荷移到同一点。这就证明 (1)。

## 一个只读条件二荷行和的版本

令 $M_R(x)$ 是 (1) 中距离乘子，$M_R(0)=0$。对于边 $e=ab$ 记 $o(e)=a$。在同一份给定资料上定义
$$
      H_R(e)=\sum_{e'=cd} M_R(o(e')-o(e))\,
                \mathbb E[z_a z_b\bar z_c\bar z_d\mid\mathcal R].
$$
令 $u_e=(1+H_R(e))^{-1}$，则
$$
      F(1/R)\lesssim_D R^{-2}
            +\liminf_L\sum_i \mathbb E\frac{H_R((0,e_i))}{1+H_R((0,e_i))}.
                                                                    \tag{3}
$$
因为每个二荷行只保留自己端点的 $u_e$，就给出了右侧。删边误差也不超过同一个量。若对任意一个固定 $q\in(0,1)$ 有 $\liminf_L\sum_i\mathbb E H_R((0,e_i))^q\lesssim R^{-\delta}$，则其中的贡献同样有幂次下降，从而由[化学势的有限频率上界](../../uniform-phase-diagram/center/frequency.md#结论)得 $g(t)\lesssim t^{2+\eta}$。这里的行和使用**真实条件角图**，先取幂再对振幅平均。未得到这个分数矩的幂界。

另可对每条边预定直径 $O(R)$ 的振幅检验，保留通过的边。若失败概率是 $O(R^{-\delta})$，则只须在 (1) 的无筛选二荷权下估两端**同时通过**的总质量。举例说，在 $|x|\asymp R$ 且 $b_{cR}\le C R^{p-3}$ 的壳上，若在四荷权下两端通过的概率为 $O(R^{-\sigma})$，该壳费用至多 $C R^{2p-3-\sigma}$，因而 $\sigma>2p-3$ 足够。这条计数仅处理所给壳，(1) 的其余距离仍要合并。
