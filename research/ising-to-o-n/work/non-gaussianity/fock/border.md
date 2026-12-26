# 用两圈平方和与可见旋转流把三、四分量的二荷时间上指数推至 $9/8$

**研究推导，待复核。** 三维最近邻零场单位球面，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。记 $z$ 为两个实轴组成的复坐标，$G(i,j)=\langle z_i\bar z_j\rangle$，
$$
    g_r=G(0,re_1),\qquad
    b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\qquad
    X_r=\sum_{j\in Q_r}G(0,j),\qquad
    p=\limsup_r\log_r(r^3 b_r).
$$
则
$$
         \boxed{\qquad N=3,4\quad\Longrightarrow\quad p\ge9/8 .
             \qquad}                                                 \tag{1}
$$
不用 W。证明把[两枚无根圈的平方和](../splice/loop.md#条件角二荷的平方和与两枚相遇的无根圈)接到[可见旋转流](current.md)上。任意固定有限 $N\ge3$ 的情形只要下述带一枚实轴的平方和 (2)。$9/8$ 是本论证需要的数值门槛，等号不在排除范围内。

## 带一枚实轴的输入

反设 $p<9/8$。固定
$$
       \lambda=15/8,\qquad a_r=X_r/r^3,\qquad
          B_r=\max_{1\le l\le r}(l/r)^3 b_l,\qquad \theta_r=B_r/a_r.
$$
有 $B_r\lesssim r^{-\lambda}$、$\theta_r\lesssim1$、$a_t\lesssim(r/t)a_r$ 于 $t\ge r$，见[两尺度比较](../returnpath/pair.md#两个尺度的比较)。写 $q_i=|z_i|^2$，给定整表 $q$ 后，隐平面与可见 $N-2$ 维方向独立。用帽号表示平面角图均值，含实际半径。取一根可见轴 $X_i^{\rm vis}$，记
$$
       K^X_{ij}=\mathbb E[X_i^{\rm vis}X_j^{\rm vis}\mid q],\qquad
                     K_2(i,j)=\widehat{z_i^2\bar z_j^2}.
$$
下文唯一需要增加的输入为，对某个 $\epsilon_0>0$，
$$
  \boxed{\qquad
     \limsup_{\rm vol}\frac1{r^3}
        \sum_{r\le|j-i|_\infty<2r}
                   \mathbb E[K^X_{ij}K_2(i,j)^2]
                            \lesssim a_r r^{-6-\epsilon_0}.
         \qquad}                                                     \tag{2}
$$
对 $N=3,4$，在每张有限图给出 $q$，两块各为 XY 或 Ising。$K^X_{ij}$ 随 $q$ 递减，$K_2(i,j)^2$ 随 $q$ 递增。用[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)，即 [Qiu §7.1](https://arxiv.org/pdf/2612.26587v1#page=25) 的两块分解，期望至多为两个期望之积。首个期望在极限中至多 $C a_r$，其余恰由[两圈平方和 (1)](../splice/loop.md)控制，可取 $0<\epsilon_0<16(3-p)/5-6$。这一步没有在角图未平均前使用平移不变性。

## 选一列磁盒

取
$$
                \nu=\limsup_{l\to\infty} -\log_l a_l,\qquad
                \gamma=\min(\lambda,\nu).
$$
由[截断后的磁上界](../newton/cap.md#在一份固定高度截断起点响应)，$\limsup\log_l X_l\le (25p-9)/12<51/32$，又 $X_l\gtrsim l$，故
$$
                       45/32<\nu\le2 .
$$
可选趋于无穷的二进 $R$ 使
$$
      g_R\asymp a_R=R^{-\nu+o(1)},\qquad
                a_r\ge r^{-\nu} R^{-o(1)}\quad(1\le r\le R).        \tag{3}
$$
第二项对所有大 $R$ 自动成立。第一项的选取如下。给定充分小的 $\delta>0$，取任意大的二进 $L$ 满足 $a_L\le L^{-\nu+\delta^2}$ 且 $a_l\ge l^{-\nu-\delta^2}$ 对 $l\ge L$ 都成立。若从 $L$ 到 $L^{1+\delta}$ 之间所有二进 $r$ 都有 $g_r<c a_r$，按轴值上界 $X_{2r}\le(1+C c)X_r$，取 $c$ 固定充分小，矛盾于此段盒和至少增加 $L^{\delta(3-\nu)-O(\delta^2)}$ 倍。所得 $R$ 有 $a_R\lesssim a_L$，再令 $\delta\downarrow0$ 即得。这里取磁密度衰减最快的一列，不要求 $b_R$ 本身是纪录。

用[远磁窗](current.md#远磁窗给一份正底)的两个正光滑体概率窗 $v,w$ 除以 $A=\sqrt{a_R}$，中心为 $0,R e_1$，半径为 $c_0R$。仍取 $\psi$ 在 $v$ 上为一，支在 $Q_{R/4}$，逐格差至多 $C/R$。普通窗方差有界，交叉二点有正底。确实盒和给上界，且 $g_{\lfloor R/8\rfloor}\lesssim a_R\lesssim g_R$，故[轴点邻域](../twoplane/average.md#从近端换到一座可平均的盒)的反射差估计适用，取 $c_0$ 固定充分小即可。

## 需要消去的和

用[流恒等式 (1)](current.md#有限图恒等式)，$L_i=\widehat{z_i\bar z_w}/2$，$C_{ij}=\partial_{q_i}\partial_{q_j}\log\mathcal Z$，$\mathcal Z$ 为角配分。令 $d(i,j)=|i-j|_\infty$。则
$$
       1\lesssim \sum_{r\ge8,\ {\rm 二进}}
               R^3 r^3 (1\wedge r/R)^2 M_r+o(1),                  \tag{4}
$$
其中
$$
     M_r=\limsup_{\rm vol}
           \frac1{R^3 r^3}
             \sum_{i\in Q_{R/4}}\sum_{r\le d(i,j)<2r}
               \mathbb E K^X_{ij} C_{ij} L_i L_j .
$$
这里仅保留径向差中的非负热项。给出两处与原稿不同的尺度说明。

* 截到任一有限距离以前先用[无穷远截断](current.md#只对有限距离使用热力学极限)。该处尾项只用固定 $R$ 的有界性与 $Dg_D\to0$。本反设下甚至有 $D a_D\to0$。
* 当 $i$ 在 $Q_{R/3}$ 内，$\mathbb E L_i\lesssim A$，且按[另一根磁腿](annulus.md#另一根磁腿)和分离反射，$\mathbb E L_i^4\lesssim \langle z_i^2\bar z_w^2\rangle\lesssim R^{-\lambda}$。所用反射面离 $i$ 和 $w$ 均为 $R$ 的固定正比例，平方根一侧是 $b_{\lfloor cR\rfloor}$，另一侧只需磁四阶矩有界。于是 $\mathbb E L_i^2\lesssim R^{-(\nu+\lambda)/3+o(1)}$，乘 $R$ 仍趋零。这控制最近邻项及所有 $d(i,j)<8$ 的贡献。

对每个相距至少八的点对，按[热项的四点升半径](current.md#热项的一份三荷)，只须将 $i,j$ 和各自邻点的 $q$ 改成一，得到 $q'$。有
$$
     C_{ij}\lesssim \widehat{z_i^2\bar z_j^2}_{q'},\qquad
      2L_i\le\widehat{z_i\bar z_w}_{q'},\qquad
      2L_j\le\widehat{z_j\bar z_w}_{q'} .
$$
固定升高的点数有界，以下任一固定荷表在 $K^X_{ij}$ 权下取平均，可把 $q'$ 换回 $q$，付固定常数。对第一项的平方也可如此。具体地，先逐项固定窗位置，局部升降角荷分子和可见单色分子，再限制被升点的原振幅都在 $[1/4,1/2]$ 内，见同处 (4) 的证明。于是 (2) 仍适用。特别 $r>R^{12}$ 时，由 $\|w\|_1\lesssim R$ 及 $K^X_{ij}\le1$，作 Cauchy 得 $M_r\lesssim R^2 r^{-7/2}$。这些档在 (4) 合计趋零。

## 在同一角图合并荷数

先在 $8\le r\le R^{12}$ 使用上面的升半径。对有号整数 $a,b$ 及非负整数 $n$ 记
$$
  T_{ab,n}=\widehat{z_i^a\bar z_j^b\,
              z_w^{(b-a)_+}\bar z_w^{(a-b)_+}|z_w|^{2n}}_{q'} .
$$
单点的负次幂读作共轭正次幂。记 $d\Pi=(R^3 r^3)^{-1}K^X_{ij}\,d\mathbb P$，含 (4) 中对 $i,j$ 的求和。所需上界为
$$
             \int T_{22,0}\,T_{10,0}\,T_{01,0}\,d\Pi .
$$
固定 $R,r$ 以后取体积上极限。为不把多次合并后出现的 $|z_w|^2$ 略掉，下面用衰减幂写有限次和差比较的推论。

若 (4) 不能排除，则在所剩档中有一列 $r$，令 $s=\lim\log_R r\in[0,12]$。可对角选取充分大偶周期体积，所需的任一固定荷表及 (2) 的上极限估计均保留任意小幂，且 $W=T_{22,0}T_{10,0}T_{01,0}$ 满足
$$
               -\log_R\int W\,d\Pi \le
                   \begin{cases}
                      1+5s+o(1),&s\le1,\\
                      3+3s+o(1),&s\ge1.
                   \end{cases}                                     \tag{5}
$$
确实档数为 $O(\log R)$。用密度 $W/\int W\,d\Pi$ 取一份样本，可以同时使每个非负测试 $T$ 满足
$$
            \frac{T}{W}\int W\,d\Pi\le c_T\int T\,d\Pi ,
$$
测试列含 $1,T_{ab,n},T_{22,0}^2$。只须按枚举取 $\sum_T c_T^{-1}<1$ 并用 Markov。抽出的样本可取 $W>0$。通过子列记
$$
        z_*=\lim\log_R\frac{W}{\int W\,d\Pi},\qquad
        x_{ab,n}=\lim(-\log_R T_{ab,n}),\qquad
        x_{ab}=\inf_{n\ge0} x_{ab,n}.
$$
允许个别 $x_{ab,n}=+\infty$。$z_*$ 有限，因 (5)、$W\le C R^2$ 和常数测试。下文各 $x_{ab}$ 有统一于 $n$ 的有限下界。确实还原振幅后 $\int T_{ab,n}\,d\Pi$ 至多是某个固定阶磁矩乘常数，因单点自旋有界且 $\langle |z_w|^2\rangle\lesssim1$，由同轴 Lee–Yang 界即可。常数可依赖 $a,b,n$，对衰减幂没有影响。记 $a_0=x_{22,0}$，$u_i=x_{10,0}$，$u_j=x_{01,0}$，则左侧 (5) 趋于 $z_*+a_0+u_i+u_j$。这三项均有限。

对整数对 $P,Q$，用[同一角图的和差](../continuation/budget/response.md#同一张角图上的递推)，
$$
            2x_P+2x_Q\ \ge\ x_{P+Q}+x_{P-Q} .                       \tag{6}
$$
这里 $x_{-P}=x_P$。先在左侧固定两个 $n$，右侧两个角表各有某个固定数目的中性窗对，再过极限和取下确界。因 $q'_i=q'_j=1$，两点处相消腿可直接约去。右侧用下确界后还可在左侧保留纯表。记
$$
        H=x_{11},\quad S=x_{1,-1},\quad
        Q=x_{12},\quad P=\tfrac13 x_{1,-2}+\tfrac23 x_{2,-1},\quad B=x_{32}.
$$
有 $4u_i+6u_j\ge Q+P$。确实令 $u'_i=x_{10},u'_j=x_{01}$，用
$$
  2u'_i+2u'_j\ge H+S,\quad
  2u'_j+2H\ge Q+u'_i,\quad
  2u'_j+2S\ge x_{1,-2}+u'_i,\quad
  2u'_i+2S\ge x_{2,-1}+u'_j.
$$
后两式按 $1/3,2/3$ 平均，再加第二式，得 $Q+P\le 2(H+S)+2u'_j$，从而成立。又 $2a_0+2u_i\ge B+Q$。这些来自 (6) 的量都有限。故
$$
       a_0+u_i+u_j\ge
              \tfrac13(2a_0)+\tfrac16(B+2Q+P).                    \tag{7}
$$
这一式特意把唯一的三荷留在 $i$，它远离磁窗。

还有一条不使用平方和的式子。记 $\bar Q,\bar B,\bar C$ 分别为 $x_{12},x_{32},x_{31,0}$ 与其交换 $i,j$ 后数值的算术平均，$\bar u=(x_{10}+x_{01})/2$，$u_0=(u_i+u_j)/2$。由 (6) 有
$$
   4u_0\ge H+x_{1,-1,0},\qquad
   a_0+x_{1,-1,0}\ge\bar C,\qquad
   a_0+\bar u\ge(\bar B+\bar Q)/2 .
$$
前两处的纯表由两枚单磁腿同号合并，再与纯 $22$ 合并，留下 $31$ 或 $13$，两枚窗腿仍然同号。另有 $2H+2\bar Q\ge\bar B+\bar u$，$\bar u+2H\ge\bar Q$，故 $4H+\bar Q\ge\bar B$。合并得
$$
          a_0+u_i+u_j\ge
                      \tfrac13\bar C+\tfrac14\bar Q+\tfrac5{12}\bar B.
                                                                    \tag{8}
$$
具体地，先减去 $(a_0+x_{1,-1,0})/3$，剩余至少 $(\bar B+\bar Q+H)/3$，再用最后一式。此处 $x_{1,-1,0}$ 是 $a=1,b=-1,n=0$。

## 圈、两种三腿和四腿的幂次

先设 $s<1$。取子列令 $\phi=\lim(-\log_R a_r)$，$h=(\lambda s-\phi)_+$，由 (3) 有 $\phi\le\nu s$。以下每个 $x$ 的价格指 $z_*+x$ 的下界。
$$
 \begin{array}{c|c}
        x&\text{价格}\\ \hline
        2a_0& 16\lambda s/5+\phi\\
        Q,\bar Q&3h+2\phi+\nu/2\\
        P&3h+\phi+3\nu/2\\
        B,\bar B&5h+3\phi+\nu/2\\
        \bar C & 2\lambda s+\lambda
 \end{array}                                                        \tag{9}
$$
第一行就是 (2)。中三行按[逐边逐处估计](../returnpath/pair.md#结论)，如同[一端散度的停步 (3)](divergence.md#在同一-j-反复添一荷)。还原物理矩以后 $X_i^{\rm vis},X_j^{\rm vis}$ 必须配在一起。两处的额外荷分别为 $|a|,|b|$，先给 $\theta_r^{|a|+|b|}$。在 $Q$ 中两处间至多有两对，在 $P$ 中只能有那对可见实轴，在 $B$ 中至多有三对。每对付 $a_r$，每条伸到窗的边付 $A$，每两枚窗标签配对付 $R^{o(1)}$。最后一步只用 $a_r=X_r/r^3$ 及 $X_l\le X_{CR}\lesssim X_R$，按距离至多多出 $O(\log R)$。因 $A^2\lesssim a_r$，取最多内部对数就给上界。均匀于任一预先固定的中性窗对数，幂次不变。

末行保留纯表。还原后由实配对，
$$
   \langle X_i^{\rm vis}X_j^{\rm vis} z_i^3 \bar z_j\bar z_w^2\rangle
        =\tfrac18\langle z_i^4\bar z_j^2\bar z_w^2\rangle
        \lesssim \langle z_i^2\bar z_j^2\rangle
                                  \langle z_i^2\bar z_w^2\rangle .
$$
等式因为四条线都从 $i$ 出发，其中一条指定到 $j$，收缩也从二改成一。不等式为[同号逐腿比较](../reconnect/pin.md#钉点后的同号源)。后因子已在有界距离项中估计。交换 $i,j$ 同理。

将 (9) 用于 (7)、(8)，因各式右侧系数按表相加均为一，可在各项同时加回 $z_*$。得到
$$
  \begin{aligned}
   z_*+a_0+u_i+u_j
      &\ge \tfrac{16}{15}\lambda s+\tfrac73 h
                              +\tfrac53\phi+\nu/2
       \ \ge\ (17\lambda/5-2\gamma/3)s+\nu/2 ,\\
   z_*+a_0+u_i+u_j
      &\ge \tfrac72\lambda s-\tfrac{13}{12}\gamma s
                                  +(\nu+\lambda)/3 .
  \end{aligned}                                                      \tag{10}
$$
第二行在代入 $h$ 前为 $17h/6+7\phi/4+2\lambda s/3+(\nu+\lambda)/3$。两行在 $\phi\le\nu s$ 上最小都可取 $\phi=\gamma s$。

两条直线中必有一条严格大于 $1+5s$。为证把常数项中的 $\nu$ 也下放到 $\gamma$。第一条与目标的差为 $a s-c$，第二条的差为 $b-d s$，其中
$$
   a=\tfrac{11}8-\tfrac23\gamma,\qquad
   b=\tfrac{\gamma+\lambda}3-1,\qquad
   c=1-\gamma/2,\qquad d=\tfrac{13}{12}\gamma-\tfrac{25}{16}.
$$
$a,b,c$ 均正，且
$$
              ab-cd=\frac{184\gamma^2-666\gamma+603}{576}>0
$$
因判别式严格负。故与 (5) 矛盾。

## 磁窗可以碰到第二点

当 $s\ge1$ 时只用 (7)。在 (9) 前四行令 $s=1,\phi=\nu,\ h=(\lambda-\nu)_+$，同时每行再加 $s-1$，第一行还要加 $16\lambda(s-1)/5$。第一行直接用 (2) 与 $a_r\lesssim R^{1-s+o(1)}a_R$，其余各行的 $s-1$ 来自保留 $X_i^{\rm vis},X_j^{\rm vis}$ 这条实际边。对 $r=R^{1+o(1)}$ 时所需的 $a_r\le R^{o(1)}a_R$ 也可用 $X_r\le X_R$ 于 $r<R$ 得到。其余直接配在 $i,j$ 间的边只用 $R^{o(1)}a_R$。$i$ 离窗远，距离分离因子仍可按 $R^{1-o(1)}$ 计算。

说明 $j$ 的分离因子。它的额外荷数 $b$ 为一或二。若窗腿全都离 $j$ 至少 $R^{1-o(1)}$，仍直接用 $\theta$。否则把最近的窗标签按距离 $l$ 分档，下截一。若它接到 $j$，它的边与分离因子一起用
$$
             a_l\theta_l^b\lesssim
               R^{o(1)} a_R R^{-b h}\,(R/l)^3.
$$
确实 $h>0$ 时 $a_l\gtrsim (R/l)a_R$，而 $B_l\lesssim l^{-\lambda}$，故距离比的幂可取 $\lambda$ 或 $2\lambda-1$，均小于三。若 $h=0$，则用 $\theta_l\lesssim1$ 及 $X_l\le X_R$ 即可。该标签在此档的总窗权至多 $C(l/R)^3/A$，足以按二进求和。若它接另一个窗标签，先把搭档求和只付 $R^{o(1)} A$，若接到 $i$ 则其边只付 $C a_R$。两种情形同样可用 $a_R\lesssim a_l$ 把 $a_R\theta_l^b$ 上控为上式。其余窗标签再按原边求和。这里可将 $j$ 的分离半径按 $l$ 与 $r$ 取小，固定倍数及 $R^{o(1)}$ 的距离差不改幂次。以上说明对每一预定的中性窗对数都成立。

于是第一行 (10) 在 $s=1$ 的下界还可加
$$
                 \left(1+16\lambda/15\right)(s-1)=3(s-1).
$$
该行在 $s=1$ 严格大于六，因为可用 $\nu\ge\gamma$，且 $\gamma\le15/8$。故仍与 (5) 矛盾。无穷远已在 (4) 后处理完毕，证得 (1)。
