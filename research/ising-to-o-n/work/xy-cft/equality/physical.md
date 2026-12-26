# 物理能带内的空环删角可反复使用

**条件推导，待复核。** 在[空环删角](oriented.md)之外，增加[带权压强有界](../action/direct.md#几何与参数) $\mathcal P_R=O(1)$。于是两份局部实现不必有原格伸缩指数精度。只要对同一闭空间上的压缩有对易关系，删角后仍给出这种关系。可逐次使用，允许不同步骤所用的矩形相交。

## 物理空间

取固定自由超滤，用 $H$ 表原格能量，$H_R=RH$ 表物理能量。采用[全部有限物理能量闭包](../modular/duality.md#全部有限能量) $\mathcal K_{\rm f}$ 及一次压缩 $b$。记
$$
   \mathcal K_0=
     \overline{\operatorname{span}}\{
        \alpha_{t_1}(b(Y_1))\cdots\alpha_{t_m}(b(Y_m))\Omega\},
$$
其中 $Y_j$ 是任意一致有界的固定物理有界支撑的整面量子算子列，$\alpha_t$ 用物理时间。包括 $m=0$。两空间均在物理时空平移下不变，$\mathcal K_0$ 受各生成算子及伴随保持。具有[小方窗内强磁实现](../action/compact.md#与磁词及模形式的衔接)时，真磁 Hilbert 空间包含在 $\mathcal K_0$，因为其向量可由有界窗量子算子作用在真空上逼近。

在 $\mathcal K_0$ 记
$$
  \mathcal N(G)=\{P_0[Z]|_{\mathcal K_0}:\quad
    \sup_R\|Z_R\|<\infty,\ \operatorname{supp}Z_R\subset G\}' ,
$$
其中 $P_0$ 为向 $\mathcal K_0$ 的投影。$G$ 可无界。

若 $T\in\mathcal N(G)$，则在任一有限张 $\mathcal K_0$ 向量表上，$T$ 与伴随可由支在 $G^c$、范数至多 $2\|T\|$ 的同一列强实现。对酉由[同时纯化](../action/recovery.md#同时搬动一组向量)得到。确实将 $T^*$ 作用后的有限输入也放入表中，若输入输出在 $G$ 及表标号上的迹距不趋零，逐格选择矩阵收缩即可在某个极限矩阵元上违反对易。一般情形在此冯诺依曼代数中把实部和虚部分别按两酉平均表示。这一陈述不需要 $\mathcal K_0$ 可分。

## 定理

沿用[删角几何 (1)](oriented.md#几何与假设)。$Q$ 与 $D$ 给定。令 $W$ 可变但留在共同的固定有界区域 $U$ 中。要求
$$
          T\in\mathcal N(Q^c)\cap\mathcal N(U).
$$
若对任意 $\epsilon>0$ 可选一套固定几何，使 $W'$ 也位于某一共同的有界窗内，并在 $F\to FA$ 有一通道，使真空的 $FASP$ 边缘由 $FSP$ 恢复的迹距上极限小于 $\epsilon$，则
$$
                            T\in\mathcal N(D).                        \tag{1}
$$
$P$ 是某固定大有界窗的补部，窗可以随 $\epsilon$ 改变。若另有[尾部小量](tail.md#尺度条件和结论)，只需从 $FS$ 恢复 $FAS$。特别可用 $I(A:S\mid F)\to0$。这里的极限均为所选超滤极限。

## 一份作用于有界物理能量的截断

记 $B=(W'\cup P)^c$。对 $L,B$ 的任意联合收缩 $J$，允许 $L$ 有附加输出标号。取 $\eta>0$ 足够小，$k_\eta$ 为积分一、非负、支在 $(-\eta,\eta)$ 的固定紧支 Gevrey 窗，令
$$
     f_\eta(E)=\int k_\eta(t)e^{itE}\,dt,\qquad
     J=\sum_i L_i B_i,\qquad
             \xi_\eta=\sum_i L_i f_\eta(H_R)B_i\Omega .
$$
先取张量和。取 Gevrey 阶 $1/\nu$，其中 $\delta=(2+\alpha)/(3+\alpha)<\nu<1$，$\alpha$ 是带权压强的固定指数。**固定** $\eta$ 时有正规延拓，并有
$$
 \begin{split}
      \limsup_R\|\xi_\eta\|&\le1,\\
   \limsup_R\sup_{\|A_0\|\le1,\ A_0\ {\rm in}\ W}
       |\langle A_0\Omega,\xi_\eta-J\Omega\rangle|&\le C\eta.         \tag{2}
 \end{split}
$$
$C$ 可依赖几何。另有对下文最重要的一项
$$
  [\xi_\eta]\in
      \overline{\operatorname{span}}\{[C]v:\quad
            v\in\mathcal K_0,\quad C\ {\rm 一致有界且支在}\ L\}.      \tag{3}
$$
$C$ 允许从物理空间输出到带标号的空间。

先说明 (3)。对包住 $B$ 的固定有界矩形，按[直接核分解 (2)、(3)、(8)](../action/direct.md#几何与参数)取矩形外变量为一。设 $E_j$ 为 $H_R$ 的 $[j,j+1)$ 投影。映射
$$
                         Y\longmapsto E_j f_\eta(H_R)Y\Omega
$$
的正规核范数至多 $C_\eta\exp(C(1+j)^\delta-c_\eta j^\nu)$。这只用两端物理能量 $j+1$ 的压缩及 Fourier 衰减。故 $j$ 尾在核范数中一致小，且 $\xi_\eta$ 有与 $R$ 无关的范数界。对于固定大 $m$ 的低段，可用同页有限坐标取得任意精度，项数与费用均一致有界。具体地，按任意给定 $\tau>0$ 可将 $\xi_\eta$ 以范数误差不超过 $\tau$ 写成固定有限和
$$
       \sum_\ell C_\ell v_\ell,\qquad
       v_\ell=\chi(H_R) f_\eta(H_R)Y_\ell\Omega ,
$$
其中 $\chi$ 为低段恒一、略大段外为零的连续函数，$Y_\ell$ 在包住 $B$ 的矩形内，$C_\ell$ 为 $J$ 在 $B$ 端的正规切片。必要时先将 $B$ 端算子张量恒等扩至包络矩形，再取坐标。
$[\chi(H_R) f_\eta(H_R)Y_\ell\Omega]$ 恰为 $\chi f_\eta$ 在极限能量上的函数演算作用于 $b(Y_\ell)\Omega$，因该函数连续且支撑有界。故属 $\mathcal K_0$。这给出 (3)。

证明 (2) 时取[单边截断 (4)–(5)](detector.md#真实收缩列)的实际收缩，改用[正序二分](../modular/order.md#结论)给出的 $V$。由[局部时间酉的带权估计](../modular/transport.md)，平滑后的压缩生成元 $K$ 有
$$
                \|E_i K\Omega\|\le C (1+i)e^{-c i^{\nu_0}}
$$
对某个 $\nu_0>0$ 成立。确实，二分的原压缩用形式界和极化给每个块至多 $C(1+i)$，再在平滑积分中对时间差频率 $i$ 取 Gevrey 分部积分。由真实酉与 $e^{itK}$ 的低能输入逼近，有 $\|(V(t)-1)\Omega\|\le C|t|+o(1)$。

在单边截断的 (5) 用 $s=Rt$，取 $\eta$ 小于其短时间余量。以 $k_\eta(t)dt$ 加权，仍作正求积，得到同一收缩映射 $\Phi$。对 $Z=\sum_i X_i B_i$，$X_i$ 支在 $W$，在真空输入和固定物理低端 $\mathbf1_{H_R\le m}$ 的输出上，积分右端为
$$
             \sum_i X_i f_\eta(RD_0) B_i\Omega .
$$
可将 $D_0$ 换成 $H$。事实上原格固定低带之外，$f_\eta(H_R)$ 的核费用由 (3) 的可和尾控制。$f_\eta(RD_0)$ 则拆成高端常数和固定原格带支撑的余项。常数乘 $Z\Omega$ 趋零，余项只付 $e^{C R^\delta}$ 的核费用，故均被 $e^{-c_\eta R^\nu}$ 消去。

所以对带相同附加标号、支在 $W$ 的所有收缩 $A_0$，取 $Z=A_0^*J$ 有
$$
    \|\mathbf1_{H_R\le m} A_0^*(\xi_\eta-\Phi(J)\Omega)\|=o(1).
$$
同页 (4) 和 $V$ 的真空界给 (2) 第二行。将上式作用于 (3) 的有限和，$m$ 取到足以覆盖 $\chi$ 的支撑，先固定 $\tau$ 后令 $\tau\downarrow0$，由 $\|\xi_\eta\|$ 的一致界知
$$
                   \|\xi_\eta\|^2-\langle\xi_\eta,\Phi(J)\Omega\rangle
                                                      \to0.
$$
这给 (2) 第一行。

## 保持同一循环空间的局部制备

对给定的有界区域 $U_1$，$\mathcal K_0$ 中有稠密集 $v=[Y_v]\Omega$，其中 $Y_v$ 一致有界，严格远离 $U_1$ 且支在某固定有界窗内，$[Y_v]$ 保持 $\mathcal K_0$。说明此处比仅有一次压缩多出的性质。

先给一个定义 $\mathcal K_0$ 的有限词。每个 $\alpha_t(b(Y))$ 可用近似恒等的紧支时间光滑窗涂抹。取包住各 $Y$ 的一个足够大的方窗，使时间均留在允许余量内。涂抹后的算子可以在此方窗中取一致有界、在 $\mathcal K_{\rm f}$ 上强实现它及伴随的格点列。用[一个方窗的能带代表](oriented.md#一致有界的两个局部代表)即可，因为在物理低能输入上，时间涂抹输出有物理能量紧性，而压缩正是所给时间积分。涂抹后的每个极限算子保持 $\mathcal K_0$，故有限乘积亦然。

先对原词作共同的时空平移，时间在一个开区间内，空间在一个远处开盒内，使上述大方窗全在 $U_1$ 外。平移后的原词向量均属所求闭包。由[联合谱锥](../action/regular.md#制备表)，仅在这个开集上消去各平移的向量便消去整个轨道。具体地，沿任一类时直线以正能谱作半平面边值唯一性，取三个线性无关的类时方向逐次延伸。故原向量也属此闭包，得证。

## 回到共同实现

如[仅在真空上恢复](oriented.md#仅在真空上恢复)，有 $J_1$ 及 $J_2$，前者支在 $X$ 并将 $D$ 上算子严格移到 $Q^c$ 和辅助，后者支在 $LB$，且
$$
                       \|(J_1-J_2)\Omega\|\le C\sqrt\epsilon+o(1).
$$
在 (2) 令 $A_0=J_1,\ J=J_2$。取 $\eta$ 任意小后由 (3) 得
$$
 \operatorname{dist}\!\left([J_1]\Omega,\
     \overline{\operatorname{span}}\{[C]v:\ v\in\mathcal K_0,\
                              \operatorname{supp}C\subset L\}\right)
                                          \le C\sqrt\epsilon .      \tag{4}
$$
对上一节的制备取 $U_1$ 包住所有 $W$。$Y_v$ 在 $L$ 和 $X$ 上均不动，故 $[J_1]v$ 到同一空间的距离至多 $C\|Y_v\|\sqrt\epsilon$，常数与 $\eta$ 无关。

取两个这样的向量 $v,w$。在 (4) 的闭包内，以附加误差 $\epsilon$ 分别选择逼近 $[J_1]v,[J_1]w$ 的有限和。用首节的同时实现，在 $Q,U^c$ 各取一个 $T$ 的代表 $T_1,T_2$，向量表包含 $v,w$ 和两份有限和中一切 $[C]$ 右侧的向量。两代表及伴随均与整个 $L$ 严格交换，故两份实现之差在每个有限和上为零。于是
$$
    \|[T_1]^*[J_1]v-[J_1]T^*v\|
       \le C\|T\|(1+\|Y_v\|)\sqrt\epsilon
$$
及 $T,w$ 对应式成立。这里只用了 $T_2$ 与 $J_1$ 交换，在辅助上各代表张量恒等。按[严格换位 (5)](oriented.md#仅在真空上恢复)比较任意 $D$ 上收缩的两个矩阵元，令 $\epsilon\downarrow0$，由稠密性即得 (1)。

因此只需在同一超滤下逐步删去有限个角区。每步开始时的 $Q$ 可为此前留下的任意区域，$U$ 仍可取一开始已有单独对易关系的类空矩形。没有要求各次恢复用同一套等距，或在此前恢复的输出态上再估计熵。本页没有证明所需的空环恢复小量，也未由临界性推出带权压强有界。
