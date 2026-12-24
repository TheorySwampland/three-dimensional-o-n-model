# 远半空间对平方振幅的预测精度

**研究推导，待复核。** 三维最近邻球面铁磁，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$。不用磁场 Wick。把[远半空间的消矩](half.md#只沿一轴消矩)改成三个方向，可以对局部二荷的预测给随时间上指数而变的幂次。三、四分量上还能控制一整组稀疏振幅的相对熵。

## 单点精度

记 $b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle$，$z=s^1+\mathrm i s^2$，$m_r=r^3 b_r$，定义
$$
         p=\limsup_{j\to\infty}j^{-1}\log_2 m_{2^j},\qquad
         \kappa=\min(3/2,3-p).
$$
由[时间包络 (2)](../twoplane/budget.md#包络和磁化率)，$1\le p\le2$。令 $D_x=s_x^{\mathsf T} A s_x$，$A$ 为任一算子范数至多一的无迹实对称矩阵。取距离 $x$ 至少 $L$ 的闭坐标半空间 $\mathcal H$ 的全部真自旋。对任意 $1\le q<\infty,\epsilon>0$ 有
$$
       \boxed{\qquad
            \|\mathbb E[D_x\mid\mathcal H]\|_q
                           \le C_{q,\epsilon} L^{-\kappa+\epsilon}.
             \qquad}                                                \tag{1}
$$
若在该侧用独立噪声读任意一列报告，以 $\mathcal F_t$ 表所读记录的滤过，则上式左边也可改为 $\|\sup_t|\mathbb E[D_x\mid\mathcal F_t]|\|_q$。在有限记录表上直接用塔式法则与 Doob，不够二阶时可先取二阶。逐步增添记录时也可按右连续版本取极大值。于是偏差超过 $L^{-\kappa+\epsilon}$ 的概率为 $O_M(L^{-M})$，$M$ 任意，应用时先将式中的 $\epsilon$ 减半。

这里及下文可先固定 $L$，在足够大的偶周期图使用两面之间的远侧及两面本身，要求测试点离两面均至少 $L$。对固定有限组预定位置和分面，极限的反射范数及体积平均只需有限个位置的收敛。条件期望本身无需假定强收敛。

### 盒平均的各阶

对任意 $0<\lambda<\kappa$，$b_r\lesssim_\lambda (1+r)^{-\lambda}$，二进之间用轴向不增。按[分离多点 (1)](../twoplane/envelope.md#分离多点)，取 $\rho>\lambda$ 时该处的 $B(r)$ 同样满足此界。设 $\mu$ 是一个边长 $l$ 盒上的均匀概率。对任意固定 $d\ge1$，
$$
         \left\|\sum_y w_y D_y\right\|_{2d}
                    \le C_{d,\lambda,C} l^{-\lambda},
                        \qquad |w_y|\le C\mu(y).                   \tag{2}
$$
先转到 $A$ 的主轴，按无迹性可用有限个两轴平方差及三角不等式。每个平方差是对应平面的 $\Re z^2$。取其 $2d$ 阶展开，每个位置 $y_i$ 用与最近其它编号的距离，重合时取一，得到绝对上界
$$
    C_{d,\lambda}\sum_{\substack{\pi:\{1,\ldots,2d\}\to\{1,\ldots,2d\}\\
                                       \pi(i)\ne i}}
                  \prod_i (1+|y_i-y_{\pi(i)}|_\infty)^{-\lambda}.
$$
每个连通块有一个长度至少二的有向圈。逐个去掉指向内层的树叶，按 $\mu$ 积分一片叶子至多付 $C l^{-\lambda}$。余下圈长 $a$ 的积分是核 $(1+|x-y|_\infty)^{-\lambda}$ 在 $L^2(\mu)$ 上的 $a$ 次方的迹，至多为 Hilbert–Schmidt 范数的 $a$ 次幂。这个范数至多 $C l^{-\lambda}$，因 $2\lambda<3$。即得 (2)。特别只需固定阶多点常数，不用指数矩或二荷可积纪录。

### 三个方向同时消矩

平移 $x$ 至零，取 $\mathcal H$ 为 $x_1\ge L$。沿负第一轴和两个横轴作位移 $(-j_1,j_2,j_3)$，每个 $j_i$ 在 $[l,2l]$ 内。给定固定大整数 $h$，每轴均可用绝对值至多 $C_h/l$ 的实权 $u_j$，满足 $\sum_j u_j j^a=\mathbf1_{\{a=0\}}$ 对 $0\le a<h$ 成立。把区间内的点按编号模 $\lfloor l/h\rfloor$ 分组，每组取 $h$ 点对零作 Lagrange 插值，再平均即可。记用三轴乘积权平均所得的量为 $\bar D$。

在经过原点的镜面 Hilbert 空间中，由[联合谱锥和转移](../../continuity/prediction.md#跨空带的微分)，法向能量 $E\ge0$，横动量 $p'$ 满足 $|p'|_\infty\le C E$。因此
$$
 \begin{aligned}
   \|\mathbb E[D_0-\bar D\mid\mathcal H]\|_2
      &\le \|D_0\|_2
        \sup_{E,p'} e^{-LE}
           \left|1-\sum_{j_1,j_2,j_3}
                 \left(\prod_i u_{j_i}\right)
                    e^{-j_1 E+\mathrm i(j_2,j_3)\cdot p'}\right|\\
      &\le C_h(l/L)^h .
 \end{aligned}
$$
首行用真镜面的条件投影平方即镜射配对。末步将复指数在零展到 $h-1$ 阶，实部非正故余项至多 $(C l E)^h/h!$，其余次数都由消矩给出。测试有界，取条件平均后仍有只依赖 $h$ 的一致上界，所以可用插值得任意固定阶。取 $\lambda<\kappa$ 足够接近 $\kappa$，$l=\lfloor L^{1-\delta}\rfloor$，$\delta>0$ 充分小使 $(1-\delta)\lambda>\kappa-\epsilon$。再取 $h$ 足够大，与 (2) 合用即得 (1)。

## 稀疏振幅的两向熵

现在取 $N=3,4$，坐标分两块，各一维或二维。以 $a_i$ 表第一块的平方振幅，$p_0$ 表其维数除以 $N$。取第一块在 $\mathcal H$ 侧的任意振幅报告事件 $\mathcal E$，满足
$$
      \Pr(\mathcal E)\ge L^{-M},\qquad
             \Pr(\mathcal E\mid a)\ \text{只依赖该侧振幅}.
$$
允许任意[逐点泊松报告](report.md)的组合，也允许直接读出该侧的全部振幅。事件不必单调。令 $S$ 为任意给定的测试点表，在另一侧且离镜面均至少 $L$。记 $\nu,\nu'$ 为 $a_S$ 在原律及条件于 $\mathcal E$ 后的边缘。则
$$
   \boxed{\quad
       \operatorname{Ent}(\nu'\mid\nu)+\operatorname{Ent}(\nu\mid\nu')
                  \le C_{\epsilon,M}|S| L^{-\kappa+\epsilon}.
         \quad}                                                     \tag{3}
$$
若 $p<3/2$ 且 $|S|\lesssim m_L$，则取 $\epsilon$ 充分小可得两向相对熵和全变差都按幂次趋零。$S$ 无需位置分离，也无需局限于同一盒。

相对单点 Beta 先验的乘积，两份边缘密度的对数各自沿每坐标有统一的 Lipschitz 常数。给定其它真自旋时，单点角度积分为
$$
             Z_d(\sqrt{a_i}|h_A|)\,
                         Z_e(\sqrt{1-a_i}|h_B|).
$$
$d,e$ 为两块维数，$Z_d(t)$ 是 $d$ 维均匀单位球第一坐标在实场 $t$ 的配分，$h_A,h_B$ 是邻居给出的有界实场。由对称性与二阶对数导数至多一，有 $|(\log Z_d)'(t)|\le |t|$，故平方根不损失所需界。事件只在远侧，积分其它真自旋并归一保持上述逐点比界。于是 $F=\log(d\nu'/d\nu)$ 沿每坐标也有固定 Lipschitz 常数 $C$。

### 将任意报告事件夹在两个有序的律之间

先设报告只读有限个高侧振幅，依次编号。由[两块振幅的 FKG 格条件](../../os/vector/cluster.md#振幅单调差与正链权)，给定任意已读振幅时，其余振幅的条件律在随机序下随已读值递增。事实上提高已读值给条件密度乘一份对其它坐标递增的似然比，原条件律仍有 FKG。于是可取独立均匀数 $U_1,\ldots,U_h$，依次以当前均匀数取相应振幅在此前各坐标给定时的条件分位，得到原高侧振幅表。整个映射 $\Psi$ 逐坐标递增。条件单点密度相对于 Beta 先验有正上下界，因此可测地反解每个均匀数。无限体积的有限表亦可直接从有限周期图取限，因为各固定表的密度有统一的正上下界和对数 Lipschitz 界，格条件及上述条件比较随之保留。

把事件似然 $w=\Pr(\mathcal E\mid a_{\rm 高})$ 写为 $w(\Psi(U))$。对独立坐标逐个作递增重排，即固定其它坐标，把此坐标上的函数换成等分布的单调分位函数。每一步均保持积分及 $[0,1]$ 值域，对任何非负递增测试，乘积的积分只会变大，由逐层集向右移动即知。后面的重排保留先前的递增性，因为两函数若逐点有序，其分位也有序。最后得到各坐标均递增的 $w^+$，反向重排得到 $w^-$。它们可写回高侧振幅的函数，并可加入一枚独立均匀数将其实现为与原事件等概率的事件。

以 $w^\pm$ 分别倾斜后所得的低侧边缘记为 $\nu^\pm$。由于给定高侧表时任何递增低侧测试的条件平均仍随高侧表递增，和 $\Psi$ 复合后亦然，重排给 $\nu^-\preceq\nu'\preceq\nu^+$。对独立均匀数的乘积律用正关联又得 $\nu^-\preceq\nu\preceq\nu^+$。$\preceq$ 表随机序。没有要求 $w^+$ 写回原振幅时仍是递增函数。由 (1) 对 $a_i-p_0$ 取充分高阶并用 Hölder，两端满足
$$
                    |\nu^\pm a_i-p_0|\le C_{\epsilon,M}L^{-\kappa+\epsilon}.
$$
令 $D=C\sum_{i\in S}a_i$，于是 $D\pm F$ 均递增。用 $2F=(D+F)-(D-F)$ 比较，得
$$
      \nu'F-\nu F\le \nu^+D-\nu^-D
              \le 2 C C_{\epsilon,M}|S|L^{-\kappa+\epsilon},
$$
这正是 (3)。若高侧报告使用全部振幅，先将事件似然对逐渐增加的有限高侧表取条件期望。积分恒定，低侧倾斜律按全变差收敛，熵的下半连续性即可。

还可给任一事先固定的 $0\le H(a_S)\le1$，在高侧振幅报告中取 $\sup_t |\mathbb E[H\mid\mathcal F_t]-\nu H|$。对任意 $\tau,M>0$，若 $|S|L^{-\kappa+\epsilon}=o(1)$，上确界超过 $\tau$ 的概率为 $O(L^{-M})$。按超出和低于两种事件分别在首次越线时取条件期望，若该事件发生，则 $\nu'H$ 相对初值的相应偏差至少为 $\tau$，用 (3) 和 Pinsker 即得矛盾。这个推论未给事后任意选择的有界读数或随所读轨迹选择 $S$ 的总变差界。
