# 每处只读一个标量也能复原全部颜色的真面磁预测

**研究推导，待复核。** [逐步的转向损失](turn.md)允许报告在不同点使用不同实轴。三维格点上可以预定一个周期轴表，使得薄带每点只观测一个标量，且每点的剂量趋零，仍可复原全部 $N$ 色在真面上的磁预测。次序先热力学后格距，与全色薄带检验相同。

## 定向报告

先在任意有限铁磁单位球面图上工作。$\mathbf X_i=\sqrt2s_i$。给出相互独立噪声的报告
$$
             Y_i=L_i\mathbf X_i+Z_i,\qquad
             B_i=L_i^\top L_i\preceq I .
$$
$Z_i$ 为独立标准高斯，允许 $L_i$ 为只有一行的实矩阵，未观测时取零阵。将实轴窗 $f,g$ 作用于 $\mathbf X$，结果为 $N$ 维向量。给出报告后的协方差矩阵记作 $C_Y(f,g)$。用 $\mu=\mu_{|f|,|g|}$ 表原始零场普通桥，$T_i$ 为实际时间。则
$$
     \boxed{\qquad
         \mathbb E\|C_Y(f,g)\|_{\rm op}
                           \le\int\mathcal W_B(\gamma)\,d\mu(\gamma).
              \qquad}                                               \tag{1}
$$
$\mathcal W_B$ 为[轴表的最大权](turn.md#路上的轴)。事实上给定 $Y$ 的后验实场为 $L_i^\top Y_i$，二次惩罚正是 $B_i$。将 (2) 的路上界乘真实报告密度，再对标准噪声参考律积分。分母的配分消去，每条路的余图只需在半径 $\sqrt{1-T_i}$ 上用同一报告方案，似然的参考均值为一。预定的 $B$ 不受平均影响，故得 (1)。

## 一小组角度

对固定步列，取任意一族互不共点的集合 $D$，每组由实际走过的边连通，$|D|\le k$。以
$$
            a_D=\lambda_{\min}\left(\sum_{i\in D} B_i\right)
$$
记这一组最弱方向的总剂量。在图的入射边强和有界时，有
$$
     \boxed{\qquad
          \mathbb E_{\mu}\!\left[\mathcal W_B\mid\text{步列}\right]
                      \le\exp\left(-c_k\sum_D a_D\right).
            \qquad}                                                \tag{2}
$$
常数还可依赖 $N$ 和局部强度上界。集合族可按步列选。

确实令 $P_i=u_i u_i^\top$，则
$$
        -\log\left(\frac{1+(u_i\cdot u_j)^2}{2}\right)^{1/2}
                                      \ge \tfrac18\|P_i-P_j\|^2
$$
取 Frobenius 范数。沿每组的一棵实际边生成树，从根 $o$ 到各点比较投影，用 $B_i\preceq I$，
$$
    a_D\le\sum_{i\in D}\|B_i^{1/2}P_o\|^2
       \le 2\sum_{i\in D}u_i^\top B_i u_i+
                       C_k\sum_{ij\in\text{树}}\|P_i-P_j\|^2.
$$
故最优轴也要支付至少 $c_k\sum_D a_D\min_{i\in D}T_i$。给定步列，每个访问点有统一正的条件概率使 $T_i\ge1/2$，允许给出其它全部位置的时间。这可用[最后一次参数](../../continuity/noisy-path.md#每个走过的点)，也可由[实际时间密度 (1)](turn.md#路上的轴)直接积分。某点停留 $l_i\ge1$ 次时，其总时间的条件密度与 $T^{l_i-1}(1-T)^{N/2-1}$ 归一化后双边可比，因为只改一颗星的半径。逐组积分，各组所有时间都至少为 $1/2$ 的条件概率有统一正底，且 $0\le a_D\le k$，得 (2)。

## 一份固定周期表

取整数 $N\ge3$，每个模 $N$ 的三维位置剩余类选择一根实单位列 $u_i$，要求任意 $N$ 根来自不同类的列线性无关。例如各类取互异实数 $x$，使用 $(1,x,\ldots,x^{N-1})$ 的单位化。每个不超过 $N$ 个点的连通集内位置都有不同剩余类，故每个恰有 $N$ 个点的连通集都有
$$
                    \sum_{i\in D}u_i u_i^\top\succeq c_N I
$$
对所选固定表成立。这里的连通均指最近邻。

沿用[真面薄带](../onset/noisy.md)的三维零场最近邻单位球面、磁化率端点周期极限态、W 和宽二荷纪录。仍记 $P$ 为零层，$S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\}$，$d=o(R)$ 且 $d\to\infty$。$U=\mathbf X(f)$ 为正高度单层窗的全部颜色，$U'=\mathbf X(\theta f)$ 为其镜像，$m$ 为给出零层全部真自旋后的 $U$ 预测。取 $1\le A\le d$，$t=A/d$。只给出
$$
                  Y_i=\sqrt t\,u_i^\top \mathbf X_i+Z_i
                                                    \quad(i\in S),
$$
每个 $Z_i$ 是独立的一维标准高斯。则
$$
  \boxed{\qquad
      \mathbb E|\mathbb E[U\mid Y]-m|^2
                \le C\big(d/R+e^{-c A}+1/M\big) .
      \qquad}                                                      \tag{3}
$$
此式逐份适用于 $U'$，可同时用于固定多个高度和切向窗。允许把 $t$ 乘小于一的固定常数。若改在偶点报告除一根轴外的全部颜色、奇点报告除另一根垂直轴外的全部颜色，则用两点组即得同一结论。

### 复原与线性预测

对每条端点留在内盒且步列留在大盒的普通桥，取首次到达带的上边以后向下穿到下边的一段，必要时截取，使该段留在 $S$。擦去回返，尚有至少 $2d$ 条边的简单路。沿它分成至少 $\lfloor 2d/N\rfloor$ 组各 $N$ 点的相邻段。每组 $a_D\ge c_N t$。由 (1)、(2) 和[出盒估计](../onset/noisy.md#平方误差及导数)得
$$
      \mathbb E\|\operatorname{Cov}(U,U'\mid Y)\|_{\rm op}
                               \le C(e^{-c A}+1/M).
$$
固定 $R,S$ 后，报告下后验均值及协方差的极限只读有限个自旋边缘，因而可先用大偶周期图，再传到所选的热力学态。不要求 $u_i$ 施加到周期缝上。给出整带自旋以后两侧条件独立，相应两侧预测 $m_\pm$ 都离 $m$ 至多 $O(\sqrt{d/R})$ 的二阶范数。于是
$$
    \mathbb E\operatorname{tr}\operatorname{Var}(m_+\mid Y)+
    \mathbb E\operatorname{tr}\operatorname{Var}(m_-\mid Y)
       = 2\,\mathbb E\operatorname{tr}\operatorname{Cov}(U,U'\mid Y)
          +\mathbb E\operatorname{tr}\operatorname{Var}(m_+-m_-\mid Y).
$$
这就给 (3)，未用报告表在反射下的对称性。

令 $A,M\to\infty$ 充分慢，在多质量时每根实色都有
$$
    \liminf_R
      \inf_{c}\mathbb E|\mathbb E[U^a\mid Y]-c^\top Y|^2
                         \ge \mathcal B-\mathcal L>0 .              \tag{4}
$$
事实上所有线性报告的精确无噪部分都属于整带各色的线性空间，而[整带线性上界](../schur/strip.md#结论)适用于任一实色，另加独立噪声不增加线性预测方差。用 (3) 即得 (4)。因此每个位置只取一根标量，仍有非线性预测差的必要条件。
