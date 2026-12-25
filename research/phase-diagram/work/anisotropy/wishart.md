# 同一个锚点上所有阶数的复高斯行

**研究推导，待复核。** 使用[严格正定的极限矩阵](nonnull.md#无余项的锚点公式)。原图有限连通，作用为通常的零场铁磁指数。$N=3,4,6$，数域 $\mathbb F$、实维数 $\delta$、$\alpha=N/2$ 和 $z_i$ 沿用该处的记号。三种数域均作同一构造。$o$ 是图中指定的一点。

## 一个随机算子族

有可分 $\mathbb F$ Hilbert 空间上的随机正半定迹类算子 $B_i$，$i\ne o$，每个几乎处处无限秩。把标准独立高斯阵 $G$ 取为无限行、无限列，各实坐标方差 $1/\delta$，独立于这些算子。$G_r$ 是其前 $r$ 行。置
$$
        A_{o,r}=I_r,\qquad A_{i,r}=G_r B_i G_r^*,\qquad
                 A_r(p)=\sum_i p_i A_{i,r}.
$$
高斯型按迹类极限定义。对每个 $r\ge1$ 同时有
$$
    \boxed{\qquad
       \frac{\langle z(p)^r\bar z(q)^r\rangle}{\langle |z_o|^{2r}\rangle}
          =\mathbb E\det A_r(p)\det A_r(q).
            \qquad}                                                 \tag{1}
$$
特别 $T_i=\operatorname{tr}B_i$ 有任意正阶矩。该表示的有限边重数版见[单锚的行积分](../inequality/incidence.md#指定点的行积分)，那里只保证在一侧全部用锚点时无损失。这里的 $B_i$ 不依赖于 $r$。

### 由角落取极限

在[锚点律](nonnull.md#无余项的锚点公式)中先取很大的阶数 $k$，令 $D_i=A_{i,k}/k$，$i\ne o$。这些矩阵在同一酉共轭下不变，左上 $r$ 阶角落乘 $k$ 的律已经固定。特别 $\mathbb E\operatorname{tr}D_i=\mathbb E A_{i,1}$ 一致有界。共同变基使 $D=\sum_{i\ne o}D_i$ 对角、本征值递减；只需任选可测的基，随后用独立的均匀正交基作角落。所有矩阵补零为可数阶。

按每个有限块及迹取联合弱极限，记 $B_i$ 和 $t_i$ 为矩阵和迹读数的极限。紧性来自 $\operatorname{tr}D$ 的一致一阶界，迹有界时所有矩阵元都在紧集。由每个有限块的正性和迹上界得到 $B_i\succeq0$、$\operatorname{tr}B_i\le t_i<\infty$。等价地先在有限支撑列上定义这些矩阵的有界二次型，再按正算子的迹判据得到迹类。

取 $r$ 固定、$k\ge r$。以前 $k$ 列的 $r$ 行标准高斯 $G_{r,k}$ 左乘
$(G_{r,k}G_{r,k}^*/k)^{-1/2}$，就得到均匀正交行的 $\sqrt k$ 倍。该左因子趋于单位阵。对 $l$ 以外的坐标作误差估计，令 $P_l$ 为前 $l$ 维正交投影。由于 $D_i\preceq D$，有
$$
     \|D_i-P_l D_i P_l\|_{\rm HS}^2
       \le2\operatorname{tr}[(I-P_l)D_i^2]
       \le C(\operatorname{tr}D)^2/l .
$$
末步用 $D_i(I-P_l)D_i\preceq (\operatorname{tr}D/l)D_i$，来自 $(I-P_l)D_i(I-P_l)$ 的算子范数。对任意 Hermite 矩阵 $X$，标准高斯给
$$
   \mathbb E_G\|G_{r,k} X G_{r,k}^*-(\operatorname{tr}X) I_r\|_{\rm HS}^2
      \le C_r\operatorname{tr} X^2 .
$$
先对角化再按独立列求和即可。故在迹有界部分可先用有限块代替高斯型并把漏掉的迹乘单位阵补回，随后先放 $k$、再放 $l$。迹超限的概率由一阶矩处理，左因子去掉也不影响弱极限。得到同一个子列对每个 $r$ 给出
$$
                A_{i,r}=a_i I_r+G_r B_i G_r^*,\qquad
                   a_i=t_i-\operatorname{tr}B_i\ge0 .              \tag{2}
$$

### 消去标量部分

对 $i\ne o$，令 $P_r^{(N)}$ 为归一带状球谐，$h_r=\langle P_r^{(N)}(C_{oi})\rangle$。由[在一侧指定一点 (3)](../inequality/anchor.md#一切阶的限制及球谐)中球谐读数的计算和[锚点公式](nonnull.md#无余项的锚点公式)，
$$
                  h_r=\mathbb E\det A_{i,r}\ge\mathbb E a_i^r.
$$
而 $h_r\le C^{r+1}/r!$，直接在点 $i$ 展开全部接触边的共同指数即可。次数低于 $r$ 时与 $P_r^{(N)}$ 正交，其余项用 $|P_r^{(N)}|\le1$ 和总键强上界控制，归一分母有固定正下界。因此 $a_i=0$ 几乎处处。由于每个 $A_{i,r}$ 几乎处处可逆，$B_i$ 有无限秩。取 $r=1$ 再用条件 Jensen 和[矩阵逆矩](nonnull.md#结论)，有 $T_i$ 的一切正阶矩。以上给出 (1)。

## 固定图的三个二阶公式

对 $i,j\ne o$，令
$$
         Q_{ij}=\operatorname{tr}(B_i B_j),\qquad
         g_{ij}=\langle C_{ij}\rangle ,
$$
迹取实部。则
$$
 \boxed{\begin{aligned}
       g_{oi}&=\mathbb E T_i,\\
       g_{ij}&=\mathbb E T_i T_j+(\alpha-1)\mathbb E Q_{ij},\\
       \langle C_{oi} C_{oj}\rangle
                         &=\mathbb E T_i T_j-\tfrac12\mathbb E Q_{ij}.
 \end{aligned}}                                                     \tag{3}
$$
前两式是 (1) 在 $r=1$ 时的高斯二次型公式，因 $2/\delta=\alpha-1$。在 $r=2$ 取 $q=e_o$，对 $p$ 极化，左边为
$$
           \frac{N\langle C_{oi} C_{oj}\rangle-g_{ij}}{N-1},
$$
这由共同旋转平均直接得到。右边给 $\mathbb E(T_i T_j-Q_{ij})$，因为对非负权列 $p$，在 $B=\sum p_i B_i$ 的本征基中有
$$
      \mathbb E_G\det(G_r B G_r^*)= r!\,e_r(B).
$$
每个 $r$ 列子集贡献相应本征值乘积，须乘标准方阵的 Gram 行列式均值 $r!$。可先取有限列再用非负性和迹界。代回得到末式。

同一计算给 $\mathbb E Q_{ij}=2(g_{ij}-\langle C_{oi}C_{oj}\rangle)/(N-1)$，即在 $o$ 定向后的单轴横向二点的两倍。特别，
$$
 \boxed{\qquad
      \operatorname{Cov}(C_{oi},C_{oj})
              =\operatorname{Cov}(T_i,T_j)-\tfrac12\mathbb E Q_{ij}.
       \qquad}                                                      \tag{4}
$$
向量 $T$ 的协方差矩阵相对于 $\mathbb E Q/2$ 在半正定序下有余量。两者的逐项比较则直接就是共端点问题。故目前不能只用压缩表示宣称共端点正关联。

## 同一列的所有球谐

每个 $B_i$ 还有精确约束
$$
 \begin{aligned}
     \sum_{r\ge0}\frac{x^r}{r!}
                   \langle P_r^{(N)}(C_{oi})\rangle
           &=\mathbb E\det(I+x B_i),\\
             \mathbb E\big[\det(G_r B_i G_r^*)^2\big]&=1
                                       \qquad(r\ge1).
 \end{aligned}                                                       \tag{5}
$$
第一式从非负 $x$ 的单调展开得到，再由绝对收敛延拓。第二式是 (1) 在两侧取同一个 $i$。因而所有初等对称式均有
$$
       \mathbb E e_r(B_i)^2\le (r!)^{-2}.
$$
固定 $i$，其任意 $l$ 个最大本征值的乘积的二阶矩也受此上界控制。这仍容许随机的谱形，尚无由此比较两点依赖或有序端点的结论。
