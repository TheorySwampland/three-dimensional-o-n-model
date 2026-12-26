# 从光滑流板直接恢复原格低能点流

**条件推导，待复核。** 三维最近邻零场 XY，先在实际齐次 $0<\beta\le\beta_\chi$ 取全格自由态，允许 $\beta=\beta_R$。沿用[流板](../insertion/slab.md)与[正转移联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)。给出两个任意低能外态之间的**单键**估计，随后传到共同重构的连续流。最后另列只给一个真空方差时的结论。

## 输入和格点结论

固定一个坐标作时间。在反射 Hilbert 空间上记 $A=e^{-H}$ 为一步转移，$U(y)=e^{i y\cdot P}$ 为两切向的格平移，$\Pi_E=\mathbf1_{[0,E]}(H)$，$A$ 的核算作无穷能量。$B_i$ 表实际耦合的正向键流在中心的插入。切向取零层乘子，法向跨零层到第一层，若 $M_a$ 是原点第 $a$ 色自旋乘子，则
$$
       B_t=\beta(M_1 A M_2-M_2 A M_1).
$$
这里按先低时间后高时间读乘积。$B_t$ 反自伴，切向自伴，$\|B_i\|\le 2\beta_\chi$。记本身的层宽为 $d_i=\mathbf1_{\{i=t\}}$。

有两套可用输入。

* 上端 $\beta_\chi$ 有[周期正弦模条件 (S)](../insertion/torus.md#一个二阶输入)，等价于[标准柱曲率有界](../insertion/period.md)。此时令 $w_R(r)=1$，以下尺度任意。
* 在 $R=2^j$ 的[带权列 (1)–(2)](../insertion/selected.md#尺度输入)取 $w_R(r)=\max(r/R,R/r)^\eta$，$0<\eta<1/2$。以下对任一固定 $L\ge1$，在 $1\le r\le LR$ 上成立，允许 $R$ 的起始值依赖 $L$。若只知小尺度版本，则取 $L=1$。

两种情形的上界常数对所有上述实际温度一致，第二种情形也不依赖固定的 $L$。有
$$
   \boxed{\begin{aligned}
     \|\Pi_E B_i\Pi_E\|&\le C E^2 w_R(E^{-1})
                                      &&(1\le E^{-1}\le LR),\\
     \|A^l B_i A^l\|&\le C l^{-2} w_R(l)
                                      &&(1\le l\le LR).
   \end{aligned}}                                                   \tag{1}
$$
第一式两侧外向量可不同。第二式在位置取 $k$ 阶有界步长格差分也成立，右侧另乘 $C_k l^{-k}$，差分时保持板两端固定。只需 $l$ 大于这些固定步数的总和。能量均以原格一步为单位。

若 $m=m(\beta)$ 为[实际轴向磁质量](../mass/threshold.md)，对 $l\ge s\ge1$，只须 $s$ 在允许范围内，有
$$
         \|A^l B_i A^l\|\le
               C s^{-2}w_R(s)\exp[-2m(l-s)] .                       \tag{2}
$$
特别地在无序相 $\Pi_E B_i\Pi_E=0$ 当 $E<m$，且 $\Pi_E B_i\Omega=0$ 当 $E<2m$。即使有磁隙，能量很接近的两个非真空态之间也可能有流矩阵元。以上没有把任意两能量的差限制为至少 $2m$。

## 只反演一次固定平均

取非负光滑 $\psi$，支在 $(-1,1)^3$ 且在原点附近严格正。半径 $r$ 先为充分大的整数。在宽 $4r+d_i$ 的板中取键起点 $(2r+n,y)$，按中点相对 $(2r+d_i/2,0)$ 的位移取权
$$
                q_r(n,y)=\psi(n/r,y/r)\big/\sum_{k,z}\psi(k/r,z/r).
$$
这些权和一。相应的实际板为
$$
        D_r=\sum_{n,y} q_r(n,y)
          A^{2r+n}U(y) B_i U(y)^* A^{2r-n}.
$$
对[光滑流板 (2)](../insertion/slab.md#格点板的范数)，流窗本身带一份 $r^{-1}$，故 $\|D_r\|\le C r^{-2} w_R(r)$。带权情形将稀疏估计的每枚窗除以 $w_R(r)$ 即得，见[带权板的证明](../insertion/selected.md#从带源矩到旋转)。实际流前因子为 $\beta$，已含在板内。

给小 $E>0$，令 $r=\lfloor\epsilon/E\rfloor$。写 $X=\Pi_E B_i\Pi_E$，在 $\Pi_E$ 的像内计算。对 $D_r$ 压缩后从两端各撤掉 $2r$ 步转移，得到
$$
        \sum_{n,y}q_r(n,y)e^{-nH+i y\cdot P}X e^{nH-i y\cdot P}.
$$
其范数至多 $e^{4rE}\|D_r\|$。由联合谱锥，在此带 $\|H\|\le E,\ \|P_j\|\le CE$，故每个共轭项与 $X$ 的差至多为 $(e^{C' rE}-1)\|X\|$。取 $\epsilon$ 足够小即吸收。这是**相对于未知压缩范数本身**的误差，故无须提前控制单键或其外壳预测。$r$ 有界时直接用原范数。又 $w_R(r)\lesssim_\epsilon w_R(E^{-1})$，给 (1) 第一式。

在两端各分能带 $[k/l,(k+1)/l)$，$k\ge0$。第 $k,j$ 块取 $E=(1+\max(k,j))/l$，若 $E>1$ 用原范数。加两端传播后块范数至多
$$
         C e^{-k-j}(1+k+j)^{2+\eta} l^{-2}w_R(l),
$$
一致版本取 $\eta=0$。零转移谱由两侧空带消掉。绝对求和即得第二式。在时间、空间上移动时仍是上述共轭，只是两端能带可不同。每次差分付 $(e^{C E}-1)$，取 $l$ 充分大使指数尾吸收增长，即多得 $C/l$。对有限个仍容纳全部步数的小 $l$ 直接用有界性。对 (2)，在两端各留 $s$ 步后按真空与正交补拆成四块。真空真空块为零，两个混合块的正交端在反号偶部，单侧有 $2m$ 的隙。双正交块两端各有 $m$ 的隙，见[谱的下限 (2)](../mass/threshold.md#谱的下限)。遂得共同的指数因子。

## 物理能带上的点值

取[全阶响应](../insertion/limit.md)、[分离解析核](../insertion/chart.md)、[板和旋转](../insertion/rotation.md)、[共同 Wightman 重构](../insertion/reconstruction.md)和[时间零能量型](../insertion/energy.md)成立的极限。也可用[带权重构](../insertion/selected.md)，此处先用其中对任意分量的初步能带界。对任意 $\Lambda>0$，记 $Q_\Lambda$ 为重构空间的物理能量截止，$w(r)=\max(r,r^{-1})^\eta$，一致版本取一。若带权界只有小尺度版，则下式限于 $\Lambda\ge1$。在固定带内有相容的范数光滑、自伴的实时间点流 $J_\Lambda^\mu(t,y)$，满足
$$
   \boxed{\quad
       Q_\Lambda j_M^\mu(0,f)Q_\Lambda
             =\int f(y)J_\Lambda^\mu(0,y)\,d^2y,\qquad
       \|\partial^\alpha J_\Lambda^\mu(t,y)\|
              \le C_\alpha\Lambda^{2+|\alpha|} w(1/\Lambda).
   \quad}                                                          \tag{3}
$$
上一式只涉及压缩的型。未据此定义无能量截止的点算子。流仍可按[强局域性和局部电荷](../insertion/strong.md)在时空涂抹后使用。

证明不需要把各格距的任意低能外向量认作同一个空间。在物理能带上，记 $X_\delta$ 为时间零型用空间光滑概率核 $f_\delta$ 涂在原点半径 $\delta$ 内所得的压缩。用[能量型的板表示 (6)](../insertion/energy.md#在能带上反演平均)及空间协变性，在宽 $4h$ 的板中再用 $h^{-3}\psi(n/h,y/h)$ 作时间和空间平均，$\int\psi=1$，中心时间为 $2h$。取 $h=\epsilon/\Lambda$。乘入该文同一 Wick 因子，撤掉两段 $2h$ 的传播，由正能谱锥正得到一个不依赖 $\delta$ 的有界线性变换
$$
      \mathscr T(X_\delta)=\int h^{-3}\psi(n/h,y/h)
          e^{-nH+i y\cdot P}X_\delta e^{nH-i y\cdot P}\,dn\,d^2y .
$$
与恒等的算子范数差小于 $1/2$。左边来自用 $f_\delta$ 进一步作空间卷积的板，卷积后的测试在同一光滑支撑族上趋于原测试。由[板界 (4)](../insertion/slab.md#连续板与两个方向的窄窗)及带权版本，$\mathscr T(X_\delta)$ 按算子范数收敛，极限至多 $C h^{-2}w(h)$。故 $X_\delta$ 本身按范数收敛。用任意光滑窗积分后由逼近恒等恢复原型，给出第一式；平移共轭与谱锥给全部导数界。带间相容性从 $X_\delta$ 保留。

对 $R m(\beta_R)\to\mu_*>0$ 的齐次升温列，重构空间在真空外及其反号偶部的谱下界分别至少为 $\mu_*,2\mu_*$。对严格正时间的任意有限测试词，格点上以[相位导数及其接触](../insertion/limit.md#反射空间与聚簇)实现，先按反号分解并去真空，原格转移的指数不等式对任意固定物理正间隙传给极限，稠密性即给该断言。因此 (2) 的带隙结论在物理单位仍有效。这里未断言极限流谱底恰为 $2\mu_*$。

## 只给一枚非梯度窗的方差

在实际温度列上只假设[单窗方差 (1)](../match/pair.md)，不要求周期方差或稀疏指数矩。由[一个窗读出尺度](../match/pair.md#一个窗读出尺度)及[实际温度的轴向上界](../bound/heating.md#二次型比较给逐温度的紧性)，对两种取向都有
$$
       \|A^l B_i\Omega\|^2
         \le \frac{C}{R l^3}\left(1+\frac{R^2}{l^2}\right),
                  \qquad l\ge1 .
$$
左侧是切向间距 $2l$ 或法向间距 $2l+1$ 的有号反射平方。由此只撤一侧传播，$0<E\le1$ 时
$$
   \boxed{\quad
       \|\Pi_E B_i\Omega\|
           \le C E^2\left[(RE)^{-1/2}+(RE)^{1/2}\right].
   \quad}                                                          \tag{4}
$$
特别在 $E=\Lambda/R$ 上，$R^2 B_i$ 的真空列范数至多 $C(\Lambda^{3/2}+\Lambda^{5/2})$。用[偶部谱下界](../mass/threshold.md#谱的下限)还可在 $l$ 大于某个起始间距时保留 $e^{-2m(l-s)}$。若 (1) 号单窗方差在临界点成立，Rayleigh 比较直接传至所有升温列。热侧一枚窗有界不能以此反推临界界。

在热磁分离见证下，[高质量谱](../match/pair.md#结论)进一步保证该真空方向在连续极限不消失。具体地沿二点聚点列取 $R m(\beta_R)\to\mu_*$，写 $d\rho$ 为其有限质量部分。连续轴向反射测度对法向、切向分别有密度
$$
  d\sigma_t(\lambda)=
        \frac{1}{4\pi}\int_{[0,\lambda]}(\lambda^2-M^2)\,d\rho(M)\,d\lambda,
  \qquad
  d\sigma_x(\lambda)=
        \frac{1}{8\pi}\int_{[0,\lambda]}(\lambda^2+M^2)\,d\rho(M)\,d\lambda .
                                                                    \tag{5}
$$
确实对 $\lambda$ 作 Laplace 变换即得[轴值 (4)](../match/pair.md#单键估计传入极限)。格点谱测度是 $R^4\|\mathbf1_{d\lambda}(RH) B_i\Omega\|^2$，法向的一步错位在固定正时间消失。对任意正时间先加指数权，利用更短正时间的界给尾部紧性，再由 Laplace 唯一性得有限能带的弱收敛。因 (5) 无原子，
$$
        \lim_R R^4\|\Pi_{\Lambda/R}B_i\Omega\|^2
                               =\sigma_i([0,\Lambda]) .
$$
接触二次项不进入此式。两种谱的支撑下端均为 $\inf\operatorname{supp}\rho\ge2\mu_*$。在[正下密度的二进尺度](../match/pair.md#结论) $L=2^j$ 上，取 $\Lambda=2L$，仅保留 $M\le L,\ 3L/2\le\lambda\le2L$ 即有 $\sigma_i([0,\Lambda])\gtrsim\Lambda^4$。若另有 (3) 的一致版，真空列的二次能幂就在这些能带达到正确数量级。

这里从方差控制的是**一端为真空**的矩阵元。(1) 两端任意向量的证明用到单板的算子范数，既有推导通过稀疏窗的高次乘积取得。单窗方差未给出这种乘积上界，不能在该步直接替代周期或带权输入。
