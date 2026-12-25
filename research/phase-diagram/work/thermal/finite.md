# 在同一个周期盒内穿过场的有限尺寸尺度

沿用[整盒模长](round.md)。$J$ 为有序开集内给定紧区间，$N\ge2$，边长 $L$ 为二次幂，$V=L^3$。纵向分量记 $T$，横向任取一根 $Y$，加场 $hT$。用[不变频带](cascade.md#记号与结论)的 $\mathcal A_n,D_n=\mathcal A_n-\mathcal A_{2n},X_n=D_n/\sqrt n$，取所有二次幂 $n<L$。置
$$
      h_-=L^{-2-\delta},\qquad h_+=L^{-2+\delta},\qquad
            \mathcal H=[h_-,h_+] .
$$
以下为研究推导，待复核。

## 结论

任取 $0<b<1$，存在 $\delta_0>0$，对每个固定 $0<\delta<\delta_0$，在 $h\in\mathcal H$ 上一致有
$$
 \boxed{\begin{aligned}
    \left|\kappa\left(U/\sqrt V,
                X_{n_1}/\sqrt V,\ldots,X_{n_k}/\sqrt V\right)\right|
                          &\le C_{k,b,\delta} L^{-b} &&(k\ge2),\\
    \left|\partial_\beta\mu B-2m m'\right|
                          &\le C_{b,\delta} L^{1/2-b} .
 \end{aligned}}                                                       \tag{1}
$$
各阶 $k$ 固定，$\delta_0$ **不依赖** $k$，常数可以依赖。$U$ 是无向近邻点积和，$B=|V^{-1}\sum_i s_i|^2$。在[更大盒上作体量比较](cascade.md#体量与有限图)只适用于 $L\sqrt h$ 以固定幂发散的情形。这次只在上端使用那一比较，其余场都留在同一张有限图上。

以下写 $L^{O(\delta)+\epsilon}$ 时，$O(\delta)$ 只乘与累积量阶无关的绝对常数，$\epsilon>0$ 可另任意取小。各行前面的乘法常数可随固定阶数及 $\delta,\epsilon$ 变化。

## 实倾斜下的矩

取[实频率源](modulate.md#实场的均值在一块内变化多少) $S=\sum_i f_i Z_i$，$Z=T$ 或 $Y$，$f_i$ 为格频率 $k$ 的余弦或正弦。在场上加 $t h S$，$t$ 实且 $|t|\le L^{-4\delta}$。写 $a_i=\mu_t s_i$，$\xi_i=s_i-a_i$，$\widetilde D_n(t)$ 用 $\xi$ 代替 $D_n$ 中的自旋。对任意固定 $q\ge2$，以下两项均无随 $q$ 增长的幂次损失，
$$
     \|[U]_t\|_q\le C_q\sqrt V\log(2L),\qquad
     \|[\widetilde D_n(t)]_t\|_q
                         \le C_q\sqrt{Vn}\log(2L).                 \tag{2}
$$
这里 $[\cdot]_t$ 表示按 $\mu_t$ 中心化。给出与[频带高阶矩](band.md)的差异。

先作一次源微分的准备。置 $P(k)=L^2/(1+L|k|)^2$。齐次场的任一分量中心化谱不超过 $C P(k)$ 于非零格频，由周期位移界。零频不超过 $1/h$，用横向 Ward 恒等式及纵横比较。将同样的界用于[复源圆盘论证](modulate.md#实场的均值在一块内变化多少)时，非零频仍用指数型的周期位移界，零频使用自旋的有界性，故可统一用 $C L^\delta P(k)$。在 $S$ 的倾斜外再加一个频率 $k'$ 的 $h w$ 源，扣一次项后的对数配分比在固定小复圆盘上至多
$$
                    C V h^2 L^\delta[P(k)+P(k')] .
$$
事实上实部上界由取模及 Hölder 得到，再在稍小圆盘内用实部控制模。按平移对称性，均值的 $t^j$ 系数只含 $a k$ 折回的频率，$|a|\le j$。同前文对 $w$ 求导再求 $t^j$ 系数，得到
$$
    \sup_i|a_i-a_i(0)|\le C |t|,\qquad
    |a_i-a_j|\le C |t| L^{-1+2\delta}|i-j| .                        \tag{3}
$$
首式也直接由[保留一根正场轴](tilt.md#保留一根正场轴)得到。次式只用 $|k'|\le j|k|$ 和 $hL^\delta |k'|[P(k)+P(k')]\le C(j+1)L^{-1+2\delta}$。并有 $\operatorname{Var}_{\mu_t} S\le C V L^\delta P(k)$。

因为 $hV\ge L^{1-\delta}$，取 $\delta<1/10$，在[变向实场](tilt.md#两种指数界)中条件符号尾、两枚场腿及代表点的证明无需改动。该处 $L^{-2}\le h$ 用于分级分部的顶层，改为直接保留 $H^{-1/2}$，$H=hV$。特别[条件导数 (2)](band.md#条件导数的和)及[乘子 (3)](band.md#先估块差再用任意阶分部)对本页各二次或一次测试成立。对 $U$，完整转动源的块和仍然逐构形至多表面积，顶层为零。按[整盒模长的分部](round.md#直接估不变量)，顶层多出可见场的 $O(hV)$，同 $O(\sqrt V)$ 合计不超过 $C\sqrt V$。这证明 (2) 首项。

对支在边长 $l$ 块上的任意模至多一的确定表 $d_i$，有
$$
   \left\|\sum d_i\xi_i\right\|_q\le C_q l^{5/2}
          \begin{cases}
            1,&\sum d_i=0,\\
            L^{\delta/2},&\text{一般情形}.
          \end{cases}                                               \tag{4}
$$
一般界只在[线性和的分部](tilt.md#分部与应用)的顶层付 $C_q l^3/\sqrt H$，其余层合计至多 $C_q l^{5/2}$。若表的和为零且 $l\le L^{1-\delta}$，顶层也够。对其余 $l$，将顶层的 $b(\Lambda)$ 先用[完整转动源 (3)](band.md#先估块差再用任意阶分部)控制。由 (3) 及已经证明的一般界，其 $2q$ 阶范数至多
$$
         C_q\left(L^2+hV+|t|l^3+ L^{\delta/2}l^{5/2}\right).
$$
因为完整转动源对常数列的贡献消失，确定均值部分只用 $a_i-a_i(0)$。上式除以 $\sqrt H$ 后至多 $C_q l^{5/2}$，证明 (4)。

回到 $\widetilde D_n(t)$，先取固定的嵌套铺砌。对 $l\le n$，完整转动源的 $l$ 块和含有 $\overline\xi_B-\overline\xi_{B'}$，$B'$ 是 $n$ 块 $B$ 的父块，故由 (4) 至多付 $C_q l^3/\sqrt n$。对 $l\ge2n$，逐块相消后只留带权 $\xi$，权由子块与父块的 $a$ 平均差给出，见[频带方差](modulate.md#频带平方的方差)。所以该阶范数至多 $C_q n L^{-1-2\delta} L^{\delta/2} l^{5/2}$。分级求和后的旋转源代价至多 $C_q\sqrt{Vn}$，顶层亦够，因为后者只需另付 $L^{\delta/2}$。其余边界及散度费用同 $U$，顶层的全图转动源单独用上式，其余仍可取 $C_q(\sqrt V+hV)$。平均铺砌后得到 (2)。

## 在有限图直接估谱导数

写 $Q(k),Q_\parallel(k)$ 为 $t=0$ 时横、纵中心化谱，$M_L=\mu T_i$。先有
$$
      Q_\parallel(k)\le C L^{1+2\delta},\qquad
                          |M_L-m|\le C L^{-1+3\delta}.              \tag{5}
$$
第一式用[纵向磁窗 (3)–(5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#一任意源的块和)的全图证明。块内横向和每次至多多付 $L^{\delta/2}$，由非零模高斯支配及 $H^{-1/2}$ 的全图方向矩，顶层再付 $L^{\delta/2}$。所以全图纵向和中心化后的二阶范数至多 $C L^{2+\delta}$。第二式在上端由[体谱比较](spectrum.md#从有限周期传到体谱)及[有序场展开](temperature.md#结论)成立，再积分 $\partial_h M_L=Q_\parallel(0)$ 即可。

给一份中心化平方和插入真实能量。置
$$
     \Psi(t)=\frac1V\operatorname{Cov}_{\mu_t}
                     \left(U,\tfrac12\sum_i |s_i-a_i|^2\right).
$$
把平方和分解为各级 $\widetilde D_n(t)$ 加顶层 $V|\overline\xi|^2/2$。对顶层用 (4)，二阶范数至多 $C V L^{-1+\delta}$，其余各级用 (2)。故在实区间内有 $|\Psi(t)|\le C_\epsilon L^{1/2+\delta+\epsilon}$。在固定小复圆盘内，所有有限阶的局部矩均有多项式界，可在[锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)内用有限次点源微分，见[实源能量](source.md#实倾斜和能量)。所以在 $|t|\le L^{-4\delta}$ 内用固定充分高阶的差商，得到
$$
                        |\Psi''(0)|\le C_\epsilon L^{1/2+9\delta+\epsilon} .
                                                                         \tag{6}
$$

由于单点长度恒定，有 $\Psi(t)=-\tfrac12\partial_\beta(V^{-1}\sum_i |a_i(t)|^2)$。在零点两次微分，合计正弦余弦，写 $Q_Z=Q$ 或 $Q_\parallel$，得到
$$
      -\Psi_{\cos}''(0)-\Psi_{\sin}''(0)
          = h^2\partial_\beta\left[Q_Z(k)^2+M_L\partial_h Q_Z(k)\right]. \tag{7}
$$
确实 $a_i'(0)=h Q_Z(k) f_i e_Z$，而 $\sum_i a_i''(0)\cdot e_T=h^2\partial_h\operatorname{Var} S$，$e_Z,e_T$ 是相应内部单位向量。此处 $S$ 的方差按未倾斜律。按已用的复源圆盘再加一个纵向齐次场，有 $|h\partial_h Q_Z|\le C L^\delta P(k)$。用 (5)、(2) 及协方差 Cauchy，$|\partial_\beta M_L|\le C_\epsilon L^{1/2+\delta+\epsilon}$。所以 $D=\partial_\beta Q_Z(k)$ 满足
$$
        |\partial_h D+(2Q_Z/M_L)D|
                     \le C_\epsilon h^{-2} L^{1/2+O(\delta)+\epsilon} .
$$
上端由[一条热源与两条自旋波 (1)](inhomogeneous.md#结论)的体量界及[加倍比较](cascade.md#体量与有限图)给 $|D|\le C_\epsilon L^{5/2+\epsilon}$。因系数 $2Q_Z/M_L\le C_J/h$，反向积分到下端只多付 $(h_+/h_-)^{C_J}$。于是整个区间内均有
$$
                   |\partial_\beta Q_Z(k)|
                         \le C_\epsilon L^{5/2+O(\delta)+\epsilon}.   \tag{8}
$$
这里 $O(\delta)$ 的常数允许依赖 $J$。这是直接对变温导数的估计，无需辨认有限尺寸下的谱主项。

## 大块上的两条腿

令 $\mathcal I$ 为一份 $U$ 与任意多份 $X_n$ 的表，长度 $r\ge1$。记
$$
       C(\mathcal I)=V^{-r/2}\kappa(\mathcal I),\qquad
       B_S(\mathcal I)=V^{-(r+2)/2}|\kappa(\mathcal I,S,S)| .
$$
$C$ 记号只在本节与下节表示有限图归一量。由 (8)，$B_S(U)\le C_\epsilon L^{1+O(\delta)+\epsilon}$。这份界对每张固定阶表都成立。事实上 $r\ge2$ 时在 $\mu_t$ 下用 $\widetilde D_n(t)/\sqrt n$ 代替各 $X_n$，按 (2) 其 $C$ 至多为对数的固定次幂。再用实轴插值对 $t$ 微分两次，按[中心化微分 (9)](cascade.md#在真实倾斜中始终扣除均值)有
$$
     B_S(\mathcal I)\le C_{r,\epsilon}\frac{L^{8\delta+\epsilon}}{V h^2}
       +2\sum_i z_i B_S(\mathcal I\setminus i)
       +2\sum_{i<j}z_i z_j B_S(\mathcal I\setminus\{i,j\}),
       \qquad z_i=\frac{w_{n_i}(k) Q_Z(k)}{\sqrt{V n_i}} .
$$
两次求和均只动 $X$。零频时 $z_i=0$。其它频率由非零频红外界及 $w_n(k)\le C\min(n^2 |k|^2,1)$，有 $0\le z_i\le C n_i^{3/2}/\sqrt V\le C$。故按阶数归纳，指数中的 $O(\delta)$ 无需乘阶数。

把 $H_n$ 取为自旋减去齐次均值后所作的 $n$ 块平方和，按[平方的 Fourier 分拆](cascade.md#大块与场微分)有
$$
     V^{-(r+1)/2}|\kappa(\mathcal I,H_n)|
          \le C_{r,\epsilon}L^{5/2+O(\delta)+\epsilon} n^{-3} .       \tag{9}
$$
确实两腿落在同一累积量的部分用 $B_S$ 的界乘 $C\sqrt V n^{-3}$。分拆项只有零频，横轴因反射为零，纵轴用 (5) 及 (2)，至多付 $C_{r,\epsilon} L^{1+2\delta+\epsilon}/\sqrt V$，已被右侧吸收。$r=1$ 时没有分拆项。若改用 $D_n$，同样成立。因此对一张有 $r\ge2$ 个读数且含任一 $n\ge L^a$ 的表，
$$
             |C(\mathcal I)|\le C_{r,\epsilon}L^{5/2-7a/2+O(\delta)+\epsilon}.
                                                                        \tag{10}
$$

## 从上端积分回同一张图

固定 $a<1$ 充分靠近一，使 $7a/2-5/2>b$。取 $l\asymp L^a$ 为二次幂。沿用 $M_L[T_\Sigma]=-[H_l]-\sum_{j<l}\sqrt j[X_j]$。对 $r\ge2$，在场区间内用 (9) 积分得到
$$
 \begin{aligned}
  \sup_{h\in\mathcal H}|C_h(\mathcal I)-C_{h_+}(\mathcal I)|
     \le{}& C_{r,\epsilon} L^{2-3a+O(\delta)+\epsilon}\\
      &+ C L^{-(1-a)/2+\delta}
                       \sup_{j<l,\ h\in\mathcal H}|C_h(\mathcal I,X_j)| .
 \end{aligned}                                                       \tag{11}
$$
下标现在只标实际场。第一项是 (9) 乘 $O(\sqrt V h_+)$，第二项把 $\sqrt j$ 按二次幂求和。取 $\delta,\epsilon$ 充分小，使 (10)、(11) 的显式幂次均小于 $-b$，第二项的乘子有严格负幂。取值对所有固定阶数同时适用。

若 $r\ge3$，在 $h_+$ 的初值也至多 $C_r L^{-b}$。确实含大块时直接用 (10)，否则 $n_i<L^a\le R=h_+^{-1/2}=L^{1-\delta/2}$，可将此处的 $V^{-1}\kappa$ 与[加强的体量界](bilinear.md#递推与撤场)相比较，取一份零频热源、没有调制的双线性标签，其余均为原来的 $X_d$。该节的 (6)、大块提取及末项递推都允许这张表。比较的误差小于任意固定负幂，归一化还多出 $(R/L)^{3(r-2)/2}\le1$。体量的指数先取在 $b$ 与一之间，再缩小 $\delta$ 即可。将 (11) 向更高阶重复有限次，末阶用 (2) 的对数幂界，得到 (1) 第一行。再在 $r=2$ 使用 (11)，得到 $|C_h(U,X_n)-C_{h_+}(U,X_n)|\le C L^{-b}$，不限制 $n$。

最后由 $V B/2=\mathcal A_L=V/2-\sum_{n<L}\sqrt n X_n$，第二行左边的实际温度导数在场区间内的变化至多 $C L^{1/2-b}$。在 $h_+$ 有精确式
$$
      \mu B=M_L^2+V^{-1}\big[Q_\parallel(0)+(N-1)Q(0)\big] .
$$
第二项的温度导数由 (8) 至多 $C_\epsilon L^{-1/2+O(\delta)+\epsilon}$。首项用体量的[混合谱 (3)](mixed.md#热源波与纵向波)在零频的值、(5) 及[有限盒逐次比较](source.md#传到体极限)。再缩小 $\delta,\epsilon$ 即得 (1) 第二行。
