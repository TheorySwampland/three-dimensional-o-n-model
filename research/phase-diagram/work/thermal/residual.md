# 从角流扣除同频自旋后的热响应

沿用[混合累积量](cascade.md)和[实波场的角流矩](current.md)。三维最近邻单位球面，有限整数 $N\ge2$，$J$ 为有序集内任一紧区间。$h=R^{-2}$ 充分小，纵轴 $T$、一根横轴 $Y$，$M=\mu_h T_0$，$Q(k)=Q_h(k)$ 为 $Y$ 协方差谱。以下为研究推导，待复核。

## 结论

令 $d_v=e^{\mathrm i k_v}-1$，$s=(\sum_{v=1}^3 |d_v|^2)^{1/2}$，$p=R|k|$，$w=1+p$。在 $k\ne0$ 定义
$$
       B_h(k)=\frac{M^2/Q(k)-hM}{s^2},\qquad B_h(0)=\rho(h).
$$
这里 $\rho(h)=\tfrac12 h^2\sum_x x_1^2 \mu_h(Y_0Y_x)$。在 $p\le R^{1/8}$ 上，对每个 $\epsilon>0$，
$$
   \boxed{\begin{aligned}
    |h\partial_h B_h(k)|&\le C_\epsilon w^2 R^{-1+\epsilon},\\
    |\partial_\beta B_h(k)|&\le C_\epsilon w^2 R^{1/2+\epsilon}.
   \end{aligned}}                                                   \tag{1}
$$
偏导保持格频率不动。因而在 $J$ 上一致有
$$
 \boxed{\begin{aligned}
       |\rho(h)-\rho|&\le C_\epsilon R^{-1+\epsilon},\qquad
                                 \rho\in C^\eta(J)\quad(0<\eta<2/3),\\
       |B_h(k)-\rho|&\le C_\epsilon R^{-1+\epsilon}(1+p)^2
                                                  \quad(p\le R^{1/8}),\\
       |\partial_\beta Q_h(k)|&\le C_\epsilon R^{5/2+\epsilon}
                                                  \quad(p\le R^{1/8}).
 \end{aligned}}                                                     \tag{2}
$$
这些幂次通过[角流正交余项](#一枚角流和一枚自旋)的累积量得到，不能把未经处理的角流直接当成能量插入。

## 两个 Ward 恒等式

取格边 $j_v(x)=\beta(T_xY_{x+\mathbf e_v}-Y_xT_{x+\mathbf e_v})$，$v=1,2,3$，并写
$$
          c_h=\beta\mu_h(T_0T_{\mathbf e_1}+Y_0Y_{\mathbf e_1}),
      \qquad J(k)=\frac1s\sum_{v,x}d_v e^{\mathrm i k\cdot x} j_v(x),
      \qquad Y(k)=\sum_x e^{\mathrm i k\cdot x}Y_x .
$$
在周期图上先取非零格频率。下面 $\langle F,G\rangle=V^{-1}\operatorname{Cov}(F,\overline G)$，同一记号用于体谱。按[局部转动分部](../../../ising-to-o-n/work/continuity/ordered-current.md#联合矩)计入真实场，对旋转 $\delta Y_x=e^{\mathrm i k\cdot x}T_x$、$\delta T_x=-e^{\mathrm i k\cdot x}Y_x$ 有
$$
          s\langle J,Y\rangle+h Q=M,\qquad
          s\langle J,J\rangle+h\langle J,Y\rangle=s c_h .
$$
确实对数权的变化为 $-sJ-hY(k)$，分别作用于 $\overline Y$、$\overline J$ 即得，第一式也说明交矩为实。令
$$
       u(k)=\frac{M/Q-h}{s},\qquad F(k)=J(k)-u(k)Y(k).
$$
于是
$$
       \langle F,Y\rangle=0,\qquad
              B_h(k)=c_h-\langle F,F\rangle=M u(k)/s .              \tag{3}
$$
$Q\le M/h$ 用非负横向核，因而 $0\le B_h\le c_h$。合用周期红外界及 $M$ 严格离开零，有
$$
           cP(k)\le Q(k)\le C P(k),\qquad |u(k)|\le C s,\qquad
                      P(k)=R^2/(1+p)^2 .
$$
取体量后 $k\to0$，$B_h(0)=\rho(h)$ 由 $Q(0)=M/h$ 和立方对称性得出。

### 显式系数随场的变化

本段只用[前一份场微分 (6)](modulate.md#实轴求导)的较弱幂次。记
$$
         E(k)=h^2(\partial_h Q+Q^2/M).
$$
则 $|E(k)|\le C_\epsilon R^{-2/3+\epsilon} w^{-2/3}$。为传到体量，在[加倍比较](cascade.md#体量与有限图)中用两份 $Y$ 和一份纵向和即可，任意频率的插值同理。由
$$
          h\partial_h u=\frac1s\left(\frac{h\partial_h M}Q
                                     -\frac{M E}{h Q^2}\right)
$$
及 $\partial_h M=O(R)$，得
$$
          |h\partial_h u|\le C_\epsilon R^{-5/3+\epsilon} w^{7/3}.
                                                                  \tag{4}
$$
$p\ge1$ 时直接代入。$p\le1$ 时括号在 $k=0$ 消失，关于 $k$ 偶，在 $p\le2$ 内一致为 $O_\epsilon(R^{-8/3+\epsilon})$。以 $R k$ 为变量取二阶导数只需多付任意小幂。具体地，按[位移矩界 (7)](spectrum.md#从有限周期传到体谱)，$hQ$ 的任意固定阶导数有界。对 $E$ 中的三点累积量，按上述近远分界在 $L'\asymp R^{1+\delta'}$ 处截断，关于 $R k$ 的 $a$ 阶导数至多 $C_a R^{C+a\delta'}$，其中 $C$ 为绝对常数。用步长 $R^{-\epsilon'}$ 的高阶插值，先选 $0<\delta'<\epsilon'$，再取阶数充分大。由此保留括号的幂次，损失可任意小。Taylor 展开多得 $p^2$，故有 (4)。

## 一枚角流和一枚自旋

记 $\mathcal I$ 为 $U$ 和 $X_n$ 组成的任意表，$U$ 为真实近邻能量，$X_n$ 为[各档均取差的频带](cascade.md#记号与结论)，允许表为空。先在[原累积量证明](cascade.md#体量与有限图)的周期图上取 $F=F(k)$，用有限图的 $u$。固定阶数后取 $L\asymp R^{1+\delta}$，$\delta$ 足够小。倾斜波 $f$ 可用与 $k$ 完全不同的频率。对任意固定 $q$ 有
$$
         \|[F]_t\|_q\le C_{q,\epsilon}\sqrt V\, w R^\epsilon .
$$
角流部分见[实波场中的角流矩 (1)](current.md#实波场中的角流矩)，$Y$ 部分用[任意权块界](tilt.md#结论)于全图及 $|u|\le C s$。因此对带 $F$ 和 $\overline F$ 的表，实轴插值代价至多多出 $w^2$。

若 $\mathcal I$ 有 $d$ 份，先证明
$$
    \frac{|\kappa(F,\mathcal I,Y(-k))|}{V^{(d+2)/2}}
              \le C_{d,\epsilon}\, w R^{1/2+\epsilon}.               \tag{5}
$$
空表用 (3) 为零。若 $d\ge1$，以 $Y$ 同频余弦或正弦按 $th$ 倾斜，$F$ 本身保持不动，在其余 $X_n$ 内换成逐点中心化自旋。对所得 $d+1$ 阶累积量作实轴一阶导数插值，按[扣除均值的证明](cascade.md#在真实倾斜中始终扣除均值)，上界为 $C_{d,\epsilon} V^{(d+1)/2}w R^\epsilon$。将两个相位合成为 $Y(-k)$，概率导数产生所要的累积量乘 $h$。任一 $X_n$ 的显式导数产生少一枚 $X$ 的相同式子，除回 $h V^{(d+2)/2}$ 后系数为 $w_n(k)Q(k)/\sqrt{V n}\le C$。向下归纳至空表，用 $1/(h\sqrt V)\le C R^{1/2}$，得到 (5)。

## 两枚角流的混合累积量

仍用[每点累积量 $K_h$ 及其归一化 $C_h$](cascade.md#记号与结论)，本节的表为
$$
                \mathcal J=(F,\overline F,\mathcal I),\qquad
                          r=2+|\mathcal I| .
$$
当 $p\le R^{1/8}$ 时，对每个固定 $0<b<1$，
$$
   \begin{aligned}
       |C_h(\mathcal J)|&\le C_{r,b} w^2 R^{-b} &&(r\ge3),\\
       h R^{-3(r-2)/2}|\partial_h K_h(\mathcal J)|
                          &\le C_{r,b} w^2 R^{-b} &&(r\ge2).
   \end{aligned}                                                     \tag{6}
$$
这里导数也计入 $u$ 的变化。说明如何逐步使用[混合累积量](cascade.md)。

* 实轴上的 $F$ 逐个按 $\sqrt V w R^\epsilon$ 计，$X_n$ 内仍换成中心化自旋。对任一额外的纵横频率作两次微分，[递推 (9)](cascade.md#在真实倾斜中始终扣除均值)只删除 $X$，其余读数合计动量为零，有两枚 $F$ 留到最后。因此该文 (6) 只用 $R/P$ 项，右端乘 $w^2$。这里 $P$ 读所加的频率，$w$ 始终读 $F$ 的频率。
* [大块平方插入 (10)](cascade.md#大块与场微分)中，两枚单腿在同一累积量的项至多 $C_{r,\epsilon}w^2 R^{5/2+\epsilon}l^{-3}$。分拆到不同组时，两枚 $F$ 若在同一组，两根单腿只能是纵向，因同时反射全部横轴时整组 $F,\overline F$ 为偶。由该文[分拆项](cascade.md#分拆项)的纵向二阶估计，归一化后代价至多 $C_{r,\epsilon} w^2 R^{-1/2+\epsilon}$。若两个 $F$ 分居两组，单腿按反射和动量只能是 $Y(\pm k)$。此时两组分别用 (5)，乘上 $V^{-1/2}$ 后也是 $C_{r,\epsilon} w^2 R^{-1/2+\epsilon}$。若其中一组只有 $F,Y$，该项正好为零。这样便得到该文 (10)、(11) 中 $\iota=0$ 右端乘 $w^2$ 的版本。
* 作[真实场微分 (13)](cascade.md#从下一阶回到本阶)时，另有显式导数。$r=2$ 时由 (3) 此项为零。$r\ge3$ 时用 (4)、(5)，在 (6) 第二行的归一化下，多出至多
$$
       C_{r,\epsilon} R^{-5/3+\epsilon}w^{7/3}\,w R^{1/2}
                     \le C'_{r,\epsilon} w^2 R^{-1+\epsilon},
$$
  因为 $w^{4/3}\le C R^{1/6}$。这里显式导数可直接在体量计算，先把 $F$ 展成 $J,Y$ 的线性组合，对固定读数取概率导数后再代入 (4)。
* 因此可按同一篇末段，从 $C w^2 R^\epsilon$ 开始，以 $a<1$ 充分靠近一，逐阶得到 (6)。每次向更小的 $R$ 寻找积分起点时，$1+R|k|$ 只会减小，且 $p\le R^{1/8}$ 的条件保持。起始常数处也可用下述频率的连续延拓。

### 频率比较的细节

给出以上论证中格频率与体频率的替换，以免在很小的 $s$ 上误用 $1/s$。

在 $k\ne0$，按[有限图到体量的近远比较](cascade.md#体量与有限图)，$J$ 的各方向可分开计算，系数 $|d_v|/s\le1$。在非零格频率 $s\ge c/L$，由 $Q\ge c P$，用体量的 $u$ 替换有限图的 $u$ 只有任意幂小误差。凡有 $F$ 的格点估计，要传的是 (5)、(6) 中的累积量以及插入一份 $H_l$ 或 $X_l$ 后的同类量。对它们，可先给每枚 $F$ 乘 $s$，使系数只含 $d_v$ 及 $M/Q-h$，后者在原点为零。

这些乘过 $s$ 的体量，在 $|k|\le 2 R^{-7/8}$ 范围内，任意 $j$ 阶频率偏导上界为 $C_{j,\delta'} R^{C_r+j(1+\delta')}$，其中 $\delta'>0$ 可任取，$C_r$ 与 $j$ 无关。对固定读数的连接函数，这是在 $R^{1+\delta'}$ 处分近远的结果。对 $1/Q$，先用 $|\partial_k^j Q|\le C_j R^{2+j}$，在 $k$ 附近步长 $R^{-1-\delta'}$ 的格点上用 $|Q|\le CP(k)$，高阶插值给 $|\partial_k^j Q(k)|\le C_{j,\delta'} P(k) R^{j(1+\delta')}$。具体地，Taylor 余项相对 $P(k)$ 只多 $R^2/P(k)\le C R^2$，可由足够高阶支付。再用 $Q\ge c P$ 求倒数即得。场微分的概率项另添一份纵向和，同样适用。

故在 $|k|\ge1/L$ 时，取 $\delta'<\delta$，用边长 $L$ 的格频率作高阶插值，邻点 $s$ 至多为当前 $s$ 的固定倍数，$w$ 可比。零频处乘过 $s$ 的读数为零，不需对其定义方向。插值余项可小于任意负幂，最后除回 $s$ 即可。可在端点使用向内的单侧格点或在原格估计中把 $R^{1/8}$ 放宽为常数倍。

若 $0<|k|<1/L$，沿穿过 $k$ 的固定射线，把每个 $d_v$ 及 $M/Q-h$ 除以射线参数。由零点为零，径向 $j$ 阶导数至多需要分子 $j+1$ 阶，$s$ 除以射线参数则光滑一致离开零。故原来的体量仍有上述高阶界，只改 $C_r$。在该射线上取 $1/L,2/L,\ldots,j/L$ 为插值点，使用上一段已得的估计。取阶数充分大即得同样的界，也适用于径向零点极限。此法只在每一步需要从有限图传到体量时使用；显式导数估计 (4) 已在体量建立。

## 刚度和横向谱

由[固定窗的场微分 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/response.md#一平行于纵向的部分)，$h|\partial_h c_h|\le C/R$。由[固定窗温度导数的撤场](local.md#从正场撤回)，$|\partial_\beta c_h|\le C$。在 (3) 中对场求导，(6) 的 $r=2$ 情形即给 (1) 首行。对温度求导，概率的变化插入一份 $U$，由 (6) 的 $r=3$ 情形至多 $C_\epsilon w^2 R^{1/2+\epsilon}$。显式的 $\partial_\beta u$ 乘 $\langle F,Y\rangle=0$，角流的显式导数只给 $J/\beta$，其二阶矩受控。故 (1) 成立。

在 $k=0$ 沿任一射线取极限，用固定正场的矩可微性，(1) 同样成立。由[刚度撤场](../../../ising-to-o-n/work/continuity/thermal-limit.md#二有序相的两个矩)对首行向小场积分，给出 (2) 中零频的精度。温差 $u_0>0$ 时，在 (1) 第二行取 $R=u_0^{-2/3}$，即得刚度的温度连续模。

对 $p\le1$，以 $R k$ 为变量，沿固定射线看 $B_h(k)-B_{2h}(k)$。其绝对值在 $p\le2$ 上至多 $C_\epsilon R^{-1+\epsilon}$，且有任意高阶径向导数的一致界，因为 $hQ$ 在该区间离开零且有[全部固定阶导数界](spectrum.md#从有限周期传到体谱)，$M^2/(hQ)-M$ 在零点有二阶零点，除以 $s^2/h$ 可直接积分二阶导数。故用高阶差商，扣去两档零频值后，相邻档之差为 $O_\epsilon(R^{-1+\epsilon}p^2)$。向较大场求和到固定小场，得
$$
                 |B_h(k)-B_h(0)|\le C_\epsilon R^{-1+\epsilon}p^2 .
$$
$p>1$ 时从 $h'=|k|^2$ 开始，沿真实场使用 (1) 首行。每一档 $R_j\le R$ 的费用至多 $C_\epsilon R_j^{1+\epsilon}|k|^2$，相加由最大档控制，即得 (2) 第二行。

最后使用
$$
                 Q_h(k)=\frac{M^2}{h M+s^2 B_h(k)} .
$$
分母至少为 $c/P(k)$，并有[磁化温度导数的界](derivative.md#结论)。由 (1) 第二行，$|\partial_\beta Q_h|\le C_\epsilon P(k) w^2 R^{1/2+\epsilon}$，得到 (2) 末式。特别当 $R|k|$ 有界时，$Q_h$ 相对 $m^2/(hm+\rho |k|^2)$ 的绝对误差为 $O_\epsilon(R^{1+\epsilon})$。
