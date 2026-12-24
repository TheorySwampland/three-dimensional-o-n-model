# 有序区不变频带的混合累积量

三维最近邻单位球面，任意固定整数 $N\ge2$，$J$ 为有序集中的紧区间。以下为研究推导，待复核。本页逐阶使用[变向实场](tilt.md)及[中心化频带矩](band.md)。它给出[磁化温度可微性](derivative.md)的主要估计。高阶累积量的阶数在每次估计中都是固定的。

## 记号与结论

取 $h=R^{-2}$ 充分小，$V=L^3$，先用二次幂周期盒 $L\asymp R^{1+\delta}$，$\delta>0$ 可任意小。以 $\mathcal A_n$ 表示[不变块](shell.md#不变块)，对二次幂 $1\le n\le R$，记
$$
     D_n=\mathcal A_n-\mathcal A_{2n},\qquad X_n=D_n/\sqrt n .
$$
所有档都取差。$D_n$ 不显含场或温度，其二次型乘子为 $w_n=W_n-W_{2n}$，$w_n(0)=0$。$U$ 为实际无向近邻点积和。

一份表 $\mathcal I$ 有 $r\ge2$ 个读数，至少一份 $U$，其余为任意 $X_n$，允许重复。若至少两份 $U$，还允许将其中两份换为
$$
      \sum_x e^{\mathrm i k\cdot x} s_x\cdot s_{x+e_j},\qquad
      \sum_x e^{-\mathrm i k\cdot x} s_x\cdot s_{x+e_l},               \tag{1}
$$
$j,l$ 可不同。定义
$$
     K_h(\mathcal I)=\lim_{L\to\infty} V^{-1}\kappa_h(\mathcal I),
     \qquad
     C_h(\mathcal I)= R^{-3(r-2)/2}K_h(\mathcal I).
$$
$\kappa$ 为联合累积量，取体量时 $h>0$ 固定，(1) 取对应的体 Fourier 变换。设
$$
    b_*=\begin{cases}
        5/6,&\text{恰有一份能量},\\
        1,&\text{至少两份能量}.
    \end{cases}
$$
则对每个固定 $0<b<b_*$，一致有
$$
  \boxed{\begin{aligned}
     |C_h(\mathcal I)|&\le C_{r,b} R^{-b} &&(r\ge3),\\
     h R^{-3(r-2)/2}|\partial_h K_h(\mathcal I)|
                       &\le C_{r,b}R^{-b} &&(r\ge2).
  \end{aligned}}                                                    \tag{2}
$$
常数可依赖 $N,J$，(1) 可取整个基本盒的任意频率。求 $\partial_h$ 时保持各个 $n$ 和频率固定。特别对 $r=2$，
$$
       |K_h(\mathcal I)-K_0(\mathcal I)|\le C_b R^{-b}
                                  \qquad(n\le R).
                                                                  \tag{3}
$$
这里 $K_0$ 先指从正场撤场的极限。在 $r=2$ 恰一份能量时，另有
$$
                |K_h(U,X_n)|+|K_0(U,X_n)|\le C_b n^{-b}
                                    \qquad (0<b<5/6).                \tag{4}
$$

## 体量与有限图

给出使用周期比较的范围。每个读数都是平移和，单个局部函数绝对值有统一常数界，支在边长至多 $4R+4$ 的窗内。确实 $\mathcal A_n$ 可写成所有平移的块平均平方之和的一半。对 (1) 两个位置只须附加模一相位。固定正场，$K_h$ 就是其中一个位置固定在原点后，对其余位置的连接函数求和。对 $\partial_h K_h$ 再添一份全图纵向和。

以上各和均绝对收敛，在 $L\asymp R^{1+\delta}$ 的周期图上，用 $V^{-1}\kappa_h$ 或相应场导数替代体量，误差小于 $C_P L^{-P}$，$P$ 可任意指定。理由如下。

* 当位置表的周期直径 $d\ge c L$，固定个窗可以分成两组，组间距至少 $c_r d$，常数在取 $R$ 足够大后有效。按[有序热迹的互信息估计](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#二从远端到有场压强)，两组窗的互信息至多为常数乘过两组邻点间横向二点的总和。该估计的链式法则和局部条件密度交比允许任意两个分离点集，见[有场标记路的平均](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)。按[位移尾 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#一小正场下的远端)，此和至多为固定多项式乘 $\exp[-c\log^2(2+d/R)]$，体量同理由固定窗取极限。由总变差界，将联合律换成两组独立后累积量消失，故远尾在所有位置求和后仍小于任意负幂。固定正场下对更远距离同样可和。
* 较近部分取 $c$ 足够小，使所有窗落在同一个半边长以内的段中，按[加倍比较 (6)](spectrum.md#从有限周期传到体谱)逐方向代换，局部总变差误差可任意提高精度。估计在场的固定倍比小邻域内一致，故求导也可先在有限图作，增添的一个位置已由同一论证控制。
* (1) 在格频率上直接适用。在体量的相对位置和中对频率求任意固定阶 $j$ 的偏导，只多付相对距离的 $j$ 次幂。用较小的盒长 $L'\asymp R^{1+\delta/2}$ 为近远分界，得 $C_{j,r}(L')^{3r+j}$ 的导数上界，含上述一阶场导数。按[频率插值](source.md#传到体极限)在边长 $L$ 的格频率上先传给体量，再沿每轴取固定个格点作高阶插值，误差至多 $C_{j,r}(L')^{3r}(L'/L)^j$。故只需证明格频率上的估计。

以下有限图中形如 $R^\epsilon$ 的损失，均允许按指定的 $\epsilon>0$ 和固定阶数，将 $\delta>0$ 选得足够小，再吸收固定个对数或 $R^{C_r\delta}$。因此 $V$ 的固定次幂可以在允许这一损失时按 $R^3$ 的相应幂计算。由[真实能量矩](heat.md)和[频带矩 (1)](band.md)，初始界为
$$
                    |C_h(\mathcal I)|\le C_{r,\epsilon}R^\epsilon .
                                                                  \tag{5}
$$

## 添加两枚单频率读数

本节也允许 $r=1$，这时表只有真实 $U$。取任一纵向或横向分量 $Z$，$f_i$ 为格频率 $k$ 的余弦或正弦，$S=\sum_i f_i Z_i$，$p=R|k|$，$P=R^2/(1+p)^2$。记
$$
      B(\mathcal I)=
          \frac{|\kappa_h(\mathcal I,S,S)|}{V^{(r+2)/2}P}.
$$
这里 $k$ 可与 (1) 所用频率不同。下面证明当 $r\ge2$ 时，
$$
 \boxed{\quad
       B(\mathcal I)\le C_{r,\epsilon}R^\epsilon
               \left(\frac R P+\mathbf1_{\{\text{一份能量}\}}
                                  R^{-5/6}(1+p)^{1/6}\right).
       \quad}                                                       \tag{6}
$$

### 一份能量的起始值

对任一纵横分量的中心化谱 $Q_Z(k)$ 有
$$
                   |\partial_\beta Q_Z(k)|
                  \le C_\epsilon R^{8/3+\epsilon}(1+p)^{-1/3}.       \tag{7}
$$
在 $p\ge\sqrt R$ 时直接用[实源能量导数 (3)](source.md#实倾斜和能量)。在 $p\le\sqrt R$ 时，按[变向场的能量方差](modulate.md#传到体谱和真实变温)，$|\partial_\beta^2 Q_Z|\le C_\epsilon R^{4+\epsilon}$。对横向谱的值用[首项与余项 (1)](modulate.md#结论)，代理项 $Q_h^*(k)$ 在温差 $t$ 上的差至多 $C_\eta P |t|^\eta$，$\eta<1/2$ 任意，由[刚度的变温](smooth.md#刚度的变温)。取 $t=R^{-4/3}(1+p)^{-1/3}$，二阶界乘 $t$，值余项除以 $t$，以及 $C_\eta P t^{\eta-1}$ 均由 (7) 控制，取 $\eta$ 足够靠近 $1/2$。纵向谱用[磁窗二阶界 (5)](bias.md#纵向谱的费用)的 $C L$，与温度二阶界取几何平均即可。以上可先在周期图计算，体谱值的替换只有任意幂小误差。横向零频也由同一估计控制。

由平移对称性，$V^{-1}\operatorname{Var}S$ 为 $Q_Z$ 乘零与一之间的确定系数，温度微分添一枚 $U$。因此
$$
                B(U)\le C_\epsilon R^{-5/6+\epsilon}(1+p)^{5/3}.
                                                                  \tag{8}
$$

### 在真实倾斜中始终扣除均值

取 $\mu_t\propto e^{th S}\mu$。在每一份 $X_n$ 内将全部自旋换成 $s_i-a_i(t)$，$a_i(t)=\mu_t s_i$，写为 $\widetilde X_n(t)$，能量读数不变。对数配分的源微分给出解析函数
$$
              F(t)=V^{-r/2}\kappa_{\mu_t}
                           (\widetilde{\mathcal I}(t)).
$$
$|t|\le t_0$ 的实轴上，$r\ge2$ 时可以逐项中心化，故 $|F(t)|\le C_{r,\epsilon} R^\epsilon$，使用[中心化频带 (1)](band.md)和[变向实场能量矩 (1)](heat.md)。在固定小复圆盘内至多多项式增长。每个自旋矩可在锥管内用至多 $2r$ 枚单点额外源，均以 $h$ 为场单位，按[点源圆盘与实轴插值](source.md#实倾斜和能量)即可。故
$$
                  |F''(0)|\le C_{r,\epsilon}R^\epsilon
$$
对任意 $\epsilon>0$ 成立。

设 $W^{(n)}$ 为 Fourier 乘子 $w_n$ 的平移不变实矩阵。忽略不影响 $r\ge2$ 阶累积量的确定常数，有
$$
      \widetilde X_n(t)
            =X_n-\frac1{\sqrt n}\sum_i s_i\cdot (W^{(n)}a(t))_i.
$$
在 $t=0$ 时等于 $X_n$，因为 $w_n(0)=0$。由齐次原场的对称性和线性响应，一次显式导数为
$$
                      -\frac{h w_n(k)Q_Z(k)}{\sqrt n}\, S .
$$
二次显式导数是一份零和系数的自旋线性和，其与其余读数的联合累积量为零。这里其余读数仍合计零动量，即使有 (1) 也成立，故该自旋腿的系数只读全图总和。

对 $F$ 微分两次，若都落在概率上，得到 $V^{-r/2}h^2\kappa(\mathcal I,S,S)$。若一枚或两枚落在显式读数上，依上面的导数，剩余项是去掉一份或两份 $X$ 后仍带两枚 $S$ 的累积量。记
$$
      z_n=\frac{w_n(k)Q_Z(k)}{\sqrt{V n}} .
$$
于是
$$
   B(\mathcal I)\le \frac{C_{r,\epsilon} R^\epsilon}{Vh^2 P}
       +2\sum_i z_{n_i}B(\mathcal I\setminus i)
       +2\sum_{i<j} z_{n_i} z_{n_j} B(\mathcal I\setminus\{i,j\}),
                                                                  \tag{9}
$$
只在 $X$ 标签上求和。由 $Q_Z\le CP$ 和 $w_n(k)\le C\min(1,n^2|k|^2)$，
$$
       z_n\le C P^{3/4}/\sqrt V\le C(1+p)^{-3/2}.
$$
若有至少两份能量，则 (9) 终止在至少二阶，无须 (8)。若恰有一份能量，递推至 (8) 时至少多一个 $z_n$，而 $5/3-3/2=1/6$。这是 (6)。

## 大块与场微分

在齐次原场下定义
$$
           H_l=\tfrac12\mathrm{Av}\sum_{B\in\mathcal B_l}
                                      |B|\,|\overline s_B-M_L e|^2 ,
$$
其中 $e$ 为实际场方向，$M_L=\mu(s_i\cdot e)$。$H_l$ 在 Fourier 表示中用中心化自旋，乘子为 $W_l$，$D_l=H_l-H_{2l}$。在有限图中，给 $\mathcal I$ 再插入 $H_l$，$r\ge2$，则 (6) 给出
$$
   \frac{|\kappa(\mathcal I,H_l)|}{V^{(r+1)/2}}\le
    C_{r,\epsilon} R^\epsilon
             \left( R^{5/2} l^{-3}
                   +\iota R^{5/6} l^{-7/6}\right),\qquad
   \iota=\mathbf1_{\{\text{一份能量}\}} .                            \tag{10}
$$
这里要注意把一份平方插入改成两枚单腿时还有分拆项。若表中只有零动量标量，则含一枚单腿的累积量只可能在零频出现，横向由反射消失，纵向仍可能留下。若有 (1)，还会有 (1) 所在频率的交叉项。下一节单独处理这些项。式 (10) 暂指**只取两腿在同一累积量中的贡献**。该贡献按 Fourier 展开至多
$$
     C\sqrt V\,V^{-1}\sum_k W_l(k)P(k) B(\mathcal I;k),
$$
对各分量和两相位求和即可。因 $V^{-1}\sum W_l=l^{-3}$ 且
$$
            V^{-1}\sum_k W_l(k) P(k)(1+R|k|)^{1/6}
                           \le C R^{1/6}l^{-7/6},
$$
得到 (10)。后式在 $|k|=1/l$ 两侧分开，低频用 $W_l\le1$，高频用其和，零频项 $R^2/V\le1/R$。把 $H_l$ 换成 $D_l$ 时因 $0\le w_l\le W_l$，同样成立。

## 分拆项

由累积量的乘积公式，插入两枚中心化单腿的乘积时，除 (10) 已处理的项外，只需将 $\mathcal I$ 分成两组，各与一枚单腿取联合累积量后相乘。可直接在带 $\mathcal I$ 各个参数的对数配分中，写二点矩为二阶累积量加均值乘积再微分得到。每组的总动量已定，故 Fourier 求和只余至多一个频率。横向分量由反射变号，两组的单腿均给零。纵向分量则有
$$
                   \|[T(k)]\|_2\le C\sqrt{V L}
$$
于全部格频率，见[磁窗二阶界 (5)](bias.md#纵向谱的费用)。每一份插入读数中心化后可用任意固定阶范数 $C_{r,\epsilon}\sqrt V R^\epsilon$，故一组含 $d$ 份原标签时，由 Hölder 其单腿累积量至多 $C_{r,\epsilon} R^\epsilon V^{(d+1)/2}\sqrt L$。两组相乘，计入 $1/V$ 的 Fourier 系数及 (10) 的归一化，合计至多
$$
                 C_{r,\epsilon} R^\epsilon L/\sqrt V
                             \le C_{r,\epsilon} R^{-1/2+\epsilon}.
$$
这个量已被 (10) 第一项控制，因为 $l\le R$。故 (10) 对完整的 $H_l$ 和 $D_l$ 均成立。只用纵向二阶界就够了。

## 从下一阶回到本阶

若 $r\ge3$ 且表内有一份 $X_n$，将其取出，对剩余的 $r-1$ 份用 (10)，则
$$
       |C_h(\mathcal I)|\le C_{r,\epsilon} R^\epsilon
          \left(R^{5/2}n^{-7/2}+\iota R^{5/6}n^{-5/3}\right).
                                                                  \tag{11}
$$
若有 $X_n$ 且 $r=2$，只能是 $\mathcal I=(U,X_n)$。这时直接用 (7) 和 $D_n$ 的谱表示，
$$
           |K_h(U,X_n)|\le C_\epsilon R^{7/3+\epsilon} n^{-19/6}.
                                                                  \tag{12}
$$
这里 $V^{-1}\sum_k w_n(k)(1+R|k|)^{-1/3}\le C R^{-1/3}n^{-8/3}$，再除以 $\sqrt n$ 即可。

以下用一个可任取的 $a<1$，充分靠近一。令 $l$ 为不超过 $R^a$ 的最大二次幂。在所有 $n\ge R^a$ 的情形，(11) 给出 $|C_h(\mathcal I)|\le C R^{-b}$，只需取
$$
                b<d_a=\begin{cases}
                \min((7a-5)/2,\ 5a/3-5/6),&\iota=1,\\
                (7a-5)/2,&\iota=0.
                \end{cases}
$$
注意只需表内**至少一份**这样的 $X_n$。$d_a\to b_*$。

再对任意表，$r\ge2$，保持各个 $X_n$ 不动，对实际场求导。用 $T_\Sigma=\sum_i s_i\cdot e$。由 $\mathcal A_1=V/2$ 及望远镜求和，
$$
                 M_L [T_\Sigma]=-[H_l]-\sum_{j<l}\sqrt j\,[X_j] .
$$
这里 $j$ 按二次幂求和，方括号为原场中心化。$M_L$ 在有序紧区间一致离开零。首项用 (10)，其它项直接保留下一阶。按前述体量比较，得到
$$
 \begin{aligned}
   h R^{-3(r-2)/2}|\partial_h K_h(\mathcal I)|
      \le{}& C_{r,\epsilon} R^\epsilon
               \big(R^2 l^{-3}+\iota R^{1/3} l^{-7/6}\big)\\
           &+ C_r R^{-1/2}\sum_{j<l}\sqrt j\, |C_h(\mathcal I,X_j)| .
 \end{aligned}                                                      \tag{13}
$$
具体地，$H_l$ 项相对 (10) 要乘 $hV^{1/2}$ 及至多固定次 $(L/R)$ 的幂。下一级项直接以 $V^{-1}\kappa$ 换成体量，归一化差仅为 $h R^{3/2}=R^{-1/2}$。加倍误差始终可取任意指定的负幂，已吸收于首项。第一行除去任意小损失的指数为 $d_a+(1-a)/2$。

现固定 $b<d_a$。若对每个固定 $r\ge3$ 有
$$
                  |C_h(\mathcal I)|\le C_r R^{-b_0}
$$
于所用的一类表，$b_0$ 允许为负，则 (13) 给出 (2) 第二行，指数可取 $b_1=\min(b,b_0+(1-a)/2)$，只要 $b_0\le b$。下证第一行也可改为 $b_1$。若有一份 $n\ge R^a$，已由 (11) 得到。否则从
$$
                 R_0=\max\{R_{\min},\ (\max_i n_i)^{1/a}\}
$$
开始，$R_{\min}$ 为固定充分大常数，若没有任何 $X$ 则直接取该常数。$R_0$ 由最大块决定时在起始处用 (11)，其它情形用 (5)。从 $R_0$ 到 $R$ 以实际场积分 (13)，所有块长保持不变，且始终在允许的范围内。令 $d=3(r-2)/2\ge3/2$，有
$$
       |K_{R^{-2}}(\mathcal I)|\le
           C R_0^{d-b_1}+C\int_{R_0}^R t^{d-b_1}\,\frac{dt}t
                       \le C' R^{d-b_1},
$$
因为 $b_1<1$。这就把估计传回了本阶。

从 (5) 的 $b_0=-\epsilon$ 开始，按此过程有限次重复即得到 $b$。每次所需的高阶矩阶数有限，若最终只需固定的 $r$，起始时只须预备到 $r$ 加上迭代次数。两类表各自对添一份 $X_j$ 封闭。令 $a$ 足够靠近一，即得 (2)。

最后 $r=2$ 时直接对 (2) 第二行向小场积分，得 (3) 和各固定表在撤场时的连续极限。对 $K_h(U,X_n)$ 从 $R=n$ 处的 (12) 开始，起点上界为 $C_\epsilon n^{-5/6+\epsilon}$，再用 (3) 即得 (4)。有限个小 $n$ 从固定小场开始即可。
