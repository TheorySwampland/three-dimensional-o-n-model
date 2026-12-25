# 混合角二点的四次矩与逐层首达

**研究推导，待复核。** 在[磁化率阈值和偶周期态](../shift/README.md#临界设定)下固定有限 $N\ge3$，用[逐层首达](../predict/growth.md#结论)中的两窗和符号。这里不用 W。下文把[沿一条角桥扣去振幅](../budget/slow.md#在高概率振幅集上消去单点峰值)中两种配对全部留到求矩，再把带相反符号的荷分别接回前臂。这样可以删掉终点截断。

## 结论

设 $x=\limsup\log_R X_R$，$X_R=\sum_{j\in Q_R}G(0,j)$。对
$$
     \max(1,x)<u<6/5,\qquad \lambda=3-u,\qquad
     s_0=5-\frac{34\lambda}{15}=\frac{34u-27}{15}
$$
有全期望界
$$
 \boxed{\quad
     \limsup_{\rm vol}\mathbb E_a\sum_{|h|\le R/4}
             \sum_{y\in\mathcal D_h}
                  \left(\frac{g_a(y,f)}{a_y}\right)^2
                 \lesssim R^{1+s_0}.
 \quad}                                                               \tag{1}
$$
其中 $a_i=|z_i|^2$，$z_i=s_i^1+\mathrm i s_i^2$，$g_a$ 为带实际半径的条件 XY 二点。每个 $R$ 先送偶周期体积。若 $x=1$，式 (1) 右侧可以取任意略大于 $22/15$ 的幂。这里未另加二荷指数条件。

## 保留两种配对

目标带加厚一层，固定其中一点 $y$。用[活动腿切开](../budget/slow.md#固定终点和一根活动腿)，将 $f\to y$ 的一条桥在 $i$ 切开，当前振幅表为 $r$，$t=r_i$。记
$$
 \begin{gathered}
  d\Lambda_i=d\mu_{fi}(\omega')\,d\rho_q(r),\quad
  g=g_r(i,y),\quad h=g_r(i,f),\quad d=g_r(y,f),\quad V_r=g_r(f,f),\\
  J=\langle z_i^2\bar z_y\bar z_f\rangle_{2,r},\qquad
  K_{ab}=\langle z_i^3\bar z_y^a\bar z_f^b\rangle_{2,r}\quad(a+b=3),\qquad
  D=g V_r+h d .
 \end{gathered}
$$
$\mu_{fi}$ 是未归一的物理桥测度，$\rho_q$ 是其扣量后表 $q$ 的平面振幅律。此处 $h$ 只在局部计算中用作二点。按[同一角图的双角比较](../budget/slow.md#在高概率振幅集上消去单点峰值)有
$$
       J^2g^2\le tK_{21}h,\qquad
       J^2h^2\lesssim tK_{12}D .
$$
平方第一式再乘第二式，约去 $h^2$ 后得
$J^6g^4\lesssim t^3 K_{21}^2 K_{12}D$。$h=0$ 时由 $J\lesssim gh$ 直接成立。于是
$$
 \frac{gJ}{t^2}\lesssim
  \left(\frac{J}{t^2}\right)^{3/5}
  \left(\frac{K_{21}}{t^3}\right)^{2/15}
  \left(\frac{K_{12}}{t^3}\right)^{1/15}
  \left(\frac{g^4}{t}\right)^{11/60}
  \left(\frac{D^4}{t}\right)^{1/60}.                                \tag{2}
$$
事实上先单独留出 $J^{3/5}g^{11/15}$，对其余幂取刚才不等式的 $1/15$ 次方，舍去 $t^{1/5}\le1$。右侧五个权重之和为一。

## 把两个终窗响应放入同一张表

设 $A_i=G(i,f)$，$B_i=(1+|i-y|_\infty)^{-\lambda}$，$V=G(f,f)$。以下对 $\Lambda_i$ 的积分上界取热力学上极限，右侧用无限态。按[终窗求和](../budget/slow.md#终窗求和)，记 $L=1+|i-y|_\infty$，
$$
  V\lesssim 1,\qquad G(i,y)\lesssim B_i,\qquad
  A_i\lesssim R^{-\lambda/2}\min(1,R/L),\qquad A_i A_y\lesssim B_i.
$$
最后一式在远区用 $A_i\lesssim (X_R/R^3)^{-1/2}B_i$ 及 $A_y\lesssim (X_R/R^3)^{1/2}$。我们证明
$$
                  \int \frac{D^4}{t}\,d\Lambda_i
                            \lesssim A_i B_i^2 .                    \tag{3}
$$

简记 $[P]=\langle P\rangle_{2,r}$，多项式均含实际半径。置
$$
     P_-=z_i^2\bar z_y^2 |z_f|^8,\qquad
     P_+=z_i^2 z_y^2\bar z_f^4 |z_f|^4 .
$$
由[双角比较及余弦 Ginibre](../response/all.md#一条桥以后的一根探针)，
$$
 \begin{aligned}
    (g V_r)^4/t &\le [z_i^2\bar z_y^2] V_r^4\le [P_-],\\
    (h d)^4/t
         &\le [z_i^2\bar z_f^2]\,[z_y^2\bar z_f^2] V_r^2
          \le \tfrac12([P_+]+[P_-]).
 \end{aligned}
$$
两式都舍去了 $r_y\le1$。第二行用 $h^4\le t[z_i^2\bar z_f^2]V_r$ 和 $d^4\le r_y[z_y^2\bar z_f^2]V_r$。固定各窗腿后，两余弦相乘给和荷及差荷各半，差荷中的窗腿合计为 $|z_f|^4$。再乘每个 $V_r$ 时，窗的两端可互换，和荷与差荷求和后相同。因此两个符号都能在各自的单表中积分。

将前臂在 $i$ 染正、在 $f$ 染负，[拼回前臂](../decay/color.md#在重新平均之前保留逆幂)并放开指定配法。此步没有剩余逆幂。按[多标签抽对](../../../large-charge/labelexchange.md#多标签交换)，
$$
 \begin{aligned}
    \int [P_-]\,d\Lambda_i
       &\lesssim\langle z_i^3\bar z_y^2 z_f^4\bar z_f^5\rangle
        \lesssim\sum_{j=0}^{2}
           G(i,y)^{2-j}A_y^j A_i^{1+j} V^{4-j}
        \lesssim A_i B_i^2,\\
    \int [P_+]\,d\Lambda_i
       &\lesssim\langle z_i^3 z_y^2 z_f^2\bar z_f^7\rangle
        \lesssim A_i^3 A_y^2 V^2
        \lesssim A_i B_i^2 .
 \end{aligned}
$$
第一行 $j$ 记录由正窗腿配到 $\bar z_y$ 的次数。第二行负腿全在窗上。用 $(u_1+u_2)^4\le8(u_1^4+u_2^4)$ 得 (3)。

## 求和及剩余问题

其余四个积分在[上一批的式 (6) 后](../budget/slow.md#在高概率振幅集上消去单点峰值)已给出，均为无事件限制的上界，
$$
 \begin{aligned}
    \int J/t^2\,d\Lambda_i &\lesssim A_i^2 B_i,&
    \int K_{21}/t^3\,d\Lambda_i &\lesssim A_i^2 B_i^2,\\
    \int K_{12}/t^3\,d\Lambda_i &\lesssim A_i^3 B_i,&
    \int g^4/t\,d\Lambda_i &\lesssim A_i B_i^2 .
 \end{aligned}
$$
因此在 (2) 用 Hölder 得
$$
      \int gJ/t^2\,d\Lambda_i
          \lesssim A_i^{28/15} B_i^{4/3}.
$$
在 $i$ 求和得 $O(R^{3-34\lambda/15})$，因 $4\lambda/3<3$ 而 $4\lambda/3+28/15>3$。严格地说，先固定切开用的大盒，送体积后再让盒增长。按[原来的出盒及显式端腿估计](../budget/slow.md#终窗求和)，出盒项消失，终值及显式端腿为 $O(R^{-\lambda})$，可吸收。得到 $\limsup_{\rm vol}\mathbb E_a g_a(y,f)^2\lesssim R^{3-34\lambda/15}$。最后对目标带用[删有向边](../shift/angle.md#一张角图上从首达到平方)将 $g_a(y,f)/a_y$ 控制于邻点二点之和，数 $O(R^3)$ 个目标点即得 (1)。

由[同一终点上的检验](../predict/growth.md#同一终点上的检验)，当 $2-u-s_0>0$ 时可取 $s=s_0$ 及任意 $0<\tau<(2-u-s_0)/2$。例如 $x=1$ 时可达任意固定 $\tau<4/15$ 且 $\tau>0$。更一般地，若 $x<87/79$，可取 $\max(1,x)<u<87/79$，从而有
$$
               u-1<\tau<(2-u-s_0)/2 .
$$
这时事先固定点对的异常概率趋零，同终点两路首个公共点却必须在承载首达质量的许多终点上以趋一的条件概率异常。式 (3) 保留了一份前臂扣量，尚未给出由两条路共同选点后的异常概率上界，未排除慢增长，也未证明截断四点非零。

## 首个公共点处同时保留两张余表

下面给出另一个结论。在[两条独立角桥的拼合](../shift/angle.md#两条独立角桥在首次公共点以前)中，仍令 $k$ 是下标和最小的公共点。到达 $k$ 后尚未付停留，两前缀已读占时分别为 $T,U$。现在观察
$$
   c_T=\frac{g_{a-T}(k,y)}{a_k},\qquad
   c_U=\frac{g_{a-U}(k,y)}{a_k},\qquad L=1+|k-y|_\infty .
$$
两前缀都未在 $k$ 用时，分母相同。令 $s=s_0$，取
$$
       0<2\tau<2-u-s,\qquad \eta>0.
$$
则在[原逐层结论 (7)](../predict/growth.md#同一终点上的检验)中可以把事件 $E_a(k,y)$ 加强为
$$
 \boxed{\quad
     \max(c_T,c_U)>R^\tau L^{-2},\qquad
     \min(c_T,c_U)> R^{1-s-u-\eta} L^{-6+11\lambda/5} .
 \quad}                                                              \tag{4}
$$
即在同一批有固定正概率的初始振幅上，除 $O(R^{1-\delta})$ 个高度外，每层都有一个终点集，承载首达质量的正下界，且在其中每个终点独立抽两条归一首达路，(4) 的条件概率至少 $1-R^{-\delta}$。这里 $\delta>0$ 取得充分小。特别在 $x=1$ 的反设下，对任意 $\epsilon>0$，可让 (4) 第二式在 $L\asymp R$ 时给出两份余表响应都超过 $R^{-2-1/15-\epsilon}$ 的要求。该例只说明在这一距离档上检验的大小，不断言这个档承载固定份额。

### 同表前缀的一次矩

固定 $k$，取所有在 $\mathcal C$ 内的 $w\to k$ 前缀对，读到首次进入 $k$，此前顶点集不交。允许一份或两份从 $k$ 出发。记
$$
 d\Xi_k^a=a_k^2\,
   \frac{Z_2(a-T-U)}{Z_2(a)}\,
        d\alpha\,d\beta ,
$$
$d\alpha,d\beta$ 只含各自的起点窗权、步权和实际停留的 Lebesgue 测度，$Z_2$ 为 XY 方向配分。时间取值各自可用。由于两前缀先前顶点集不交，按[角图配分比](../shift/angle.md#两条独立角桥在首次公共点以前)，给定 $k,y$，原来的两条路在任意这类前缀事件上的质量上界是同一事件上的 $\int c_T c_U\,d\Xi_k^a$。若要保留最高层限制，仍可要求两前缀的最高层不超过 $y_1$。

写 $A'_j=G(j,w)$。核心界为
$$
     \limsup_{\rm vol}\mathbb E_a\int c_T\,d\Xi_k^a
             \lesssim A'_k R^{-\lambda/2} L^{3-11\lambda/5}.
                                                                         \tag{5}
$$
交换 $T,U$ 也成立。先给定第一前缀，令 $r=a-T$。在第二前缀的末端 $k$ 补一段长度在 $[a_k/4,a_k/2]$ 的停留，改变一颗星的有界作用。记 $\mathcal E(\alpha)$ 为由所有与第一前缀相容的第二前缀这样补成的留盒路。这样 $a_k$ 乘第二前缀质量可由该事件上的 $w\to k$ 角桥质量上控。因此 (5) 左侧在送体积以前至多是常数乘
$$
  \mathbb E_a\int d\alpha\,
       \frac{Z_2(a-T)}{Z_2(a)}
          \int d\mu^r_{wk}(\beta';\mathcal E(\alpha))\,g_r(k,y).              \tag{6}
$$
还可给第一前缀在 $k$ 补同样范围的停留。在 (6) 中 $\beta'$ 仅在末端访问 $k$，两段停留之和不超过 $a_k$，作用之比有固定正底。对 $g_r(k,y)$，在 $i=k$ 用[导数界 (3)](../budget/slow.md#固定终点和一根活动腿)，混合二荷等于 $r_k g_r(k,y)$，故
$$
            0\le\partial_{r_k} g_r(k,y)\lesssim g_r(k,y)/r_k .
$$
当 $k=y$ 时直接成立。沿 $r_k$ 减至原值一半也只损失固定倍数。于是从原先两裸前缀直接同时补停留，再放开限制，得到 (5) 左侧在送体积以前的上界
$$
   C\,\mathbb E_a
      \int d\mu^a_{wk}(\alpha';\mathcal C)
      \int d\mu^{r}_{wk}(\beta';\mathcal C)
                        \frac{g_r(k,y)}{r_k},\qquad
               r=a-\text{第一条完整路的占时}.                        \tag{7}
$$
两段停留的长度积分给 $a_k^2$，$r_k\asymp a_k$ 用在放开限制以前。这里没有对一般 $\beta'$ 使用留盒质量随半径递增的断言。

### 沿第二条前缀积分第一份响应的变化

若 $k=y$，式 (7) 中最后的比为一，两条路接回物理图，用一实色和一平面分开后至多 $C(A'_k)^2$，即得 (5)。以下取 $k\ne y$。沿 $\beta'$ 扣量，把 $g_r(k,y)$ 写成终值加沿程下降，除数仍是第一条路走完时的 $r_k$。在各项中可将它换成相应当前表在 $k$ 的值作上界。

终值项用[两块卷积](../decay/color.md#在同一张角图读整条路)把两完整臂接回物理图。给第一臂配 $X_wX_k$，$X=\sqrt2s^3$，给第二臂配 $\bar z_w z_k$。余表有 $z_k\bar z_y$，可支付 $k$ 处的一次逆幂，详见下段。放开指定配对，[分出实色并抽对](../excursion.md#在保留下来的中段删掉一步)，得上界
$C(A'_k)^2 G(k,y)$。

对下降项，在 $\beta'$ 内标记当前位置 $i$，切开得两条已读臂 $w\to k,w\to i$，后段质量上界是当前角图上的 $g=g_{\tilde r}(i,k)$。记 $\tilde r$ 为当前表，$t=\tilde r_i$，$b=\tilde r_k$，记两臂合用实际时间密度并带当前表的未归一测度为 $\Lambda_{ki}$。由同一两块卷积，它可先读物理图的两臂，再按物理余表 $q$ 抽 $\rho_q$。给第一臂配实色，第二臂配 $\bar z_w z_i$。若 $i\ne k$，对当前角荷表在 $i,k$ 所需的逆幂，先逐点用[角表逆幂平均](../decay/color.md#在重新平均之前保留逆幂)转成物理表 $q$ 的相同逆幂。每处所用次数不超过剩余表在该处的同号腿数。再用[两处同时保留剩余接合](../excursion.md#在保留下来的中段删掉一步)的 Dirichlet 矩和局部重数估计支付。只有一处时同理。这一步在放开指定配对前完成。

先取 $i\ne k,y$。用 $k,y$ 替代 (2) 中的 $y,f$，定义
$$
      h=g_{\tilde r}(i,y),\qquad
      J=[z_i^2\bar z_k\bar z_y],\qquad
      K_{ab}=[z_i^3\bar z_k^a\bar z_y^b]\quad(a+b=3).
$$
方括号指当前角期望。现在负腿都是单点，双角比较直接给
$$
           J^2 g^2\le t K_{21} h,\qquad
           J^2 h^2\le t K_{12} g .
$$
故 (2) 中的 $D$ 可以用 $g$ 代替，两项 $g^4/t$ 的权重相加为 $1/5$。另外将左侧及右侧每个括号都除以 $b$。写 $B=G(i,k),\ C'=G(i,y)$，有
$$
 \begin{aligned}
   \int \frac{J}{bt^2}\,d\Lambda_{ki}&\lesssim A'_k A'_i B C',&
   \int \frac{g^4}{bt}\,d\Lambda_{ki}&\lesssim A'_k A'_i B^2,\\
   \int \frac{K_{21}}{bt^3}\,d\Lambda_{ki}&\lesssim A'_k A'_i B^2 C',&
   \int \frac{K_{12}}{bt^3}\,d\Lambda_{ki}&\lesssim A'_k A'_i B (C')^2.
 \end{aligned}
$$
例如第一式放开配对后是 $\langle X_w X_k z_i^3\bar z_w\bar z_k\bar z_y\rangle$，先分出实色再逐枚抽负腿。第二式先用 $g^4\le tb[z_i^2\bar z_k^2]$。其余两式中 $i$ 有三根正腿，$k$ 至少一根负腿，足以支付全部逆幂。故 Hölder 给
$$
       \int\frac{gJ}{bt^2}\,d\Lambda_{ki}
                \lesssim A'_k A'_i B^{4/3}(C')^{13/15}.             \tag{8}
$$
此式控制[活动腿导数 (3)](../budget/slow.md#固定终点和一根活动腿)乘后段质量再除 $b$ 所得的项。

若 $i=k$，后段质量为 $t$，导数至多 $C h/t$，连同 $b^{-1}$ 只需积分 $h/t$，上界是 $C(A'_k)^2G(k,y)$。若 $i=y$，导数至多 $C g/t$，后段再乘 $g$，由 $g/t\lesssim1$ 只需积分 $g/b$，上界是 $C A'_k A'_y G(k,y)$。两处仍用相同实色及平面外腿。

标记 $i$ 限于固定倍数盒内，故 $A'_i\lesssim R^{-\lambda/2}$。将 (8) 按 $i$ 求和，所用卷积的两幂 $4\lambda/3,13\lambda/15$ 都小于三，和 $11\lambda/5$ 大于三。以 $k,y$ 为中心各取半径 $|k-y|_\infty/2$ 的近区，余下远区按距两点较小的距离二进求和，得 $O(L^{3-11\lambda/5})$。因 $-\lambda\le3-11\lambda/5$，显式端点和终值也被吸收，证完 (5)。

### 同时删去两类小响应

第一类是 (4) 第一式失败。按[原来的最高层求和 (6)](../predict/growth.md#删掉小响应的一切点对)，此时直接用 $c_T c_U\le R^{2\tau}L^{-4}$，把两前缀拼成留盒回桥，总质量逐张表至多 $C R^{2\tau}\log(2R) U_a$。

第二类是 (4) 第二式失败，写其右侧为 $q(L)$。此时用 $c_T c_U\le q(L)(c_T+c_U)$。在每个二进档 $L\asymp l$，按 (5) 考虑全部 $k,y$，总质量的振幅期望至多
$$
 C R^3 l^3 R^{-\lambda} l^{3-11\lambda/5} q(l)
                     = C R^{1-s-\eta}.
$$
这里 (5) 的上界先取热力学上极限，再对每个 $R$ 回到充分大偶周期体积。二进求和后用 Markov，第二类总质量以趋一的概率至多 $R^{1-s-\eta/2}$。

取 $6\delta<\min\{2-u-s-2\tau,\eta\}$。按[同一终点检验](../predict/growth.md#同一终点上的检验)在固定正概率的振幅上同时有 $Z_a\gtrsim1$、$\sum_h T_h\lesssim R^{1+s}$、$U_a\lesssim R^{u-1+\delta}$ 和刚得的第二类上界。每个 $b_y(a)>0$ 处记两条独立归一首达路上 (4) 失败的概率为 $r_y$。于是
$$
        \sum_y b_y(a)^2 r_y
          \lesssim R^{2\tau+u-1+\delta}\log(2R)+R^{1-s-\eta/2}.
$$
对 $r_y>R^{-\delta}$ 的点，首达分解中的 $b_y(a)t_y$ 之和至多
$$
    \left(R^\delta\sum_h T_h\sum_y b_y(a)^2 r_y\right)^{1/2}
                      = O(R^{1-\delta}).
$$
再按原证明删去 $O(R^{1-\delta})$ 个高度并逐层用 Cauchy，得到 (4) 所说的终点集。

(4) 的第一式迫使至少一侧的**实际余表**相对预先指定点对的尺度异常，第二式限制另一侧可损失的幅度。在 $x=1$、$L\asymp R$ 时，(5) 所给的最小响应门槛与 $R^{-2}$ 的幂次仍相差至少 $1/15$。即使补上这段差距，仍需要处理由两条路共同选择的点对与表的相关，本文尚未排除慢增长。
