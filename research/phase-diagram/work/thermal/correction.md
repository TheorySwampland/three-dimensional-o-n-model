# 刚度的平方根场修正与全部温度导数

三维最近邻单位球面铁磁，$N\ge2$，有序紧区间 $J$。沿用[有序区光滑性](smoothness.md)的 $R=h^{-1/2}$、$m$、$\rho$、$Q_h$、$B_h$ 和 $D=\partial_\beta$。本页在[非线性变分式](texture.md)的基础上计算实际均值平方的一、二阶场响应的首项。以下为研究推导，待复核。

## 结论

记
$$
       \lambda=m/\rho,\qquad
       d=\frac{N-1}{16\pi}\lambda^{3/2},\qquad
       c=\frac{N-2}{4\pi}\sqrt\lambda .
$$
任取固定整数 $k\ge0$ 和 $\epsilon>0$，$R|q|$ 在任一给定的有界范围，有
$$
 \boxed{\begin{aligned}
    D^k M(\beta,h)&=D^k(m+2d\sqrt h)+O_\epsilon(R^{-5/4+\epsilon}),\\
    D^k\rho(h)&=D^k(\rho+c\sqrt h)+O_\epsilon(R^{-5/4+\epsilon}),\\
    D^k B_h(q)&=D^k(\rho+c\sqrt h)+O_\epsilon(R^{-5/4+\epsilon}).
 \end{aligned}}                                                     \tag{1}
$$
三式均可再取一次 $h\partial_h$，保持格频率不动。特别在 $N=2$，刚度及同场尺度的 $B_h$ 中都没有 $\sqrt h$ 项。由此
$$
 \begin{aligned}
    D^k[p(\beta,h)-p(\beta,0)]
            &=D^k\big(m h+\tfrac43 d h^{3/2}\big)
                                   +O_\epsilon(R^{-13/4+\epsilon}),\\
    D^k[h Q_h(q)]
            &=D^k\left(
              \frac{(m+2d/R)^2}{m+2d/R+(\rho+c/R)|R q|^2}\right)
                                   +O_\epsilon(R^{-5/4+\epsilon}).
 \end{aligned}                                                       \tag{2}
$$
温度导数从头至尾保持实际场和频率不动。纵向首个系数 $d$ 见[原单元的纵向响应](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md)。$c$ 的计算还需保留两外腿的相对动量。

## 一条频率较大的腿

采用[场波方程 (3) 至 (5)](texture.md#场波系数满足的方程)的记号 $C_j,C_j^*,B_j$，其中 $B_j$ 是当前均值长度平方一半的 $j$ 次场微分，区别于横向谱定义的 $B_h(q)$。$p_l=R q_l$，$P=\max_l |p_l|$。先把该文任意固定 $j$ 的**无温度微分**版本扩大到 $P\le C R^{1/4}$，
$$
                |C_j-C_j^*|\le C_{j,\epsilon} R^{-1+\epsilon}.        \tag{3}
$$
此范围内 $|B_j|\le C_\epsilon R^{-1+\epsilon}$ 已由[第一轮场微分](packet.md#第一轮场微分)给出，该文允许任意 $\delta<1$。$C_j^*$ 在任意实动量上固定阶一致有界。确实在[变分方程](texture.md#变分式的系数)的切向部分写 $n=(\sqrt{1-u^2},u)$，递推中至多有两次空间导数。按阶数同时估计 $u$ 及 $\Delta u$ 的每个系数为有界就够了。为见这一点，若在乘积中作用 $\Delta$，合计频率模平方至多为固定倍的各个模平方之和，每一项均由某一较低阶的二次导数界控制。当前阶再用 $(m+\rho |p|^2)^{-1}$ 及其乘 $|p|^2$ 后的一致界。

$j=2$ 时，混合正交内轴读数为零，相同内轴用
$$
           M(h\partial_h-1) C_2+C_2^2=B_2
$$
及对应的变分式。作差后左侧为 $h\partial_h-a$，其中 $a=1-(C_2+C_2^*)/M$，右侧为 $O_\epsilon(R^{-1+\epsilon})$。对于 $P\ge C_0$ 足够大，由[非零频率红外界](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)有 $a\ge3/4$。保持 $q$ 不动，从 $r=C_0/\max |q_l|$ 开始，对 $r=h^{-1/2}$ 积到 $R$。起点由[有界动量的系数](texture.md#结论)控制，沿途有 $(r/R)^{3/2}$ 的因子，得 (3)。若 $j\ge3$，在 $P$ 较大时至少两枚缩放动量的模不小于 $P/j$，于是同文 (5) 的 $a_j\ge3/4$。右侧由低阶估计仍为 $O_\epsilon(R^{-1+\epsilon})$，同样积分即得 (3)。有限 $R$ 的起点可用固定正场的局部界。

## 只留连续变分式的迹

接下来只需 $j=1$ 的一枚纵向常场和 $j=2$ 的两枚互反频率 $p,-p$ 的同一横轴 $Y$ 场，现要求这些外部 $p$ 在给定紧集。记
$$
          b_j=-\tfrac12\int_{\mathbb R^3}
               \sum_b C_{j+2}^*(\boldsymbol p,Q,-Q;
                                     \boldsymbol b,b,b)
                              \frac{d^3Q}{(2\pi)^3}.
$$
这里 $b$ 遍历全部 $N$ 根内轴。下节给出被积和在大 $Q$ 为 $O(|Q|^{-4})$，一致于外部动量。则
$$
                    B_j=R^{-1} b_j+O_\epsilon(R^{-5/4+\epsilon}).
                                                                    \tag{4}
$$
证明取 $l$ 为不超过 $R^{3/4}$ 的最大二次幂。在[平方恒等式 (5)](packet.md#第一轮场微分)中取每点均值再微分，左边给 $-B_j$。所有 $n<l$ 的项合计至多 $C_\epsilon l R^{-2+\epsilon}$，见[短频带 (2)](short.md#结论)。余下 $H_l^\circ$ 是以 $W_l$ 平均的中心化协方差。按 Fourier 展开后，各次微分作用在二阶累积量上，故
$$
       B_j=-\frac1{2R}\int W_l(Q/R)
                  \sum_b C_{j+2}(\boldsymbol q,Q/R,-Q/R;
                                          \boldsymbol b,b,b)
                                  \frac{d^3Q}{(2\pi)^3}
                       +O_\epsilon(R^{-5/4+\epsilon}).
$$
$W_l$ 此处只取基本盒内的乘子，盒外置零。前因子来自 $h^{-1}R^{-3}/2$。从有限盒到此式用[每点体量](motion.md#体量与插值规则)，也可对每个固定 $h$ 先取体极限。支撑内 $|Q|\le C R^{1/4}$，故 (3) 使替换成 $C_{j+2}^*$ 的误差至多 $C_\epsilon R^{-2+\epsilon}(R/l)^3$，而去掉 $W_l$ 的误差至多 $C R^{-1}(l/R)$。由此得 (4)。

## 迹的计算

写
$$
   G(Q)=(m+\rho |Q|^2)^{-1},\qquad
   I=\int_{\mathbb R^3}G(Q)^2\frac{d^3Q}{(2\pi)^3}
                         =\frac1{8\pi\rho^{3/2}\sqrt m}.
$$
等号沿半径积分即得。$b_j$ 所用的迹是变分值对两枚额外场波的二阶微分之和，再对所给 $j$ 枚外部场微分。在纵向常场 $t$ 时，未作外部微分的迹为 $(N-1)m^2/(m(1+t)+\rho |Q|^2)$。故
$$
                   b_1=\frac{N-1}2 m^3 I=m d .
$$

对横向的两枚场，置
$$
       g(y)=Y w(y),\quad
       w=t e^{\mathrm i p\cdot y}+u e^{-\mathrm i p\cdot y},
                  \qquad a=\frac{m}{m+\rho |p|^2}.
$$
以 $T$ 表示纵向单位向量。最大点只在 $T,Y$ 平面活动，写 $n=\cos\theta\,T+\sin\theta\,Y$，在零点附近 $\theta=a w+O((|t|+|u|)^3)$。这是线性化及反号对称性；复参数指从实三角多项式极化而来。

取切向单位向量 $V=-\sin\theta\,T+\cos\theta\,Y$，余下 $N-2$ 根单位切向量 $W$ 恒定。对实际场波在最大点作二阶变分，负 Hessian 在这些方向上为
$$
  \begin{aligned}
      L_V&=-\rho\Delta+m(\cos\theta+w\sin\theta),\\
      L_W&=-\rho\Delta+m(\cos\theta+w\sin\theta)-\rho|\nabla\theta|^2.
  \end{aligned}
$$
确实由[变分增量的等式](texture.md#变分式的系数)，负二阶型为 $\rho|\nabla v|^2+\lambda(y)|v|^2$ 的积分，$v$ 为切向变分，$\lambda=m(\cos\theta+w\sin\theta)-\rho|\nabla\theta|^2$。$V$ 的位置导数正好抵消 $\lambda$ 中最后一项，$W$ 没有此项。对 $H$ 的外部微分读数已用 $g$ 的单位。设额外一腿 $F(y)=b e^{\mathrm i Q\cdot y}$，另一腿为其共轭 $\overline F$。则变分值的二阶场微分是
$$
       m^2\,\mathrm{Av}\sum_{E=V,W}
                    (E\cdot\overline F) L_E^{-1}(E\cdot F),
$$
和按一根 $V$ 与所有 $W$ 取。此式由对极值方程作一次场微分即得。只需先取在同一盒中可实现的动量，再按系数连续延拓。

记 $c_V=m(2a-a^2)$，$c_W=c_V-2\rho |p|^2a^2$。它们恰为 $L_V,L_W$ 中势项在 $tu$ 的系数。势项没有线性部分，因此逆算子在该阶给 $-c_E G(Q)^2$。外部 $V$ 的两次微分另给两侧的平移，合并后有
$$
 \begin{aligned}
   \sum_b C_4^*(p,-p,Q,-Q;\,Y,Y,b,b)
     =m^2\big[&
         a^2(G(Q+p)+G(Q-p)-2G(Q))\\
               &-(c_V+(N-2)c_W)G(Q)^2\big].
 \end{aligned}
$$
第一行来自 $V$ 的两枚一次系数分别作用于两端，以及其二次系数 $-a^2Y$ 作用于任一端。此处 $G$ 的中心二阶差在无穷远为 $O(|Q|^{-4})$，积分严格为零。可将差写成沿 $p$ 方向二阶导数的三角权平均，二阶导数可积，大球面上的边界项为 $O(1/\text{半径})$。这也说明了 (4) 所用的尾界。于是
$$
        \boxed{\qquad
         b_2(p)=m d(2a-a^2)-\tfrac12 m c\, |p|^2 a^2 .
        \qquad}                                                      \tag{5}
$$

## 刚度的场导数

(4) 允许对缩放外部动量作任意固定阶导数，也允许作任意固定阶温度导数，误差只损失任意小幂。对频率用[相对位移矩的插值](motion.md#体量与插值规则)，对温度用[均值平方 (5)](smoothness.md#为什么保留当前中心)给出的全部高阶粗界和一维高阶插值，均在稍大紧集上进行。

实际的 $B_1=hM\partial_h M$。实际的 $B_2$ 在零动量附近沿任一格轴展开为
$$
       hM\partial_h M-M h(\partial_h\rho(h))|p|^2+O_h(|p|^4),
$$
见[提取刚度](slope.md#提取刚度)，这里 $q=p/R$。而 $2a-a^2=1+O(|p|^4)$，故由 (4)、(5) 有
$$
         h\partial_h M=d/R+O_\epsilon(R^{-5/4+\epsilon}),\qquad
         h\partial_h\rho(h)=c/(2R)+O_\epsilon(R^{-5/4+\epsilon}).
$$
这里用[已有的温度光滑界](smoothness.md#结论)把分母 $M$ 换成 $m$，各固定阶 $D$ 后仍成立，下文同。沿 $h$ 积分得到 (1) 前两行。

在非零 $q$，按[非零格频率](slope.md#留下非零格频率)有
$$
    h\partial_h (B_h(q)/M^2)=
        \frac{h}{s(q)^2}
        \left(\frac{h\partial_h M}{M^2}
                     -\frac{B_2(p)}{M h^2 Q_h(q)^2}\right),
        \qquad s(q)^2=4\sum_\alpha\sin^2(q_\alpha/2).
$$
代入 $h Q_h(q)=m a+O_\epsilon(R^{-1+\epsilon})$ 及 (5)，得
$$
   h\partial_h (B_h(q)/M^2)=
     R^{-1}\left(\frac{c}{2m^2}-\frac{2\rho d}{m^3}\right)
                             +O_\epsilon(R^{-5/4+\epsilon}).
$$
这里括号的首项在原点被第二项抵消，误差在除以 $s(q)^2/h$ 前有二阶零点。沿任意射线用二阶 Taylor 积分，前述频率插值允许保留再两阶导数。故扣掉 $q=0$ 后，余量还有一份 $|p|^2$。由乘积法则并用 $B_h(q)-\rho(h)=O_\epsilon(R^{-1+\epsilon}|p|^2)$，后者由[低频任意阶的估计 (3)](smoothness.md#结论)及同一频率插值得到，有
$$
       h\partial_h(B_h(q)-\rho(h))
                             =O_\epsilon(R^{-5/4+\epsilon}|p|^2).
$$
固定 $q$ 从固定正场起步，起点差 $O(|q|^2)$，沿途 $|p|^2$ 换成 $|q|^2 r^2$，$r$ 是沿途的逆平方根场尺度。积分给出同一误差界，证明 (1) 末行。将磁化积分并在横向谱代入 (1)，得到 (2)。
