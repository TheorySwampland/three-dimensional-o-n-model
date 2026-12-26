# 同一反项下固定物理质量差的深 Higgs 族

**研究推导，待复核。** 使用[质量稳定性](stability.md)的中心选择、[真空参数比较](vacuum.md)的记号。$d$ 表示最粗格距，$\epsilon=d5^{-N}$，$E=e\sqrt d=e^{-\ell}$，$g=e\sqrt\epsilon$。$\kappa>0$ 固定。原物理真空参数是 $x_0=\epsilon$，反项为 $d_*(N,n)=2g^2\mu_*$。以下由细到粗编号 $j$，最粗为 $N$。

## 结论与量词

可在选 $d$ 前固定一个充分小的 $d_{\max}>0$。取 $0<d\le d_{\max}$。对每个满足 $0<\lambda d\le d_{\max}$ 的固定 $\lambda>0$，下列质量反项仍给有隙的深 Higgs 族
$$
 \boxed{\qquad
     d_*(N,n)+\left[4\kappa(1-\lambda^2)
                            +\frac{2 e^2 s}{d}\right]\epsilon^2 .
          \qquad}                                                    \tag{1}
$$
这里 $s$ 保留一个固定的小开区间。$\ell$ 充分大，允许门槛依赖 $d,\lambda$。对任意**预先指定的有限组** $\lambda$，取共同边长及 $\ell$ 门槛，在原反项上同时成立。无移除递推的界对上列全部 $\lambda$ 一致。下文将其与末层各定理的门槛分开。

按原 $\epsilon$ 读物理坐标时，(1) 在固定充分弱耦合仍有冻结层、非零单位磁通与分离截断四点、质量导数场的分离二点、联合旋转及共同实时间局域场。在弱耦合下，以各自当前均值中心化，任一联合聚点给
$$
          (T^\circ,Y)\Longrightarrow
                   (2\lambda\phi_{\lambda\sqrt{8\kappa}},
                              Y_{{\rm P},\lambda}).                  \tag{2}
$$
两者为独立自由场。$\phi_m$ 为质量 $m$ 的标量，$Y_{{\rm P},m}$ 为质量 $m$ 的 Proca 场强对偶，协方差分子保持 $|p|^2 I-pp^\mathsf T$。收敛含义同[径向弱极限](radial.md#结论)。特别可先规定任意有限个物理质量平方差 $t<4\kappa$，再选 $d$ 使 (1) 覆盖这些差值。这里没有到达 $\lambda=0$ 的结论。

## 精确换元

在裸作用中，模长势为
$$
          \kappa g^2(\rho^2-x_0^2/g^2)^2 .
$$
改为 $x_0=\lambda\epsilon$，只给原作用添加 $2\kappa(1-\lambda^2)\epsilon^2\rho^2$ 及常数。保持 $\mu=\mu_*+s/L$，就得到 (1)。新读法是
$$
          d'=\lambda d,\qquad
       \epsilon'=\lambda\epsilon,\qquad
                 e'=e/\sqrt\lambda,\qquad E'=E.
$$
因此最细耦合、全部尺度耦合和所有锐窗都相同。小场核只用格层，也可原样保留。须证明的是 $\mu_*$ 对新真空仍给逐层有界轨道。不能重新使用存在性而另取一次反项。

## 比较总作用

先令 $s=0$。以 $\sigma=1,\lambda$ 标记两份递推，记
$$
   W_j^\sigma=\mathrm{WW}_\sigma(\mu_*,N-j),\quad
   A_j^\sigma=L_j^{-2}\mathrm{mm}_\sigma(\mu_*,N-j),\quad
   \mathcal W_j^\sigma=\sum_q W_j^\sigma(q,\cdot).
$$
以 $\mathcal B_j^\sigma$ 表示第 $j$ 步的 $\mathrm{SS}$ 总和。在实小场上，它就是[该步正积分的负对数](window.md#复参数与统一无零盘)加同一个常数。对复小场只使用 $\mathrm{SS}$ 的全纯性和局部界。

原轨道在某个上界 $C_0$ 中，以下允许先缩小局部类定义域和速率。设新轨道在第 $j$ 步以前已有充分大的固定上界 $C_1$。则[一步局部定理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L63-L80)给第 $j$ 步的 $\mathrm{SS}$ 一个与 $C_1$ 无关的上界，只需在选 $C_1$ 后保证所有 $(P_j^3+C_1 P_j)r_j$ 足够小。$P_j,r_j$ 见[一步经典能量](vacuum.md#一步经典能量与实积分)。[提取及有限步重排](stability.md#线性部分和余项的传递)给 $W_j^\lambda$ 全纯性与暂时的有限一致上界，其大小允许依赖 $C_1$。后面用总作用的常量二次项把它改回 $C_1$。

对新参数下的第 $j$ 级小场临界构形 $F$，定义
$$
      \bar F_j=F_j^1(u_j^\lambda(F)),\qquad
      Q_j(F)=m_j^{-1}
     \big(\mathcal W_j^\lambda(F)-\mathcal W_j^1(\bar F_j)
               -\mathcal W_j^\lambda(0)+\mathcal W_j^1(0)\big).
$$
这里是**相同数据**处的两解，$0$ 表示零构形。取充分小的固定 $c_*>0$，用
$$
       D_j=\sup\{|Q_j(F)|:F\text{ 实临界},\ |F|_j\le c_*\}.
$$
$D_0=0$。以下参数的小球互留固定余量，说明如下。先取局部类的域，给[小场比较 (1)–(2)](vacuum.md#同一数据的两个解)与一步指数估计留一个较小球。再将 $c_*$ 取到使 $|F|_j\le 2c_*$ 的数据、旧解及全部所读的低层构形都在该较小球内。$|F|_{j-1}\le |F|_j/5$，故对 $|F|_j\le c_*$ 的步前位移，只要 $|r_j y|_\infty$ 在一个固定的小盘内，位移解仍在 $c_*$ 球内。这由[位移界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L67-L73)或同参数的 (1) 得到。最高步原窗也落在该盘内。

由[总和递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L112-L132)消掉常数项，
$$
 \begin{aligned}
   Q_j(F)&=125 Q_{j-1}(F)+R_j(F),\\
   R_j(F)&=m_j^{-1}\big[
          \mathcal W_{j-1}^1(\bar F_{j-1})
                     -\mathcal W_{j-1}^1(\bar F_j)
                 +\mathcal B_j^\lambda(F)
                     -\mathcal B_j^1(\bar F_j)\big]_{F=0}^{F}.
 \end{aligned}                                                       \tag{3}
$$
方括号表示减去零构形的值。$\bar F_j$ 也是旧参数的第 $j-1$ 级临界构形，但其数据一般不同于 $\bar F_{j-1}$。这一项需要保留。每个 $R_j$ 在上述复小场域有一致常数界，依赖此前选定的局部类。作为第 $j$ 级数据的函数，它在零处的一阶导数全部消失。对两标量数据同时反号来自常相位 $\pi$，对纯键数据反号来自电荷共轭，数据解的相应对称性由方程和唯一性给出。

## 单步实差

取 $\alpha=19/20$。以下使用实轴小量估导数的初等事实。函数在固定复盘内全纯且一致有界，在实直径上不超过 $a$。在一个固定较小的实区间内，任意固定阶导数至多 $C_\alpha a^\alpha$。例如先按二分之一盘半径截 Taylor 多项式到次数 $m$，在更小固定实区间余项及其固定阶导数至多 $C_k m^k 2^{-m}$。多项式的实区间 Markov 不等式反复用 $k$ 次给 $C_k m^{2k}(a+C2^{-m})$，取 $m$ 为 $1+|\log a|$ 的充分大倍数即可。$a=0$ 用恒等定理。

若 $F$ 实、$|F|_j\le c_*$，有
$$
 \boxed{\quad
      |R_j(F)|\le C\left(\delta_j^\alpha+
                            r_j P_j D_{j-1}^\alpha\right).
        \quad}                                                      \tag{4}
$$
证明如下。

* (3) 第一项与第二项之差按步前体积计为 $O(\delta_j)$。由[数据差 (2)](vacuum.md#同一数据的两个解)，两份步前数据在相应范数相差 $O(\delta_j)$。沿连线取固定余量的复盘，用旧 $W_{j-1}$ 的全纯性和上界即可。两级的体积只差 $125$ 倍。
* 比较两套步积分的实对数。经典部分的代价由[积分差 (5)](vacuum.md#一步经典能量与实积分)控制。对任一窗口标签 $y$，记 $Y_\lambda(y)$、$Y_1(y)$ 为分别从 $F,\bar F_j$ 作步前位移的解，$\bar Y(y)$ 为将 $Y_\lambda(y)$ 的第 $j-1$ 级数据交给旧参数所得的解。$\bar Y(y)$ 与 $Y_1(y)$ 的数据差仍为 $O(\delta_j)$，因为位移相同。故将后者上的旧总相互作用换成前者，只付 $O(m_{j-1}\delta_j)$。
* 剩下的新旧相互作用差，在减去零标签的值后恰为
  $$
              m_{j-1}\big(Q_{j-1}(Y_\lambda(y))-Q_{j-1}(F)\big).
  $$
  沿归一化位移直线，以 $r_j y/\|r_j y\|_\infty$ 为方向。固定复盘上由两套各自局部界得一致有界，实盘上由球的余量得 $D_{j-1}$ 界。用上面的导数估计，此项绝对值至多 $C m_{j-1} r_j P_j D_{j-1}^\alpha$。零位移显然满足。
* 在两套完整步指数间作线性插值。位移相互作用使用以上逐点界，经典差使用积分二阶界，两端窗口相同。对 $F=0$ 同样成立，即得 (4)。

这一比较没有要求不同参数的 $W$ 在同一个系统范数下作差。

## 跨级求和

将 (3) 从 $j$ 级展开到底。对第 $j$ 级实构形 $|F|_j\le c_*$，它在所有 $l\le j$ 上都是第 $l$ 级临界构形，且
$$
          |u_l^\lambda(F)|_l^{\rm dat}
                      \le C c_* L_l/L_j .
$$
在数据方向上取固定小半径，沿实直径解仍在 $c_*$ 球内，沿复直径所在盘有一致上界。由 (4)、二阶实导数估计及 $R_l(0)=R_l'(0)=0$，
$$
          |R_l(F)|\le
              C (L_l/L_j)^2
               \left(\delta_l^{\alpha^2}
                           +(r_l P_l)^\alpha D_{l-1}^{\alpha^2}\right).
$$
上式先用于 $L_l/L_j$ 足够小的项，其余固定级数直接用 (4) 并放大常数。由 $125^{j-l}=(L_j/L_l)^3$，
$$
       D_j\le C\sum_{l=1}^j\frac{L_j}{L_l}
                \left(\delta_l^{\alpha^2}
                            +(r_l P_l)^\alpha D_{l-1}^{\alpha^2}\right).
                                                                    \tag{5}
$$

记 $u_l=L_l/L$，这里 $u_l$ 只表示级比。$\delta_l\le d_{\max}^2 u_l^2$，且
$$
             r_l P_l\le C_K E(1+\ell)^8 u_l^{2/5}.
$$
若此前 $D_k\le u_k^{8/5}$，则 (5) 中两个幂次分别为 $2\alpha^2$ 与 $2\alpha/5+8\alpha^2/5$，均大于 $8/5>1$。几何求和得到
$$
       D_j\le C\left(d_{\max}^{2\alpha^2}
               +[C_K E(1+\ell)^8]^\alpha\right)u_j^{8/5}.          \tag{6}
$$
括号连同常数可先减小 $d_{\max}$、再取 $\ell$ 充分大而任意小。

## 闭合局部界

对第 $j$ 级常数据 $\zeta=\zeta'=z/L_j$，键数据零，$Q_j$ 的 $z^2$ 系数为 $A_j^\lambda-A_j^1$。说明这一点。取常细场 $F_c$，[所读常数据](window.md#统一的一步输入)的一次系数是 $D_j^{\rm lin}=1-4\kappa x_0^2L_j^2/\mathrm{pin}(j)$，最细级取一。总相互作用在 $F_c$ 的 $c^2$ 系数为 $m_j(D_j^{\rm lin})^2\mathrm{mm}_j$。这是因为[抽取定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L82-L100)在总和的常数据上正读两标量槽的混合二次系数，纯平方项由常相位消掉。由细向粗递推时，步前总作用在这一系数上可换为 $\mathrm{mm}_{j-1}$ 乘其数据模平方和，见[常量系数 (5)](../gauge/shift.md#只用最后固定步数的压力余项)。在零附近反解常数据即可。于是再用一次实导数估计，
$$
                      |A_j^\lambda-A_j^1|\le C D_j^\alpha .
$$
其复盘上界只用当前步暂时的有限界。把 (6) 的系数取足够小，便有 $|A_j^\lambda|\le C_0+1$。

选常数的顺序如下。先定原局部类与 $C_0$。在任一步，若所有已抽取的 $A_l^\lambda$ 至多 $C_0+1$，且步密度有一步定理的界，则[重排公式及余项衰减 (4)](stability.md#线性部分和余项的传递)把各 $W_l^\lambda$ 的局部类上界控制在只依赖这些数和固定域、速率的常数内。事实上各步的余项读到当前级，体积求和及系统搬移后有可和的 $(3/5)^{j-l}$。取 $C_1$ 大于这个上界和 $C_0+1$。暂时界只须从 $C_1$ 界递推一步，故现在可定 (4)–(6) 和实导数估计的常数。取 $d_{\max}$ 足够小并取大 $\ell$，以 $D_0=0$、$|A_0|=|\mu_*|\le C_0$ 开始，即可逐步保持全部界。若需同时留出 $s$ 窗口，按[质量方向差分](stability.md#留出固定质量区间)在上述 $C_1$ 外再留固定余量。$K$ 及后续 GG 参数使用这一较大的基准界，在 $d_{\max}$ 及 $\ell$ 前固定。$C_K$ 只进入可由小 $E$ 控制的项。

## 传回层律和物理单位

至此无移除区已有 [Good 所需全部轨道界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L56-L84)，原 $\mu_*$ 保持不动。对指定的 $d'=\lambda d$，用同一 $K$、同一 $\ell$ 在[几何构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L279-L380)中重取其余数据。这样只使用了给定 $\mu$ 的界。末层的各个 [TPre](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L122-L132) 在 $d'$ 后另选 $C_t$、门槛，给出[原层族结论](../gauge/family.md#共同结论)与[联合局部律](local.md#结论)。对任一固定 $N$，原冻结列上的反项只增加 (1) 的显式项。原有均值集中及[压强形状比较](freeze.md#结论)适用。

[压强二阶差](pressure.md#结论)及[联合响应](response.md)只使用当前中心的有界轨道和内闭区间的质量差，不使用该中心末层的零提取条件。故[分离见证](witness.md)、[联合重构](scalar.md)和[弱耦合极限](radial.md)均可用在该 $d',e'$。在重排到更细网格时也只需上述有界轨道。原单位下 $f_\lambda(x)=f(x/\lambda)$，
$$
    J(f)=\lambda^{-1}J'(f_\lambda),\quad
    Y(f)=\lambda^{-3/2}Y'(f_\lambda),\quad
    T^\circ(f)=\lambda^{-3/2}(T')^\circ(f_\lambda).
$$
这由 $J$ 的细面权 $\epsilon/(2\pi)$、$Y=J/c_e$ 及 $T$ 的站点权 $e\epsilon^2$ 直接得到。原物理隙下界为新单位下界的 $\lambda$ 倍。两个归一化乘子均在 $p/\lambda$ 处读取，得 (2)。对有固定中心的 $T$，这里可在各 $\lambda$ 处分别减掉 $s=0$ 的均值，不预设不同 $\lambda$ 的均值相同。
