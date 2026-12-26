# 两条不交自避路的联合权与升维损失

研究推导，待复核。有限无场铁磁图，全部整数 $N\ge2$。用[随机禁配图](../inequality/polygon.md)的 $W(D)$，令 $w(P)=\prod_{ab\in P}(J_{ab}/N)$，空路权为一。以下 $P:i\to j$ 一律是自避路，端点相同时只含长度零。写
$$
     L_{ij;pq}=\sum_{\substack{P:i\to j,\ Q:p\to q\\
                                V(P)\cap V(Q)=\varnothing}}
              w(P)w(Q)W(V(P)\cup V(Q)).
$$
$G_{ij}$、$\Gamma$、$G^\star_{ij}$、$n_{ij}$ 同[两阶收缩](collision.md)。这里不需要关联矩阵。

## 真实温度的等式

对每个 $i,j$，
$$
 \boxed{\quad
   \Gamma(G^\star_{ij}-G_{ij})
     =\frac{N(N+2)}8 n_{ij}
       +\sum_{p,q}\big(L_{ij;pq}-L_{ip;jq}-G_{ij}G_{pq}\big) .
     \quad}                                                        \tag{1}
$$
并且逐项有
$$
        0\le L_{ip;jq}\le N^2\langle X_i X_p Y_jY_q\rangle ,
          \qquad \sum_{p,q} L_{ip;jq}\le \frac{N^2}8 n_{ij}.         \tag{2}
$$
可同时保留一条完整开迹和另一条路的擦圈结果。用[正交标签](access.md#同一份带标签的配对图)，
$$
       \mathcal A_{ij}[\eta\text{ 碰到 }\sigma
                                    \text{ 的依次擦圈路}]
          =\frac{n_{ij}}8-\frac1{N^2}\sum_{p,q}L_{ip;jq}.
                                                                    \tag{3}
$$
故这里可不预先指定触点。该事件包含[碰到任一固定端](access.md#两个不花额外距离的接触)的两种事件。

三维最近邻偶周期、$i\sim j$ 时，(1) 左侧是 $\chi_L'/3$，而两项 (2) 及 (1) 首项都已有 $O(\chi_L^2)$ 的上界。因此一次倒数的正向粗界等价于
$$
    \sum_{p,q} L_{ij;pq}\ \le\ \Gamma G_{ij}+O(\chi_L^2).
                                                                    \tag{4}
$$
右侧的 $\Gamma G_{ij}$ 可用两条独立自避路展开。因此一个较强的充分条件是对不交路点集有 $W(D\cup E)\le W(D)W(E)$，这时 (1) 直接给 $\chi_L'/(3\chi_L^2)\le (N+2)/N$。但下面给出该乘积条件在一般铁磁图上的反例，第一条路甚至只需一条真键。

## 一条路擦圈，另一条避开它

沿用[主子式的变换 (3)](../inequality/erase.md#主子式的变换)中的 $r,U,\alpha,B,M,R,F,\Delta_D$。固定四枚标签，先将各分量乘 $\sqrt{r_x}$。则 $U(r)\langle X_i X_j Y_pY_q\rangle$ 的变换为 $F R_{ij}R_{pq}/4$。这是两根正交高斯轴独立，单轴协方差为 $R/2$。此式保留每条开迹的实际步列时，两份 $R$ 正是两列游走各自的权。确实在实球面配对中先走两条带标签路径，余下一份无标签配分。若在某点的总访问为 $l$，余图还有 $b$ 次配对，径向逆变换相对空路径给出的 $(\alpha)_b/(\alpha)_{b+l}$ 恰是单点分母比中升阶乘的部分。每个普通步给 $J/2$，两条路径再合计给 $1/4$，正好给出单点分母中二的幂。各边标签的编号选择和阶乘消去相同。

将 $i\to j$ 路按行进次序擦圈，得到 $P$，点集为 $D$。要求另一条完整路避开 $D$，在删去 $D$ 的图中再擦圈，得到 $Q$，点集为 $E$。按同一[擦圈公式](../inequality/erase.md#完整路与擦圈)，这两组步列和除去所留自避路的边权后正给
$$
                       \Delta_D\Delta_E^{\setminus D}
                          =\Delta_{D\cup E}.
$$
变换取逆到 $r=\mathbf1$，除以配分再乘 $N^2$，由 $N^2/4=\alpha^2$ 正得 $L_{ij;pq}$。这已经证明 (2)，因为 $\sum_{p,q}\langle X_i X_p Y_jY_q\rangle=n_{ij}/8$。

另一方面
$$
  R_{ij}R_{pq}-R_{ip}R_{jq}
       =\frac{[uv]\det(M-u e_j e_i^{\mathsf T}
                            -v e_p e_q^{\mathsf T})}{\det M}.
$$
$e_x$ 为点指标向量。按排列展开，含两条指定弧的不同圈给正号，同一圈给负号。去掉这两条弧，前者留下 $i\to j,\ q\to p$，后者留下 $i\to p,\ q\to j$，各为不交自避路。余点的主子式除以 $\det M$ 正是 $\Delta_{D\cup E}$。同一起点或同一终点导致两行或两列重叠时，行列式系数及两份不交路和都为零。其余重合允许产生零步路。因此
$$
       N^2\big(\langle X_i X_j Y_pY_q\rangle
                   -\langle X_i X_p Y_jY_q\rangle\big)
                           = L_{ij;pq}-L_{ip;jq}.
$$
取和后减去已算的避开事件即得 (3)，再用[正交标签恒等式](access.md#另选附加箭时的精确式)得到 (1)。

## 乘积条件的障碍

取两张不相交的有限铁磁图 $D,E$，在它们之间加耦合矩阵 $\lambda f g^{\mathsf T}$，$f,g$ 为各自的非负窗，$\lambda\downarrow0$。点集也记为 $D,E$，没有其它点。令 $M=N+2$，这节中 $M$ 只表示分量数。用各块不连跨边时的点积二点阵记
$$
       A_a=f^{\mathsf T}G_a^D f,\qquad B_a=g^{\mathsf T}G_a^E g
                            \qquad (a=N,M).
$$
则
$$
 \boxed{\quad
   \log\frac{W(D\cup E)}{W(D)W(E)}
      =\frac{\lambda^2}{2N}
          \left((A_N-A_M)(B_N-B_M)-\frac2M A_M B_M\right)
             +O(\lambda^4).
       \quad}                                                       \tag{5}
$$
确实由[只在最后一步升维 (6)](../inequality/polygon.md#只在最后一步升维)，全块升维是整个 $M$ 分量配分，$D$ 单独升维则先用 $N$ 分量积分 $E$。后一次计算中，跨边二阶项在 $E$ 上给 $B_N/N$ 乘 $D$ 中的平方模，在 $D$ 上再取 $M$ 分量平均给 $A_M$。因此四份配分的对数在零点的二阶导数为 $A_M B_M/M,A_N B_N/N,A_M B_N/N,A_N B_M/N$，取相应的和差得 (5)。跨边次数为偶数，级数在原点附近绝对收敛。

令 $D$ 仅为一条正边，$f$ 取两端全一。取充分小的正边强，则 $A_N>A_M$，因为单边点积均值的首项是边强除以分量数。$E$ 取深度 $l$、分枝数 $b$ 的齐次树，$g$ 取叶点指标。每边选同一个固定小正耦合，记 $a$ 分量的单边点积为 $u_a$，有 $u_N>u_M>0$。逐叶积分给树上二点恰为 $u_a$ 的距离次幂，所以
$$
       B_a=b^l\left[1+\frac{b-1}b\sum_{d=1}^l (b u_a^2)^d\right].
$$
取整数 $b$ 使 $b u_M^2>1$，再增大有限深度，即可使 $B_N/B_M$ 任意大。这样 (5) 的二阶系数严格为正。此时仍可在 $E$ 中补入充分小的正边强，使它有一条遍历全部点的自避路，并保持严格正号。最后选充分小的 $\lambda>0$，得到两个不交自避路点集的反例。这个例子使用分枝树及非局部跨边，没有判断三维最近邻周期的加权式 (4)。

若只看更强的 $\log W$ 次模性，连四个点也已有障碍。取四边形，四条边强均为 $t>0$，$i,j$ 为相对两点。用 $K_S$ 表示[主子式变换](../inequality/erase.md#主子式的变换)中的函数，令 $A=V\setminus\{i,j\}$。有
$$
   K_V=U_{\alpha+1},\quad
   K_{V\setminus i}=\partial_{r_i}U_{\alpha+1},\quad
   K_A=\partial_{r_i}\partial_{r_j}U_{\alpha+1}.
$$
最后一式用 $B_{ij}=0$。这些式子由变换上余下的主子式直接得到，因 $U_{\alpha+1}$ 含 $\prod r_x^\alpha$ 没有边界项。在 $r=\mathbf1$ 处，次模性将要求 $\partial_{r_i}\partial_{r_j}\log U_{\alpha+1}\le0$。该导数的首项却是 $t^4/M^3$。事实上去掉四圈时，四次及以下的对数展开只剩各单边自身的偶幂，因为每个真子图都是森林，单边项没有同时含 $i,j$ 的。四圈各取一次的球面积分为 $1/M^3$，它在四个平方半径上各含一次幂。
