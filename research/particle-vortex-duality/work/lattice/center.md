# 标量热场加法中心的格距误差

**研究推导，待复核。** 在[原 GG 的共同反项](../diagonal/counterterm.md)上，从[带窗一步积分](../diagonal/window.md)、[小质量轨道](../diagonal/stability.md)及[块树消元](../diagonal/tree.md)读取标量模长平方的一阶压强系数。这里需要的是加法中心本身，不只是真空压强二差。以下仍是基于公开源码和邻近推导的纸面接续。

## 结论

取 $L=5^N$，细格步长 $\epsilon=\delta_0/L$，$g=e\sqrt\epsilon=E/\sqrt L$，$E=e\sqrt{\delta_0}$，固定 GG 的允许参数 $\kappa,\delta_0,e$，$n=ML$ 为允许环面边长，$V=n^3$。$G_*=G_{\mathbb Z^3}(0)$ 是单位格每个实分量的无质量对角 Green 值。则
$$
          \boxed{\quad
             m_{N,0}=E_{N,0}\rho_0^2
                          =2G_*+O_{\kappa,\delta_0,e}((1+N)g^2).
            \quad}                                                 \tag{1}
$$
先在充分大的允许有限环面取原反项证明，随后取[冻结热力学中心](../diagonal/freeze.md#结论)。由[全轴热场的单站估计](../gauge/thermal.md#结论)，有界物理质量平移也满足同一误差。这个计算不确定对数项的系数。由[带荷质量上界](upper.md#结论)立得 $M_{d,N}(t)\le C_{d,T}\sqrt g$，按格步计。

## 压强的两条割线

按[带窗压强分解 (2)](../diagonal/pressure.md#分解配分)写 $\mu_*$ 为原中心，$b=\pm s_0/L$，其中 $s_0>0$ 为充分小的固定数，使两条轨道 $\mu_*+b$ 都有[统一小质量控制](../diagonal/stability.md#结论)。质量系数的改变在格点指数中精确为 $-b g^2\sum_x \rho_x^2$。从细到粗写
$$
      L_j=5^j,\qquad s_j=L_{j-1},\qquad
      r_j=g\sqrt{s_j},\quad m_j=V/s_j^3,\qquad x_0=\epsilon
                   \quad(1\le j\le N).
$$
取 $J=N-j_0$，$j_0$ 为固定充分大整数，以便前 $J$ 步中 $r_j$、$x_0 L_j$ 均在[一步小球](../diagonal/window.md#统一的一步输入)内。记 $W_j^+,W_j$ 为两条轨道的第 $j$ 个无移除相互作用。$S_j(W)$ 是当步的 $\mathrm{SS}$ 密度，记
$$
     \Delta_j(F)=\sum_q\big(S_j(W_{j-1}^+)-S_j(W_{j-1})\big)(q,F).
$$
密度已按步后每个点归并 $125$ 站。令 $F_{\rm v}=(x_0,x_0,0)$ 为真空背景，$0$ 为全零背景。则
$$
   -\log\frac{Z(\mu_*+b)}{Z(\mu_*)}
        =b x_0^2 V+\sum_{j=1}^{J}\Delta_j(F_{\rm v})+
                                                O_{j_0}(V/L^3).    \tag{2}
$$
这里两边反项是实际取值，不对绝对误差求导。[真空仿射项](../gauge/pressure.md#去掉共同的线性项)来自 $-\mu x_0^2 V$。末 $j_0$ 个内步的各站密度有界，最粗层带窗积分的参数差及结构和余项同为 $O(V/L^3)$，由所引分解与[真空上的质量差](../diagonal/pressure.md#真空上的质量差)可得。除以 $|b|g^2V$，首项和末项都只花 $O(g^2)$，因为 $L=E^2/g^2$。

## 一步密度差的偶次估计

用 $F_j(U)$ 表第 $j$ 步之后的临界解，数据 $U$ 的标量两槽与键角均按该层归一，即在细单位中为 $U/L_j$。先记两个待用结论，$U$ 在固定小复球内。$\mathscr W_{j-1}$ 是上一步相互作用差的全体和在该步前数据上的函数，
$$
    \mathscr W_{j-1}(Z)=\sum_q
            (W_{j-1}^+-W_{j-1})(q,F_{j-1}(Z)).
$$
记 $\mathscr W_{j-1}^{(2)}$ 为其在零点的二次齐次项。以 $Y_j$ 表协方差 $H_j(0)^{-1}$ 的实中心高斯标签，$H_j(0)$ 是[零背景的经典步 Hessian](../diagonal/window.md#结论)。$\mathcal E_j y$ 为标签到归一数据的线性位移去掉 $r_j$，其标量两坐标即实、虚标签，键按自由键延拓。则
$$
\begin{aligned}
       |\Delta_j(F_j(U))| &\le C m_j |b| s_j r_j^2 ,                 \tag{3}\\
       \Delta_j(F_{\rm v})
           &=r_j^2 E\,\mathscr W_{j-1}^{(2)}(\mathcal E_j Y_j)
                              +O(m_j |b|s_j r_j^4).                 \tag{4}
\end{aligned}
$$

**辅助参数。** 由[轨道的一阶差](../diagonal/stability.md#变量和局部界)，
$B_j=(W_{j-1}^+-W_{j-1})/(b s_j)$ 的局部界一致。给步输入取 $W_{j-1}+t B_j$，$t$ 为固定小盘中的辅助参数。保留背景及所有局部系数，按[步积分的复参数方法](../diagonal/window.md#复参数与统一无零盘)只把标签级数中的显式 $r_j$ 换成 $w$。经典第 $l$ 次项乘 $w^{l-2}$，相互作用第 $l$ 次项乘 $w^l$，两组都减去零标签值。记半径 $P$ 积窗上归一积分的负对数除以 $m_j$ 为 $b_P(U,w,t)$。取 $P_j=K^2(-\log r_j)^8$，则
$$
      \Delta_j(F_j(U))=m_j\big(b_{P_j}(U,r_j,b s_j)
                                      -b_{P_j}(U,r_j,0)\big).
$$
这里 $b s_j$ 落在所取辅助盘内，可一开始缩小 $s_0$。

**为何可对一般小数据使用同一解析估计。** 只需对任意实方向 $U_0$（上确界至多一）考察 $U=\zeta U_0$，再由实二次型极化。这种方向的临界解由[小数据解界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L62-L72)和[全纯性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L17-L27)在固定 $\zeta$ 盘给出。上一页使用常量背景处的各项依据均保持。具体地，[第一阶消失与零背景形式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L38-L50)只要求背景临界且小。经典项和 $W,B_j$ 的[标签系数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTay.lean#L26-L40)仍满足[网络衰减 (3)](../diagonal/window.md#统一的一步输入)，$t$ 只在交互项上线性进入，对于非实参数直接取系数的复线性组合。以零背景形式为基准，二阶项的改变由 $\zeta$ 盘 Cauchy 估计至多 $C|\zeta|$ 乘原指数核。故[步积分定理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepW.lean#L81-L102)的小量仍为
$$
                       C\big(|\zeta|+(P^3+(1+|t|)P)|w|\big).
$$
取固定小 $\zeta,t$ 盘和 $|w|<r_0 P^{-3}$ 即得无零及一致 $|b_P|\le C$。变换 $y\mapsto-y$ 使 $w$ 为偶参数。$w=0$ 的常数项与 $t$ 无关。

**去掉窗口对数。** 在实参数方块，$P\le P'\le2P$，用[实窗高斯输运 (5)](../diagonal/window.md#变动窗口的实参数代价)，
$|b_P-b_{P'}|\le C e^{-c'P^2}$。对任意上述实数据方向和实 $t$，该证明只用零标签 Hessian 的实正下界、指数衰减及余项在 $3P$ 窗中梯度至多 $C/P$，与这里完全相同。把[实轴小量的解析延拓](../diagonal/window.md#消掉窗口的对数幂)逐个应用于 $\zeta,w,t$，得在稍小的固定 $\zeta,t$ 盘上
$$
             |[w^h](b_P-b_{P'})|\le C_h P^{3h} e^{-c''P^2}
                                     \qquad (h=2,4).
$$
故二、四阶系数有一致上界，且与 $P\to\infty$ 的极限误差至多 $C e^{-c'''P^2}$。同样可对 $t$ 微分。用 $w$ 偶性和 Cauchy，$P=P_j$ 时六阶以上余项及其 $t$ 导数至多 $C r_j^6 P_j^{18}\le C' r_j^4$。于是 $t$ 从零到 $b s_j$ 取差，得 (3)。这里若只在每个 $w$ 固定时从压强估计去微分，会丢掉显式的 $r_j^2$。

真空的层后数据与零数据之差为 $O(x_0 L_j)=O_{e}(r_j^2)$，由 (3) 的 Cauchy 估计，改成全零背景只付 (4) 的误差。全零背景时 $\mathscr W_{j-1}$ 的一次项因标量整体反号与角共轭消失。故 $[w^2]$ 中涉及 $t$ 的差只有相互作用的二次项，系数正是以零背景经典步 Hessian 为协方差逆的高斯期望。按[标签的实际定标](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L95-L125)，步前归一数据位移为 $r_j\mathcal E_j y$。先在固定有限维度令辅助 $P$ 趋无穷读出该二阶系数，再用上述窗口比较返回 $P_j$，得到 (4)。

## 质量插入的全局二次型

设 $\mathcal H_{j-1}$ 是 $F_{j-1}$ 在数据零点的细标量线性化，作用于归一化的步前标量数据。零背景下不依赖角的一阶变化。则对任意实步前数据 $Z$，有
$$
     \left|\mathscr W_{j-1}^{(2)}(Z)
         - b\|\mathcal H_{j-1} Z_{\rm scalar}\|_2^2\right|
                   \le C |b|s_j r_j^2 \|Z\|_2^2 .                 \tag{5}
$$
在 $j=1$ 时 $\mathcal H_0$ 为恒等，(5) 是最细初值。

为证 (5)，在第 $j-1$ 层小数据临界解上用[总站点和递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L126-L130)。相对于零场扣掉常数后，恰有细点初始质量差 $b\sum_x|\psi_x|^2$ 和各个 $l<j$ 的 $\Delta_l$ 之差。步 $l$ 的背景用其自己的归一数据来读，零点线性化的上确界算子范数至多 $C L_l/s_j$。这是[从粗到细的归一化界](../gauge/coercivity.md#逐步误差的额外小量)在零处的版本，可由[逐层数据递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L81-L87)直接读出。角的平均不放大，标量的相位在零处乘零，原细标量导数至多 $C/s_j$，残差递推的系数至多 $1/25$。各 $\Delta_l$ 在数据零点的一阶也由对称性消失。故在 $\|Z\|_\infty\le1$ 的实方向，以 (3) 的二阶 Cauchy 界求和，所余至多
$$
        C|b|\sum_{l<j} m_l s_l r_l^2 (L_l/s_j)^2
           \le C' |b| m_j s_j r_j^2 .
$$
左边对应的总二次型对第 $j-1$ 层整格平移不变。在每一动量的实正弦、余弦方向上用刚才的上界，并对固定个标量与角分量极化，除以 $m_j$ 即得 (5)。这是先在**完整数据**上取符号，之后才代入自由键标签；无需假设块内的树截面保留一步平移。

## 迹的求和

$\mathcal E_j$ 在 $\ell^2$ 上有一致界，因为每个自由键只参与本块内有界个输出。$E\|Y_j\|_2^2\le C m_j$。把 (5) 代入 (4) 后有
$$
        \Delta_j(F_{\rm v})= b r_j^2
                     E\|\mathcal H_{j-1}Y_{j,\rm scalar}\|_2^2
                               +O(m_j |b| s_j r_j^4).
$$
在[块树总 Hessian](../diagonal/tree.md#合并高斯消元)中，取零背景，固定第 $J$ 层数据为零，将步间标签取独立高斯。由 Schur 消元，细标量是各级独立条件涨落的线性延拓之和。第 $j$ 步的标量位移在细单位为 $g/\sqrt{s_j}$，归一后为 $r_j$，延拓正是 $\mathcal H_{j-1}$。反方向先消去中间层标量，则每个实分量的细格协方差为 $g^2 K_x^{-1}$，其中
$$
      K_x=\mathcal L+\mathrm{pin}(J)L_J^{-2}P_{L_J}
                                     -4\kappa x_0^2 I .
$$
$P_{L_J}$ 为块常量投影。因两个实分量在零背景相同，故
$$
          \sum_{j=1}^J r_j^2 E\|\mathcal H_{j-1}Y_{j,\rm scalar}\|_2^2
                            =2g^2\operatorname{Tr} K_x^{-1}.
$$
这是普通有限高斯的全方差恒等式，不涉及相互作用场的独立性。

最后 $m_j s_j r_j^4=V g^4$，每步余项求和至多 $C |b|V N g^4$。由[软钉迹比较](../diagonal/tree.md#两个迹)，$V^{-1}\operatorname{Tr}K_x^{-1}=G_*+O(L_J^{-1}+x_0^2 L_J+n^{-1})=G_*+O(g^2)$。代回 (2)，对 $b$ 的两种符号同时得到
$$
       -\frac{\log Z(\mu_*+b)-\log Z(\mu_*)}{b g^2 V}
                     = 2G_*+O((1+N)g^2).
$$
由凸性，实际中心的 $E\rho_0^2$ 夹在两条割线之间，得 (1)。
