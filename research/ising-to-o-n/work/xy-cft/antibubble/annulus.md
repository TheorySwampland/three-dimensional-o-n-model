# 实际交点的四条分支在每个内环带的时间

**研究推导，待复核。** 取[交点的四条分支](affinity.md)，三维最近邻临界自由 XY，假设[非零全格距磁场极限](../normalization.md)。齐次正场满足
$$
 c_*a_s\le m\le\epsilon_0 a_s,\qquad U=\langle z_x^2\rangle_h\asymp b_s,
       \qquad g_r=a_r^2,\quad d_r=b_r/g_r,\quad X_r=r^3g_r .
$$
这里 $a_r^2,b_r^2$ 是普通、二荷零场二点的轴值，$c_*>0$ 固定，$\epsilon_0$ 充分小，$U$ 用[整层定标](../arm/calibrate.md#一张平移不变层)。大环面上以 $x$ 为交点按实际两迹接合权取样，沿拆出的四条分支各至首次到场端为止，记 $T_i$ 为其在 $i\ne x$ 的总时间，$\mathbb E_x$ 见[接合与补配](affinity.md#从有场开迹到自由幽灵点)。

有固定 $c_0>0$，令 $r=|i-x|_\infty$。则
$$
 \boxed{\qquad c g_r\le\liminf_{\rm vol}\mathbb E_x T_i
                \le\limsup_{\rm vol}\mathbb E_x T_i\le C g_r,
                         \qquad 1\le r\le c_0s .\qquad}            \tag{1}
$$
令 $D_r$ 为 $r/2<|i-x|_\infty\le r$ 上 $T_i$ 的和，有
$$
 \boxed{\quad
    \limsup_{\rm vol}\mathbb E_x D_r^2\lesssim X_r^2,\qquad
    \liminf_{\rm vol}\mathbb P_x\{D_r\ge c X_r\}\ge c>0 ,
                         \qquad 1\le r\le c_0s .
        \quad}                                                      \tag{2}
$$
常数均不依赖 $s/r$。下文在固定 $h,s$ 后送体积，磁矩读[齐次场的周期极限](../conductance/frequency.md#扣除场端的电阻)，对配对积分只取所需方向的上下极限。

## 两层背景的有向核

场的共同自由点记作 $\star$，$C(A)$ 是增广图零场磁矩。令 $B=x-\star,\ P=2B$，置
$$
       K_{ij}=C(P+i-j)/U,\qquad G_{ij}=C(i-j).
$$
对 $1\le |i-x|_\infty, |j-x|_\infty\le s$，记相应半径为 $r_i,r_j$。有
$$
 \begin{aligned}
      K_{ij} K_{ji}&\ge G_{ij}^2,\\
      K_{ij}&\le G_{ij}
                 +G_{xj}+C b_{r_j}/d_{r_i},\\
      K_{ij}&\lesssim g_{r_j}d_{r_j}/d_{r_i}
                        &&(r_i\le c_1 r_j).
 \end{aligned}                                                       \tag{3}
$$
首式是[任意背景的到访下界 (1)](../../infrared/charged.md#条件下界)，在该式取开迹两端均为 $i$。第二式在 $B$ 上作[两腿交换](../separated/erasure.md#同一行的二次变差由-wick-缺损控制)，
$$
      m C(P+i-j)
        \le U C(B+i-j)+C(2x-j-\star) C(x+i-2\star).
$$
首项的 $C(B+i-j)$ 按普通 Wick 至多 $m(G_{ij}+G_{xj})$，余项用[同号二点及普通腿 (1)](split.md#先保留实际同点值)。末式直接由[小目标中的两种裂距](../pressure/visit.md#在小窗保留原半径的荷比)，其证明给出 $C(P+i-j)\lesssim U g_{r_j} d_{r_j}/d_{r_i}$，可将该文尺度取 $s(m)$。

## 在根圈的另一处读到不对称

取 $r_i=r$，$R=Lr$，其中 $L$ 为充分大固定整数，$2R\le s$。令 $E$ 为 $R\le |j-x|_\infty\le 2R$ 的位置，$w$ 为 $E$ 上均匀概率。则
$$
       K_{ij}\le G_{ij}/2,\quad
       K_{ij}K_{ji}\gtrsim g_R^2,\quad
       K_{ij}+K_{ji}\lesssim_L g_R .
$$
这由 (3)、$G_{ij}\gtrsim g_R$ 及 $d_R/d_r\lesssim L^{-\alpha}$，$0<\alpha<D_2-2\Delta$。于是
$$
         \sum_j w_j\min(K_{ij},K_{ji})|K_{ij}-K_{ji}|
                            \gtrsim g_R^2.                           \tag{4}
$$
对背景 $P$ 从 $i$ 开到 $i$ 的根圈，记 $\tau_j$ 为其在 $j$ 的绝对时间。由[任意背景两访](../../switch/background.md#定理)将两枚时间上界为访问指示，得到
$$
 \begin{aligned}
      \int\left(\sum_j w_j\tau_j\right)^2 d\mu_i^P
           &\le 4\sum_{j,k}w_j w_k K_{ij} K_{jk} K_{ki}
             \lesssim_L g_R^3 .
 \end{aligned}                                                       \tag{5}
$$
这里 $K_{jk}\lesssim G_\infty(j,k)+g_R$，用 (3) 第二式及带场普通二点上界，平均至多 $C g_R$。

在 $P,P$ 两份物理荷下先补配 $\star$，记四条开迹在 $i$ 总份额的均值为 $\widetilde d_i$。由[第二处计时的删圈比较 (1)](../conductance/asymmetry.md)把 (4) 的平方除以 (5) 的四倍，得
$$
                 \widetilde d_i\gtrsim_L g_R\asymp_L g_r .
$$
首次到场后的续段至多付 $m^2$，见[接合与补配 (1)](affinity.md#从有场开迹到自由幽灵点)。现固定 $L$ 再取 $c_0$ 充分小，由 $m^2\lesssim g_s$ 可吸收这项误差。这证明 (1) 下界。

## 上界及同臂二访

在[相邻荷比较](../conductance/contrast.md#四种外荷)的单点删圈记录中，$f_j$ 是初始背景 $jB$ 对初始零背景的密度平方根，末端剩余振幅积写 $p$。把 $f_j$ 张乘单位向量 $e_j(p)$，令其 Gram 为 $p^{|j-k|}$。例如固定 $0\le p<1$，在整轴标准正交基上取 $\sqrt{1-p^2}\sum_{n\ge0}p^n\delta_{j+n}$，$p=1$ 用共同向量。则两向量距离平方的一半为相应开迹总时间的 Laplace 亏损。沿 $2,1,0,-1,-2$ 走四步，使用平方三角不等式，取速率趋零的一阶，得到
$$
       \widetilde d_i\le
            8\left(\frac{C(2x-i-\star)C(x+i-2\star)}{2mU}
                                   +\frac{G_{xi}}2\right)
                    \lesssim g_r.
$$
两项分别由[背景一访 (5)](split.md#场端一条开迹的时间)及零背景一访。未补配的时间只减小。

对 $i\ne j$，在一条分支上按从 $x$ 出发的次序先选 $i$ 处一枚接合，再选 $j$ 处一枚，计其时间之积；$A(i,j)$ 为按此顺序的所有选择及四条分支的总和。有
$$
              \mathbb E_x A(i,j)\le K_{ji}^2 .                      \tag{6}
$$
确实先保留补配。每个点把所选接合切开为两个带编号外腿，配对分母的改变正给该接合的平均份额，因为两点不同可相乘。把 $i$ 至 $j$ 的中段和它两端的外腿同时反向，差方向不变，和方向荷增添 $2j-2i$。所得两份物理荷都是 $P+j-i$。由编号可恢复这次选择，把指定连接型放宽到所有连接即得 (6)。特别若 $r_j\le c_1 r_i$，这种先远后近的选择至多 $C g_{r_i}^2(d_{r_i}/d_{r_j})^2$。

$D_r^2$ 至多四倍各分支时间平方之和。每条上的异点项用 (6) 及 (3)，同点项用时间至多一和 (1)。故在 $A_r=\{r/2<|i-x|_\infty\le r\}$ 上，
$$
     \limsup_{\rm vol}\mathbb E_x D_r^2
           \lesssim X_r+\sum_{i,j\in A_r}(G_\infty(i,j)+g_r)^2
           \lesssim X_r^2 .
$$
末步用 $4\Delta<3$。将 (1) 在环带求和再用 Cauchy 即得 (2) 的概率下界。这尚未证明总时间倒数紧，也未要求第二长分支有正比例的时间。
