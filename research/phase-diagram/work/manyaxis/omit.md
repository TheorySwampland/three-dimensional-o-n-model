# 保住一份单调事件的概率，只留一份迹有界的高斯观测

**研究推导，待复核。** 用[互补高斯记录的终端格条件](uncouple.md)及原单元[切向线性报告的极限](../../../ising-to-o-n/work/non-gaussianity/cascade/tangentline.md#软投影和极限)。以下在任意有限真实零场图上，$N\ge5$。沿用两正交平面 $P,Q$，投影平方长度表 $x,y$，互补坐标 $u$，补对角 $M\succeq0$，并取任意实阵 $B$ 使
$$
                     B^{\mathsf T} B=M\otimes I_{N-4}.
$$
特别可按边取 $B$ 的每行只读两端某一分量的和乘 $\sqrt{J_{ij}}$，此时对角为入射边强度的总和。

## 结论

固定可测事件 $E$，不要求单调，令 $p=\mu(E)\in(0,1)$。有一份只使用 $u$ 与独立随机数的预备记录 $\mathcal A$，给出它以后
$$
 \boxed{\begin{aligned}
       \Pr(E\mid\mathcal A)&=p,\\
       d\mu_{\mathcal A}&\propto
             \exp\big(h\cdot u-\tfrac12 u^{\mathsf T}
                          (M\otimes I_{N-4}-R)u\big)\,d\mu,\\
       0\preceq R&\preceq M\otimes I_{N-4},\qquad
                              \operatorname{tr} R\le\|M\|_{\rm op}.
 \end{aligned}}                                                     \tag{1}
$$
$h,R$ 都由记录读出。于是只剩下精度为 $R$ 的一次普通高斯观测需要补齐，就得到未保留互补耦合的终端。注意迹界不乘图的大小或 $N-4$。保留 $b$ 个指定有界读数的均值时，迹上界乘 $b$ 即可。

在 (1) 中再抽取
$$
               Z=R^{1/2}u+\zeta,\qquad
               H=h+R^{1/2} Z,\qquad
                         \zeta\ \text{独立标准高斯}.
$$
给出 $\mathcal A,Z$ 后的自旋律正是[终端 (1)](uncouple.md#条件比较)，场为 $H$，$c_i=M_{ii}/2$。而且
$$
           H\mid s\ \sim\
                \mathcal N((M\otimes I_{N-4})u, M\otimes I_{N-4}).
                                                                    \tag{2}
$$
这里 (2) 不再给定 $\mathcal A$。整个终端边缘与不做任何自适应选择的普通全量观测一致。故[终端统一输运](uncouple.md#终端的统一输运)也可在这次补齐后使用。

## 一份切向高斯报告

令 $S=Bu$。用 $a_t,D_t$ 记录累积的线性系数及精度，后验密度相对原律正比于
$\exp(a_t\cdot S-S^{\mathsf T}D_t S/2)$。设
$$
    v_t=\operatorname{Cov}_t(S,\mathbf1_E),\quad
    P_t=\frac{v_t v_t^{\mathsf T}}{\epsilon+|v_t|^2},\qquad
    L_t=I-P_t .
$$
从零开始解
$$
            da_t=L_t S\,dt+L_t^{1/2}\,dW_t,\qquad
                          dD_t=L_t\,dt,\qquad 0\le t\le1 ,
$$
$W_t$ 为独立布朗运动。固定 $\epsilon>0$ 后系数有界且局部 Lipschitz，按漂移变换得到所写的真实后验。创新公式给事件的预测鞅二次变差率
$v_t^{\mathsf T}L_t v_t\le\epsilon$。因此只读 $(a_1,D_1)$ 已有该后验，且事件概率的均方变化至多 $\epsilon$。有 $0\preceq D_1\preceq I,\ \operatorname{tr}(I-D_1)\le1$。

只需让 $(a_1,D_1)$ 连同自旋取一个共同弱极限，因漂移和扩散有界而紧。给定终点的后验公式右端对终点连续，对任何固定有界可测自旋读数都如此，因自旋空间紧，分母严格正。对连续读数取联合极限，再按单调类延拓，证明极限中仍有该后验。特别预备记录给出后 $E$ 的条件概率仍等于 $p$。后验密度只读 $u$，故极限记录也可由给定 $u$ 后补独立随机数生成。取 $h=B^{\mathsf T}a_1,\ R=B^{\mathsf T}(I-D_1)B$ 即得 (1)。多个预测时将 $v_t$ 换成以各个协方差为列的阵 $V_t$，$P_t=V_t(\epsilon I+V_t^{\mathsf T}V_t)^{-1}V_t^{\mathsf T}$。

补齐一次普通高斯观测后，似然相乘即得所述终端。在固定 $\epsilon$ 的构造中，给定 $s$，
$$
       H-B^{\mathsf T}B u=B^{\mathsf T}\int_0^1 L_t^{1/2}\,dW_t
                                                +R^{1/2}\zeta .
$$
把第二项用另一段时长一的独立布朗运动积分表示。两段合成的连续鞅末端括号恰为确定矩阵 $B^{\mathsf T}B$，不是仅期望等于它。对任一实方向用指数鞅，得 (2)。终点联合弱极限保留这条公式。

## 若发生隔离

设 $E=\{x\in A\}$ 是同向单调事件，写
$$
          \varepsilon=p^{-1} E(\mathbf1_A(x)-\mathbf1_A(y))^2 .
$$
令 $g(H)$ 为终端中 $E$ 的概率，$D=\mathbf1_{\{g(H)>1/2\}}$。由[反向比较 (2)](uncouple.md#条件比较)和二值错判界，
$$
       E|D-\mathbf1_E|\le p\varepsilon,\qquad
       E\left|E[D\mid\mathcal A]-p\right|\le p\varepsilon .           \tag{3}
$$
所以终端可把信号读出，预备记录中事件概率却完全不变。

更明确地，先按原律抽同一份 $\mathcal A$，再各自按 $E,E^c$ 条件独立抽两份自旋并补齐，记两端场为 $H^+,H^-$。令 $p\le1/2$。条件概率恒定确保两端边缘是真实的两个事件律。由 (3)，
$$
               \Pr\{D(H^+)=1,\ D(H^-)=0\}\ge 1-2\varepsilon .
$$
这里把 $D$ 看作场的函数。事实上对任意 $0<\tau<1$，
$$
     \Pr\{g(H^+)<1-\tau\ \text{或}\ g(H^-)>\tau\}
                 \le \varepsilon/\tau ,
$$
因为两侧错误的软概率均值分别为 $E[g(1-g)]/p$ 及 $E[g(1-g)]/(1-p)$。结论对任意给定的单调 $A$ 成立。场可以写成
$$
           H^\pm=h+R u^\pm+R^{1/2}\zeta^\pm .                      \tag{4}
$$
故两端场之差除独立噪声外，来自同一个半正定阵。噪声差的均方范数至多 $2\|M\|_{\rm op}$，信号项 $R(u^+-u^-)$ 还没有这样的估计。特别迹有界不能单独换成这一项总能量有界。

## 预先分区的版本

可预定 $B$ 的行指标的任意分割。每块各按当前协方差列在本块的限制形成 $P_t$，取直和，仍然使总括号率至多块数乘 $\epsilon$。可以分别在每块取极限，给出
$$
    R=\sum_a R_a,\qquad
       0\preceq R_a\preceq B_a^{\mathsf T} B_a,\qquad
              \operatorname{tr}R_a\le \|B_a\|_{\rm op}^2 .
$$
$B_a$ 为该组行。补报告的噪声可按组独立。该版本能防止一组上的长程信号通过另一组少数位置的大系数直接改变场，代价是总迹上界变为各组上界相加。
