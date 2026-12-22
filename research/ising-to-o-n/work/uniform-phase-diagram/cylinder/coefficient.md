# 面积时间的扩散系数等于体刚度倒数的一半

取三维零场最近邻单位球面铁磁，$2\le N<\infty$，固定有序点 $m>0$，体刚度 $\rho=m^2/A_T$。取周期正方截面，边长 $L$，面积 $A=L^2$。先送时间至无穷，用真空平稳层链。记 $M_j$ 为第 $j$ 层的自旋平均，$E_q$ 为一个平面上第 $q$ 荷的首能量，$c_q=|q|(|q|+N-2)$。以下为研究证明，待复核。

## 定理

当 $L\to\infty$，
$$
 \boxed{\qquad
       E_q\sim \frac{c_q}{2\rho A}
                       \qquad(1\le |q|=o(A)).
          \qquad}                                                    \tag{1}
$$
对 $q\ge1$ 且 $q=o(A)$，$E_q-E_{q-1}\sim(2q+N-3)/(2\rho A)$。在层均值上有
$$
 \boxed{\begin{aligned}
    M_{\lfloor At\rfloor}/m
        &\ \Longrightarrow\
         \text{平稳球面布朗运动，生成元 }(2\rho)^{-1}\Delta_{S^{N-1}},\\
    \frac A j\mathbb E|M_j-M_0|^2
        &\ \longrightarrow\ (N-1) A_T
                              \qquad(1\ll j\ll A).
 \end{aligned}}                                                      \tag{2}
$$
首行用线性插值及局部一致拓扑。特别地，[方向过程](memory.md)、[固定荷首态](charge.md)、[完整热迹](trace.md)及沿该过程建立的[路径族](circle.md)在各自原有条件下都可以沿全部偶宽取 $b=1/(2\rho)$，没有柱宽子列的参数选择。

下面先在[正交与面对角热迹条件 (1)](frequency.md#热迹条件与结论)下证明 (2) 和 $1\le |q|=o(L)$ 的 (1)。[有序压强幂界](../ordered/thermal.md)在全部分量数给出该条件。[倍荷推论](../ordered/charge.md#无穷时间)只用这里的 $o(L)$ 部分就将荷数放大到 $o(A)$。

## 一　时间频带与无限格

记 $\nu_L$ 为层平均 $M$ 对 $-\log P$ 的谱测度，各自旋分量相加，$P$ 为真空转移。即
$$
      \int e^{-j E}\,d\nu_L(E)=\mathbb E[M_0\cdot M_j]\qquad(j\ge0).
$$
总质量趋于 $m^2$。事实上[小盒和层平均的比较](heat.md#二移去弱场)也适用于单层，把零横频积分改用 $C R/A$，其中 $R$ 是先固定的小盒半径。需要的时间增量次高斯界为
$$
   \mathbb E\exp\big(u\cdot(M_j-M_0)\big)
                  \le\exp\!\left(\frac{j|u|^2}{2\beta A}\right).
                                                                    \tag{3}
$$
给每步竖边同一个高度差，用[共轭转移的高斯界](neutral.md#一余轴的时间差)在零偏移、全空间上作 $j$ 次即可。单步差趋零，所以 $\nu_L\Rightarrow m^2\delta_0$。

写 $\Omega(w)=4\sin^2(w/2)$，时间 Fourier 变换用 $dw/(2\pi)$ 作逆变换。由于 $M$ 没有真空平均，整层横动量零的点积谱密度恰为
$$
     S_L(w)= A\int\frac{2\sinh E}{2(\cosh E-1)+\Omega(w)}\,d\nu_L(E).
$$
设 $\chi\ge0$ 光滑，支撑在 $(0,\pi)$ 的紧子集。由[时间频带的横和 (3)](frequency.md#热迹条件与结论)，
$$
     \int\chi(w)\Omega(w) S_L(w)\,\frac{dw}{2\pi}
       \longrightarrow
     \int\chi(w)\Omega(w)\operatorname{tr}\widehat C_0(w,0,0)
                                                \,\frac{dw}{2\pi}.    \tag{4}
$$
右边的 $C_0$ 是任一固定磁化方向的中心化体协方差。确实，单点取各个坐标再求和，横向平移给左边因子 $A$。无限格的点积二点按[纯态分类](../../continuity/sphere.md)等于 $m^2+\operatorname{tr} C_0$。常数不贡献。右边先作时间积分再取横动量零，合法性如下。该时间带的横向 Fourier 系数由 (2) 的无限宽极限绝对可和，所得函数连续。它与用[离零连续谱代表](../../continuity/crossover.md#二自旋的任意频率)积分所得的函数几乎处处相同，故在横动量零也相同。此处不能只凭局部自旋收敛将一整条横向零动量直线传至极限。

## 二　取出最小能量

对 $0<E\le\delta$，$\Omega$ 乘谱核在 $\chi$ 的支撑上一致为 $2E(1+O_\chi(\delta^2))$。由非负性，在 (4) 只保留这一段，取 $\int\chi(w)\,dw/(2\pi)=1$，先送 $\delta\downarrow0$ 再把支撑移向零。由[体低频公式 (1)](../../continuity/crossover.md#联合低频公式)，
$$
       \lim_{\delta\downarrow0}\limsup_L
           2A\int_{(0,\delta]}E\,d\nu_L(E)\le (N-1) A_T .             \tag{5}
$$
每根自旋坐标都是某个一荷读数的实部，其能量至少为 $E_1$。故 $2m^2\limsup A E_1\le (N-1) A_T$。

反向使用[面积能量下界 (1)](spectrum.md#结论)。说明只需第一荷时的简证。任意固定 $l$，体增压倍增给 $\liminf A E_l\ge l^2/(2\rho)$，再用该页 (7)
$$
             1-e^{-E_l}\le \frac{c_l}{N-1}(1-e^{-E_1}) .
$$
送 $l\to\infty$ 得 $\liminf A E_1\ge(N-1)/(2\rho)$。于是 (5) 取等。

对于 $1\le q=o(L)$，刚才的有限图不等式取 $l=q$ 即得 (1) 上界。$q\to\infty$ 的下界同样用[小偏移倍增 (5)](spectrum.md#一有限截面自身的真空)。固定 $q$ 的下界在圆周已经足够，$N\ge3$ 时用该页[升阶论证](spectrum.md#三在更高的起始阶上升阶)。这些下界的宽度奇偶不重要。具体地，[余轴的块平均估计](neutral.md)用到未定荷周期高斯支配的地方，可直接用[奇宽证明](heat.md#二移去弱场)。[固定荷的定位](direction.md)中有限宽层差的核比较不限制奇偶，压强倍增先到固定参数，再由切边得相同体极限，体上界仍可取偶周期计算。升阶的 Lipschitz 变换只读单层及一步。至此就有附带热迹条件的结论。

$N\le4$ 时其余荷数由[线性荷 (1)](linear.md#结论)得到。对所有有限 $N\ge2$ 也可用[有限截面倍荷](../ordered/charge.md#无穷时间)。差分对固定荷直接相减，对发散荷在 $(1\pm\epsilon)q$ 处取整作凸割线，最后令 $\epsilon\downarrow0$。负荷由反射。

## 三　各个时间尺度

由 (5)，对 $j\to\infty$，
$$
  \frac{A}j\mathbb E|M_j-M_0|^2
        =\frac{2A}j\int(1-e^{-jE})\,d\nu_L(E)
$$
的上极限至多 $(N-1)A_T$。具体地，$E\le\delta$ 用 $1-e^{-jE}\le jE$，其余由 (3) 给出的 $A\int(1-e^{-E})d\nu_L\le C$，代价至多 $C/[j(1-e^{-\delta})]$。当 $j\ll A$，用最低能量和总质量得反向，证明 (2) 末行。

由 (3) 及层均值的长度极限，面积时间过程紧，极限 $n_t$ 是连续平稳的球面过程。下面直接说明系数确定后为何没有隐藏的时间记忆。由同一上界，对任意 $t>0$，
$$
                      \mathbb E|n_t-n_0|^2\le (N-1)t/\rho .
$$
用[单位球谐评价向量的弦长界 (6)](spectrum.md#二从一阶升到任意阶)，对任一均方归一的 $q$ 次实球谐 $Y$，旋转不变性给
$$
         1-\mathbb E[Y(n_t)Y(n_0)]
                          \le c_q t/(2\rho).
$$
把 $Y$ 按齐次多项式延拓至 $M/m$。有限宽的谱质量趋于一，支撑在 $E\ge E_q$，因为整个协变球谐向量的每个分量有相同的归一化谱测度，且包含第 $q$ 荷。按 $A E$ 取弱极限，暂可把无穷远点加入；上式在 $t\downarrow0$ 时先排除无穷远质量，再由 Fatou 给出第一矩至多 $c_q/(2\rho)$。由 (1) 的支撑下界只余该处的单个原子。因此
$$
       \big\|P^{\lfloor At\rfloor}Y(M/m)
                       -e^{-t c_q/(2\rho)}Y(M/m)\big\|_{L^2(\pi)}
                    \longrightarrow0 .
$$
对任意有限组时刻，从最后一项起向前迭代，测试函数的乘积在球上仍是有限个球谐的线性组合。在居读数上相应替换的均方误差趋零，因为 $|M|/m\to1$ 且所有固定多项式一致有界。由多项式稠密性得到球面热半群的全部有限维分布，证明 (2) 首行。
