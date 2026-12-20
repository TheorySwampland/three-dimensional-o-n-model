# 任意割上的正臂下界与平移耦合的流

取[单臂平移](gap.md)的真实三维自由柱和 $k=2i$，其中 $1\le i$、$k<L$。原柱为 $P$，向正向延长 $k$ 步为 $Q$，原柱向正向平移 $k$ 步为 $P'$。任取
$$
        k\le a<b\le L,\qquad
        D=\Lambda\times[a,b],\qquad
        B_j=\Lambda\times\{j\}.
$$
本页 $B_j$ 只表示横层的点集。取 $P$ 和 $P'$ 在 $D$ 上的任意耦合，记
$$
       d_x=s_x-s'_x,\quad u_x=\mathbb E|d_x|^2,\qquad
       c_{xy}=\beta\left(\sqrt{u_xu_y}+\mathbb E[d_x\cdot d_y]\right)
                       \quad(x,y\text{ 是 }D\text{ 内的邻点}).
$$
这些数既可依赖位置也可依赖所选耦合。由 Cauchy，$0\le c_{xy}\le8\beta$。

## 一　流的存在

**定理。** 在 $D$ 的原格边上，存在从 $B_a$ 到 $B_b$ 的流，满足
$$
  \boxed{\quad
     |\theta_{xy}|\le c_{xy},\qquad
        \operatorname{val}(\theta)\ge k(M_{a,k}-V_0)
                                      \ge k(R_i-V_0) .
  \quad}                                                             \tag{1}
$$
可取为有限条简单路上的非负质量之和，各边不计方向的总质量也不超过 $c_{xy}$。这里 $M_{a,k}=k^{-1}p_a\log(a_a/a_{a-k})$ 是[多步端面位移](shift.md#三偶数步的移动)，$a_t$ 表示端向量。此结论不需要对路径本身作任何随机流表示。

**证明。** 取任意 $S\subset D$ 使 $B_a\subset S$，$B_b\subset D\setminus S$。将每条跨割边 $x\in S,y\notin S$ 都作独立正高斯分解，给定实自旋后记录
$$
         Z_{xy}=\sqrt\beta(t_{xy}s_x+t_{xy}^{-1}s_y)+G_{xy},
               \qquad t_{xy}>0
$$
其中各 $G_{xy}$ 为独立标准高斯。用两个指数因子的[正分解](latent.md#二高斯分解和平方输运)可知，给定全部 $Z$ 后，割的两侧条件独立。事实上把 $a$ 以前的整段放在 $S$ 侧，$b$ 以后的整段放在另一侧，删掉的相接边只有这些跨割边。故在 $P,Q$ 中，$B_a$ 给定 $Z$ 后的条件律相同。

因此
$$
       D(P_Z\Vert Q_Z)\ge k M_{a,k}
                        +\log(Z_{2L+k}/Z_{2L}),\qquad
       D(P'_D\Vert Q_D)\le k V_0+\log(Z_{2L+k}/Z_{2L}).
$$
第一式用原柱和加长柱在 $B_a$ 上的比，第二式仍只依赖 $B_a$，见[单臂比较 (2)、(3)](gap.md#一由条件核的相对熵比较输运)。把两边实样本按已给耦合联合，用第一边的条件核生成全部 $Z$，再连同第二边实样本对照 $Q$ 的同样联合律。投影及条件相对熵的凸性如该文给出
$$
        k(M_{a,k}-V_0)\le
          \tfrac\beta2\sum_{x\in S,\,y\notin S,\,x\sim y}
                    \mathbb E |t_{xy}d_x+t_{xy}^{-1}d_y|^2.
$$
每条边分别取正参数的下确界即得该割的容量至少为 $k(M_{a,k}-V_0)$。若某端 $u$ 为零，参数趋向零或无穷，结论仍成立。有限图最大流最小割定理给 (1)，抵消反向流、去圈后作路径分解，得到最后的断言。

例如，若中心有非消失的固定受控插入差，则当 $i$ 充分大时，(1) 的值至少为 $c k\log k$，见[所有层距的下界](band.md#一结论)。边容量的一致上界又意味着在 $c_{xy}>0$ 的子图上，至少有 $c' k\log k$ 条边不交的贯穿路。若 $k$ 与 $L$ 同阶，每个允许的割至少要有 $c''L\log L$ 条边有正容量。这只是正容量的计数，若要得到有效量级须使用 (1) 中的实际大小。

## 二　任意格点权

取 $r_x\ge0$，记 $d_r$ 为从 $B_a$ 至 $B_b$ 的路上 $\sum r_x$ 的最小值，包含两端。由 (1) 可以得到
$$
 \boxed{\qquad
       \sum_{x\in D}r_x\sqrt{u_x}
              \ \ge\ \frac{d_r}{24\beta}\, k(M_{a,k}-V_0) .
 \qquad}                                                             \tag{2}
$$
事实上每条边有 $c_{xy}\le2\beta\sqrt{u_xu_y}\le4\beta\sqrt{u_x}$，每个点至多接六条边。每条贯穿路至少花费 $d_r$，按路径质量求和即得。

若 $r$ 在相邻点间的比有上界 $C_0$，则也有
$$
      \sum_{x\in D}r_x u_x
             \ge\frac{d_r}{6\beta(1+C_0)}\,k(M_{a,k}-V_0).          \tag{3}
$$
这里要求 $r_x\le C_0r_y$ 在每个有向邻点对上成立。用 $c_{xy}\le\beta(u_x+u_y)$，每条边在两端至多花费
$\beta(r_x+r_y)(u_x+u_y)\le\beta(1+C_0)(r_xu_x+r_yu_y)$，再求和即可。以上为同一份耦合产生的全部点权下界，不是各个格点单独输运距离的和。

## 三　整张割的矩阵估计

同一个割还能不按边分别取参数。将跨割相互作用写为 $\beta s_S^{\mathsf T}K s_{D\setminus S}$，故 $K$ 是跨割邻接矩阵张 $I_N$。记
$$
      A=\mathbb E[d_S d_S^{\mathsf T}],\quad
      B=\mathbb E[d_{D\setminus S}d_{D\setminus S}^{\mathsf T}].
$$
则
$$
  \boxed{\quad
      k(M_{a,k}-V_0)\le
       \beta\left(\|A^{1/2}K B^{1/2}\|_1
                       +\mathbb E[d_S^{\mathsf T}K d_{D\setminus S}]\right),
  \quad}                                                              \tag{4}
$$
其中 $\|\cdot\|_1$ 为奇异值之和。取任意可逆 $C$ 作用在 $S$ 的坐标上，将整割的记录换成
$$
             \sqrt\beta(C s_S+C^{-\mathsf T}K s_{D\setminus S})+G .
$$
高斯积分仍恰好给出跨割作用。第一节参数优化以前的右端变成对应均值差的平方期望的一半。按[二阶矩的矩阵优化](latent.md#三按耦合的二阶矩选取矩阵)，只需把其中 $B$ 换成 $K B K^{\mathsf T}$，即得 (4)。逐边版本方便给出流，整割版本还保留同侧各点之间的相关。

这些结论使用的是在两个不同位置观察同一根真实柱得到的两份边缘。它们排除只在少量相互断开的点集上改变样本的耦合，仍未构造违反这些下界的耦合。
