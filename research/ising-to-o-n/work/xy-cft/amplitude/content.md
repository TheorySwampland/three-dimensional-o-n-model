# 大簇罕见时外邻响应集的覆盖

**研究推导，待复核。** 沿用[路径外邻点](entrance.md)中已经给定的路径、余振幅 $p$、访问支撑 $S$、体窗 $f_0$ 及裁剪后的窗 $f$，假设该文 (2) 成立。以下把大簇的条件概率记作
$$
       P=\Pr\bigg(\sum_{i\in A} f_0(i)r_i\ge c a_s/2\bigg).
$$
取 $c$ 为该文 (3) 的常数。记 $U$ 为 $S$ 外与 $S$ 相邻的全体点，要求这些邻接边的边强有固定正下界。给定任意
$$
            \Delta<d\le3,\qquad 0<\xi<1 .
$$
对任意 $\lambda\ge0$ 支于 $U$，定义其浓度
$$
   B_{s,d}(\lambda)=
     \sup_{x,\ 1\le l\le s}(s/l)^d\sum_{j\in Q_l(x)}\lambda_j ,
   \qquad Q_l(x)=\{j:|j-x|_\infty\le l\}.
$$
先只取支撑在直径 $O(s)$ 内的 $\lambda$。有与路径和 $s$ 无关的 $C_{d,\xi}$，使
$$
       \boxed{\quad
       K_{p,h}(f,\lambda)\le C_{d,\xi} a_s^2
                                  B_{s,d}(\lambda) P^\xi .
           \quad}                                                   \tag{1}
$$
因而若 $P$ 很小，则在任意边长 $s$ 的盒中，满足 $K_{p,h}(f,j)\ge b a_s^2$ 的外邻点可以用格盒 $D_\alpha$ 覆盖，且
$$
     \boxed{\quad
    \sum_\alpha\left(\frac{\operatorname{side}(D_\alpha)}s\right)^d
                             \le C_{d,\xi} b^{-1} P^\xi .
           \quad}                                                   \tag{2}
$$
特别地，取 $\Delta<d<1$ 时，每个坐标投影中的这些点至多占 $C b^{-1}P^\xi$ 比例的层。式 (2) 还允许不按层取点。

## 测度型的单簇高矩

先归一 $B_{s,d}(\lambda)=1$。对余图簇 $C$，$W_C=\sum_{i\in C}\lambda_i r'_i$。令 $k\ge4$ 为偶数，且 $k(d-\Delta)>d$。有
$$
             \mathbb E\sum_C W_C^k\le C_{k,d}a_s^k .                \tag{3}
$$
这是[逐层单簇矩](../channel/line.md#分开的标签与一小段内的聚集)对任意分散测度的版本。给出证明以说明阈值中的 $d$。

对直径 $O(s)$ 的支撑，取边长为 $N$ 的整数幂的包含立方体，边长 $l_0\asymp_N s$。逐级向下作 $N^3$ 等分至单点。以 $k$ 个标号的有序抽样说明每层的估计。设母盒 $D$ 边长 $l$，在某簇上记 $m=\sum_{D\cap C}\lambda_i r'_i$，子盒质量为 $m_j$。记 $S_C(D)$ 为抽到的 $k$ 个子盒两两不相邻也不重合的权积和，角相接亦算相邻。若最大 $m_j$ 不到 $m/(54k)$，每次排除前面已取子盒及其全部邻居，仍有至少一半质量。若有大子盒，只计该子盒即可。因此
$$
         m^k\le 2^k S_C(D)+(54k)^k\sum_j m_j^k .
$$
对第一项，任两标签间距至少 $l/N$。用同簇事件的横向 Wick 上界，
$$
     \mathbb E\sum_C S_C(D)\le C_{N,k} a_l^k\lambda(D)^k .
$$
在一层上求和，因 $\sum_D\lambda(D)\le C$，$\max_D\lambda(D)\le C(l/s)^d$，右边总计至多
$C_{N,k,d} a_l^k(l/s)^{d(k-1)}$。特别这里按母盒的**总质量**求和，未付环境维数的盒数。在单点层同样使用 $\sum\lambda_i^k\le C s^{-d(k-1)}$。取 $\Delta<b'<d(1-1/k)$，有 $a_l/a_s\le C(s/l)^{b'}$ 对 $l\le s$ 成立。令 $N$ 足够大使 $(54k)^k N^{k b'-d(k-1)}<1/2$，逐级迭代即得 (3)。最初的 $l>s$ 至多固定多级，常数允许依赖 $N$。

## 回到接合事件

任取每个 $j\in U$ 的一个邻点 $x(j)\in S$，以 $\lambda_j$ 作为这条邻接边的权。由[接合证明的 (6)](entrance.md#接到原路只剩一个截断)，
$$
   c_4 K_{p,h}(f,\lambda)\le
        \mathbb E\left[\mathbf1_{\{\text{大簇}\}}
          \max_C W_C \sum_{C:F_C\ge c a_s}F_C\right]
        \le \frac1{ca_s}\mathbb E[\mathbf1_{\{\text{大簇}\}}
                                     V\max_C W_C],
$$
其中 $V=\sum_C F_C^2$，$V/a_s^2$ 有各固定阶的一致矩。取 $k$ 足够大使 $1/k<1-\xi$，用 (3) 和三因子 Hölder，得 (1)。

对高响应集合取一个边长在 $[s,2s)$ 的二进包含盒，沿其子树计算使覆盖代价最小的值。每个节点代价取本盒的 $(l/s)^d$ 及各子代价之和两者的较小者，空叶代价为零。令根质量为最小代价，逐层向下分配，任何子盒不超过其代价。这是可行的，因为子代价之和至少为母代价。所得叶测度支于高响应集合，任一格盒被有界多个直径同阶的树盒覆盖，故 $B_{s,d}$ 有常数上界。将 (1) 用于这份测度，得 (2)。

## 允许多个入口层次

取裸线 $\ell$，在 $U$ 上用[首次击中权](entrance.md#首次进入的核)
$$
             \lambda_j=\sum_{x\in S}J_{jx}G(x,\ell).
$$
若 $K_h(f,\ell)\ge b a_s^2$，将 $\lambda$ 切成任意有限个非负子表 $\lambda^{(l)}$，每个的直径至多 $C s$。由 (1) 和首次击中，
$$
             P\ \ge\
       \left(\frac{b}{C_{d,\xi}\sum_l B_{s,d}(\lambda^{(l)})}
                                                     \right)^{1/\xi}. \tag{4}
$$
更一般地，可先在每个块中按树形覆盖选择不同的阈值。若 $P\to0$，(2) 迫使外邻点中存在大响应的部分在每个宏观窗内都有小的 $d$ 维覆盖代价。稠密路径的首次击中权仍可能集中，这时 (4) 不能给固定正常数。识别这种集中与余图近似保留整个体窗方差是否相容，仍是问题。
