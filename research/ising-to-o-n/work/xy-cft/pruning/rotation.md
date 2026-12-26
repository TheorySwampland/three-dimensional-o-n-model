# 给三根平移速度加入相互交换的噪声旋转

**有限表恒等式及条件推导，待复核。** 采用[单窗高斯表](annulus.md)的记号。以下先在任意有限光滑信号上计算。三形式取全数据空间的普通微分。得到的迹读数可以只动**数据本身**，也可用一个匹配高斯密度扣掉二阶主项。还未取得相应的零值估计。

## 在高斯纤维上积分

令 $s=s(\Phi_0)\in\mathbb R^n$ 为有界区域内的真磁信号，关于真场公共平移 $D_i$ 二次可微，具有所有所用的固定阶矩。$i=1,2,3$ 表单位空间方向，$Z$ 为独立标准高斯，$Y=s+Z$。用 $\tau$ 记[三扇区的标量三阶系数](../separated/sensor-cycle.md#平移与三次交错)，作用于真场变量。仅需其连续性及 $\tau D_i=0$，不对某个固定的场配置作此消去。取相互交换的三个实反对称矩阵 $B_i$，置
$$
 V_i(u)=D_i s+uB_i Z,\qquad
    I(u)=\tau E_Z\big[\omega_Y(V_1(u),V_2(u),V_3(u))\big].
$$
对任一光滑三形式 $\omega$，系数及各阶导数有多项式上界，得
$$
 \boxed{\quad
 I'(u)=\frac12\sum_{(i,j,k)\ {\rm 循环}}\sum_{a,b=1}^n
       (B_i)_{ab}\,
       \tau E_Z\big[(d\omega)_Y(e_b,e_a,V_j(u),V_k(u))\big].
       \quad}                                                       \tag{1}
$$
$e_a$ 为数据空间的单位向量。

事实上取 $R_i=D_i+u(B_i Z)\cdot\nabla_Z$，则 $R_iY=V_i(u)$，$R_i$ 两两交换，$\tau E_Z R_i=0$。求 $I'$ 时固定第一槽为 $B_i Z$，另两槽按循环次序。在 $Z_b$ 上作高斯分部积分，微分 $V_j$ 的项含
$\sum_b(B_i)_{ab}(B_j)_{cb}=-(B_i B_j)_{ac}$，关于 $a,c$ 对称，和三形式的交错性相消。微分 $V_k$ 同理。余下的是
$$
 \sum_{a,b}(B_i)_{ab}
     \tau E_Z\big[(\partial_b\omega)_Y(e_a,V_j,V_k)\big].
$$
使用 $B_i$ 的反对称性把 $\partial_b$ 与 $\partial_a$ 交错。补上沿 $V_j,V_k$ 的两项得到 $d\omega$，因为这两项在 $\tau E_Z$ 下之差等于
$$
     -\tau E_Z\big[\omega_Y(e_b,e_a,R_j V_k-R_k V_j)\big]=0 .
$$
这就得到 (1)。该式在 $d\omega$ 的每个输出都为零时是严格不变性。一般情况下若 $n$、支撑半径、矩阵范数和各速度的固定阶矩都以 $L$ 的固定幂控制，则对实际数据律 $\mu$ 有
$$
            \|I(1)-I(0)\|\le C L^{C_0}
                                      \|d\omega\|_{2,\mu}.          \tag{2}
$$
使用[弱矩界](../hodge/band.md#两端都用弱矩)取 $4/3$ 阶，其余两个速度用八阶，$0\le u\le1$ 一致。这里只要求 $I$ 的导数在真律下小。

## 数据上的三个平移

取[高斯格表](annulus.md)的单位坐标、物理倍率 $t$ 和 $s=(a\Phi(g_{j,L}))_{j\in J_L}$。在离散周期格 $J_L$ 上作 Fourier 变换，对两色各自取相同的三个乘子
$$
       \widehat{A_i v}(\xi)=t\,\mathrm i\,\xi_i\,\vartheta(\xi)\widehat v(\xi),
       \quad
       \xi=\frac{2\pi k}{2L+1},\qquad k\in J_L ,
$$
其中 $\vartheta$ 是实偶光滑函数，在 $\widehat\psi$ 支撑上为一，紧支在 $(-\pi,\pi)^3$。矩阵 $A_i$ 实、反对称且两两交换。在 $|j|\le L/2$ 及每个固定有限阶真场范数有
$$
                      (A_i s)_j-(D_i s)_j=O_N(L^{-N})               \tag{3}
$$
对任意 $N$ 成立。这里 $D_i$ 将窗中心在物理坐标平移 $t e_i$。确实无限格乘子是快速下降的卷积，未作支撑截断时对所有带限窗精确微分。周期化、窗口截断及远格点的差均为 Schwartz 尾，$a,t$ 的固定幂代价不改变结论。

构造[确定格号三形式](annulus.md#回到确定格号) $\Omega$ 时只保留 $|j|\le L/2$ 的插值列。此前所有传回的中心都在 $L/3$ 内，故仅增添任意小幂的误差。若场不共形，任给 $J$，则在所有充分大的 $L$ 和 $L^{-\rho}\le a\le L^B$ 有该形式满足
$$
       \|d\Omega\|_{2,\mu}\le L^{-J},\qquad
       \|\tau E_Z\Omega_Y(D_1s,D_2s,D_3s)\|\ge c_1>0 .
$$
其系数和固定阶导数在全数据上至多为固定幂，幂与 $J$ 无关。取 $B_i=A_i$，由 (2)、(3)，提高 $J$ 得
$$
 \boxed{\qquad
           \|\tau E_Z\Omega_Y(A_1Y,A_2Y,A_3Y)\|\ge c_1/2 .
        \qquad}                                                     \tag{4}
$$
只须给一次真实高斯数据，这三枚速度是它的确定线性函数。$\tau$ 仍取三阶伸缩插入，不能用普通数据均值代替。

## 扣掉任一平稳高斯二点

令 $p(y)=\tau[\gamma_n(y-s)]$，$\gamma_n$ 是标准高斯密度。$p$ 取值于有限维插入空间，是有号的，总质量为零。令 $K$ 为任意实对称正定矩阵，与全部 $A_i$ 交换。记 $g_K$ 为协方差 $K$ 的中心高斯密度。定义三向量密度
$$
 \mathcal J_K(y)=g_K(y)
   \sum_{\alpha,\beta,\delta=1}^n
      \partial_\alpha\partial_\beta\partial_\delta(p/g_K)(y)
             \ (A_1K e_\alpha)\wedge(A_2K e_\beta)
                                   \wedge(A_3K e_\delta).
$$
若 $\|K\|\le L^B$，在 (4) 的同一张表和同一枚 $\Omega$ 上可得
$$
 \boxed{\qquad
     \left\|\int \Omega_y(\mathcal J_K(y))\,dy\right\|\ge c_1/2 .
     \qquad}                                                        \tag{5}
$$
预定 $B$ 后先把 $J$ 取足够大，结论对这些 $K$ 同时成立，无须下界其最小特征值。特别可取 $K$ 为无限格未截断 $Y$ 二点矩阵的周期化，它由光滑环带谱及单位噪声给出。式 (5) 对这批 $\mathcal J_K$ 的任意凸组合仍成立，因为下面的比较给与同一个向量的范数差趋零。

取 $B_i=A_i(I-K)$，则 $V_i(1)$ 在活动槽中可换成 $A_i(Y-KZ)$，误差由 (3) 支付。给出代数恒等式
$$
 \int\Omega_y(\mathcal J_K(y))\,dy
       =\tau E_Z\big[\Omega_Y\big(A_1(Y-KZ),
                   A_2(Y-KZ),A_3(Y-KZ)\big)\big].
$$
置 $T_i=y_i+\sum_j K_{ij}\partial_j$，此段指标为数据分量。$T_i$ 两两交换，且 $T_i f=g_K\sum_j K_{ij}\partial_j(f/g_K)$。对固定 $s$，$T_i\gamma_n(y-s)$ 为 $(y-K(y-s))_i\gamma_n(y-s)$。连续作用三次，除三个分量的乘积外，还出现三项，每项是一对指标上的 $K(I-K)$ 乘第三个分量。分别给三槽作用 $A_1,A_2,A_3$ 再交错，这三个校正都为零，因为 $A_i K(I-K) A_j^{\mathsf T}$ 对称。最后取 $\tau$ 即得所列积分式。对固定表所有微分可换序，且对 $y$ 绝对可积，直接用有任意有限矩的 $s$ 与高斯尾对 $\gamma_n(y-s)$ 及其导数分区即可。将 (2) 用在这一次旋转，证得 (5)。

(5) 只作用于三个相互独立的频率方向。具体地，在周期 Fourier 基中，每组 $\xi_1,\xi_2,\xi_3$ 的交错乘子含因子 $\det(\xi_1,\xi_2,\xi_3)$，相应三个截断乘子和 $t^3$。这里先用 $K$ 作用三次对称导数张量，再对频率分解。共面频率恰被消去。该消去未控制三次密度导数中的非共面部分。
