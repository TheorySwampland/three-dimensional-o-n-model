# 首次超额图上的高空间模式

**研究推导，待复核。** 取[首次超额水平](../largefield/level.md#结论)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录和有限周期对角逼近。初图单层用零场，$K$ 为 $Y$ 各轴的协方差，$Kv=v>0$，$\|v\|_2=1$，$\|K\|_{\rm op}=1$。在两张起始独立层上写
$$
 \begin{gathered}
    M=Y_v,\quad M'=(Y')_v,\quad U=M\cdot M',\quad
                   B=\sum_iY_i\cdot Y'_i-U,\\
   \eta^4=1-\mathbb E(M^1)^4/3,\qquad \tau=\eta^2,\qquad
               X=\eta Y,\quad X'=\eta Y'.
 \end{gathered}
$$
用首次超额水平处的 $q=q_R\to1$，图 $\mathbb Q$ 的归一权正比于 $e^{U+q B}$。以下**不加补偿磁场**。在所用小超额水平，尤其有
$$
       \mathbb E_{\mathbb Q}\exp\{c|\tau (U+qB)|\}\lesssim1          \tag{1}
$$
对固定 $c>0$ 成立，见所引 (1)。不要求 $(1-q)/\tau$ 发散。

## 结论

对固定 $0<\delta<1$，按[小胞投影](cell.md#低空间模式与一层内部的符号簇)，将格盒分成边长 $\asymp 1+\delta R$ 的小胞。令 $F$ 为各胞保留 $v$ 在该胞限制的正交投影，$D=I-F$。对任一实轴 $a$，
$$
        \boxed{\qquad
            \lim_{\delta\downarrow0}\limsup_R
                 \mathbb E_{\mathbb Q}
                        |\langle D X^a,D (X')^a\rangle|=0 .
          \qquad}                                                   \tag{2}
$$
故先取格距极限，再放开小胞时，$\tau B$ 只余低模式。这里允许在大尺度外固定一族嵌套的二进小胞。与[较宽区间](interior.md)相比，需要把[增长阶数](aggregate.md)中的单列 Laplace 界加强到主磁极点尺度，格距极限对每个 $\delta$ 分别取。

## 固定小胞后的单列大矩

令 $W$ 是任意以非负空间向量 $w_i$ 为列的有限矩阵。暂在初图单层零场下计算。取固定 $A_*\ge1$ 和
$$
                k=\lceil A_*/\tau\rceil .
$$
对任意固定 $0<\lambda<1$、所有 $z\ge0$，令
$$
      g=W z,\qquad \ell=K(g,g)+K(Fg,Fg),\qquad
      b(z)=K(Dg,Dg)+\lambda\ell,\qquad H=\langle Y^a,Dg\rangle .
$$
对充分大的 $R$，有
$$
          \mathbb E H^{2k}\le (2k)!\,(C b(z)/k)^k                 \tag{3}
$$
其中 $C$ 为数值常数，充分大的门槛允许依赖于 $\lambda,\delta,A_*$。尤其不依赖 $W$、列数和 $z$。

事实上只考虑 $\ell>0$。取非负窗
$$
         Z=\langle Y^a,Fg\rangle/\sqrt\ell,\qquad
         U_1=\langle Y^a,g\rangle/\sqrt\ell .
$$
二者方差都至多一。又 $Fg\le C\delta^{-3}(v^{\mathsf T}g)v$ 且 $(v^{\mathsf T}g)^2\le K(g,g)$，故 $(-\operatorname{cum}_4 Z)^{1/4}\le C\delta^{-3}\eta$，由[非负磁窗的四阶比较](../continuation/decay/one.md#窗的加法和两尺度比较)。取 $t=\sqrt{k/b(z)}$，则 $t\sqrt\ell\le C_{\lambda,A_*}/\eta$。用[两磁窗的极点尺度上界 (1)](../duplicate/compact.md)于 $U_1-Z$，
$$
   \log\mathbb E e^{\pm t H}
      \le t^2\big(K(Dg,Dg)/2+o_{\delta,\lambda,A_*}(1)\ell\big)
      \le k .
$$
最后一步先将余项控制到不超过 $\lambda$。$\cosh$ 级数给 (3)。若 $\ell=0$，(3) 显然成立。

## 所有小簇一起积分

现在用[首次超额图内部簇的估计](../duplicate/end.md)。在第二层取该轴内部 FK 开边，$w_C=|(X')^a|\mathbf1_C$，簇号记 $\sigma_C$，故 $(X')^a=\sum_C\sigma_C w_C$。称 $v^{\mathsf T}w_C<\tau$ 的为小簇。取 $W$ 的列为这些小簇的 $w_C$。用所引 (2)–(3) 中的 $\Lambda,\Lambda_0$，在 $z\ge0$ 上分别控制 $K(Dg,Dg)$ 和 $\ell$。于是 $\Gamma=\Lambda+\lambda\Lambda_0$ 为逐项非负的半正定矩阵，满足 $b(z)\le z^{\mathsf T}\Gamma z$。由 (3) 及[正组合的有序槽求和 (4)](aggregate.md#从正组合恢复全部平方)，
$$
     \left\|\sum_{C\ {\rm 小簇}}\langle Y^a,D w_C\rangle^2\right\|_{L^k}
                       \le C(\operatorname{tr}\Gamma+
                                             k\|\Gamma\|_{\rm op}).
$$
左边先在独立两层及第二层独立开边种子下，给定第二层和种子后对第一层取 $k$ 次矩范数。因而此时所有列都固定。

回到 $\mathbb Q$。相对于独立两层的密度至多 $e^{U+q B}$，因归一分母由 Jensen 至少为一。给两律加相同的开边种子，密度不变。故 (1) 正好允许在[换回真图 (6)](aggregate.md#从独立层换回真竖边图)中将 $s$ 换成 $\tau$，把 $qZ$ 换成 $\tau(U+qB)$。先取 $A_*$ 充分大，常数与 $\lambda,\delta$ 无关。得到
$$
   \begin{aligned}
   \mathbb E_{\mathbb Q}
       \sum_{C\ {\rm 小簇}}\langle X^a,D w_C\rangle^2
       &\lesssim\tau\left(
            \|\operatorname{tr}\Gamma\|_2+
                           \tau^{-1}\|\|\Gamma\|_{\rm op}\|_2\right)\\
       &\lesssim \tau\big(\tau^b+\delta^b+\lambda\big)
   \end{aligned}                                                    \tag{4}
$$
对某个 $b>0$ 成立，末式用上述两矩阵的迹与算子范数界。此处 $R$ 的门槛仍可依赖于固定的 $\lambda,\delta$。

## 回到两层重叠

给定第一层、第二层除第 $a$ 轴符号以外的资料及其内部开边。簇号条件独立，此次的偏置是
$$
       t_C=\tanh\!\left(\tau^{-1}\langle
             (q I+(1-q)vv^{\mathsf T}) X^a,w_C\rangle\right) .
$$
大、小簇的划分及全部列均已确定。由[偏置总量 (4)](../duplicate/end.md)，$\mathbb E_{\mathbb Q}\sum_C t_C^2\lesssim1/\tau$。将各簇号写成 $t_C$ 加条件中心量。以 Cauchy 控制前者、以条件二阶矩控制后者，得到
$$
 \begin{aligned}
      \mathbb E_{\mathbb Q}\left|
                \sum_{C\ {\rm 小簇}}\sigma_C\langle X^a,D w_C\rangle\right|
      &\le\left(1+\Big(\mathbb E_{\mathbb Q}\sum_C t_C^2\Big)^{1/2}\right)
           \left(\mathbb E_{\mathbb Q}
               \sum_{C\ {\rm 小簇}}\langle X^a,Dw_C\rangle^2\right)^{1/2}\\
      &\lesssim(\tau^b+\delta^b+\lambda)^{1/2}.
 \end{aligned}
$$
剩余簇的同一绝对值均值在格距上极限由[大簇 (1)](../duplicate/end.md)控制到 $\delta$ 的一个正幂。两部分相加，先取格距上极限，再令 $\lambda$ 和 $\delta$ 依次趋零，即得 (2)。

对各轴相加，(2) 给出[低空间模式的相对熵比较](../onset/entropy.md#量和结论)所需的 (2)。结合[内部区间的精确压强](interior.md#结论)，按该页最后的参数移动排除首次超额。于是沿 W、可积二荷纪录和磁根共同子列，全部固定有限 $N\ge3$ 均有
$$
              \eta^N\mathbb E e^{\sum_i Y_i\cdot Y'_i}
                         \longrightarrow \mathcal I(0)D(1)^N .
$$
这里的压力等式是所列高斯反设的必要条件。还没有从这一等式排除反设，也没有去掉可积二荷纪录条件。
