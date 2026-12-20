# 抽出额外方向后的确定性多项式

采用[高斯径向矩](vertex-disk.md)中每点一次的多项式，令 $C=AA^{\mathsf T}$，其中 $A$ 逐项非负。取实平面场 $h_i$ 和 $c_i\ge0$，以 $Z=\operatorname{diag}(z_i)$，置
$$
 \begin{aligned}
  H(v,q)_{ij}&=h_i\cdot h_j+(c_i h_j+c_j h_i)\cdot v+c_i c_j q,\\
  P(v,q)&=[\textstyle\prod_i z_i]\,
     \frac{\exp\operatorname{tr}(H(v,q)(I-ZC)^{-1}Z)}
                     {\det(I-ZC)},\qquad q>|v|^2.
 \end{aligned}
$$
本页给出一个联合对数凹的充分条件。它不含高斯积分，辅助匹配的边权允许是任意复数，只限制绝对值。该条件在[至多三点](gram-three.md)时成立。

## 普通路和无向匹配

将实平面写成复平面，令 $\eta=q-|v|^2$。取有向简单路的无序族 $\Gamma$，各路不共用任何点，允许单顶点路。写 $B(\Gamma)$ 为所有路的顶点并，置
$$
 w_\Gamma=\prod_{\gamma\in\Gamma}
            \left(c_{\mathrm{start}(\gamma)} c_{\mathrm{end}(\gamma)}
                       \prod_{ij\in\gamma} C_{ij}\right).
$$
单顶点路在 $i$ 给因子 $c_i^2$。用独立标准圆复高斯 $\zeta$ 写 $\xi=A\zeta$，令
$p_B(v)=\prod_{i\notin B}(\xi_i+h_i+c_i v)$。
则
$$
                  P(v,q)=\sum_\Gamma w_\Gamma
                     \eta^{|\Gamma|}\mathbb E_\zeta |p_{B(\Gamma)}(v)|^2 .
                                                                         \tag{1}
$$
事实上，将 $H$ 写成场 $h+c v$ 的实 Gram 矩阵加 $\eta cc^{\mathsf T}$。在[有向圈路分解](vertex-disk.md#有向圈和路)中把选用后一项的路全部指定，剩余的圈与路恰是实平面场的普通高斯矩。也可把剩余的每个点分成左右两份，将 $\xi_i$ 与 $\bar\xi_j$ 匹配，不匹配的单点分别给复场及其共轭。两种方向的外场路求和只读实部。

另取复数 $a_i$ 和复对称边权 $Q_{ij}$，满足 $|Q_{ij}|\le C_{ij}$，$i\ne j$。在删去 $B$ 的图上，用 $Q_{ij}$ 作无向匹配边权，$a_i+c_i v$ 作未匹配的单点权，记匹配总权为 $Z_B(v)$。定义
$$
             \Phi(v,q)=\sum_\Gamma w_\Gamma
                             \eta^{|\Gamma|}|Z_{B(\Gamma)}(v)|^2.           \tag{2}
$$
若每个 $c_i>0$，只取全由单点组成的覆盖就知 $\Phi>0$。在 (1)、(2) 中也可将 $c$ 全部归一为一。除去总因子 $\prod_i c_i^2$，只须对每个端点 $i$ 把 $h_i,a_i$ 除以 $c_i$，把每条 $ij$ 边的 $C,Q$ 除以 $c_i c_j$。若 $c$ 有零分量，可在原问题中取严格正的逼近后传极限。

## 自适应实现

**充分条件。** 若 (2) 对所有上述 $a,Q$ 在 $q>|v|^2$ 联合对数凹，则 (1) 也在该域联合对数凹。

取 $c_i>0$。固定域内一点及任一实方向，用上点表示沿该方向的导数，置 $m=\dot P/P$。对此点的检验只须令[随机 Wick 引理](probe-wick.md#一个指定的实内积)保持以下单个实数
$$
      \sum_\Gamma w_\Gamma\left[
          ((\eta^{|\Gamma|})^{\displaystyle\cdot}
                         -m\eta^{|\Gamma|})\langle p_B,p_B\rangle
       + 2\eta^{|\Gamma|}\operatorname{Re}\langle p_B,\dot p_B\rangle
                       \right]=0,\qquad B=B(\Gamma).
$$
这里用了该引理的直接推广，即保持任意**一个**有限实线性组合的实内积。在[逐步选相位](probe-wick.md#逐步选相位)时，对全部指定的多项式对按该组合将一步噪声相加，仍然只有关于单位相位的一个实线性式。使它为零，后面的矩极限证明原样成立。同时保留对任意多项式对的平均内积等式。

将相应 $\lambda$ 作用到 $p_B$，则 $\lambda(p_B)=Z_B$，其中 $a=h+A\mu$，$Q=A\operatorname{diag}(\omega)A^{\mathsf T}$，由[一次实现后的匹配](probe-wick.md#一次实现后的匹配)知其满足所需模界。对这个固定的实现，求导时不改动 $\lambda$。上面的实内积保持式说明 $\dot\Phi=m\Phi$ 几乎处处。平均内积等式则给 $\mathbb E\Phi=P,\ \mathbb E\ddot\Phi=\ddot P$。故只要 (2) 对数凹，就有
$$
                   \ddot P=\mathbb E\ddot\Phi
                        \le m^2\mathbb E\Phi=\frac{\dot P^2}{P}.
$$
这一论证允许每个检验点和每个方向选择不同的概率律。若直接任取一种平均实现，单项对数凹通常不足以给出平均后的对数凹。
