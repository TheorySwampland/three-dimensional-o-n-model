# 用一枚圈的三个切口给非线性本征值作下界

**有限图推导，待复核。** 任一有限零场铁磁 XY 图，实际平方振幅 $a_i>0$ 任给。$z_i=\sqrt{a_i}\,e^{\mathrm i\theta_i}$，$G_{ij}=\langle z_i\bar z_j\rangle$。采用[一访型](minimum.md)及[实际时间普通桥](../traceaxis/active.md#普通链的绝对时间)的规范。先假设图连通，用非空顶点集 $D$ 作检测区，所有矩阵下标均取在 $D$，两点和路径仍在整个图上读。

## 非线性映射

对支在 $D$ 上的非负窗 $f\ne0$，写
$$
       P_i(f)=V(i,f)=(G f)_i,\qquad
       B_i(f,g)=\tfrac12\langle z_i^2\bar z_f\bar z_g\rangle,\qquad
       T_i(f)=B_i(f,f)/P_i(f).
$$
设 $T(0)=0$。对实窗，$B_i$ 在 $\ker P_i$ 上半负，见[一访的矩阵](../traceaxis/active.md#一访的矩阵)。故 $T$ 是一次齐次、每个分量为凹函数、序保持的映射。事实上二阶方向导数为
$$
     \partial_h^2 T_i(f)=
                 \frac2{P_i(f)}B_i\left(h-\frac{P_i(h)}{P_i(f)}f,
                                         h-\frac{P_i(h)}{P_i(f)}f\right)
                                    \le0 .
$$
以 $A^f=DT(f)$ 表一阶导数，
$$
           A^f_{ij}=
               \frac{2 B_i(j,f)-T_i(f)G_{ij}}{P_i(f)}
                                \ge\frac{B_i(j,j)}{G_{ij}}>0 .       \tag{1}
$$
末式即切平面在 $e_j$ 的值不小于 $T_i(e_j)$。连通性保证严格正。令 $\lambda$ 表 $T$ 的正本征值，则
$$
          \lambda=\inf_{v>0}\max_{i\in D}\frac{T_i(v)}{v_i}.
$$
用 $T$ 除以各分量的和，在非负概率单纯形上应用 Brouwer 得到严格正的本征向量。以任意 $v>0$ 从上方按倍数刚好罩住该向量，按序保持性在相等处比较即得公式及本征值唯一性。

对任何非负窗 $g$，即便不支在 $D$，有
$$
       V(T(f),g)\le 2B_D(f,g),\qquad V(T(f),f)=B_D(f,f).
$$
第一项由 (1) 中一阶导数的非负性，同一证明允许 $g$ 在检测区外。特别若 $T(f)=\lambda f$，则对任意非负的弱端 $w$，
$$
               \int T^\gamma(D)\,d\mu_{w,f}(\gamma)
                             \ge \tfrac{\lambda}{2} V(w,f).          \tag{2}
$$
这里 $T^\gamma$ 表路径实际时间，$T(f)$ 专指上文的映射。

即使本征窗高度没有上界，按磁范数 $\|f\|_V=\sqrt{V(f,f)}$ 仍有
$$
        \|T(f)\|_V\le C \sqrt{K(D,D)}\,\|f\|_V,\qquad
                 K(D,D)=\left\langle\left|\sum_{i\in D}z_i^2
                                              \right|^2\right\rangle .
                                                                    \tag{3}
$$
确实 $|B_D(f,g)|\le C\sqrt{K(D,D)}\|f\|_V\|g\|_V$，用 Cauchy、Hölder 及磁窗四阶界。取 $g=T(f)$ 即可。若 $\|f\|_V=1$ 而 $B_D(f,f)\gtrsim\sqrt{K(D,D)}$，则 $\|T(f)\|_V$ 也有同阶下界。以上有限图的代数在任意 $N\ge2$ 上都成立。

## 计算同圈的费用

记
$$
        L_{ijk}=\|\Pi_{ij,jk,ki}^{a}\|,\qquad
         M_3=\sum_{i,j,k\in D} L_{ijk},
$$
三条指定配对普通桥按共同扣量读出，只除一次原图配分，单桥按 $G$ 计质量。$L_{ijk}$ 对三个标记完全对称。则
$$
      \boxed{\qquad
               \lambda\ge\frac{M_3}{6\operatorname{Tr}G_D^2},
            \qquad \operatorname{Tr}G_D^2=\sum_{i,j\in D}G_{ij}^2 .
            \qquad}                                                \tag{4}
$$
由三条桥接回同一条根闭迹，亦可写
$$
  2\sum_{j,k\in E} L_{ijk}
           =\int T^\gamma(E)^2\,d\mu^a_{ii}(\gamma),\qquad
    \int T^\gamma(E)\,d\mu^a_{ii}(\gamma)
            =\tfrac12\sum_{j\in E}\langle z_i^2\bar z_j^2\rangle .
                                                                    \tag{5}
$$
第一式按闭迹的真实时间先后切两次。即使两次在同一格点的同一次停留，停留的有序分割也给出同一式。特别若 $C,E\subset D$，置
$K(C,E)=\sum_{i\in C,j\in E}\langle z_i^2\bar z_j^2\rangle$，则
$$
     M_3\ge\frac{K(C,E)^2}
                         {8\sum_{i\in C}\mu^a_{ii}\{T^\gamma(E)>0\}} .
                                                                    \tag{6}
$$
这是在各根闭迹的和上用 Cauchy。若两块互离，(6) 的分母只计确实触及另一块的根闭迹。

### 一个混合方向的点态上界

固定任一 $v>0$，写 $A=A^v$。有
$$
                     B_k(i,j)\le G_{ki} A_{kj}+G_{kj} A_{ki}.       \tag{7}
$$
为证，对 $\ker P_k$ 上的型 $-B_k$ 用半正定内积。置
$$
               d_i=e_i/G_{ki}-v/P_k(v).
$$
由 (1) 有
$$
     \frac{A_{ki}}{G_{ki}}
                =\frac{B_k(i,i)}{G_{ki}^2}-B_k(d_i,d_i).
$$
另一方面
$$
     \frac{2 B_k(i,j)}{G_{ki}G_{kj}}
         =\frac{B_k(i,i)}{G_{ki}^2}+\frac{B_k(j,j)}{G_{kj}^2}
                                      -B_k(d_i-d_j,d_i-d_j).
$$
最后一项不超过 $-2B_k(d_i,d_i)-2B_k(d_j,d_j)$。丢去两项非负对角费用的一半即得 (7)。

### 选择三个位置中的一个

把 $i\to k\to j$ 两条路先读，所得质量是 $B_k(i,j)$。在剩余角图上从 $j$ 到 $i$ 的普通桥质量至多 $G_{ij}$，因为半径和耦合只减小，用[角度 Ginibre 比较](../../os/vector/cluster.md#振幅单调差与正链权)。因此
$$
                         L_{ijk}\le G_{ij} B_k(i,j).                \tag{8}
$$
这里是证明 (4) 唯一用到 XY 而非一般球面的地方。

令 $w_k=(\sum_{i\in D}G_{ki}^2)^{1/2}$。对每个三元组选 $v_k/w_k$ 最小的位置作为 $k$，平局可重复计。由对称性及 (7)–(8)，
$$
 \begin{aligned}
     M_3
       &\le 6 \sum_{k\in D}\sum_{j:\ v_j/w_j\ge v_k/w_k}
                          A_{kj}\sum_{i\in D} G_{ki}G_{ij}\\
       &\le 6\sum_k\sum_{j:\ v_j/w_j\ge v_k/w_k}
                                              A_{kj}w_k w_j\\
       &\le 6\sum_k\frac{w_k^2}{v_k}\sum_j A_{kj}v_j
        =6\sum_k w_k^2\frac{T_k(v)}{v_k}.
 \end{aligned}
$$
第二行用普通 Cauchy，第三行只用排序。对 $v$ 优化得到 (4)。

特别，当两块的二荷和 $\gtrsim m^2$、跨块根闭迹总质量 $\lesssim m$，且 $\operatorname{Tr}G_D^2\lesssim m^2$，就有 $\lambda\asymp m$。上界用 (3) 和 $K(D,D)\le 4\operatorname{Tr}G_D^2$。这三个输入需在同一张图上成立。式 (4) 尚未把普通二点的平方迹换成二荷和，也没有给本征窗在空间各部位的高度下界。
