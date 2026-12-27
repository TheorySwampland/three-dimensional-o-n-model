# 单侧边沿的交换项恰给原来的维三读数

**固定共形聚点上的推导，待复核。** 沿用[线性漂移的单点公式](../modulus/driftindex.md#只用一枚位置导数的等式)、[真面的一次微分](commute.md)和[两球计算](../modulus/balls.md)。交换两次微分中的首次落点时，即使两枚传感器都在真面的同一侧，也需保留截断边沿的项。本页给出该项的角平均，并核对它的维三系数。

## 本地坐标中的恒等式

记 $J(F)=\langle Z,j_3(F)\rangle$，$Z$ 为维三标量初级。取[光滑表 Casimir 势 (4)](../modulus/casimir.md#得到真正的势)的 $T,h,H$，$h$ 具有某个 $p>1$ 的全部多项式局部层权并满足闭路恒等式。置
$$
       T_r=\tau_r T,\quad Y_0=\mathcal U h_0,\quad
       Y_{0r}=\mathcal U(\nabla_r h_0),\quad
             P_r=\sum_a r_a P_a .
$$
格位记为 $r\in\mathbb Z^3$，坐标下标 $a,b$ 取 $1,2,3$。$P_r$ 在 $r$ 是位置向量时表示上述线性组合。约定省去字母指标，$T_0,T_r$ 分别与根差中相应的字母槽收缩。以下对 $T_r$ 写生成元时一律以 $r$ 为本地中心，例如 $D T_r=\tau_r(DT)$。定义
$$
 \begin{aligned}
    S_D&=\sum_{r\ne0}J\big[Y_{0r}(D T_0)(P_r T_r)\big],\\
    S_M&=-\sum_{r\ne0}\sum_{a,b} r_b
                      J\big[Y_{0r}(P_a T_0)(M_{ab} T_r)\big],\\
    S_2&=\sum_{r\ne0}J\left[Y_{0r}\left(
                -(P_r T_0)(P_r T_r)
                      +\tfrac12 |r|^2\sum_a(P_a T_0)(P_a T_r)
                                   \right)\right].
 \end{aligned}
$$
则
$$
                         \boxed{\quad S_D+S_M+S_2=J(H).\quad}       \tag{1}
$$

为证此式，记
$$
      \eta(U)=J[(UT_0)Y_0],\qquad
      Q(U,V)=\sum_{r\ne0}J[Y_{0r}(UT_0)(VT_r)] .
$$
由改写闭路、$J$ 平移不变和 $r\mapsto-r$，$Q$ 对称。各和及固定生成元微分都绝对收敛，因为一层只有层半径内的 $r$ 才能贡献，指定改写只付固定正底，微分、位数和 $J$ 只付固定多项式，见[光滑表导数](../interior/switch.md#光滑读数的矩)及[弱矩读数](../modulus/moment.md)。无需每个局部层各自闭合。

对作用在 $T_r$ 上的原点生成元，$D,M_{ab},K_a$ 在本地记号中依次要写成
$$
       D+P_r,\qquad M_{ab}+r_a P_b-r_bP_a,\qquad
       K_a+2r_aD+2\sum_b r_b M_{ab}+2r_aP_r-|r|^2 P_a .
$$
故按 [Casimir 的交叉项](../modulus/casimir.md#系数只用相对位置)展开，
$$
 \begin{split}
 J(H)={}&\eta(C)+Q(D,D)-\sum_{a<b} Q(M_{ab},M_{ab})
                    -\sum_a Q(P_a,K_a)\\
        &\hspace{12mm}+2(S_D+S_M)+S_2 .                           \tag{2}
 \end{split}
$$
其中线性项的一半来自第二位的 $K_a$，另一半来自该位的 $D,M_{ab}$。两半相等用 $r\mapsto-r$ 及两次改写的对称性。特别
$$
       \sum_{r\ne0}\sum_{a<b}J[Y_{0r}(M_{ab} T_0)
                                      ((r_aP_b-r_bP_a)T_r)]=-S_M.
$$
按 $JD=3J,\ JM_{ab}=JP_a=0$，在 $(U T_0)Y_0$ 上用乘积法则，
$$
 \begin{aligned}
       Q(D,D)&=3\eta(D)-\eta(D^2)-S_D,\\
       \sum_{a<b}Q(M_{ab},M_{ab})&=-\sum_{a<b}\eta(M_{ab}^2)+S_M,\\
       Q(P_a,K_a)&=-\eta(P_aK_a) .
 \end{aligned}
$$
例如最后一行在 $U=K_a$ 时取 $P_a$ 微分再用 $Q$ 的对称性。由 $[P_a,K_a]=-2D$，有 $C-D^2+\sum_{a<b}M_{ab}^2+\sum_aP_aK_a=-3D$。代入 (2) 得 (1)。

## 法向截断的两个边沿

取单位法向 $n$，正法向一侧记为正，正交坐标系的其余两轴为 $e_\alpha$，$\alpha=1,2$。以下 $P_n$ 沿 $n$，$M_{\alpha n}$ 的速度为 $x_\alpha n-(x\cdot n)e_\alpha$。所有运动均按此坐标系读取。将第一位放在 $u n$，第二位放在 $u n+r$。记 $r_n=n\cdot r$，$r_\parallel=r-r_n n$。若两位同侧，记该侧的号为 $\varsigma$。使用[平面式 (8)](commute.md#切向移心)中
$$
                    A\otimes D-\sum_\alpha B_\alpha\otimes P_\alpha .
$$
在两侧符号相反的法向微分 $Y_V$ 下，考察
$Y_A t_D-\sum_\alpha Y_{B_\alpha}t_{P_\alpha}$，其中 $t_U$ 是按原号将 $U$ 分配到首次微分位。仅取不同格位的两次微分。将法向微分落到第二位、面内微分落到第一位的系数写为 $\varsigma C_{01}$，次序互换写为 $\varsigma C_{10}$。按上节本地记号将两位移回 $0,r$，公共 $Y_{0r}$ 暂放在外面，则
$$
 \begin{aligned}
 C_{01}={}&(DT_0)(P_nT_r)
       -\sum_\alpha (P_\alpha T_0)(M_{\alpha n}T_r)
       -(P_{r_\parallel}T_0)(P_nT_r)\\
       &+r_n\sum_\alpha(P_\alpha T_0)(P_\alpha T_r)
                           +u\sum_a(P_aT_0)(P_aT_r),\\
 C_{10}={}&(P_nT_0)((D+P_r)T_r)
       -\sum_\alpha(M_{\alpha n}T_0)(P_\alpha T_r)
                           +u\sum_a(P_aT_0)(P_aT_r).
 \end{aligned}                                                      \tag{3}
$$
确实对第二位，$B_\alpha$ 要写成 $M_{\alpha n}+r_\alpha P_n-(u+r_n)P_\alpha$，对第一位则写成 $M_{\alpha n}-uP_\alpha$。因此 $C_{01}-C_{10}$ 既无 $u$ 项，也与共同切向移动无关。

在首次微分处截取 $|u|\le L$，把同侧第二次微分和首次微分交换，就需保留 $|u+r_n|>L$ 的项。这里只计算将边沿单侧读数取为 $J$ 后的系数。具体而言，对 $|r|\le L/2$ 有
$$
        \int_{-L}^L \mathbf1_{\{|u+r_n|>L\}}
                             \operatorname{sgn}(u)\,du=r_n .
$$
第一位在本带而第二位在带外时，$u,u+r_n$ 必同号。先把根层截到半径 $L/10$，则位于边沿的整份读数都在同一侧，可按平移不变的 $J$ 取值。去掉层截断后，因 $J$ 的层费用只损多项式，误差仍比任意负幂小。这一步只关乎单侧维三系数。若先在真实面上配 $\Pi Z$ 而读数可能同时碰到两侧，本段并没有估计它的余项。

于是两边沿的系数为
$$
       \mathcal F(n)=\sum_{r\ne0} r_n J[Y_{0r}(C_{01}-C_{10})].
$$
用单位球上的概率面积元 $d\omega(n)$，有
$$
         \boxed{\qquad \int\mathcal F(n)\,d\omega(n)=\tfrac23J(H).\qquad}
                                                                    \tag{4}
$$
确实从 (3) 得
$$
 \begin{aligned}
 C_{01}-C_{10}={}&(DT_0)(P_nT_r)-(P_nT_0)(DT_r)\\
     &-\sum_a(P_aT_0)(M_{an}T_r)+\sum_a(M_{an}T_0)(P_aT_r)\\
     &-(P_rT_0)(P_nT_r)-(P_nT_0)(P_rT_r)
                         +r_n\sum_a(P_aT_0)(P_aT_r),
 \end{aligned}
$$
其中 $M_{an}=\sum_b n_b M_{ab}$。乘 $r_n$ 后用 $\int n_a n_b\,d\omega=\delta_{ab}/3$。前两行经 $r\mapsto-r$ 和闭路对称分别给 $2S_D/3$ 和 $2S_M/3$。最后一行直接给 $2S_2/3$，由 (1) 即得结论。

特别地，将半径 $R$ 的球面在所测位置[拉平](../modulus/flatten.md#换图和位置积分)，取当地长度比例一，则球心在高度 $t=2R$，球心处的长度比例为四。球面单位代表的换图因子是 $(4R)^3$。[式 (6)](commute.md#去掉未微分的传感器) 的 $U_0$ 系数为 $t/2$，单侧读数的维三系数带 $t^{-6}$。故在以球面面积归一的这个首项上，计入两球的权得
$$
         (1-2^{-3})\,4\pi R^2(4R)^3\,\frac{(2R)^{-5}}2
                      \int\mathcal F(n)\,d\omega(n)
                 =\frac{7\pi}3 J(H).
$$
这与[两球体积分 (6)](../modulus/balls.md#从普通-casimir-密度取体积项)的系数相同。若把边沿漏掉，即使其余部分能成对消去，也不能据以排除漂移。
