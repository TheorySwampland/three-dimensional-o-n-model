# 普通桥硬命中由随机删圈途中的正预测控制

**研究推导，待复核。** 任意有限零场铁磁 XY 图，先验为各点独立均匀圆周分布，仍用 $z_i=e^{\mathrm i\theta_i}$，作用为 $\sum_{i<j}J_{ij}\operatorname{Re}(z_i\bar z_j)$。设最大入射耦合和至多 $b<\infty$。给定一个点集 $S$、非负源 $w$，允许 $w$ 在 $S$ 上有质量。记 $G$ 为原图点积二点。对 $0\le p_i\le1$ 置
$$
 q_i=p_i^2,\qquad
 F_{ij}=F^p_{ij}=p_i p_j G^{pJp}_{ij},\qquad
 m_i=(Fw)_i .
$$
令 $\Pi^p_{ww}$ 为两端均取 $w$ 的普通单副本配对开迹，端腿另带 $p$，除以本图真空配分，故总质量为 $w^{\mathsf T}Fw$。定义
$$
 \begin{aligned}
 B(p)&=\Pi^p_{ww}(\gamma\cap S\ne\varnothing),\\
 M(p)&=\sum_{i\in S} m_i^2,\qquad M_0=M(\mathbf1),\\
 P(p)&=\sup_{\mu\ge0,\ \operatorname{supp}\mu\subset S}
              \frac{(\mu^{\mathsf T}Fw)^2}{\mu^{\mathsf T}F\mu}.
 \end{aligned}
$$
零分母项取零。$P(p)$ 即用改图中 $S$ 上的自旋非负线性组合预测 $w$ 所能取走的最大方差。

## 结论

若对全部 $p$ 有 $P(p)\le\epsilon$，$\epsilon>0$，则
$$
       \boxed{\quad
         B(\mathbf1)\le C_b\,\epsilon
                     \big(1+\log_+(M_0/\epsilon)\big) .
       \quad}                                                       \tag{1}
$$
$M_0=0$ 时左边为零。证明中只在每一档停止后的状态要求 $P(p)\le\epsilon$。由[首达公式](../../large-charge/firstsurface.md#证明与精确余项)，对 $w$ 支于 $D=V\setminus S$，这个硬命中量也控制 $w^{\mathsf T}(G-G^D)w$，$G^D$ 取自由子图核。若只给原图的正容量，则还需[把它传到删圈途中的改图](shell.md)。本文不主张常数一的整体正源删除式。

## 一个激活点

在 $i\in S$ 且 $q_i>0$ 时，按当前普通 $i\to i$ 根闭迹的概率律读一次，依[根闭迹的生成元](../interior/damping.md#生成元)把每处 $q_j$ 减去本次闭迹在该处的实际时间。用撇号表示下一状态，$\mathbb E_i$ 只对这一步取平均。对非负 $f,h$ 记
$$
 U_i(f,h)=q_i\sum_{x,y}p_x f_x p_y h_y
                 \langle z_i^2\bar z_x\bar z_y\rangle_{pJp}.
$$
由所引文 (2)–(3)，
$$
  \begin{aligned}
 q_i\left(f^{\mathsf T}Fh-\mathbb E_i f^{\mathsf T}F'h\right)
       &=\tfrac12 U_i(f,h),\\
 q_i\left(B(p)-\mathbb E_i B(p')\right)&=\tfrac12 U_i(w,w).
 \end{aligned}                                                       \tag{2}
$$
第二行因为避开 $S$ 的普通路在 $i$ 耗时为零，故其总质量在这一步条件均值不变。

固定第二个非负源 $h$。由[同号三角 (3)](../../large-charge/collisionlimit.md#两条格点比较)，
$$
       U_i(w,w)(Fh)_i\le 2 U_i(w,h)m_i .
$$
故在 $(Fh)_i>Tm_i$、$T>0$ 时，$B$ 的条件平均减少量至多为 $w^{\mathsf T}Fh$ 的条件平均减少量的 $2/T$ 倍。若 $m_i=0$，也可直接用 $U_i(w,w)\le m_i^2$。这一步保留两端同号，因而无须估计最优预测系数在跳跃后的改变量。

## 一档内保持第二个源

一档开始记状态为 $p_{\rm in}$，取 $h_i=\mathbf1_{\{i\in S\}}(F^{p_{\rm in}}w)_i$。固定 $T>0$。每步在 $S$ 中找使 $(Fh)_i-Tm_i$ 最大的点，平手固定次序。最大值非正即停，否则按上段更新该点。无限步时用 $q$ 的逐点下降极限定义 $p_{\rm out}$。有
$$
 \begin{aligned}
 B(p_{\rm in})-\mathbb E B(p_{\rm out})
   &\le (2/T) M(p_{\rm in}),\\
 M(p_{\rm out})&\le T P(p_{\rm out}).
 \end{aligned}                                                       \tag{3}
$$
期望给定本档初态。第一式在有限步直接相加。取极限时 $F$ 连续，$B$ 也连续。事实上按绝对时间密度逐步列积分后每一项连续，且在全参数盒中均可由原半径一时的同一步列质量乘固定的真空配分上界控制。这个上界只用在给定有限图上的极限交换。

第二式先证终态 $(Fh)_i\le Tm_i$ 在 $S$ 上成立。无限步时，每次被选中的点 $i$ 的 $q_i$ 在这一步条件均值减半，由 (2) 第一行取 $f=h=\mathbf1_{\{i\}}$ 得到。每步对全部 $q$ 的和取期望，故所选点的步前 $q_i$ 之和几乎处处有限。若极限还有严格正的最大违例，其后所选点的 $q_i$ 就有正下界，矛盾。由 Ginibre 单调，终态 $m|_S\le h|_S$。取 $\mu=\mathbf1_S m$，则
$$
              \mu^{\mathsf T} F\mu\le T M,\qquad
              \mu^{\mathsf T}Fw=M .
$$
代入 $P$ 即得第二式。整个证明对每档的终态作新初态仍成立，下一档才重选 $h$。

## 收尾

任一状态下都有
$$
               B(p)\le \sum_{i\in S:\ q_i>0} m_i^2/q_i
                         \le e^{2b}\sqrt{M_0 M(p)} .               \tag{4}
$$
第一步是在这张图上对[普通单访问](../../large-charge/foldcharge.md#普通有向流与停止点)作并集估计。为证第二步，固定其余半径，只把 $p_i$ 放大到一。对任意 $y$，带腿二点的未归一分子 $Z(p)F_{iy}$ 展开后是 $q_i$ 的非负系数级数，最低幂至少一，因该点箭头与外腿共计偶数且至少为二。故除以 $q_i$ 后的分子随 $p_i$ 增加。配分函数改变至多 $e^{2b}$ 倍。恢复其余半径用 Ginibre，得到 $m_i/q_i\le e^{2b}(Gw)_i$。这也处理了 $y=i$ 的对角项。最后用 Cauchy–Schwarz。

若 $M_0\le\epsilon$，直接用 (4)。否则从 $T_0=M_0/\epsilon$ 开始，每档取 $T_j=2^{-j}T_0$，到第一档满足 $T_j\le\epsilon/M_0$ 为止。第一档费用至多 $2\epsilon$，以后每档由 (3) 至多 $4\epsilon$，档数至多 $2+2\log_2(M_0/\epsilon)$。最后 $M\le\epsilon^2/M_0$，用 (4) 得到 (1)。

## 改图只需检查一项非负读数

实际只使用了终态上的
$$
        \left(\sum_{i\in S}m_i^2\right)^2
               \le\epsilon\sum_{i,j\in S}m_i F_{ij}m_j.             \tag{5}
$$
若每次均只在给定数 $M_*>0$ 以上的终态有 (5)，则同样的证明在 (1) 右侧加 $e^{2b}\sqrt{M_0 M_*}$ 即可。确实一旦 $M\le M_*$ 便直接使用 (4)。因而改图上的低响应点可按总量截断。
