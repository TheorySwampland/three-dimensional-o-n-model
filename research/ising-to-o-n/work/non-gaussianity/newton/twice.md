# 小窗起点和两次角图比较

**研究推导，待复核。** 三维零场最近邻铁磁球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取周期热力学极限。沿用[慢二荷时间](../returnpath/slow.md)的 $X_R,g_R,b_R$，写
$$
    x=\limsup_R\log_R X_R,\qquad p=\limsup_R\log_R(R^3 b_R),
                   \qquad \lambda=3-x .
$$
本页给出
$$
              \boxed{\qquad p\le1.005\quad\Longrightarrow\quad
                           \lambda>1.755 .\qquad}                   \tag{1}
$$
这里无需 Wick。不单独认定 $\beta_*$ 是任一自发磁化阈值。先把[初始角图的算子下界](trace.md)中的真点换成一个小窗，再对末图的角响应平方作一次[两种角图比较](duhamel.md)。两次读取之间，仍保留第一条桥访问点上的二荷费用。

## 参数及磁尺度

反设 $p\le1.005,\ \lambda\le1.755$，固定
$$
    e=0.005,\quad \beta=2-e=1.995,\quad
    \eta=0.115,\quad \alpha=0.0085,\quad
              h=\lfloor R^\eta\rfloor,\quad S=\lceil R^{1+\alpha}\rceil .
$$
$\beta$ 是二荷衰减幂。由[慢二荷时间 (1)](../returnpath/slow.md)有 $\lambda\ge1.74$。在[磁历史纪录](axis.md#指数)上取二进 $R$，使 $X_R\asymp R^3g_R=R^{3-\lambda+o(1)}$。写
$$
       a_d=X_d/d^3,\qquad A_d=\sqrt{a_d},\qquad
             B_d=\max_{l\le d}(l/d)^3 b_l .
$$
下标 $d$ 用于尺度，与没有下标的初始平面表 $a$ 分开。$\lesssim_*$ 表可付任给正幂 $R^\epsilon$，各估计先固定 $R$ 取热力学上极限。使用
$$
      d^{-2}\lesssim_* a_d\lesssim_* d^{-\lambda},\qquad
      B_d\lesssim_* d^{-\beta},\qquad
      G(i,k)\gtrsim_* d^{-2e} a_d
              \quad(|i-k|_\infty\asymp d,\ d\le R^{100}).          \tag{2}
$$
前两项由[逐点二荷下界](../twoplane/current.md)、上指数及尺度比较。幂二的包络也有相同的 $d^{-\beta}$ 上界。

说明 (2) 末项。在[时间包络 (2)](../twoplane/budget.md#包络和磁化率)取任意小的 $0<\delta<5/6$，有
$$
                   (1-o(1))m\le Y_m\le(1+e+o(1))m .
$$
若从 $m$ 到下一枚 $\delta$ 纪录 $n$，则 $Y_{n-1}=Y_m+(n-1-m)\delta$，因此
$$
                        n\le (1+e/(1-\delta)+o(1))m.
$$
取 $m$ 使 $2^m\asymp d$ 且 $2^m$ 大于 $2|i-k|_\infty$，$H=2^n$。由[最大坐标反射](../onset/radial.md#最大坐标上的反射)、[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)及[宽纪录](../twoplane/regular.md#结论)，
$$
            G(i,k)\gtrsim (H/d)g_H
                 \gtrsim (H/d)a_H\gtrsim (d/H)^2 a_d .
$$
先取 $\delta$ 充分小即得 (2)，有界 $d$ 用正性。若 $1\le d\lesssim R$，按本列的磁历史纪录还可用 $G(i,k)\gtrsim (R/d)a_R$，见[同号点腿 (5)](forward.md#物理表上的几种同号腿)。

取 $Y$ 为 $Q_h$ 上的均匀概率，$F$ 为
$$
          F=\frac{\mathbf1_{Q_{\lfloor R/4\rfloor}
                       \setminus Q_{\lfloor R/8\rfloor}}}{R^3 A_R}.
$$
于是 $G(Y,F)\asymp A_R$，且
$$
                    \langle z_Y^2\bar z_F^2\rangle
                     \lesssim_* h^2 B_R=o(A_R^2).                  \tag{3}
$$
这是[同号近腿沿格路移动](../returnpath/triangle.md#一处允许近点错开)中 $H_V$ 的界，对 $Y$ 中两腿位置逐项使用，大窗可以用指数尾覆盖。末步用 $2\eta-\beta=-1.765$。

## 第一次比较

在充分大有限偶周期图按原边缘抽第一平面平方振幅 $a$，在角图读一条未归一的 $P:F\to F$。写 $\mathbb E_P$ 为联合积分，$V$ 为访问点集，$T$ 为实际占时，$b=a-T$，角图读数含实际长度。记
$$
          M_c(i,Y)=G_c(i,Y)/c_i,\qquad f_i=M_b(i,Y).
$$
包括 $i$ 属于小窗的情形，都有 $0\le f_i\le C$，用[异点删步](../continuation/shift/angle.md#一张角图上从首达到平方)并对同点保留 $G_b(i,i)=b_i$ 即可。有
$$
       A_R^2\lesssim_* \limsup_{\rm vol}\mathbb E_P
                       \sum_{i\in V\cap Q_{R^{10}}} f_i^2 .         \tag{4}
$$

如[真点方向的算子下界 (2)](trace.md#从当前角图向两侧比较)，先在初始图读一条 $F\to Y$ 的留盒角桥，盒为充分大固定倍数的 $Q_R$。由六面反射及 Jensen，对初始响应 $G_a(F,Y)$ 的积分至少为 $c A_R^2$，而末值贡献由 (3) 控制。活动点 $k$、当前表 $r$ 下响应下降率至多为 $\langle z_k^2\bar z_Y\bar z_F\rangle_r/r_k^2$，见[相对半径导数 (1)](volterra.md#相对半径的导数)。付续段的 $G_r(k,Y)$，把前一矩按[同一末图 (2)](volterra.md#一条路上的时间次序)换成接续 $k\to F$ 之后对 $2 G_b(k,Y)$ 的积分。故
$$
      A_R^2\lesssim \mathbb E_P
                  \int_{I_t\in Q_{C R}} f_{I_t}
                                   M_{r_t}(I_t,Y)\,dt
$$
按热力学下极限成立。$r_t=a-T_{[0,t)}$ 为 $P$ 的当前表，$I_t$ 为位置。可要求 $P$ 留在 $Q_{R^{10}}$，因原积分有 $O(R^3)$ 确定上界，出盒质量至多 $O(R^{-10}/A_R^2)$。

在 $k=I_t$ 用[二点差 (2)](duhamel.md#一张确定的平方半径表减去时间)直接比较 $r_t,b$，把 $k$ 处的对角项并给末值，其余用 $0\le r_{t,j}-b_j\le r_{t,j}$，有
$$
        M_{r_t}(k,Y)\lesssim f_k+
                     r_{t,k}^{-1}\sum_{j\in V}G_a(k,j) f_j .
$$
因此与[对数及算子 (4)](trace.md#从当前角图向两侧比较)一样用 $\max_k\log(a_k/b_k)$ 与 $G_a|_{V\times V}$ 的算子范数。前者可截至 $C_M\log R$，后者由[慢二荷时间 (3)](../returnpath/slow.md#逐处只用二荷的分离代价)至多付任意小幂，因为 $p<12/11$。例外质量可取任意负幂，例外上用原积分上界，即得 (4)。

### 首尾两档

左端为 $R^{-\lambda+o(1)}$。先在 (4) 右端按 $Y$ 用 Jensen 回到单点 $y\in Q_h$。$j\ne y$ 时将 $G_b(j,y)/b_j$ 放大到 $G_b(j,y)/(b_j b_y)$，按[去重访问 (6)](trace.md#去重访问点上的末图平方和)处理。$j=y$ 时直接用 $\mathbb E_P\mathbf1_{\{j\in V\}}\lesssim_* B_R$，即同一处的首次停留换元后用 $j$ 的一访。

对 $j\in Q_{4h}$、$j\ne y$，$d=|j-y|$，每点费用由[钉点的窗腿 (6)](forward.md#物理表上的几种同号腿)及 (2) 至多为
$$
        C_* R^{-\beta} d^{-5\beta/3+(2+2e)/3}.
$$
故内盒合计至多 $C_* R^{-\beta} h^{(11+2e-5\beta)/3}=o(A_R^2)$。

对 $S<|j|\le R^{10}$，用[到多项式大盒的外档](../returnpath/slow.md#窗外直到多项式大盒)，小窗到 $F$ 仍有固定正比例 $R$ 的距离。每个二进档 $|j|\asymp D$ 合计至多
$$
     C_* D^3 (R/D)D^{-7\beta/3}
                                     R^{-\beta/3} A_R^{-2/3}.
$$
这是因为两种物理表的 $j$ 均有 $n+2$ 根跨 $D$ 的边，$n=1,2$，而 $y$ 的最近其它标签距离可取 $cR$。外档合计除以 $A_R^2$ 后的幂为
$$
        3-8\beta/3+4\lambda/3+\alpha(2-7\beta/3)<-0.0025 .         \tag{5}
$$

## 第二次比较

余下 $4h<|j|\le S$。在这部分只用 (4) 的原积分上界，未留任何依赖于 $P$ 的筛选。对 $\ell\ne j$，记下面的**原物理表指定配对**，均先放两条 $j\to F$，再加所列各条。用同一记号表示其质量。
$$
\begin{array}{c|l}
     Z(j)    & j\to Y\ \text{两条}\\
     P_n(j,\ell) & j\to\ell\ n\ \text{条},\quad \ell\to Y\ 2n\ \text{条}\\
     K(j,\ell) & j\to\ell\ \text{两条}.
\end{array}
$$
则
$$
 \boxed{\quad
 \mathbb E_P\mathbf1_{\{j\in V\}} f_j^2
   \lesssim_* Z(j)+R^{-40}
        + a_h^{1/6}
           \sum_{\substack{\ell\in Q_{R^{100}}\\ \ell\ne j}}
             P_1(j,\ell)^{2/3}\, P_2(j,\ell)^{1/12}
                                       K(j,\ell)^{1/4} .
          \quad}                                                     \tag{6}
$$
固定有限图上的积分及物理表先作以下比较，在 (6) 对各项取热力学上极限。

### 再读一条桥

先在 $j$ 进行[访问指标换元 (6)](trace.md#去重访问点上的末图平方和)中的停留减半、首停留加 $1/4$、$b'_j=b_j/2+1/4$。得到
$$
       \mathbb E_P\mathbf1_{\{j\in V\}} f_j^2
              \lesssim_* \mathbb E_P T_j\, G_b(j,Y)^2+R^{-50}.
$$
这里及以下，固定处换元带来的访问重数 $2^{n_i}$ 可限到任意小幂以下，因为[局部重数 (2)](../reconnect/edgecount.md#结论)给出每个固定次数的矩界，剩余读数在换元后均有固定多项式上界。例外可先取任意负幂。

在 $b$ 上新读 $Q:j\to Y$，占时为 $U$，末表 $c=b-U$。在平方中保留的另一份二点，用[二点差 (2)](duhamel.md#一张确定的平方半径表减去时间)得
$$
       G_b(j,Y)
          \lesssim M_c(j,Y)+
               \sum_{\ell\ne j}G_b(j,\ell)
                              \frac{U_\ell}{b_\ell} M_c(\ell,Y).
$$
对角项用了 $U_j\le b_j$。只需对留于 $Q_{R^{100}}$ 的 $Q$ 用此式。其它路径上原来的 $G_b(j,Y)$ 至多一，忽略 $T_j$，在同一物理表上先读 $Q$ 再读 $P$，后者至多付总端权 $C/A_R^2$。前者的六面出盒质量为 $O(R^{-100})$，可吸收进误差。

固定 $b$，记帽号为条件角平均，令
$$
           H=\widehat{z_\ell^3\bar z_j\bar z_Y^2},\qquad
                                     g=G_b(j,\ell).
$$
对 $Q$ 积分并放开留盒条件后，首项至多 $C b_j^{-1}\widehat{z_j^2\bar z_Y^2}$，每个 $\ell$ 至多付 $C b_\ell^{-2} gH$。具体地，在第一项接一条 $j\to Y$，第二项在 $U_\ell$ 处切开后接一条 $\ell\to Y$，均是固定平方半径 $b$ 角图的[同表切口](../traceaxis/active.md#普通链的绝对时间)。在新接的起点 $i$，$c_i$ 的分母只须恢复成 $b_i$。给定总边数和配对时，余表份额 $c_i/b_i$ 在 $Q$ 已用 $l$ 个接合、余下 $m$ 个接合时服从 $\operatorname{Beta}(1+m,l)$，$l=0$ 时取一。新接的桥保留至少一个接合，故 $m\ge1$，逆一次矩为 $1+l/m$。局部重数在这张角图的指定配对中直接吸收，见[同点份额](void.md#核乘积的上界)。这些接法全都允许把 $j$ 或 $\ell$ 的同处腿取同号，余腿取反号，故放开配法得上述角矩。

回到 $P,b$ 的联合积分，尚有 $T_j$。用[径向换元 (4)–(5)](../continuation/budget/response.md#消去任意固定次数的逆端点因子)在带分母的 $i$ 将全部已读停留减半，改 $b_i$ 为 $(1+b_i)/2$。首项角矩在 $j$、次项 $H$ 在 $\ell$ 各有足够的同号腿数提出相应幂，若 $Y$ 的腿落在 $\ell$ 亦提供配平。$T_j$ 至多补一个因子二。故首项可按 $T_j$ 的切口直接拼回为 $O_*(Z(j))$，次项只需上控 $\mathbb E_P T_j g H$。

### 小窗方差也保留

在 $b$ 上用[双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)，得
$$
      g^4\le \widehat{z_j^2\bar z_\ell^2},\qquad
      H^4\lesssim \widehat{z_\ell^6\bar z_j^2\bar z_Y^4}\,
                                             G_b(Y,Y)^2 .
$$
后式按每枚窗标签展开，和、差荷式逐项开根再用 Cauchy。差荷的读数至多为 $\widehat{|z_Y|^4}\lesssim G_b(Y,Y)^2$，来自 $j,\ell$ 的实际半径均不超过一。在联合表上，$G_b(Y,Y)/a_h$ 的每个固定阶矩有界。事实上先由角图 Jensen 换成 $\widehat{|z_Y|^{2m}}$，与 $P$ 同表拼回并放开配法，至多付 $C_m\langle |z_F|^2 |z_Y|^{2m}\rangle$，再由 Cauchy 和[同号磁矩上界](../../phase-diagram/charge.md)付 $C'_m a_h^m$。故可在 $G_b(Y,Y)\lesssim_* a_h$ 时使用，例外按原读数的固定多项式界处理。

现在写
$$
                    gH=H^{2/3}(H^4)^{1/12}(g^4)^{1/4}
$$
并对 $T_j$ 所在的积分作 Hölder。$H$ 和六荷矩分别强制 $\ell$ 向 $j$ 接一或两条、向 $Y$ 接两或四条。最后的二荷矩只接 $j,\ell$。在原来的 $P$ 上按 $T_j$ 切开，另添两条 $j\to F$。各张表要在保留这些指定配对后才取物理图的上界。第一窗方差因子给 $a_h^{1/6}$，即得 (6)。

## 先估计第二张桥后没有内边的项

令 $D=|j|$。在 $D\le4R$ 时取 $U=R$，在 $4R<D\le S$ 时取 $U=S$。分别用[两窗估计的大窗](mixed.md#随距离改变小窗系数) $W_0$，尺度为 $U$，覆盖 $F$。两根 $F$ 腿的总放大费用为
$$
            C J_U,\qquad
       J_U=(U/R)^6 a_U/a_R\lesssim (U/R)^5 .                        \tag{7}
$$
这里用 $a_U\lesssim(R/U)a_R$。有
$$
        Z(j)\lesssim_* J_U h^2 D^{6e} B_U B_D^3/a_D .
$$
确实大窗满足 $G(j,W_0)\gtrsim A_U$、$\langle z_j^2\bar z_{W_0}^2\rangle\lesssim_* B_U$ 及 $\langle z_j^2\bar z_Y\bar z_{W_0}\rangle\lesssim_* A_U B_D$，如[混合窗 (2)](mixed.md#随距离改变小窗系数)的证明。在 $Y$ 上的任意两点间走格路，把[同号两腿的三角](fusion.md#同号二腿的换点)用于固定反源 $j,j$。每对近邻腿移到同点后读数至多 $C B_D^2$；桥的移动只损常倍，见[指定配对移步](../returnpath/offset.md#按指定配对移动一步)。格路上 $G(j,\cdot)$ 介于 $c_* D^{-2e}a_D$ 和 $C a_D$ 之间，因为 $D>4h$。故
$$
                     \langle z_j^2\bar z_Y^2\rangle
                              \lesssim_* h^2 D^{4e} B_D^2.
$$
在 $j$ 钉点，依次加两根 $W_0$，按[同号源比较 (2)](../reconnect/pin.md#钉点后的同号源)分别付 $C_* A_U B_D/G(j,Y)$ 和 $C_* B_U/A_U$，得所述上界。

在 $D\le4R$ 求和，每个二进档至多为 $C_* h^2 B_R D^{5+6e-3\beta}$。$D$ 的幂小于 $-0.95$，故总和至多 $C_* h^2 B_R=o(A_R^2)$。在 $4R<D\le S$ 多出的 $J_S\lesssim R^{5\alpha}$ 被 $D$ 的负幂吸收。

## 第二次标记仍在大盒内

设 $|\ell|\le 4S$，$L=|j-\ell|>0$，$r=h\vee|\ell|$，$T=D\wedge r$。用 (7) 的 $U=S$。由[两窗与指定内边 (1)](mixed.md#一大一小两个窗与两处之间的指定内边)，以及[钉点的窗腿 (6)](forward.md#物理表上的几种同号腿)，
$$
   P_n(j,\ell)\lesssim_* J_S B_S B_L^n B_T^{2n},\qquad
   K(j,\ell)\lesssim_* J_S B_S B_L^3/G(j,\ell).
$$
后式不须 $S$ 为磁纪录。以覆盖 $j,\ell$ 的指数尾大窗取代两根 $F$，保留一根 $\ell$ 后添首根大窗付 $C_* A_S B_L/G(j,\ell)$，再添一根付 $C_* B_S/A_S$，即可在 $j,\ell$ 间的二荷上得到此式。用 (2) 及 $a_L\gtrsim(S/L)a_S$，代入 (6)，每个 $j,\ell$ 合计至多
$$
    C_* J_S h^{-\lambda/6} S^{-\beta+e/2} A_S^{-1/2}
                        (L/S)^{1/4} L^{-19\beta/12} T^{-5\beta/3}.
$$
这里 $19/12=2/3+2/12+3/4$，$5/3=4/3+4/12$。按 $T,L$ 的二进档至多有 $C T^3 L^3$ 对位置，先定靠近原点的一处即可。因 $13/4-19\beta/12>0$，$3-5\beta/3<0$，求和后为
$$
        C_* J_S h^{3-5\beta/3-\lambda/6}
                           S^{3-31\beta/12+e/2} A_S^{-1/2}.
$$
由 $J_S A_S^{-1/2}\lesssim (S/R)^{21/4} A_R^{-1/2}$，除以 $A_R^2$ 后的总幂至多
$$
     3-31\beta/12+5\lambda/4+\eta(3-5\beta/3-\lambda/6)
       +\alpha(33/4-31\beta/12)+(1+\alpha)e/2<-0.0021.            \tag{8}
$$

## 第二次标记在更远处

取 $4S<|\ell|\le R^{100}$，$L=|j-\ell|\asymp|\ell|$。用 (7) 将 $F$ 覆盖到 $Q_S$ 上的均匀大窗，置 $\Theta_D=D^{-\beta}/a_D$。直接用[逐边逐处指定配对 (1)](../returnpath/pair.md#结论)，得
$$
 \begin{aligned}
    P_1(j,\ell)&\lesssim_* J_S a_S\,a_L B_L^2\Theta_D^2,\\
    P_2(j,\ell)&\lesssim_* J_S a_S\,a_L B_L^5,\\
    K(j,\ell)&\lesssim_* J_S a_S\,a_L B_L .
 \end{aligned}                                                       \tag{9}
$$
三表的 $\ell$ 处分别有 $3,6,2$ 根腿，所有跨距可比 $L$，每根边付 $a_L$，在 $\ell$ 再付相应次数减一的 $B_L/a_L$。两根大窗边单独各付 $C_* A_S$，可由二进档及盒和定义得到。后两行其它处的多荷费放大到常数。

首行还要在 $j$ 保留两份多荷费。小窗离 $j$ 至少 $3D/4$，故若两根大窗腿也不靠近 $j$，已有 $C_*\Theta_D^2$。若最近大窗腿距 $j$ 为 $s<D/2$，重合时取一，在该档有
$$
        a_s (B_s/a_s)^2\lesssim_*
                       a_D\Theta_D^2 (D/s)^{2\beta-1}.
$$
这是 $a_s\gtrsim(D/s)a_D$。乘大窗的 $C s^3/(S^3 A_S)$，因 $2\beta-1<3$ 及 $D^3 a_D\le S^3 a_S$，求和仍至多付 $C_* A_S\Theta_D^2$。另一根窗腿照常计，证明 (9)。

由 $\Theta_D\lesssim (S^{-\beta}/a_S)(S/D)^{\beta-1}$ 及 $a_L\lesssim(S/L)a_S$，(9) 放入 (6) 后用
$$
              \sum_{j\in Q_S\setminus\{0\}}\Theta_D^{4/3}
                           \lesssim S^3 (S^{-\beta}/a_S)^{4/3}
$$
以及 $2-2\beta<0$ 的外档求和，合计至多
$$
            C_* J_S h^{-\lambda/6} S^{6-10\beta/3} a_S^{2/3}.
$$
此处 $B_L$ 的幂为 $4/3+5/12+1/4=2$。用 $J_S a_S^{2/3}\lesssim (S/R)^{13/3} a_R^{2/3}$，除以 $A_R^2$ 的总幂至多
$$
       6-10\beta/3+\lambda/3-\eta\lambda/6
                       +\alpha(31/3-10\beta/3)<-0.06 .
$$
以上各幂均在 $\lambda=1.755$ 最大。故 (6) 的和为 $o(A_R^2)$，且有固定正幂余量。结合 (5) 及最内层上界，与 (4) 矛盾，得到 (1)。

## 与首达下界合并

于是有无条件的二荷时间上指数下界
$$
                          \boxed{\qquad p\ge 1.005 .\qquad}         \tag{10}
$$
事实上若 $p<1.005$，由 (1) 有 $x<1.245$。在[逐档生成树 (1)](../returnpath/balance.md#结论)取 $e=0.005$、该处的磁衰减指数 $1.7545$，即得矛盾。
