# 带偏移的前两次逆矩与剩余轴的谱重

研究推导，待复核。固定 $N\ge2$，三维最近邻单位球面模型，沿第一格轴给 $X,Y$ 平面加化学势 $\mu$，同面实场 $hX$。逆温在正紧区间，$\mu$ 在实紧区间，$0<h\le1$。用边长为偶数 $L$ 的周期横截面，面积 $A$，记 $T$ 为层内作用各放一半的时间转移，$\lambda=\|T\|$，$P=T/\lambda$，$\psi$ 为归一首态，见[同面偏移](biased.md)。令 $U$ 是任一实单位内轴，$U_i$ 为层上相应坐标乘子。把
$$
    A^{-1/2}\sum_{i} e^{\mathrm i k\cdot i}
             (U_i-\langle\psi,U_i\psi\rangle)\psi
$$
在 $-\log P$ 上的正谱测度记为 $\omega_k$，$k=(k_2,k_3)$ 是横向格频。

## 结论

存在与频率无关的实系数 $a,b,d$，使
$$
 \boxed{\quad
      \int 2\sinh(E)\,d\omega_k(E)=a,\qquad
      \int 2\sinh(2E)\,d\omega_k(E)
                     = b+d[4-2\cos k_2-2\cos k_3],
        \qquad |a|+|b|+|d|\le C .
        \quad}                                                       \tag{1}
$$
常数不依赖横截面及 $h$。第一式是[一步逆矩](../disorder/massive.md#转移谱的质量)在有同面化学势时的版本。这里还把反向两步的差限制到最近邻。第二式在固定的无限横宽极限中至少保留相同的一致上界，以下对该式不用极限等号。

若 $N\ge3$ 且 $U$ 在化学势平面外，$a\ge c>0$。在[倾斜开路的层谱 (1)](loaded.md#一份正谱和两份导数)取 $\omega=\omega_0$，$M=\partial_h\mathcal P(\mu,h)$，$j=\partial_\mu\mathcal P(\mu,h)$。则对 $\mu>0$，
$$
 \boxed{\quad
       j\ge \frac{\sinh\mu}{a}\,M^2,\qquad
       \sum_{l\in\mathbb Z}\sum_y\langle U_0 U_{(l,y)}\rangle_{\mu,h}
                 \le \frac{a}{2(\cosh\mu-1)} .
        \quad}                                                       \tag{2}
$$
这两式对固定柱及横宽极限均成立。若固定 $\mu>0$ 后 $h\downarrow0$，$M\to m_\mu>0$，那么在任何 $j\to j_*$ 且 $\omega_0$ 收敛的列上，$j_*>0$ 且极限测度 $\omega_*$ 满足
$$
             \boxed{\qquad
                 \omega_*(\{\mu\})\ge \frac{m_\mu^2}{2j_*}.
                       \qquad}                                      \tag{3}
$$
所以偏移背景的磁化会在剩余实轴上产生恰在能量 $\mu$ 的谱重。由[增压的一阶跳跃](biased.md#体压强的导数与一阶跳跃)，这也是零实场化学势增压 $g$ 在该点斜率不连续的必要条件。仅有该原子并不能反推斜率跳跃。

## 局部乘子的定义域

写 $T=V K V$，$V$ 为半份层内作用的指数乘子，$K=\bigotimes_i K_i$，其中 $K_i$ 是单点纵向转移，已经含有偏移。单点球谐次数 $l$ 及平面角频 $q$ 上的本征值是
$$
           e^{\mu q}\Gamma(N/2)(2/\beta)^{N/2-1} I_{l+N/2-1}(\beta),
                  \qquad |q|\le l
$$
（荷号反向也可）。$U_i$ 只连 $l$ 相差一、$q$ 相差至多一的块。由[球谐本征值及递推](../pressure/kinetic.md#层上的两个算子)，这些相邻本征值之比和倒数均至多 $C(1+l)$，本征值自身有一致的阶乘尾。因此在有限球谐和上定义
$$
     R_i=K_i^{-1}U_iK_i,\qquad R_i^\dagger=K_i U_i K_i^{-1}
$$
后，两算子从球面一阶 Sobolev 空间到平方可积空间的范数一致有界。对每个次数块分解为三个角频位移后，各支上不同输入频率的输出相互正交，不必乘以球谐重数。

需要的向量是
$$
       D_i\psi=V^{-1}R_i V\psi=P^{-1}U_i\psi,\qquad
       D_i^\dagger\psi=V R_i^\dagger V^{-1}\psi=P U_i\psi .
                                                                    \tag{4}
$$
它们有统一二范数界。说明第一式的定义域及常数。固定 $i$，将 $V=V_i V_0$，$V_i$ 只含触及 $i$ 的层内作用与该处的场，$V_0$ 不含 $i$。$V_i^{\pm1}$ 及任意固定阶的局部导数一致有界。删除这些作用后，得到 $K_i\otimes T_{\rm 余}$。因合同乘子 $V_i$ 有上下界，
$$
         c\|K_i\|\,\|T_{\rm 余}\|\le\lambda
                          \le C\|K_i\|\,\|T_{\rm 余}\| .
$$
用首方程 $\lambda\psi=V_i(K_i\otimes T_{\rm 余}) V_i\psi$，$K_i$ 有一致的平滑界且范数离零，故 $\psi$ 在坐标 $i$ 的任一固定阶 Sobolev 范数一致有界。固定图上 $\psi$ 对全部坐标光滑。因为 $V_0$ 与 $R_i$ 对易，$D_i=V_i^{-1}R_i V_i$，故 $\|D_i\psi\|\le C$。对第一式左边作用 $P$，用 $K R_i=U_i K$ 即得 $U_i\psi$，从而第一式成立，且无需对整个层作无界乘积。第二式用 $K V\psi=\lambda V^{-1}\psi$，在固定层上 $V^{-1}\psi$ 属于 $K$ 的值域，故可直接核对。$D_i,D_i^\dagger$ 在光滑向量上互为形式伴随，且都将光滑向量送到光滑向量。

## 两步的消去

第一步在 $i\ne j$ 时，
$$
 \begin{aligned}
       \langle U_i\psi,P^{-1} U_j\psi\rangle
          &=\langle\psi,U_i D_j\psi\rangle\\
          &=\langle\psi,D_j U_i\psi\rangle
               =\langle P U_j\psi,U_i\psi\rangle .
 \end{aligned}
$$
因为 $U_i$ 是乘子，对不在 $i$ 处作球谐变换的 $D_j$ 可直接移位。第二步把 $P^{-2}$ 理解为两侧各作一次 $P^{-1}$ 的二次型。在 $i,j$ 不相同也不相邻时，
$$
 \begin{aligned}
        \langle P^{-1}U_i\psi,P^{-1}U_j\psi\rangle
          &=\langle\psi,D_i^\dagger D_j\psi\rangle\\
          &=\langle\psi,D_j D_i^\dagger\psi\rangle
                 =\langle P U_j\psi,P U_i\psi\rangle .
 \end{aligned}
$$
确实 $V_i,V_j$ 即使含公共邻点，也只在该点作乘法，且 $V_i$ 不含 $j$、$V_j$ 不含 $i$。故两个操作可交换。减去均值只增减首态上的项，在逆矩差中抵消。由横向平移和反射，上面右端的反序矩阵等于正序矩阵。因而第一次的差只有对角元，第二次的差支在对角和四个最近邻，系数一致有界。再用横轴互换得 (1)。

## 剩余轴的下界与极限

条件于 $P$ 平面的角 Fourier 展开中的所有边及场计数，保留平面外坐标。其余角作用给每点一份 $r_i^{n_i}$，$r_i$ 为平面半径，$n_i$ 为该点的平面腿数。其它作用为平面外的实点积。此为正概率，因所有角频均按非负系数展开且局部配平。任意固定时间周期上 $\mathbb E n_i\le C$ 一致成立。在所有平面边、场的系数同时乘 $\exp(1)$，增压至多 $C$ 乘体积，因改后逐边取模、原图只留平面零次项即可。凸性、平移和一条平面边有两端给出上界。

所以给定其它点和计数后，$U_i$ 的条件方差均值有统一正下界。只需限在 $n_i\le2C$，此事件概率至少为一半，单点作用有界，有限个固定幂的半径权都给严格正的余轴方差。取相邻时间的同点两次之差，用一次单点条件方差得
$$
            2\langle U_i\psi,(I-P)U_i\psi\rangle\ge c .
$$
这里按固定横宽先送时间周期到无穷。用 $r^{-1}-r\ge2(1-r)$ 于 $0<r\le1$ 即得 $a\ge c$。

固定 $h>0$ 送横截面到无穷，[层谱的弱收敛](loaded.md#由层谱读距离)及 (1) 的第二次矩上界给第一次矩一致可积，因而 $a$ 也有极限，记号不变。用 (1) 给出的 $a$ 在[两个导数 (1)](loaded.md#一份正谱和两份导数)中作 Cauchy，有
$$
        (M/h)^2\le
           \left(\int\sinh E\,d\omega_0\right)
           \left(\int\frac{\sinh E}{(\cosh E-\cosh\mu)^2}
                                                      d\omega_0\right)
                         =\frac{a j}{h^2\sinh\mu}.
$$
另用 $E\ge\mu$ 得 (2) 次式。固定正 $\mu$ 以后，(1) 和 $E\ge\mu$ 给总质量一致有界。对任意 $\delta>0$，(1) 的 $M$ 积分只需保留 $\mu\le E\le\mu+\delta$，余项有界 $C_{\mu,\delta}h$。在这个区间再用上述 Cauchy，取上极限得
$$
      m_\mu^2\le
       \frac{2j_*}{\sinh\mu}
          \int_{[\mu,\mu+\delta]}\sinh E\,d\omega_*(E).
$$
最后送 $\delta\downarrow0$ 即证 (3)。
