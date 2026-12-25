# 有序分支上的任意阶变温

三维最近邻单位球面铁磁，任意 $N\ge2$，$p(\beta,h)$ 是每点压强，$h$ 为齐次纵向无量纲场。沿用[刚度温度导数](slope.md)的记号。以下推导依赖[均值方向微分](motion.md)、[平滑频带](packet.md)、[含一份真实能量的变场累积量](velocity.md)。研究结果待复核。

## 结论

在有序集的任意紧区间 $J$ 上，
$$
  \boxed{\qquad
       p(\,\cdot\,,0),\quad m=m_*,\quad \rho,\quad A=m^2/\rho
                              \ \in\ C^\infty(J).
  \qquad}                                                          \tag{1}
$$
任取固定整数 $k\ge0$，写 $D=\partial_\beta$，$\epsilon>0$ 任意，$R=h^{-1/2}$，$h>0$ 充分小。在 $J$ 上一致有
$$
 \boxed{\begin{aligned}
   |D^k(M-m)|+|D^k(\rho(h)-\rho)|
        +|h\partial_h D^k M|+|h\partial_h D^k \rho(h)|
                            &\le C_{k,\epsilon}R^{-1+\epsilon},\\
   |D^k[p(\beta,h)-p(\beta,0)-hm]|
                            &\le C_{k,\epsilon}R^{-3+\epsilon}.
 \end{aligned}}                                                     \tag{2}
$$
对于某个 $\delta>0$，还在 $R|q|\le R^\delta$ 的格频率范围内一致有
$$
   |D^k(B_h(q)-\rho)|\le C_{k,\epsilon}R^{-1+\epsilon},\qquad
   \left|D^k\left(Q_h(q)-\frac{m^2}{hm+\rho|q|^2}\right)\right|
                                  \le C_{k,\epsilon}R^{1+\epsilon}.  \tag{3}
$$
这里的 $B_h(q)$ 是代入真实横向谱的刚度，定义见[刚度温度导数 (2)](slope.md#结论)。$D$ 始终保持场及频率不变。常数允许依赖 $J$，未得到有序集端点的延拓或逆温方向的符号。

## 为什么保留当前中心

给带有空间变化的场 $H$，置 $a_x=\mu_H s_x$。在[平滑频带](packet.md#光滑截断与主要估计)的每个 $X_n$ 中，两个自旋都减去当前均值。当变温 $k$ 次时，只在表中显式放一枚能量 $U$，对所算出的量作 $k$ 次**包括这些均值变化**的温度导数。特别地，在
$$
       H_l^\circ=\tfrac12\sum_{xy}W_l(x-y)(s_x-a_x)\cdot(s_y-a_y)
$$
中，单独留在一组的单腿的中心化为零，这件事在每个温度上都成立。若只把新能量腿一直保留在联合累积量里，分拆时两枚单腿可以各自带走一枚能量，便会多出体积的平方根。

使用[变场累积量](velocity.md)中的 $F_{\mathcal I}=V^{-1}\kappa(\mathcal I)$，表 $\mathcal I$ 有一份 $U$ 和 $r-1$ 份 $X$。写 $E=\mu_H U/V$，$d_r=3(r-2)/2$。场波下标 $j$ 始终按[单位长度给出的微分](motion.md#单位长度给出的微分)取，所有频率限于 $R|q_l|\le cR^\delta$，$c$ 可任取固定常数。待归纳的估计为
$$
 \begin{aligned}
   |(D^k E)_j|&\le C_\epsilon R^{-2+\epsilon} && (j\ge1),\\
   R^{-d_r}|(D^k F_{\mathcal I})_j|
          &\le C_\epsilon R^{-3/2+\epsilon}
        && (r\ge3,\ j\ge0\ \text{或}\ r=2,\ j\ge1),\\
   |D^k F_{U,X_n}|&\le C_\epsilon n^{-3/2+\epsilon} && (j=0).
 \end{aligned}                                                      \tag{4}
$$
还一同归纳
$$
   |(D^k G)_j|\le C_\epsilon R^{-1+\epsilon}\qquad(j\ge1),\qquad
       G=D\Big(\frac1{2V}\sum_x |a_x|^2\Big)=h^{-1}\mathcal V E.       \tag{5}
$$
$\delta>0$ 可依赖 $k,\epsilon$，但可适用于任意固定的 $r,j$，常数再依赖这些阶数。所有式子 $k=0$ 分别见[变场累积量 (1)、(2)](velocity.md#结论)与[均值平方 (3)](slope.md#一对场波作用在均值平方上)。

在正场对 $\beta$ 微分及传到体量，每次新添一枚能量和或微分一处显式均值，仍完全在[体量规则](motion.md#体量与插值规则)的固定阶范围内。以下所有有限盒阶数估计都在该处的 $L\asymp R^{1+\eta}$ 下使用，$\eta>0$ 按需要缩小。

## 较低次数的输入

设 $k\ge1$，(4)、(5) 在所有较低阶成立。对 $1\le u\le k$，任意 $j\ge0$，
$$
       |(D^u a_x)_j|\le C_\epsilon R^\epsilon,\qquad
       |(D^u(\mathcal V a_x))_j|\le C_\epsilon R^{-1+\epsilon}.       \tag{6}
$$
第一项在相位剥离后正是 $(D^{u-1} E)_{j+1}$ 的某个取值除以 $h$，第二项是 $(D^{u-1}G)_{j+1}$。各自补一枚抵消其余动量的单腿即可。$u=0$ 用[均值及频率](motion.md#体量与插值规则)及[第一轮场微分](packet.md#第一轮场微分)。在已有频率下，若 $A_n$ 非零则 $n\ge c' R^{1-\delta}$，因此
$$
 \begin{aligned}
 |(A_n D^u a)_j|&\le C_\epsilon R^{-1/2+\delta/2+\epsilon},\\
 |(A_n D^u(\mathcal V a))_j|&\le C_\epsilon R^{-3/2+\delta/2+\epsilon}.
 \end{aligned}                                                      \tag{7}
$$
在首行 $u=0$ 时**没有** $\delta/2$，由[均值的频率界 (3)](motion.md#体量与插值规则)即可。

采用[加单腿的表](velocity.md#加一枚或两枚自旋)的 $C_{\mathcal A},P_{\mathcal A},Q_{\mathcal A}$，这里 $C_{\mathcal A}=V^{-|\mathcal A|/2}\kappa(\mathcal A)$。归纳中一并保留以下两项低阶输入，$0\le u<k$，$j\ge0$，
$$
 \begin{array}{c|cc}
      & |(D^u P_{\mathcal A})_j| & |(D^u Q_{\mathcal A})_j|\\ \hline
     \mathcal A\text{ 仅含 }X& O_\epsilon(R^{1/2+\epsilon})&\text{不用}\\
     \mathcal A\text{ 含 }U& O_\epsilon(R^\epsilon)&
                                         O_\epsilon(R^{1/2+\epsilon}).
 \end{array}                                                        \tag{8}
$$
$u=0$ 即所引文中的第二轮。

## 本阶的单腿界

对仅含 $X$ 的非空表 $\mathcal A$，
$$
       D C_{\mathcal A}=\sqrt V\, C_{U,\mathcal A}
             -\sum_{n\in\mathcal A}
                       P_{\mathcal A\setminus n}(S(A_n D a)).
                                                                    \tag{9}
$$
$S(v)=\sum_x v_x\cdot s_x$，表长一时最后的和规定为零，由中心化即得。再取 $D^{k-1}$ 和 $j\ge1$ 枚场微分。首项由 (4) 至多 $C_\epsilon R^\epsilon$，其余项由 (7)、(8) 至多 $C_\epsilon R^{\delta/2+\epsilon}$。所以
$$
                  |(D^k C_{\mathcal A})_j|
                              \le C_\epsilon R^{\delta/2+\epsilon}
                                          \qquad(j\ge1).
$$
在含 $U$ 的表上，先设有一个暂定指数 $\nu\le1/2$，能对所有固定阶 $j\ge1$ 和任意表长证明
$$
               |(D^k C_{\mathcal A})_j|\le C R^{-\nu}.
                                                                    \tag{10}
$$
这包括只有 $U$ 的情形，也就是 $|(D^k E)_j|\le C R^{-3/2-\nu}$ 的估计。有限盒与体量归一化之间始终允许另损失任意小幂。

对[单腿递推 (3)](velocity.md#加一枚或两枚自旋)及其含 $P,Q$ 的版本取 $D^k$。用 (7)、(8) 及 (10) 得到
$$
 \begin{array}{c|cc}
      & |(D^k P_{\mathcal A})_j|& |(D^k Q_{\mathcal A})_j|\\ \hline
     \mathcal A\text{ 仅含 }X&
        O_\epsilon(R^{1/2+\delta/2+\epsilon}) &\text{不用}\\
     \mathcal A\text{ 含 }U&
        O_\epsilon(R^{1/2-\nu+\delta/2+\epsilon})&
        O_\epsilon(R^{1-\nu+\delta/2+\epsilon}).
 \end{array}                                                        \tag{11}
$$
这里 $j\ge0$。具体地，每次增加一腿除以 $h\sqrt V$，至多付 $R^{1/2}$。若微分显式中心后删掉一份 $X_n$，则当 $k$ 枚温度导数全部留在缩短的 $P$ 或 $Q$ 上时，(7) 首行按 $u=0$ 使用，抵消该因子。若至少一枚打在均值上，余因子直接用 (8)，至多多付 $R^{\delta/2}$；由于 $\nu\le1/2$，仍在表内。由此按表长归纳，两遍各自都只在转入低温度阶数处付这种损失，代入第二遍的本阶 $P$ 界时不再乘 $R^{\delta/2}$。使用低阶界时的 $\epsilon$ 可预先指定。

## 大块与输运项

在[大块估计 (4)](velocity.md#取出一份大块)的同一分解中取 $D^k$，表 $\mathcal A$ 含 $U$，$d=|\mathcal A|$。所有导数落在一份 $Q$ 或两份 $P$ 的乘积上，若有两份则必有一份含 $U$。在 (8)、(11) 中取相应行，得到
$$
 \left|\left(D^k\left[V^{-(d+1)/2}
           \kappa(\mathcal A,H_l^\circ)\right]\right)_j\right|
        \le C_\epsilon R^{5/2-\nu+\delta/2+\epsilon}l^{-3},
                       \qquad l\ge R^{1-\delta}/2,\quad l\le R.      \tag{12}
$$
即使两枚单腿分开，$P$ 乘积也至多付 $R^{1-\nu+\delta/2+\epsilon}$。在将乘积展开以前，没有额外插入新的未中心化能量。故含 $U$ 的长表只要有一份 $n\ge R^{1-\delta}$，取出该份 $X_n$ 得
$$
           R^{-d_r}|(D^k F_{\mathcal I})_j|
                      \le C_\epsilon R^{-1-\nu+4\delta+\epsilon}.
                                                                    \tag{13}
$$

对[场微分 (6)](velocity.md#场微分与下一阶)取 $D^k$。含 $P$ 的显式项用 (7)、(8)、(11)，至多为 $C_\epsilon R^{-1-\nu+\delta+\epsilon}$。将 $D^k$ 移到 $\mathcal V$ 内时有交换项
$$
   \sum_{u=1}^k\binom ku h
          \sum_x D^u a_x\cdot\partial_{H_x} D^{k-u} F_{\mathcal I}.
$$
在每点归一化并除以 $R^{d_r}$ 后，这些项的任意固定阶场微分至多为 $C_\epsilon R^{-3/2+\epsilon}$。因为 (6) 的每项保留一枚确定相位，另一因子用 (4) 中至少有一枚场波的情况，系数 $h$ 正好支付这枚波。只有一枚 $U$ 的标量 $E$ 做相同交换时，费用为 $C_\epsilon R^{-2+\epsilon}$。于是 $r\ge2$，$l$ 取不超过 $R^{1-\delta}$ 的最大二次幂时，
$$
 \begin{aligned}
      R^{-d_r}|(\mathcal V D^k F_{\mathcal I})_j|
       \le {}& C_\epsilon R^{-1-\nu+4\delta+\epsilon}\\
             &+R^{-1/2}\sum_{n<l}\sqrt n\,
                   R^{-d_{r+1}}|(D^k F_{\mathcal I,X_n})_j| .        \tag{14}
 \end{aligned}
$$
对单枚能量，除去多出的 $\sqrt V$，用 (12) 得
$$
     |(\mathcal V D^k E)_j|\le C_\epsilon(R^{-2+\epsilon}+R^{-5/2-\nu+7\delta/2+\epsilon})
               +h\sum_{n<l}\sqrt n\, |(D^k F_{U,X_n})_j| .           \tag{15}
$$
本节的场微分数均允许 $j=0$。

## 从粗界开始提升

说明 (10) 的起始及增益。将任意小的归一化损失留到每次传递时处理。给定目标 $\nu_*<1/2$，可取充分靠近 $1/2$。暂时以 $\nu\le\nu_*$ 同时估计下列量，
$$
 \begin{array}{ll}
   |(D^k E)_j|\le C R^{-3/2-\nu} & (j\ge1),\\
   R^{-d_r}|(D^k F_{\mathcal I})_j|\le C R^{-\nu}
             & (r\ge3,\ j\ge0\ \text{或}\ r=2,\ j\ge1),\\
    |D^k F_{U,X_n}|\le C(R^{-\nu}+n^{-\nu}) & (j=0).
 \end{array}                                                        \tag{16}
$$
这些估计中前两项正好足以作 (10)。

可从 $\nu=-3k-1$ 开始。确实在实际倾斜上，未微分的各个中心化读数用[平滑频带矩 (3)](packet.md#频带的矩)。每多一枚能量插入至多花费 $\sqrt V R^\epsilon$。一处 $D^u a_i$ 用该点与 $u$ 份能量的累积量，至多花费 $C V^{u/2}R^\epsilon$。显式微分一份 $X_n$ 后在累积量内只需留下自旋线性和，因 $r\ge2$ 时确定常数不给贡献。由 $A_n$ 的绝对行和及[带权单腿块界](tilt.md#结论)，相对于 $\sqrt V$ 的代价至多 $C L V^{u/2} R^\epsilon$。这样的显式读数至多 $k$ 份。单能量 $D^k E$ 用 $k+1$ 份能量的累积量除以 $V$。故实轴插值后上述粗指数足够，且指数不依赖表长或场微分个数。

假设已有 (16)。在 (14) 中第二行至多为 $C R^{-\nu-\delta/2}$。在 (15) 中，$j\ge1$ 时的频带和至多为 $C R^{-3/2-\nu-\delta/2}$，$j=0$ 时还要加
$$
     C h\sum_{n<l} n^{1/2-\nu}
              \le C_{\nu_*} R^{-3/2-\nu-(1/2-\nu_*)\delta}.
$$
因此 (14)、(15) 中都取得与 $(1/2-\nu_*)\delta$ 成正比的指数增益，直至目标为止。把[频率传递](motion.md#频率小的时候减去零频)应用于 $D^k F_{\mathcal I}$ 和 $D^k E$，便得到 (16) 前两行的同样增益。对于暂时非正的目标衰减指数，该传递仍成立，证明只用到了 $b<2$，而 $d>0$ 的情形另用 $d>b$。起点仍用 (13)，单能量从固定常数起步。最后从 $R=n$ 处的 (13) 起，对 $j=0,r=2$ 的 (14) 作一次积分，得到 (16) 末行的相同增益。经过指数零时可略损一点以吸收对数。于是有限次后到达 $\nu_*$。

固定已达到的 $\nu_*$，在 (14) 中继续提高 (16) 的第二行，第一行只维持原来的指数。因为 (10) 只须取所有已得上界中较弱的一份，(13)、(14) 首项的指数仍为 $1+\nu_*-4\delta-\epsilon$。第二行仍每次取得 $\delta/2$ 的增益，直至任一严格小于 $1+\nu_*-4\delta-\epsilon$ 的指数。与[第一轮传递](velocity.md#场微分与下一阶)一样得到 (4) 的全部估计，末行先按第二行的最终指数重新积分，再用 $R\ge n$。

为明确小幂的先后，给 (4) 一个最终损失 $\epsilon_*>0$。先取 $1/2-\nu_*$ 远小于 $\epsilon_*$，再令较低阶输入 (4) 至 (8) 的各处损失都远小于 $1/2-\nu_*$。这些输入在单次估计中至多有固定个数相乘，删项递推使用[加单腿公式](velocity.md#加一枚或两枚自旋)，未降温度阶数的连续删项只用 (7) 中 $u=0$ 的均值乘子，可给任意小损失，与 $\delta$ 无关。然后选 $\delta$ 小于所有较低阶允许的频率指数，且 $4\delta$ 远小于 $1/2-\nu_*$。这样 (13)、(14) 首项和 (15) 中不含和的项都有固定余地。含和的项传递时没有使用低阶输入，周期比较及插值等处可取远小于每次增益的损失。只需有限次迭代，对任意固定最终阶数所需的全部有限盒估计也只涉及有限阶。如此选取允许 $\delta$ 不随表长变化。

将 (11) 的 $\nu$ 取为 $\nu_*$（$1/2-\nu_*$ 和 $\delta$ 可任意小），即得本阶的 (8)。对 (5) 直接用 $D^k(\mathcal V E)/h$，无需交换导数。在 (15) 的推导中删去交换项，除以 $h$，取 $j\ge1$，得
$$
       |(D^k G)_j|
           \le C_\epsilon R^{-1/2-\nu_*+7\delta/2+\epsilon}
                     +\sum_{n<l}\sqrt n\, |(D^k F_{U,X_n})_j|.
$$
由 (4) 得 (5)，完成归纳。

## 取回真实热力学量

所有固定 $k$ 的 (4) 首行取纵向常场给
$$
              |h\partial_h D^k \partial_\beta p(\beta,h)|
                             \le C_\epsilon R^{-2+\epsilon}.
$$
沿 $\log h$ 可一致积分，且压强本身一致收敛。由每阶导数的一致极限，$p(\,\cdot\,,0)$ 为光滑函数，各阶导数正是这些极限。下面取回 $m$ 和 $\rho$。

用
$$
     B(H)=\frac1{2V}\sum_x |a_x|^2.
$$
由 (5) 和[均值平方 (3)](slope.md#一对场波作用在均值平方上)，任意 $k\ge0,j\ge1$ 有
$$
                    |(D^k B)_j|\le C_\epsilon R^{-1+\epsilon}.
$$
在 $j=1$ 取纵向常场给 $|h\partial_h D^k M^2|\le C_\epsilon R^{-1+\epsilon}$。因此各阶导数均一致收敛到对应 $m^2$ 的导数，误差同阶。$m$ 一致离零，得 $m$ 光滑及 (2) 中 $M$ 的部分。用 $\partial_h p=M$，积分得 (2) 第二行。

对 $j=2$ 取互反频率的横向场，有
$$
             B_2=h^2(Q_h(q)^2+M\partial_h Q_h(q)).
$$
在 $q=0$ 沿一根格轴的二次项系数等于 $-M\partial_h\rho(h)$，如[提取刚度](slope.md#提取刚度)所算。对 $D^k B_2$ 用二阶缩放频率导数，得
$$
        |h D^k(M\partial_h\rho(h))|\le C_\epsilon R^{-1+\epsilon}.
$$
由 $M$ 的各阶估计，除去 $M$ 后保持同阶。故 $\rho$ 的所有温度导数也是一致极限，并有 (2) 的误差。

最后，任意 $k\ge1$ 的 $h^2D^k Q_h(q)$ 由 (4) 首行用于 $D^{k-1}E$ 得 $C_\epsilon R^{-2+\epsilon}$ 的界。因而[非零格频率](slope.md#留下非零格频率)的分母下界、零处二阶消失及沿 $h$ 积分均适用于任意固定阶 $D^k$，用上面的 $B_2$ 代替该页的 $E(q)$ 即可。所有 $R^\delta$ 的固定次幂损失均可让 $\delta$ 再小。这证明 (3)。
