# 互补平面预测差的空间梯度必须放大

**研究推导，待复核。** 沿用[互补半径输运](../../../ising-to-o-n/work/infrared/radius.md)和[空间角流势](../../../ising-to-o-n/work/infrared/spatial.md)的逆拉普拉斯思路，这次不需要先在直线上平滑。角流协方差的算子范数一致有界，[实际开迹根数](exit.md#过内带的根)使其投影的平均迹为幂次小量。结果是，普通自由盒若有固定中心异常，两份条件端点预测的差在普通格上必须比在原来加权的网上多用一个幂次的梯度。这个条件对删去一切固定邻域内小半径后的预测也成立。低权点可以先作最小能量延拓。

## 图与两份预测

设三维最近邻单位球面铁磁 $N\ge5$，$m_*(\beta)=0$。原端距 $n$，截面积与 $n^2$ 同阶，整柱体积 $V\asymp n^3$。取[实际柱选样](stop.md#在实际柱上)，将两个端的方向都取成 $a_0 X+b_0 T$，$a_0,b_0>0$ 固定且平方和为一，$T=(T_1+T_2)/\sqrt2$。整柱另有小场 $wX$。照该页的角速度与四图选样，不用两端夹角的下界，只要 $X$ 投影有正下界。记
$$
        L=b_0 t\,\mathbf1_{\rm 左端},\qquad
        R=b_0 s\,\mathbf1_{\rm 右端},\qquad H=L+R,\qquad
        \Gamma=L^{\mathsf T}K R,
$$
$K$ 是实际柱任一空轴的二点核。若普通自由立方盒的固定中心沿柱方向有平移异常，相应子列能取到
$$
                  c n/\log(2n)\le\Gamma\le C n.                      \tag{1}
$$

各取一根空轴 $Y_1,Y_2$，记与 $T_1,T_2$ 组成的两个平面的逐点平方半径为 $r_i,s_i$，与端场强度 $t,s$ 以有无下标区别。给定两份表后两图独立，各自是最近邻铁磁圆周图。用 $\mathbb E$ 对原自旋或保留的半径取平均。取[互补半径的记号](../../../ising-to-o-n/work/infrared/radius.md#再次取条件和只保留远处半径)
$$
    u_i=\sqrt2\,\mathbb E[T_{1i}\mid r,s],\qquad
    v_i=\sqrt2\,\mathbb E[T_{2i}\mid r,s].
$$
其中 $T_{ki}$ 是原自旋的真实坐标。$a_i$ 是第一份横轴核乘 $L$ 的第 $i$ 项除以 $u_i$，$b_i$ 用第二份横轴核及 $v_i$。两个条件核均乘回各自的半径。整体旋转给第一份核乘 $H$ 就是 $u$，第二份同理。几乎处处各分母正，$0\le a_i,b_i\le1$。置
$$
   z_i=(a_i+b_i)/2,\quad y_i=(a_i-b_i)/2,\quad
   c_{ij}=\beta(u_i v_j+u_j v_i),\qquad
   j_{ij}=\beta(u_i v_j-u_j v_i).
$$
$c$ 对称，$j$ 反对称。$\sum_e$ 每条普通格边只计一次，$\Delta_e f=f_i-f_j$ 按选定方向。取 $f$ 左端一右端零，单步差至多 $C/n$，只在中间三分之一内有变化。由[两份预测的平方变差与通量](../../../ising-to-o-n/work/infrared/radius.md#再次取条件和只保留远处半径)式 (4)、(9) 前的等式，按边对称化，
$$
 \begin{aligned}
     \mathbb E\sum_e c_e\big[(\Delta_e z)^2+(\Delta_e y)^2\big]
                      &\le 2\Gamma,\\
               2\Gamma
                      &=\mathbb E\sum_{e=ij}\Delta_e f
                           [c_e\Delta_e z+j_e(y_i+y_j)] .
 \end{aligned}                                                       \tag{2}
$$

## 角流的空间谱

令 $\mathcal B$ 是中间三分之一各层的全截面长方盒，令 $-\Delta$ 是该盒内单位键的自由边界图拉普拉斯。以下点表上的范数和内积都按计数测度。令
$$
            d_i=n\sum_{j\sim i}(f_i-f_j) j_{ij},
                  \qquad A=n^{-2}I-\Delta .
$$
则每个 $\eta<124/963$，$\eta>0$，都有
$$
      \boxed{\quad
         \mathbb E(d d^{\mathsf T})\preceq C I,\qquad
         \mathbb E\langle d,A^{-1}d\rangle
                               \le C_\eta V n^{-\eta}.
                   \quad}                                             \tag{3}
$$
这一步对同一类柱都成立，不需要 (1) 的下界。

首先 $j_{ij}$ 是 $T_1,T_2$ 面的真实角流在两张表上的条件均值乘二。对任意确定实边表 $p$，沿边引入相对转角 $\tau p_{ij}$，配分在 $\tau=0$ 取最大值。确实保留该平面外的全部分量，相位的 Fourier 展开系数非负，端场在该平面内有同一方向。取对数二阶导数，角流方差至多 $C\sum_e p_e^2$，其均值由反射为零。条件 Jensen 仍有此界。对任意实列 $\xi$，取 $p_{ij}=n(f_i-f_j)(\xi_i+\xi_j)$，由有界度得第一式。

其次对每个 $\rho<124/321$ 有
$$
            \mathbb E\sum_{e\subset\mathcal B} c_e
                   \le C_\rho V n^{-\rho}.                           \tag{4}
$$
确实 $\mathbb E u_i v_j=\mu(T_iT_j-Y_iY_j)$，$Y$ 为任一空轴。把 $T_1,T_2$ 换成 $T$ 和与它垂直的轴直接得到此式。用真实 $N$ 维配对，右边正是两枚测试腿各自接到 $T$ 场腿的贡献。乘 $\beta$ 后换为一份普通边副本，成为该边上 $T$ 色开迹访问数的期望。指定该副本的选择数抵消新增的阶乘，开路去掉该边后恰产生两条通场的路。于是由[开迹根数上界](exit.md#过内带的根)得 (4)，该处第三根场轴可以不用。因 $j_e^2\le C c_e$，故 $\operatorname{Tr}\mathbb E(d d^{\mathsf T})\le C_\rho Vn^{-\rho}$。

对任意 $1/n\le q\le1$，在 $-\Delta$ 的特征值至多 $q^2$ 处用 (3) 的第一式，其余用迹界。自由区间有 $k$ 个点时的特征值为 $4\sin^2(\pi l/(2k))$，$0\le l<k$，故三维低谱部分的 $A^{-1}$ 迹至多 $C V q$，包括常数模。得到
$$
       \mathbb E\langle d,A^{-1}d\rangle
            \le C_\rho V(q+q^{-2}n^{-\rho}).
$$
取 $\rho=3\eta,\ q=n^{-\eta}$ 即得 (3)。

## 允许局部重抽，再在低响应处任意延拓

固定整数 $l\ge0$。令 $D_e$ 为离边 $e$ 任一端点至多 $l$ 步的点集，$c_e^*$ 为外部两份半径记录不变、$D_e$ 中任意选择可行半径时 $c_e$ 的上确界。令 $\widehat y_i$ 为 $y_i$ 在以 $i$ 为心、半径 $l+1$ 的格球内重抽两份半径平方到 $[1/8,1/4]^2$ 后的均值，重抽用独立均匀概率。也可完全不作这一步，此时规定 $c_e^*=c_e,\ \widehat y_i=y_i$。

在 $\mathcal B$ 内有
$$
     \mathbb E\sum_{e\subset\mathcal B}c_e^*
                                  (\Delta_e\widehat y)^2\le C_l\Gamma.
                                                                      \tag{5}
$$
确实由[固定邻域的重抽 (5)](../../../ising-to-o-n/work/infrared/radius.md#再次取条件和只保留远处半径)，
$$
   \mathbb E\sum_{\substack{e=ij\\ e\subset\mathcal B}}
           c_e[(\widehat y_i-y_i)^2+(\widehat y_j-y_j)^2]
                           \le C_l\Gamma.                            \tag{6}
$$
该估计用的是离端场足够远处的局部比较，整柱上的 $wX$ 不动条件两平面，且边界附近选连通的盒内邻域即可。由 (2) 已有 (5) 的原 $c_e$ 版本。给定 $D_e$ 外记录，两个重抽后的读数均不读 $D_e$ 内的半径。而 $c_e^*$ 至多是 $c_e$ 条件期望的固定倍。事实上在 $D_e$ 全体取中间小方块 $[1/8,1/4]^2$ 的条件概率有一致正下界，来自有界的局部作用和单点先验。把任一对可行表换到这批记录，两个条件平面中的每项磁化都至多损失固定因子。先固定圆周横分量和纵分量绝对值，用非负场 Ising 的 $\tanh$ 展开，各改变边至多用一次，新耦合不少于旧耦合的固定倍。明确的端点半径也是这样，局部配分比及其它坐标的相对密度有界，故可对方向积分。这证明了所需比较，进而得到 (5)。

定义须保留的点集
$$
       S=\left\{i\in\mathcal B:\,
         \sum_{j\sim i,\ j\in\mathcal B} c_{ij}^*
                         >\frac1{n\log^2(2n)}\right\}.
$$
取任意可测的 $\mathcal B$ 上实列 $z^*$，只要求 $|z_i^*|\le1$ 且 $z_i^*=\widehat y_i$ 于 $S$。尤其可取给定这些值的普通格最小梯度平方和延拓，空集时取零。若有 (1) 的异常，对任意
$$
                  0<\eta'<\eta<124/963
$$
必有
$$
  \boxed{\quad
     \mathbb E\sum_{\substack{e\subset\mathcal B\\
                              c_e^*<n^{-\eta'}}}
                   (\Delta_e z^*)^2
              \ge c_{\eta,\eta',l}\frac{n^{1+\eta}}{\log^2(2n)} .
           \quad}                                                     \tag{7}
$$

证明时，(2) 右端的 $\Delta z$ 项，以及把 $y$ 换成 $\widehat y$ 的误差，由 (2)、(4)、(6) 和 Cauchy 至多为
$$
       C_l\sqrt{\Gamma V n^{-2-\rho}}=o(\Gamma).
$$
从 $\widehat y$ 换成 $z^*$ 时，$|j_e|\le c_e^*$ 且只改 $S$ 外的点，故对 $n^{-1}\langle d,\widehat y\rangle$ 的改动至多为 $C V/(n^2\log^2(2n))=o(\Gamma)$。于是
$$
             (2+o(1)) n\Gamma= \mathbb E\langle d,z^*\rangle.
$$
由 (3) 的第二式及 Cauchy，
$$
          \mathbb E\langle z^*,A z^*\rangle
           \ \ge\ c_\eta\frac{n^2\Gamma^2}{V n^{-\eta}}
           \ \ge\ c'_\eta\frac{n^{1+\eta}}{\log^2(2n)} .
$$
对角质量项至多 $V/n^2$。$c_e^*\ge n^{-\eta'}$ 的边两端都在 $S$，所以这些边的梯度平方和期望至多为 $C_l n^{\eta'}\Gamma$，由 (1) 可一并删去。证得 (7)。

这说明低权处随意制造的大梯度不能单独解释异常。即使只要求保留 $S$ 上的数值，原格延拓仍须耗去 (7) 的能量。这里的低权是对整个固定邻域的两平面半径作最有利调整后仍然低，尚未排除这样的边连成空间屏障。
