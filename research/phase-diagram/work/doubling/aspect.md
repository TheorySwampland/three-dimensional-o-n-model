# 缓慢增长长宽比下的压强与层均值

研究推导，待复核。采用[固定截面的压强](shape.md)的记号，$2\le N<\infty$ 固定，三维最近邻球面，$\beta$ 在给定有序紧区间内，$L$ 为任意偶宽，$B=L^2$，时间周期 $l=rL$，$r$ 为正整数。记 $\lambda$ 为零场真空首值，$M_j$ 为第 $j$ 层均值，$m=m_*(\beta)>0$，$A=m^2/\rho$。

## 结论

存在 $\kappa,\eta>0$，在 $1\le r\le L^\kappa$ 上一致有
$$
 \boxed{\begin{aligned}
  D_{L,r}&=\log Z_{L,r}-rL^3 p
         =d[\log(\rho L/r)+r c_*+B_r]-\log c_N+O(L^{-\eta}),\\
  C_L&=L\log\lambda-L^3p=d c_*+O(L^{-\kappa}\log L).
 \end{aligned}}                                                      \tag{1}
$$
因此存在 $\epsilon>0$，对 $1\le r\le L^{\kappa/2}$，
$$
        \operatorname{Tr} P^{l}
           =(\rho L/r)^d e^{d B_r} c_N^{-1}(1+O(L^{-\epsilon})).
                                                                      \tag{2}
$$
这里 $P$ 是真空转移。另有严格零场的定量读数。置
$$
           n=M_0/|M_0|,\qquad Y=\sqrt{B/l}(M_{l/2}-M_0).
$$
条件于自旋，令 $v$ 在 $n^\perp$ 的单位球面上均匀，$N=2$ 时只取两个符号。适当减小 $\epsilon>0$ 后，对 $1\le r\le L^\kappa$，
$$
 \boxed{\begin{aligned}
    \Pr(|M_0|\le m/2)&\le C e^{-c L/r},\qquad
                          \Pr(|Y|\ge t)\le C e^{-ct^2},\\
    \mathbb E|n\cdot M_{l/2}-m|&\le C L^{-\epsilon},\\
    \sup_{|u|\le L^\epsilon}
      \left|\mathbb E e^{\mathrm i u v\cdot Y}-e^{-Au^2/8}\right|
                                     &\le C L^{-4\epsilon}.
 \end{aligned}}                                                      \tag{3}
$$
本页只需有限组矩及未作温度微分的估计。下页用它控制[首能量的误差](cap.md)。

## 几何与小场上端

说明为什么在[全部偶宽的铺砌](even.md#铺砌改成整数等分)中可让 $r$ 增大。先限制 $r\le L^{1/8}$。在本节中 $C,c$ 不依赖 $r$。记 $G=(-\Delta)^\dagger$，零频取零。周期 Green 核满足
$$
     |G(x)|\le C(1+\operatorname{dist}(x,0))^{-1}+ C r/L,
               \qquad \|G\|\le C r^2 L^2 .
$$
确实在时间参数 $s\le L^2$ 的热核积分，用[分散盒估计所用的无限格热核界](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#三共享投影的两份符号)逐个周期像求和即可，最短非零周期是 $L$。对 $s>L^2$，用 Fourier 绝对和支配。横频非零部分积分至多 $C/L$，因为归一化的横向求和至多 $CL^{-2}e^{-cs/L^2}$，轴向求和至多 $C(s^{-1/2}+1/l)$。横频零而轴频非零部分直接求和至多 $C l/B$。范数界用最小非零格频即可。

在[固定精度零场集中](../thermal/round.md#固定精度的零场集中)中，固定边长 $k$ 的滑动均值平方乘子 $W_k$ 去掉常数模后，有
$$
              V^{-1}\operatorname{tr}(W_k G)
                               \le C(1/k+r/L),\qquad V=lB .
$$
这是把上式核界平均到一个 $k$ 块的两点上。经验更新只要求最短边增长。高斯线性化中取 $c/(r^2 L^2)$，得到全图平均模长在任意固定精度下的尾 $Ce^{-cL/r}$。层均值减全图均值的次高斯方差参数至多 $C l/B$，同样适用于任意两层之差。因此有 (3) 首行。另在齐次场中，[零频选择 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#一零频的选择)仍保留 $C e^{-c h V}$。该步只需零场模长接近 $m$ 的概率有正下界，拒绝其它局部经验值仍用体积速度。

对[小块及分散盒](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)，边长 $k\le\sqrt L$ 的自旋块的额外方差参数 $C r/L$ 不超过 $C/k$。二次谐波先按原文把块扩大到 $L$ 立方体，再一次性与全图均值比较。这最后一次只在时间轴作差，取固定的额外逼近精度，使用该文 (7) 和时间前缀流，流平方和 $O(r/L)$。故二次谐波的小块尾界也保留原常数。对分散盒并集 $U$，截断路径距离 $D'=\min(D,\lfloor L/10\rfloor)$，有 $|U|\le C_* (D')^{1/4}$，$C_*$ 只依赖先固定的盒半径。额外 Green 费用 $C r|U|^2/L=o(|U|)$。故[变向实场](../thermal/tilt.md#两种指数界)中条件符号尾及代表点的原证明适用。距离超过 $L/10$ 的尾至多 $C\exp(-c L^{1/4})$，足供任意固定幂求和。处理最小场量 $hV\asymp\log L$ 时仍按[对数场量截断](../thermal/round.md#把已有投影估计降到对数场量)再截 $D'$，所需的固定幂可由增大对数前的系数吸收，因为 $V\le L^{4}$。

取 $h_\pm=L^{-2\pm\delta}$，$\delta>0$ 足够小。上端用立方体转移直接作比较，无须对长宽比增长的盒子作第二次体极限。在 $h_+$，正场的真空归一化转移 $P_+$ 有 $\operatorname{Tr} P_+^L=1+O_D(L^{-D})$ 对每个固定 $D$ 成立，由[转至体谱 (6) 的证明](../thermal/spectrum.md#从有限周期传到体谱)。因此
$$
             0\le D_{L,r}(h_+)\le rD_{L,1}(h_+)=O_D(L^{-D}).
$$
半个立方周期内任意两层的律可用同一真空链替换，误差任意负幂，用该文的 Hilbert–Schmidt 估计即可。两层的最短时间距离若至少为 $L/4$，真空链的中心化二点由 $(\operatorname{Tr} P_+^L-1)^{1/4}$ 控制。周期律在此情形取两段核各去首投影，算子范数均为任意负幂。两段同时取余项的迹用 Schatten Hölder，次数分别取 $l/j,l/(l-j)$，$j$ 为两层间距，界为 $\operatorname{Tr}P_+^l-1$。结合立方比较及体远端尾界，长环面上的 $M,Q$ 仍与体量相差任意负幂，包括新增的轴向格频。这里单点与两点的任意负幂误差乘体积仍可任意取小。

## 各级矩与两次积分

现在将长宽比造成的损失记为 $r^{O(1)}$，只用于有限个固定矩阶或微分阶。说明每一步只付固定幂，尤其不让这种损失逐尺度相乘。

* [带权分部](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#二分部测试的乘子)从单点到 $L$ 块的各级与[偶宽估计](even.md#逐项传递场估计)相同。最后把 $r$ 个 $L$ 块送至全图，每块的单位流平方和 $O(r/L)$，对 $r$ 块用 Cauchy，合并代价至多
$$
                 C r L^{-1/2}\left(\sum_C\|b(C)\|_{2p}^2\right)^{1/2}.
$$
    这只在一个尺度发生。全图项仍以 $\sqrt{hV}$ 作分母。一般线性和用零频及非零频时，$l_0\le L$ 块上的 $l_0^{5/2}$ 只须乘 $C(1+r)^{1/2}$，取自 Green 核界，分部中遇到跨块支撑也最多拆成 $r$ 块。全图旋转源的体积、面积均是原尺度的固定幂 $r$ 倍。由此[整盒模长](../thermal/round.md#直接估不变量)的 $b=|V^{-1}\sum s_i|^2$ 中心化二阶范数至多 $C r^{O(1)}/L$，小至零场的传递使用固定精度指数尾 $e^{-cL/r}$。在对数场量下降的二阶截断中，若原来小概率为 $O(L^{-1})$，现在只改成 $O(r^{O(1)}L^{-1})$，最后选 $\kappa$ 充分小。
* [非齐次实场的频带](../thermal/finite.md#实倾斜下的矩)用到的 $P(k)=L^2/(1+L|k|)^2$ 以 $C r^2 P(k)$ 代替。实源圆盘的半径不变，锥管只读单点的源大小，$k'$ 折回仍保留 $|k'|\le j|k|$。所以实均值的空间差界多付 $C r^2$。对于每个固定矩阶，线性和、零和表、平方频带的分部依次做一次，各级的几何和在合并 $r$ 个块以前完成。故该文 (2)–(5) 保持全部 $L$ 次数至多多付 $r^{O(1)}$。这里 (5) 的纵向界还使用[纵向磁窗](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#一任意源的块和)，其中任一全图线性测试也可先拆成 $r$ 个 $L$ 块再相加。
* 在[横向谱和纵向响应](../thermal/casimir.md#纵向响应的离散主项)中，实轴插值只选一次固定的足够高阶，复圆盘的多项式代价可直接按 $V\le L^4$ 取。格频求和至多将轴向间距缩短 $r$ 倍，非零模最坏分母的倒数多 $r^2$，顶层归一和仍为 $L^{-3}$。横向谱微分不等式反向积分时，系数至多 $C/h$，常数**不随 $r$ 增长**，因为正场的横向零频为 $M_{L,r}/h$，其它频率不超过它，且 $M_{L,r}\ge m/2$ 由上端向下用纵向谱的界积分，$r^{O(1)}L^{-1+3\delta}$ 取小即可。故反向积分只多付 $L^{O(\delta)}$，不存在以 $r$ 为指数的损失。

这样[固定长宽比式 (3)](shape.md#固定长宽比的场估计)中各个误差只多付 $r^{O(1)}$，在场区间内一致，主项仍用真实的时间格距与体积。特别
$$
       Q(k)=\frac A{|k|^2+mh/\rho}
                         +O(r^{O(1)} L^{4/3+O(\delta)+\epsilon_0})
$$
可取任意固定小 $\epsilon_0>0$。两次场积分也只增加固定幂，得[场下式 (4)](shape.md#分离轴向常数)，误差至多分别为 $C r^{O(1)} L^{-1-c_0}$ 及 $C r^{O(1)} L^{-c_0}$，$c_0>0$。这里先固定足够小的 $\delta,\epsilon_0$，再选 $\kappa$。

当 $t_-=mh_-L^2/\rho$，$r\sqrt{t_-}\to0$ 时，按[轴向分解 (5)](shape.md#分离轴向常数)，
$$
 \begin{aligned}
     F_r(t_-)&=-\log t_-+r c_*-2\log r+B_r+O(r\sqrt{t_-}),\\
     G_r(t_-)&=1/(rt_-)+O(1+r).
 \end{aligned}
$$
第二行可在正 $t$ 对第一行的原始级数微分，非零横频项指数小，零轴像的二维和用热核积分扣常数，亦可直接在 $-G_r'$ 的格频和中去掉零格频后积分。为明确 $G_r$ 的常数，轴向零像在 $G_r$ 中为 $\sum_{k\ne0}e^{-\sqrt t|k|}/(4\pi |k|)=1/(2\sqrt t)+O(1)$。这由二维热核 Poisson 求和扣零格频后得可积余核。非零轴像中横频零给 $1/[\sqrt t(e^{r\sqrt t}-1)]=1/(rt)-1/(2\sqrt t)+O(r)$，正好相消。

因此在 $H_-=h_-V$ 处，$M_{L,r}=m-d/H_-+O(r^{O(1)}/L)$。按同一 Ward 等式及方向积分，对全部 $0\le h\le h_-$，
$$
       |\mu_h b-m^2|+\|b-\mu_h b\|_2\le C r^{O(1)}/L .
$$
对方向平均的场律与零场律的总变差至多 $C r^{O(1)}L^{-\delta}$，方法同[低频联合律](lag.md#低频联合律)，积分长度 $H_-=rL^{1-\delta}$。对数配分的方向积分误差也有此界，体场展开的误差为 $O(r L^{-3\delta/2})$。至此只涉及有限个固定幂，取 $\kappa>0$ 充分小得 (1) 首行。

对 $R=\lfloor L^\kappa/2\rfloor$，用 $\operatorname{Tr}P^{2RL}\le\operatorname{Tr}P^{RL}$、$\operatorname{Tr}P^{RL}\ge1$，
$$
            (D_{L,2R}-D_{L,R})/R\le C_L\le D_{L,R}/R .
$$
代入首行得次行，继而由 $D_{L,r}=r C_L+\log\operatorname{Tr}P^l$ 得 (2)。

## 定量的层差高斯界

用 $h=h_-$ 沿给定方向 $e$。在此场下 $M_j-me$ 的二阶范数为 $O(L^{-1/2+O(\delta)}r^{O(1)})$。这是由层均值与全图均值的差、全图纵向零频及横向 Ward 等式得到。零场下估 $n\cdot M_{l/2}-m$ 直接用模长二阶界及两份层均值差，得 (3) 第二行。

先取任一固定单位切向量 $v_0\perp e$。对 $Y$ 的轴向 Fourier 展开只保留 $0<|j|\le D=\lfloor L^{8\epsilon}\rfloor$，这里 $\epsilon$ 足够小，取值可比 (2) 更小。略去部分二阶范数至多 $C D^{-1/2}$，由非零频高斯支配按 $\sum_{|j|>D} j^{-2}$ 求和。为保留下文 $\epsilon$ 的余量，先用 $|u|\le L^{\epsilon/2}$。截断部分 $Y_D$ 乘 $v_0$ 的方差为
$$
       \frac1{l^2}\sum_{0<|j|\le D}
            |(-1)^j-1|^2 Q(2\pi j/l,0,0)
        = A/4+O\big(D^{-1}+r^2 L^{-\delta}
                   + D r^{O(1)}L^{-2/3+O(\delta)+\epsilon_0}\big).
$$
其均值为零。每个自旋在 $v_0\cdot Y_D$ 中的系数至多 $C D/(l\sqrt V)$。对该测试的对数矩母函数，在半径 $c h l\sqrt V/D$ 的复圆盘内，由[锥管圆盘](../thermal/shell.md#带有频率的四阶界)同一证明有 $CVh$ 的界。故到二阶以后的 Taylor 余量在 $\mathrm i u$ 至多
$$
       C V h\left(\frac{|u|D}{h l\sqrt V}\right)^3
                         \le C L^{-1/2+2\delta+26\epsilon}.
$$
先选 $\kappa$ 小于 $\delta/4$ 且使前面所有幂次损失可吸收，再选 $\epsilon$ 充分小。由此及截断误差 $C |u|D^{-1/2}$，实际特征函数误差至多 $C L^{-3\epsilon}$。

最后在 $e^\perp$ 均匀选 $v_0$，用送 $e$ 到 $n$ 的最小转角旋转它，所得 $v$ 条件律正合要求。改动特征函数的误差至多 $C |u|\|n-e\|_2\|Y\|_2$，可用 $|n-e|\le 2|M_0-me|/m$。所得读数共同旋转不变，故对 $e$ 平均后按上节的总变差界撤场。把 (3) 的 $\epsilon$ 减为当前的 $\epsilon/2$，即得结论。
