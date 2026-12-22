# 从圆周的对角下界到任意有限分量数

有限简单铁磁图，$2\le N<\infty$，单位球面自旋，非负场 $h_i X_i$，$Y$ 为固定横轴。写
$$
  m_i=\mu X_i,\quad M_{ij}=\mu(X_iX_j-Y_iY_j),\qquad
  D=mm^{\mathsf T}-M
    =\mu(YY^{\mathsf T})-\operatorname{Cov}_\mu(X).
$$
每个 $i$ 在一组独立点 $S$ 内时，假设该点和其所有邻点度数、边强及场强有共同上界，从 $i$ 发出的非零普通边强有共同正下界。以下为研究证明，待复核。

## 结论

常数只依赖这些局部界及 $N$，对任意全图实向量 $v$，
$$
      \boxed{\qquad v^{\mathsf T}D v
                     \ge c\sum_{i\in S}M_{ii}v_i^2 .\qquad}           \tag{1}
$$
若全图满足相同局部限制，则按有界度数作顶点着色，再对各独立集平均即可在右侧取全部顶点。特别地可用 $m_i^4$ 替换 $M_{ii}$，见[条件整数荷 (2)](../../embedding/charge-axis.md#整数电荷的二次幂下界)及 Jensen。

$N=2$ 已由[闭迹上的局部微分](diagonal.md)给出。高维时，将圆周上的 $D$ 直接平均会多出一个条件磁化的协方差。下面用平方恒等式的其它两项支付这部分。

## 一　补回条件均值的起伏

设 $N\ge3$。用 $z$ 表示 $XY$ 以外的投影，$r_i=\sqrt{1-|z_i|^2}$，加帽表示给定 $z$ 后的条件量，保留实际半径。条件圆周的边强、场强为 $J_{ij}r_ir_j,h_i r_i$。先取全图严格正场，最后再由连续性去掉。对光滑 $\psi(z)$，置
$$
   w_i=\partial_i\psi,\quad
   g_i=\operatorname{div}_i w_i+\sum_j J_{ij}(w_i-w_j)\cdot z_j .
$$
有
$$
 \begin{aligned}
 v^{\mathsf T}D v=\inf_{\psi}\mathbb E\bigg[&
       (v+g)^{\mathsf T}\widehat D(v+g)
       +\sum_i h_i\widehat m_i |w_i|^2\\
       &+\sum_{i<j}J_{ij}\widehat M_{ij}|w_i-w_j|^2
               +\sum_{ij}\widehat M_{ij}\|\partial_i w_j\|_{\rm HS}^2
                                     \bigg] .                        \tag{2}
 \end{aligned}
$$
这是[有符号轴向读数的变分式 (4)](../center/mixed.md#余量的变分式)在隐去一整平面时的写法。确实由[投影分部 (6)](../../center-kernel/projection.md#二两个分部积分式)，对 $\mathcal L\psi=\sum_i h_i z_i\cdot w_i-\widehat m^{\mathsf T}g$ 有
$\mathbb E[(v^{\mathsf T}\widehat m)\mathcal L\psi]=-\mathbb E[v^{\mathsf T}\widehat D g]$。用同文 (7)，右侧取下确界前正是
$$
      v^{\mathsf T}D v+
               \operatorname{Var}(v^{\mathsf T}\widehat m-\mathcal L\psi),
$$
因为 $D=\mathbb E\widehat D-\operatorname{Cov}(\widehat m)$。像稠密性证明 (2)。

## 二　在局部保留半径

记 $A_i$ 为 $i$ 与全部邻点的 $r$ 都至少为 $1/2$ 的事件。给定 $z$，在 $\{i\in S:A_i\}$ 上应用圆周的对角下界，可将 (2) 第一项从下估为
$$
             c_1\sum_{i\in S}\mathbf1_{A_i}
                                   \widehat M_{ii}(v_i+g_i)^2 .
$$
在 $A_i$ 上，对每个普通邻点 $j$ 还有
$$
             \widehat M_{ij}\ge c_2\widehat M_{ii}.                   \tag{3}
$$
确实在条件图把场接至一个额外点 $o$，两项除去各自半径因子后分别为 $i+j-2o$ 和 $2i-2o$ 的整数荷矩。对边 $ij$ 用[一次局部移荷 (3)](../../embedding/energy.md#有界电荷的局部换位)即可。这里只要求这条边的有效强度离零。

因 $|g_i|^2\le C(\|\partial_i w_i\|_{\rm HS}^2+\sum_{j\sim i}|w_i-w_j|^2)$，由 (3)、(2) 的最后两项和独立集条件，便有
$$
            v^{\mathsf T}D v
                  \ge c_3 \sum_{i\in S} v_i^2
                              \mathbb E[\mathbf1_{A_i}\widehat M_{ii}].
                                                                         \tag{4}
$$
这里 $v$ 可在 $S$ 外任意取值，因此 (4) 是全矩阵的下界。

最后在 $\widehat M_{ii}$ 乘投影边缘的未归一化积分里，条件圆周配分约掉。给定投影长度后，余 $N-2$ 个方向是独立于该圆周的球面图。在 $i$ 及邻点处改变这些长度，余图方向配分至多相差固定倍数，因为接触这些点的边总强有界。圆周分子是有效边、场强的非负系数级数，乘回端点半径平方后仍随各 $r_k$ 不减。故固定其它点的半径后，以独立先验对上述局部半径用递增函数正关联，可保留 $A_i$ 的先验概率乘固定正因子。即
$$
          \mathbb E[\mathbf1_{A_i}\widehat M_{ii}]
                   \ge c_4\mathbb E\widehat M_{ii}=c_4 M_{ii}.
$$
代入 (4) 即得 (1)。全程对场强只用了局部上界。
