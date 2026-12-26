# 五张正交平面与自由盒的固定中心

**研究推导，待复核。** 三维最近邻单位球面铁磁，固定有限整数 $N\ge10$，$0<\beta<\infty$，$m_*(\beta)=0$。则普通自由立方盒 $[-L,L]^3$ 在固定原点的任意固定有限窗上，沿全部整数半径局部收敛到唯一平移不变 Gibbs 态。有界长宽比的居中长方体亦同。特别包括 $N=10,11$，温度可取 $\beta_c$ 或 $\beta_*$，不要求两者相等。

先对整个 $N\ge5$ 的范围证明化学势增压估计。记 $m=\lfloor N/2\rfloor$，$g(t)$ 为[单平面的体化学势增压](../../../ising-to-o-n/work/continuity/density-energy.md)，$f(t)=2g(t)/t^2$。有
$$
   \boxed{\qquad
        f(t)\le C_\nu\log^{-\nu}(2/t)
           \qquad\left(0<\nu<
              \frac{\log m}{\log(1/0.2002)},\quad 0<t\le1\right).
         \qquad}                                                    \tag{1}
$$
因 $5\cdot0.2002>1$，五张平面已允许 $\nu>1$。这里的 $0.2002$ 是准确小数。

## 证明结构

从[接合后的易平面幂](join.md)出发，经[整倍复制](repeat.md)、[双副本中间频段](band.md)和[单向输运](cost.md)，在[分离代价的保序性](order.md)中得到一份同时有一次和四次费用上界的计划。下一步只需其中的二次费用幂 $0.4356$ 以及[保序斜率](slope.md)提供的单点估计。

[高斯热流](heat.md)通过有界的费用导数，把最优位移在观测后损失的信息写成最优费用的下降量。[直段上的速度](velocity.md)使这个费用导数成为梯度，并控制内插熵。[副本的反对称位移](skew.md)在相邻精度之间取差，用相同的速度在多份副本上得到单射变换。[角增压的转移 (1)](transfer.md#结论)在第零份使用带偏移的切平面，放大速度的系数，因而可让误差小于任意指定的体增压倍数。下文把该转移用于各平面。固定平均到访数的[直接倍乘](contact.md)不作为输入。

## 共同参考表

在三维偶周期长方图上，体积 $n$。读出 $m$ 张正交平面的逐点半径平方表，若 $N$ 为奇数，另读出末轴有符号的值。记零场普通记录律为 $\mu$。在第 $j$ 张平面沿时间轴加纯虚角偏移 $-\mathrm i t$，记录律为 $\lambda_j$。对每张表 $w$，$a_u(w)$ 表该平面以半径平方 $w$ 条件化之后的圆周角对数配分增量。于是
$$
       d\lambda_j=e^{a_t(w_j)-n g_n(t)}\,d\mu,\qquad
       g_n(t)=n^{-1}\log\mu e^{a_t(w_j)} .
$$

先取 $Y$ 为一份 $\lambda_1$ 表。对每个 $j\ge2$，在 $j,1$ 两张平面间应用[保序实验](heat.md#结论)，把第 $j$ 张看作第一平面 $P$。该处共同资料若还含有 $Y$ 的记录中没有的其它平面角，可先按无偏移条件角补上。由条件角的独立性，这不改变上述两个平面分割表的条件律。再按 $Y$ 粘合各份计划，所得第 $j$ 张有利表记为 $X_j$，等于 $\lambda_j$ 的相应边缘。记 $B_j$ 为其例外位置，置 $X_1=Y_1,B_1=\varnothing$，$B=\bigcup_{j=1}^m B_j$。由[各自的例外费用 (3)](velocity.md#端点的坐标)及熵的次可加性，
$$
                       \mathbb E|B|+H(B)\le C n t^{0.4034}.           \tag{2}
$$
把 $Y_j$ 在 $B_j$ 上的半径平方改成该对的总平方半径，得 $\widetilde Y_j$。它们暂时不必是同一份可行表。

现在只在 $B$ 上重采 $Y$ 的全部记录。给定 $B$ 及原表，按单点独立球面先验在每张平面的平方半径均至少 $1/(2m+2)$ 这一事件下的条件律，逐点独立重采。这个先验事件具有正概率。所得完整表记作 $W$，其律记作 $\chi$，满足
$$
         D(\chi\Vert\mu)\le C n t^{0.4034},\qquad
         W_{ij}\ge \widetilde Y_{ij}/(2m+2)
                     \quad\text{对所有 } i,j .                      \tag{3}
$$
事实上条件于 $B$ 时，保留 $B^c$ 的平均熵费用至多为 $D(\lambda_1\Vert\mu)+H(B)$，由链式熵和数据处理。给定 $B^c$，零偏移律在 $B$ 的条件密度相对乘积先验介于 $e^{\pm C |B|}$，由原球面图触及 $B$ 的作用有界即可。因此每处重采多付固定常数。最后 $\lambda_1$ 的熵为 $O(nt^2)$，移除 $B$ 标签后由凸性给 (3)。

## 比较各平面

固定 $p>1$，$u=2^k t\le1/(2p)$，$k\ge0$ 为整数。由[条件角倍乘](../center/exchange.md#半径平方的单纯形)，逐平面有
$$
    n\,4^k g_n(t)\le 4^k\mathbb E a_t(X_j)
                           \le \mathbb E a_u(X_j) .
$$
第一步用 $\mathbb E a_t(X_j)=n g_n(t)+D(\lambda_j\Vert\mu)$。由[角增压转移](transfer.md#结论)及 (3)，任意固定 $\epsilon>0$ 有
$$
 \begin{aligned}
        \mathbb E a_u(X_j)
           &\le\mathbb E a_u(\widetilde Y_j)
                         +\epsilon n g_n(2pu)+C_{\epsilon,p} n t^{0.401}\\
           &\le p^{-1}\mathbb E a_{pu}(W_j)
                         +\epsilon n g_n(2pu)+C'_{\epsilon,p} n t^{0.401}.
 \end{aligned}
$$
对 $j=1$ 第一式直接成立。第二步是[角配分的 Hölder 比较](../center/exchange.md#角配分的交换)，因 $\widetilde Y_j,W_j$ 只在 $B$ 上可能不同且比值有界，费用至多 $C_{p,m}\mathbb E|B|$。

对全部 $j$ 求和，在 $\chi$ 下用熵变分，得到
$$
    m\,4^k g_n(t)
         \le (pn)^{-1}\log\mu
                    \exp\!\left(\sum_{j=1}^m a_{pu}(w_j)\right)
                   +m\epsilon g_n(2pu)+C_{\epsilon,p}t^{0.401}.
$$
先送时间周期再送横截面边长至无穷。由[正交平面荷合并 (2)](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)，多个平面同时偏移的对数配分增量除以体积趋于 $g(pu)$；给定半径时角独立。又 $4 g(pu)\le g(2pu)$。故
$$
       f(t)\le (p/m+4p^2\epsilon)f(2pu)
                                  +C_{\epsilon,p}\,t^{0.401}/u^2 . \tag{4}
$$

## 迭代与固定中心

取 $k$ 使 $t^{0.2002}\le 2pu<2 t^{0.2002}$。误差为 $O(t^{0.0006})$。给定 (1) 中的 $\nu$，可取 $0<a<0.2002$、$p>1$、$\epsilon>0$，使 $p/m+4p^2\epsilon<a^\nu$。在足够小的 $t$ 上，$\log(2/(2pu))\ge a\log(2/t)$。乘以 $\log^\nu(2/t)$，由 (4) 作几何迭代，直到参数离开小邻域，便得 (1)。

$m\ge5$ 时取 $\nu>1$，于是 $f(t)\log(1/t)\to0$。按[柱端角曲率 (1) 至 (5)](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)，普通自由立方盒的自由柱端残余对数配分为 $o(L\log L)$。有界长宽比时，柱端证明中的 $S=O(L^2)$，横截面拼接误差 $O(1/W)$ 改用较小横边长的倒数即可，沿两条横轴分别拼接，切边数除以横面积给两个边长倒数之和。轴向的 $L$ 取各自半长，仍是同一个小量级。由[半步采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md)逐轴推出每个局部弱极限都平移不变。固定窗的 Gibbs 更新可传给极限。此时才使用 [Barez 定理 1](https://hexagonmath.org/pdf/2612.07648v1#page=1) 的零磁化部分确定极限，紧性给沿全列的收敛。其定理 2 也给出体磁化起点的零磁化条件。

本文不涉及任意 Gibbs 外边界。[Goel 书面稿定理 11.1](https://zenodo.org/records/25484460/files/xy_heisenberg_continuous_transition_v1.pdf#page=20) 在二、三分量以中心位置集合取平均，未用于推断单个固定中心；[作者的 Lean 范围说明](https://github.com/david44hello/paper_xy_heisenberg_continuous_transition/blob/89ea0f5e6550058334c6b799cef09db5001f4281/lean/README.md#L25) 将该部分列于范围外。[Qiu 定理 1.2](https://arxiv.org/pdf/2612.26587v1#page=3) 涉及标度极限的空间旋转，其同向外边界条件也未用于这里的固定窗识别。
