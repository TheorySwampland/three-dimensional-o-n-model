# 固定物理间隔的单极归一化下界

**研究推导，待复核。** 采用原 GG 的一份复标量、原 Maxwell 权重、共同配平中心和全部整数面绕数。令 $\epsilon=d5^{-N}$，$g_N=e\sqrt\epsilon$，$c=g_N^2/(4\pi^2)$，$\kappa,d,e$ 按[共同处方](../gauge/unique.md#结论)取定。质量平方平移 $t$ 在任一固定有界非负区间内，可以随 $N$ 改变。各细层先沿充分大的共同容许偶环面取热力学聚点。允许每层冻结的中心和趋零的物理质量误差。以下仅需真空在固定物理盒内的正活动积分，不需要带荷模型的小场假设。

## 结论

令 $q=\sum_i d_i\delta_{x_i}$ 是固定有限整数荷列表，和为零。允许所有 $x_i$ 随格距改变，只要求平移后 $\epsilon x_i$ 在一个给定紧集内。取 $z_q$ 为[原带荷配分比](../lattice/maxwell.md)，$E_q=\|D G_{\mathbb Z^3}q\|^2$ 为无限格完整 Coulomb 能，$\mathcal D(q)$ 为[无质量复标量行列式 (1)](../lattice/determinant.md#结论)。有常数 $C<\infty$ 与 $N$ 及这些位置无关，使
$$
   \boxed{\qquad
       H_q=e^{E_q/(2c)}z_q\ \ge\ e^{-C-\mathcal D(q)}
                          \qquad(N\text{ 充分大}).
   \qquad}                                                         \tag{1}
$$
特别当 $\epsilon x_i\to y_i$ 两两互异，$\Delta_d$ 为[高斯标量指数](../lattice/index.md#级数)，
$$
   \boxed{\qquad
      \liminf_{N\to\infty}
          \epsilon^{-\sum_i\Delta_{d_i}}\,
                    e^{E_q/(2c)} z_q>0 .
   \qquad}                                                         \tag{2}
$$
下界对互异点表的紧集一致。等价地，可只扣除各点自能，再把有限的交叉项留在结果中。确实在此范围内 $G_{\mathbb Z^3}(x_i-x_j)/c$ 一致有界。若只要求 (1)，不必把重合点或合并中的荷分开。

## 证明

选取[紧支确定场](pole.md#紧支的确定场)，在最细环面上做加整数面和键的变换。用 $n$ 表最细边长，保持真空 $Z_N$、圆周键及真面作为期望中的变量。按该处 (2)，
$$
        H_{q,n}=e^{-\|F-U_n\|^2/(2g_N^2)}\mathbb E_0 e^{-D^{\rm true}_N}.
$$
这里 $D^{\rm true}_N$ 只含 Maxwell 交叉及标量磁动能的改动。最细指数读数在真空规范变换下不变，尤其可以在[正增广律](edge.md#正真空的内区)及其实际树规范上求值。

取一次充分大的停止高度 $h$，固定所有物理盒及余量。只保留[好终点和正活动积分](edge.md#正真空的内区)，其相对真空质量至少为 $1/2$。条件于终点和保留数据后，沿各层再保留该页的 $\mathcal E_j$。在所保留的历史上，$D^{\rm true}_N$ 与[接合读数 (2)](attach.md#密度与两种读法) $D_N^A$ 的差至多 $C\ell_N^C g_N^{5/8}$，因最细所读区域的面角已用真实提升，所有确定联络的变动都在这一区域。每个中间层都使用[逐层实规范 (3)](edge.md#所保留历史的逐层规范)。

对上述每份终点和保留数据，由[一步保留式 (2)](edge.md#一步保留式)从最细向后逐次取条件期望，得到
$$
 \begin{aligned}
  &\mathbb E_0\left[
          \left(\prod_{j=h+1}^N\mathbf1_{\mathcal E_j}\right)
                   e^{-D_N^A}\ \middle|\ \mathscr P_h\right]\\
  &\qquad\ge
       \exp\left[-D_h^A-\sum_{j=h+1}^N d_{j,n}
                     -C\sum_{j=h+1}^N\ell_j^C g_j^{1/8}\right].
 \end{aligned}                                                       \tag{3}
$$
确实在此前各事件成立处，父表满足该步所需的 $\ell_{j-1}^4$ 界，故无需估计在更早的失败历史上条件积分的大小。每步不等式中的误差在对数中，$\sum_{j>h}\ell_j^C g_j^{1/8}$ 一致有限。$|D_h^A|\le C_h$，因为只在给定物理盒内读终点数据，且磁核的界对更细层数一致。积分 (3)，恢复真空归一并使用非负性，得
$$
       H_{q,n}\ge
               \tfrac12\exp\left[-\frac{\|F-U_n\|^2}{2g_N^2}
                                   -C_h-\sum_{j=h+1}^N d_{j,n}\right].
$$
先在固定层取热力学极限，第一项由[紧支截断代价 (1)](pole.md#紧支的确定场)有界，行列式和由[软钉停层 (1)](pinned.md#结论)与 $\mathcal D(q)$ 的差有界，得到 (1)。按[多点有限部分](../lattice/fusion.md#逐点常数和全表公式)，互异点的紧集上
$$
          \mathcal D(q)=\sum_i\Delta_{d_i}\log(1/\epsilon)+O(1),
                          \qquad \Delta_d=2C_d .
$$
代入即得 (2)。

此下界保留的历史在每个高度都有明确的一步代价。行列式项以外，外区用[小表一步平移](join.md#在外区作局部平移)控制父数据导数，核心只覆盖 $O(g_j^{-3/8})$ 个站，真空角为零的常数项则用[局部共轭消去一次项](ratio.md#取共轭后的一次项)。证明本身没有给出未保留历史的上界，也不从此下界推出归一化读数的唯一极限。
