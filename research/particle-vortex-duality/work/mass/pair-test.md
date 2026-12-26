# 两枚真磁通的低动量试探态

**研究推导，待复核。** 取[真流轻壳](proca.md#结论)的同一深窗族。$\mu=\sqrt{8\kappa}>0$ 固定，$d$ 预先取得充分小，$e=\exp(-\ell)/\sqrt d$。写 $m=m_J$。本页构造试探态，估计两组 Wick 配对的代价，并把真实四点截断项化成时间核。[阈下谱](below.md)将据此得到低于 $2m$ 的严格谱界。

## 试探态与估计

用[一枚切向面窗](../gauge/branch.md#空间波与时间窗) $f_i=e_i u_i(y)\psi(s)$，$i=0,1$，$\psi(s)=(1-|s|/d)_+$，$w_i(0)=\sqrt d$。令 $X^i_{x,T}$ 读 $Y(f_i)$ 平移 $(d x,T)$，$x\in\mathbb Z^2$，$T\in d\mathbb Z$ 用物理单位。两个分量关于时间反射都为奇。取实对称 $2\times2$ 矩阵 $S$，$\|S\|^2=\operatorname{Tr} S^2$。在 $s=0$ 的正侧作共轭偶、正交真空的读数
$$
  O_x(S)=\sum_{r\in\mathbb Z^2} f_L(r)
         \sum_{i,j} S_{ij}
         \big[\widetilde X^i_{x,T(r)}\,
              \widetilde X^j_{x+r,T(r)}\big]^\circ ,
          \qquad
      \widetilde X^i_{x,T}=\sum_z g_T(z) X^i_{x+z,T} .              \tag{1}
$$
上标圆圈表示减去普通期望，横向权 $g_T$、时间 $T(r)$ 和对数窗 $f_L$ 见下节。令
$$
        M_a(S)=\sum_{x\in\mathbb Z^2}
                      \mathbb E[(\Theta O_0(S))\tau_a O_x(S)],
                                  \qquad a=0,d .
$$
$\tau_a$ 为时间正向平移。平面和在各固定参数时绝对收敛，读的是反射空间中 $e^{-aH}$ 在粗平面动量零处的矩。

置
$$
 \begin{split}
       H_\lambda(s)&=e^{-\lambda |s|}/(2\lambda),\qquad q=(H_1*\psi)',\\
       I(t)&=\int q(s)^2\,H_\mu(s-u)\,q(u-t)^2\,ds\,du,\\
       J(t)&=\int q(s)q(s-t)\,H_\mu(s-u)\,q(u)q(u-t)\,ds\,du,\\
       F_S(t)&=(\operatorname{Tr} S)^2 I(t)+2\|S\|^2 J(t).
 \end{split}                                                       \tag{2}
$$
取 $L=\exp(B/e^2)$，$B\ge1$ 任意固定。对 $T_0=d\lceil\ell/(100d)\rceil$，下述常数独立于 $S,L,B$。有
$$
 \boxed{\begin{split}
   0\le M_0(S)&\le C L^2\|S\|^2,\\
   e^{2dm}M_d(S)-M_0(S)
     &\ge c_d e^2 e^{4mT_0}
                    [e^{2dm} F_S(2T_0+d)-F_S(2T_0)]\\
     &\hspace{10mm}
           -\left(\frac C{\log L}+o(e^2)\right)\|S\|^2 ,
 \end{split}}                                                     \tag{3}
$$
其中 $c_d=4|w_0(0)|^4/d^6>0$。$o(e^2)$ 对连续聚点一致。距离与时间的指数为自然指数，孤立的 $e^2$ 是物理电荷的平方。

## 两种平面窗

令 $k\in[-\pi,\pi]^2$ 为粗平面动量，取实偶 Gevrey 函数 $\chi(k)$，在零附近为一，支在 $|k|<d/4$，阶为 $3/2$。可用[紧支卷积窗](../gauge/residue.md#检验色散关系)。令
$$
    E(k)=\sqrt{m^2+|k/d|^2},\qquad
               \widehat g_T(k)=\chi(k)e^{T E(k)}.
$$
这是正时间平移对精确轻壳的补偿。由 Cauchy 及 Gevrey 导数界，存在 $C_d,c_d'>0$ 使
$$
                 |g_T(z)|\le C_d e^{3T-c_d' |z|^{2/3}} .           \tag{4}
$$
确实在支撑附近一个与 $T,e$ 无关的小复邻域内 $|E|\le3$，按单轴积分分部至 $c_d' |z|^{2/3}$ 阶即可。另取
$$
     f_L(r)=\left(1-\frac{\log(1+|r|)}{\log L}\right)_+,\qquad
     T(r)=T_0+d\left\lceil
            A\log(1+(|r|-\ell^2)_+)/d\right\rceil .
$$
$A$ 为足够大固定常数，依赖 $\kappa,d$。则
$$
              \sum_r |f_L(r)|^2\le C L^2,\qquad
              \sum_{r\in\mathbb Z^2}\sum_{j=0,1}|f_L(r+e_j)-f_L(r)|^2
                                                    \le C/\log L .  \tag{5}
$$
第二式对半径 $a$ 的单位环带用 $O(1+a)$ 个点和 $C/((1+a)\log L)$ 的差即可。对于固定的 $c>0$，只要 $c A>3$ 就有
$$
                  \sum_r e^{-cT(r)}
                               \le C(1+\ell)^4 e^{-cT_0}.         \tag{6}
$$
只对有限个正 $c$ 使用此界。

在固定 $\ell,L$ 时，(1) 的普通二阶矩有限，由 (4) 及单流矩界。反射配对对 $x$ 的绝对和也有限，先把空间系数截到 $|x|/8$ 内，在 $|x|\gg L$ 时由横向公共隙给指数尾，系数截尾按 (4) 及普通四阶矩。这也证明保留中心平移 $x$ 的实 Fourier 变量时，所得矩为连续函数。

## 两份跨镜 Wick 配对

写
$$
           K(k,t)_{ij}=-\sum_z e^{-ik\cdot z}
                            \mathbb E[X^i_{0,0}X^j_{z,t}] .
$$
对 $|k|<d/4$，$t\ge 2T_0$，有
$$
       e^{t E(k)}K(k,t)=B(k)+R(k,t),\qquad
       \|B(k)\|\le C,\quad
       \|R(k,t)\|\le C\big(e^2 e^{-c t}+e^{-t/d}\big).             \tag{7}
$$
$B$ 为正矩阵，只取质量 $m$、平面动量 $p=k/d$。具体按[切向谱式](../gauge/branch.md#零粗格空间动量)，和中每份 $p=(k+2\pi n)/d$ 的质量 $M$ 贡献（窗的共轭次序随平移约定）为
$$
       \frac{\overline{w_i(p)}w_j(p)}{d^2}
            (M^2\delta_{ij}+p_i p_j)
          \frac{\left(\int e^{\omega s}\psi(s)\,ds\right)^2}{2\omega}
                               e^{-t\omega}\,d\rho(M),
                       \qquad \omega=\sqrt{M^2+|p|^2}.
$$
由[余谱质量下界和权](proca.md#结论)，零像余项给 (7) 第一项。非零像有 $\omega>5/d$，全部总量至多一，留固定时间余量可求和，得第二项。因而选定 $A$ 使 (6) 适用于 $c$ 及 $1/d$。

在 $M_a$ 里因中心化已无两侧各自内部的 Wick 配对。余下两份跨镜配对的平面求和令两个线动量为 $k,-k$。每对时间都是 $t=T(r)+T(r')+a$，每一线两端补偿恰给 $e^{(t-a)E(k)}$。若用 (7) 的两份 $B$，则相对位置相位是 $e^{ik\cdot(r-r')}$ 或 $e^{ik\cdot(r+r')}$，按 $r,r'$ 求和均为 $|\widehat f_L(k)|^2$。因此两份贡献之和在 $a=0$ 时的模至多 $C L^2\|S\|^2$，在 $e^{2dm} M_d-M_0$ 中多乘
$$
                 e^{-2d(E(k)-m)}-1,
$$
绝对值至多 $C_d\sum_j|1-e^{ik_j}|^2$，由 (5) 及 Parseval 得所需动能代价 $C\|S\|^2/\log L$。若用到任一份 $R$，丢掉相位并用 (6)，上界为
$$
       C\|S\|^2 (1+\ell)^8
                       \big(e^2 e^{-2cT_0}+e^{-2T_0/d}\big)
                           =o(e^2)\|S\|^2 ,
$$
预先取 $d<1/200$ 即可。若所有相对位置只用同一个固定准备时间，后一项估计会多出发散的相对体积。因此仅在 $|r|\le\ell^2$ 保持时间不变。

## 四点截断与共同准备时间

对四枚任意粗面窗 $h_1,\ldots,h_4$（包括平移）令 $B_i=(1-\Delta)^{-1}\operatorname{curl} h_i$。其位置的粗空间直径记为 $D$。有
$$
  \operatorname{cum}(Y(h_1),\ldots,Y(h_4))
       =4e^2\sum_{ij|kl}\langle B_i\cdot B_j,
                (\mu^2-\Delta)^{-1}(B_k\cdot B_l)\rangle
            +O_d\big(e^{-12\ell/5-c_d' D}\big).                    \tag{8}
$$
主项本身至多 $C e^2 e^{-c_d'D}$。这是[两个长间距的四点展开](tri.md#对两个长间距同时估计)中只留粗空间直径的版本，这里任意 $\mu>0$ 均可用。确实按[辅助参数展开](cubic.md#在图估计内另取一个小参数阶数)对四份实际方向求导，每份协方差外腿按其裸率支付正指数，按[有根绝对和](graph.md#带长度费用的绝对收敛)的连通性给总直径支付某个共同正指数，不需任何特定分割的最小率。一次项消失，二次为[经典四阶](../gauge/classical.md#连续极限)的极化，窗口误差及三次起的 Cauchy 界给上式。主项亦可直接用自由核的指数尾获得。

在 (1) 的四点截断中展开 (4)，把四个窗的偏移及 (8) 的直径费用放在一起后，固定 $r,r',x$ 的总绝对值至多
$$
       C e^2\|S\|^2 \exp\{6(T(r)+T(r'))-
                         c (|r|+|r'|+|x|)^{2/3}\}.
$$
误差则可把 $e^2$ 换为 $\exp(-12\ell/5)$。事实上四个原中心为 $0,r,x,x+r'$，其直径连同偏移量之和控制括号里的距离和，留一半尾即可付四个偏移的求和。$e^{6(T(r)-T_0)}$ 至多固定次多项式。故总误差为 $O(\exp(-12\ell/5+12T_0))\|S\|^2=o(e^2)\|S\|^2$。在主项中可把两份 $T(r),T(r')$ 都换成 $T_0$，因为改变只在一个半径超过 $\ell^2$ 时发生，余下尾 $\exp(-c\ell^{4/3})$ 足以吸收 $e^{12T_0}$。又可把 $f_L$ 两份均换为一，代价至多 $C e^2 e^{12T_0}\|S\|^2/\log L=o(e^2)\|S\|^2$。这几步都在截断部分使用，不对 Wick 配对这样更换。

最后 $x,r,r'$ 独立全求和正好固定全部四条外腿的平面频率为零，四个空间乘子各给 $e^{mT_0}$。可在大周期格先将四腿全部平移求和再除一份平面点数，或固定一腿后用上文绝对收敛。每一端的平面窗和恰为 $w_i(0)/d^2$ 倍时间帽，取旋度后为同一常数乘 $q(s)$ 和一对互相正交的单位方向。空间积分每粗平面点给 $d^2$，中间径向核积去两维给 $H_\mu$。三个配对在 $S$ 上分别给 $(\operatorname{Tr} S)^2,\|S\|^2,\|S\|^2$。故截断部分为
$$
                   c_d e^2 e^{4mT_0} F_S(2T_0+a)+o(e^2)\|S\|^2.
$$
它在 $a=0$ 的模也由上文 $C e^2 e^{12T_0}\|S\|^2$ 控制。与 (7) 的两份估计合并，得 (3)。
