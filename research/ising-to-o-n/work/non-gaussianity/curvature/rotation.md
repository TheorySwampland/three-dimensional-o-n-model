# 旋转测试中的两端删链核

取[正测度分部积分](../transport/identity.md)中的有限零场铁磁 XY 图，$D$ 为被观测点集，$b>0$ 是每个实分量的原始精度。令 $Y=\sqrt b\,s_D+Z$，律为 $P_b$。对 $i,j\in D$，令 $Q_{ij,b}$ 是从 $i$ 到 $j$ 的普通链按 $G_{ij}$ 归一，删去其耗时后读取余图物理坐标 $p\sigma$ 的报告律，定义
$$
        r_{ij}=dQ_{ij,b}/dP_b,\qquad
        M_{ij}(Y)=\tfrac12 G_{ij} r_{ij}(Y).
$$
$G_{ij}=0$ 时 $M_{ij}=0$。按[开迹的连续时间权](../competition/stop.md#连续时间与改换终点)，路径反向不影响余图律，所以 $M$ 对称。具体地，固定步列及各次耗时后，边权及余下真空配分只看各边的使用次数与各点总耗时，逐次耗时可随反向一起搬运。也可在展开中先固定无向配对路，再给路径指定方向。$M$ 的每个元素非负，但这里不要求矩阵半正定。

## 任意荷的精确恒等式

令 $h=u+\mathrm i w$ 为报告坐标的有界光滑函数，有界一、二阶导数，满足
$h(e^{\mathrm i\theta}x)=e^{\mathrm i k\theta}h(x)$，$k$ 为整数。记 $\Omega$ 为每点同时转正直角的矩阵。则
$$
 \boxed{\quad
         k\,\mathbb E|h|^2
          =2\mathbb E\left[\nabla w^\top
                    \Omega\big((I+bM)\otimes I_2\big)\nabla u\right].
       \quad}                                                       \tag{1}
$$
这里 $M$ 使用删链后的真实报告相对密度，没有乘普通链存活折扣。对任何测试函数 $\psi$，高斯噪声分部积分和[双分量报告 (3)](../transport/identity.md#双分量高斯报告)合用给
$$
      \mathbb E[Y_{i,\nu}\psi(Y)]
          =\sum_{j\in D}\mathbb E[
                 (\mathbf1_{\{i=j\}}+bM_{ij}(Y))\,\partial_{j,\nu}\psi(Y)] .
$$
令 $\psi$ 为 $u$ 乘 $w$ 的一阶导数或相反，再用
$D h\,\Omega Y=\mathrm i k h$。两处二阶导数分别与反对称矩阵收缩为零，得到 (1)。给定任意固定有限 $D$，取自由穷竭及全部 $Q_{ij,b}$ 同时有极限的子列即可传递。只需先对各对的无噪声余图边缘在闭圆盘上取弱极限，此后可共同使用任意 $b$。

特别地，定义荷一函数上的 Poincaré 常数为其二阶矩除以导数平方积分之上确界。由 (1)，这恰是**同一梯度测试类**上右端有符号面积积分除以导数平方积分的上确界。没有把这个比值换成逐场的最大特征值。

## 边缘律下的必要增长

现在取[全部固定阶梯度矩](gradient.md)的三维临界自由态及固定过去薄盒 $D$，满足[增长前提 (1)](renyi.md)。写 $X=X_R$，$b=H/X$，$H/\Gamma_R\to\infty$，$H\le R$。对每个固定 $p>1$，
$$
     \boxed{\qquad
       \big\|\|M(Y)/X\|_{\rm op}\big\|_{L^p(P_b)}
                \ge c_p\,H^{1/3}\Gamma_R^{-4/3}.
             \qquad}                                                \tag{2}
$$
确实，对该文中荷一的有界 $h$ 有 $\mathbb E|h|^2\ge c>0$，因为 $PU$ 的范数有正下界。用 (1) 及 $2ab\le a^2+b^2$，
$$
     c\le \mathbb E\left[(1+H\|M/X\|_{\rm op})\|Dh\|_{\rm HS}^2\right]
       \le C_p(1+H\big\|\|M/X\|_{\rm op}\big\|_p)
                                            (\Gamma_R/H)^{4/3}.
$$
这证明 (2)，不用高斯极限。若 $p=2$，$M_0=(G_{ij}/2)_{i,j\in D}$ 满足 $\|M_0\|_{\rm op}\lesssim X$。用 Hilbert–Schmidt 范数放大差，得到
$$
       \boxed{\quad
         \sum_{i,j\in D}\frac{G_{ij}^2}{X^2}\,
                  \chi^2(Q_{ij,b}\Vert P_b)
          \ge \left(c H^{1/3}\Gamma_R^{-4/3}-C\right)_+^2.
                \quad}                                              \tag{3}
$$
这里 $\chi^2(Q\Vert P)=\int(dQ/dP-1)^2dP$。特别是 $\log\Gamma_R=o(\log H)$ 时，左侧至少 $H^{2/3-o(1)}$，而权重和至多 $C\log R=H^{o(1)}$。因此至少有一对确定端点的卡方散度达到 $H^{2/3-o(1)}$。它与[固定磁腿的删链成本](../transport/cost.md)使用不同终点分布，此处并不要求两端分离到宏观距离。

将 $M(b)$ 放在同一布朗历史中，以 $b s_D+W_b$ 作为报告。每个 $r_{ij}$ 都是先验改变的似然比，故矩阵 $M(b)$ 的各元素在 $P$ 下是鞅。其算子范数以及 $\|M(b)-M_0\|_{\rm HS}$ 都是次鞅。(3) 给出后一个次鞅的二阶矩必须达到的量级。
