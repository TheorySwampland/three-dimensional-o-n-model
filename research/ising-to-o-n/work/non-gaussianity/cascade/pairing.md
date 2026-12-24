# 固定半径圆周图的两套配对与有号实能量

**研究推导，待复核。** 研究[树上的实能量比较](../arrival/tree.md)在含圈图上的余项。取任意有限零场铁磁 XY，$z_i=e^{\mathrm i\theta_i}$，作用 $\sum_{i<j}J_{ij}\cos(\theta_i-\theta_j)$。允许预给不同的确定半径，把半径并入边强及各腿。下面的两套配对共用边重数，给定重数后相互独立。它们与在一份径向时间预算上按先后读出的普通桥有别。

对实对称 $H$，置
$$
 U_H=z^\ast H z,\qquad S_H=z^{\mathsf T}H z,\qquad
 R(H,L)=\langle S_H\bar S_L\rangle
                               -2\operatorname{Cov}(U_H,U_L).
$$
各双线性式为实值，因可共同取共轭。

## 共用边重数

取两份独立原图，把角分别写成 $\phi_i-\psi_i,\phi_i+\psi_i$。两套角在先验下独立均匀，见[双角计算](../../infrared/plane-pair.md#每块的计算)。原配分平方为
$$
       Z^2=\sum_n b(n) W_n(0)^2,\qquad
       b(n)=\prod_{i<j}(2J_{ij})^{n_{ij}}/n_{ij}!,\qquad
       W_n(k)=\int e^{\mathrm i k\cdot\phi}
           \prod_{i<j}\cos(\phi_i-\phi_j)^{n_{ij}}\,d\phi ,
$$
积分用归一 Haar 测度。记 $m=\sum n_{ij}$。$2^m W_n(k)$ 就是把各条有编号边定向，使之与外标签 $k$ 在每点配平的方式数。外标签也有编号，允许同点重合。若某点原边的半边和外标签合计为奇数则为零，其余情形写合计为 $2d_i$。有
$$
    W_n(k)
     =\frac{2^{-m}}{\prod_i d_i!}
        \sum_{\mathcal P:\,\text{外腿连接相容}} 2^{c(\mathcal P)} .
                                                                    \tag{1}
$$
$\mathcal P$ 在每点把所有半边及标签两两配起来，$c(\mathcal P)$ 为不含外腿的闭圈数。相容要求每条带标记开链的两头一正一负。确实固定一种相容定向后，每点把正反两组各 $d_i$ 枚作双射，有 $d_i!$ 种。先配完再定向时，每枚圈有两个方向，其余方向由外腿规定。

## 四端的不同配对

固定四个编号 $i,j,k,l$，写
$$
 \begin{aligned}
    p &= W_n(\delta_i+\delta_j-\delta_k-\delta_l),\\
    q &= W_n(\delta_i+\delta_k-\delta_j-\delta_l),\\
    r &= W_n(\delta_i+\delta_l-\delta_j-\delta_k).
 \end{aligned}
$$
以 $a,b,c$ 记 (1) 中分别连接 $(ik)(jl),(il)(jk),(ij)(kl)$ 的权，先不要求相容，保留同一公因子。故
$$
                    p=a+b,\qquad q=b+c,\qquad r=a+c .
$$
在 $\langle S_H\bar S_L\rangle$ 的 $H_{ij}L_{kl}$ 项中用第一份图，双角分别给 $p,p$。在实能量协方差中，用两副本差的乘积除以二。每对 $i,j$ 的差为 $2\sin(\phi_i-\phi_j)\sin(\psi_i-\psi_j)$。单套角的两个正弦相乘给 $(r-q)/2$。因此
$$
  \boxed{\quad R(H,L)=Z^{-2}\sum_n b(n)
                         \sum_{i,j,k,l} H_{ij} L_{kl}\,4ab .\quad}   \tag{2}
$$
特别若 $H,L$ 逐项非负，则 $\operatorname{Cov}(U_H,U_L)$ 在零及 $\langle S_H\bar S_L\rangle/2$ 之间。同点端 $i=j$ 或 $k=l$ 时 $a=b$，余项就是该项的全部二荷量。即使同点的正负标签在指数里已经消去，仍依 (1) 保留其配对。

也可以将 $ij$ 和 $kl$ 视为两枚额外标记边 $e,e'$，先限于各自两端不同。标记边不含强度，配分中的每条边只插入 $2\cos(\phi_i-\phi_j)\cos(\psi_i-\psi_j)$。给定原重数 $n$，相应真空权为 $4W_{n+e+e'}(0)^2=(q+r)^2$，不含 $b(n)$。按闭圈权 $2^c$ 在增广边图独立抽两套配对 $\mathcal P,\mathcal Q$。每套中若两标记边共圈，记录任选定向下它们沿圈的相对方向，两边各自预给一个参考方向。则
$$
 (q+r)^2\,\Pr\{\text{两套中标记边均共圈，且相对方向相反}\}
                          =2ab .                                    \tag{3}
$$
事实上每套分为三种连接，质量比为 $2a:2b:4c$，最后一类两边不共圈，前两类相对方向相反。因此 (2) 是这一事件质量的二倍。若增广权为零，两侧均按零处理。

## 对角块的真空内积

按 $b(n)W_n(0)^2/Z^2$ 抽真空重数，给定它后按上述规则抽两套配对。记 $\gamma,\gamma'$ 分别为第一、第二套中的圈，$m_i(\gamma)$ 为圈在 $i$ 的接合数，$d_i$ 是该处边重数总和的一半。令
$$
     D_{\gamma,\gamma'}(h)=2\sum_i
            \frac{h_i m_i(\gamma)m_i(\gamma')}{(d_i+1)^2},
         \qquad
      Q_h=\sum_i h_i z_i^2 .
$$
则对任意实权 $h$，
$$
 \boxed{\quad
   \langle |Q_h|^2\rangle
     =\mathbb E^\circ\sum_{\gamma,\gamma'}D_{\gamma,\gamma'}(h)^2
           +\mathbb E^\circ\sum_i h_i^2\,\frac{2d_i+1}{(d_i+1)^2}.
       \quad}                                                       \tag{4}
$$
$\mathbb E^\circ$ 用上述真空及双配对。同一公式可极化。

确实对 $i\ne j$，在一套真空配对中选分别在 $i,j$ 的两个接合，要求同圈。切开以后各加两枚端腿，一处全正、一处全负，每处可按两个次序加入。共四种方式，闭圈数少一。反之每份相容配对把同处外腿去掉并重接两处，就回到所选接合。故
$$
    \frac{W_n(2\delta_i-2\delta_j)}{W_n(0)}
          =\frac{2\mathbb E_n\sum_\gamma
                              m_i(\gamma)m_j(\gamma)}
                      {(d_i+1)(d_j+1)} .                            \tag{5}
$$
$\mathbb E_n$ 表固定重数的一套配对。只用全部度为偶数的重数，因为两端的度各增加二，不改变奇偶性。将 (5) 平方即得 (4) 的非对角部分。

对角有 $\mathbb E_n\sum_\gamma m_i(\gamma)^2=d_i(d_i+1)/2$。给定 $i$ 以外的配对后，进入 $i$ 的 $2d_i$ 枚半边已经由外部接成 $d_i$ 条段。在 $i$ 配定后再给每个回圈独立方向，相当于每条段先选朝向，再把终点到起点作一份均匀排列，因为圈权正好是二。故圈长分拆按一份 $d_i$ 元均匀排列取，两条不同段同圈的概率为一半。于是 (5) 的右边在 $i=j$ 取值为 $d_i/(d_i+1)$，与所需的一相差一项，取平方补回即得 (4)。

## 一枚标记边

设 $i\ne j$，$G_{ij}=\langle z_i\bar z_j\rangle>0$，用一枚额外边 $e=ij$。此时取原重数的概率为
$$
       \frac{2b(n) W_{n+e}(0)^2}{2 Z^2 G_{ij}} .
$$
确实 $W_{n+e}(0)=W_n(\delta_i-\delta_j)$，而后者的平方加权和是 $Z^2G_{ij}$。$d_x$ 和 $m_x$ 现在均在含 $e$ 的图上计，$\gamma_e,\gamma'_e$ 为两套中含 $e$ 的圈。对任意实 $h$，
$$
 \boxed{\qquad
     \langle z_i z_j \bar Q_h\rangle
               =2G_{ij}\,\mathbb E_e D_{\gamma_e,\gamma'_e}(h).
                     \qquad}                                       \tag{6}
$$
在一套配对的 $\gamma_e$ 上选 $x$ 处一个接合，先把 $e$ 换成两枚外腿，再把这个接合切开接入另两枚有编号外腿，前两枚全正、后两枚全负。每个接合有两种接法，闭圈少一。$x=i$ 或 $j$ 时也允许选取紧邻标记边的接合，因同点标签仍有编号。由 (1)，
$$
 \frac{W_n(\delta_i+\delta_j-2\delta_x)}
             {W_{n+e}(0)}
             =\frac{2\mathbb E_{n+e}m_x(\gamma_e)}{d_x+1}.
$$
两套独立给此式的平方，按 $h$ 加总即得 (6)。

## 还缺的比较

对于 $K$ 逐项非负且只在非对角取值，$H=K-\operatorname{diag}(h)$，$h\ge0$，$\operatorname{Var} U_H=\operatorname{Var} U_K$。在 (2) 里，所有只含非对角的项非负，所有只含对角的项合在一起按 (4) 非负。仅有一组标记边和一处对角的负交项，要求未增广重数恰有两枚奇点。此项是 (6)。这里的表示没有把一枚或两枚增广边的圈律替换为真空。对较高分量可以给定前两轴的平方半径以后应用本页，但要恢复原图的实能量方差，仍有条件均值的方差需要处理。
