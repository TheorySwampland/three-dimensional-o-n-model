# 固定直径的任意外部读数对高阶格差的线性预测

**研究推导，待复核。** 采用[矩阵谱](frequency.md#结论)的三维最近邻球面态。$N\ge3$，偶周期磁化率端点 $\beta_*$。沿用[固定格差检验](../cascade/difference.md#检验)的 $q_i=s_i^{\mathsf T}T s_i$、$L=-\Delta_{\rm lat}$ 及 $B_d$，其中 $T$ 为非零实对称无迹矩阵。

## 结论

令 $\mathcal V_{d,K}$ 为支在 $Q_{d-1}^c$、最大范数直径至多 $K$ 的任意二阶函数所张成的闭线性空间。对固定整数 $a,K\ge1$ 和任意 $d\ge2$，
$$
   \boxed{\qquad
       \|\operatorname{proj}_{\mathcal V_{d,K}} (L^a q)_0\|_2
                  \le C_a e^{C_a K^3} d^{-2a} B_d .
          \qquad}                                                    \tag{1}
$$
特别地 $a=4$ 时，对任意斜率 $|s|\le1/16$，将[斜半空间条件 (1)](../cascade/angle.md#一个原图的充分条件)的投影空间换成该半空间上直径至多 $K$ 的函数的闭线性张成，即有该式中的幂次。因为所用半空间落在 $Q_{\lfloor d/2\rfloor}^c$，且 $B_{\lfloor d/2\rfloor}\lesssim B_d$。只读 $q_i$ 的线性组合是其中的特例。这里的线性投影没有对整份外部资料取条件期望。

## 不同频率上的矩阵谱比较

取 $l=K+2$。$F$ 是 $Q_{l-1}$ 中的中心化读数。用上页的 $W_F$，令 $A_\xi[F]=W_F(\xi)+l^3\|F\|_2^2$。对两个非零环面频率 $\xi,\eta$，写 $r=|\xi|_\infty,\ u=|\eta|_\infty$，则
$$
                 A_\eta[F]\le C\max(1,r^2/u^2) A_\xi[F] .            \tag{2}
$$
先只变动一个坐标，取该轴作时间。[奇偶分解 (10)](frequency.md#奇部可全收进有界项)及紧随其后的估计给
$$
                 A_\xi[F]\asymp U_+(\xi)+l^3\|F\|_2^2 .
$$
在横频率相同的两点比较 $U_+$ 中各个 Poisson 核，分母可比于 $(1-\lambda)^2$ 加该时间频率的平方，且 $1-\lambda$ 不小于常数乘横频率模长。故在两点的 Poisson 核之比至多为 (2) 所给倍数。先对几乎所有共同横频率，再由连续性推广。改变多个坐标时，先作绝对值增大的改变，再作绝对值减小的改变。若中途最大模上升，该中途最大模至多是 $r\vee u$。后段的模长比望远镜相消，得到 (2)。

令 $W_{q,F}$ 表平移交叉谱，第一端为 $q_0$。它是对 $F$ 线性的。记
$$
           \Lambda(\xi)=\sum_{j=1}^3(2-2\cos\xi_j),\qquad
                    H_F(\xi)=\Lambda(\xi)^a W_{q,F}(\xi).
$$
固定 $k\ge0$，对任一坐标有
$$
         |\partial_j^k H_F(\xi)|
            \le C_{a,k}\,l^k r^{2a-k}
                               \sqrt{A_\xi[q_0] A_\xi[F]} .          \tag{3}
$$
确实对[相对微分 (1)](frequency.md#结论)作二次型极化，先以各自的 $A_\xi$ 归一。$k=0$ 用谱 Cauchy。再用 $\Lambda^a$ 的 $k$ 阶导数为 $O_{a,k}(r^{2a-k})$ 即得。

## 一份支在小盒内的逼近

取实偶 Schwartz 函数 $J$，使 $\widehat J$ 支在 $(-1/2,1/2)$，且零点邻域恒为一。于是 $J$ 积分一，其余正阶矩全零。记
$$
         \mathscr J_d H(\xi)=\int_{\mathbb R^3}
               H(\xi-z/d)\prod_j J(z_j)\,dz .
$$
被积函数按周期读。这一运算只留下 Fourier 指标在 $Q_{d-1}$ 中的项。取 $k=2a+4$，有
$$
    |(I-\mathscr J_d)H_F(\xi)|
       \le C_a l^k d^{-2a}(1+dr)^{-4}\sqrt{A_\xi[q_0] A_\xi[F]} .    \tag{4}
$$

为核对，先在 (3) 零阶使用 (2)。移动到 $\eta=\xi-z/d$ 的费用中，$u^{2a}\max(1,r^2/u^2)\le (r+|z|_\infty/d)^{2a}$，这里用了 $a\ge1$。故 $dr\le1$ 时直接积分足够。$dr>1$ 时依次插入三个一维卷积，用一次恒等式减去其中一个卷积。已经在外侧卷积的坐标先固定。若那些位移和本次位移都小于 $r/4$，在本次坐标把函数展开到 $k-1$ 次，(3) 和 (2) 给余项上界为
$$
         C_a l^k r^{2a}(dr)^{-k}|z_j|^k\sqrt{A_\xi[q_0] A_\xi[F]} .
$$
在此前位移小而本次位移至少 $r/4$ 时，函数本身用零阶整体界，Taylor 多项式各项用 (3) 控制。由 $J$ 快速下降，尾部积分也至多为所需量。各多项式在整条轴上用消矩抵消。若此前已有大位移，直接对两份函数用零阶整体界，再由大位移所在的 $J$ 取得任意负幂。这证明 (4)，只用了单坐标高阶导数。

## 代回原态

取 $\mathcal V_{d,K}$ 的一份有限和 $f$，减去常数。如[局部项分解 (4)](oblique.md#对每个位置只保留一份局部读数)，有
$$
          f=\sum_{i\notin Q_{d-1}}\tau_i F_i,\qquad
          \sum_i\|F_i\|_2^2\le e^{C K^3}\|f\|_2^2 .
$$
这里每个 $F_i$ 都在 $Q_K$ 上，首点仍为原支撑中的位置。按首点分组后使用的盒可以直接取 $i+Q_K$，所以条件密度只需 $e^{\pm C K^3}$。置 $a_\xi=\sum_i e^{\mathrm i i\cdot\xi}F_i$。由 (4) 的 Fourier 支撑及矩阵谱公式，
$$
 \begin{aligned}
  |\langle (L^a q)_0,f\rangle|
    &=\left|\int [(I-\mathscr J_d)H]_{a_\xi}(\xi)\,d\xi\right|\\
    &\le C_a l^k d^{-2a}
       \left(\int(1+dr)^{-8}A_\xi[q_0]\,d\xi\right)^{1/2}
       \left(\int A_\xi[a_\xi]\,d\xi\right)^{1/2}.
 \end{aligned}                                                       \tag{5}
$$
第一行是先对每个固定方向 $F$ 卷积、然后才代入 $a_\xi$。第二个括号的平方根至多 $e^{C K^3}\|f\|_2$，因为谱项积分为 $\|f\|_2^2$，单位算子的部分用 Parseval。

令 $C_q(i)=\langle q_0 q_i\rangle$。由旋转及平面正配对，它是 $\langle z_0^2\bar z_i^2\rangle$ 的固定正倍数。因此
$$
              \int_{r\le D^{-1}} W_{q_0}(\xi)\,d\xi
                             \lesssim B_D^2,\qquad D\ge1 .
$$
确实在该域用三个坐标的长度 $D$ 的 Fejér 核相乘，下界为 $cD^3$，其全积分对 $W_{q_0}$ 至多 $\sum_{i\in Q_D} C_q(i)$。对 $D\le d$ 有 $B_D^2\le(d/D)^3 B_d^2$，所以按 $dr$ 作二进求和，(5) 中第一份积分至多为 $C l^3 B_d^2$。单位算子部分用 $B_d^2\gtrsim d^{-3}$。代回 (5) 并取闭包即得 (1)。
