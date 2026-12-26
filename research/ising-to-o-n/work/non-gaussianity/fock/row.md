# 把三腿的一行作为普通桥占时

**研究推导，待复核。** 沿用[两次磁窗](scale.md)的三维零场最近邻铁磁单位球面，先在偶周期磁化率端点取周期热力学极限，$N=3,4$。设
$$
           p=\limsup_R\log_R\!\left(
                     R^3\sqrt{\langle z_0^2\bar z_{Re_1}^2\rangle}
                              \right)=\frac98,
           \qquad \lambda=\frac{15}8,\quad p_0=\frac98 .
$$
不用 W，也不另设四点亏损。则在全部充分大的尺度上
$$
    \boxed{\quad
       \langle z_0^k\bar z_{Re_1}^k\rangle=R^{-k\lambda+o(1)}
                       \quad (k=1,2,3),\qquad
        X_R=\sum_{i\in Q_R}\langle z_0\bar z_i\rangle=R^{9/8+o(1)}.
          \quad}                                                   \tag{1}
$$
在任意 $g_R\asymp a_R$ 的列，取[旋转流的远磁窗](current.md#远磁窗给一份正底) $w$，初始振幅必有[高响应点的构形](level.md#饱和条件)。特别地，在初始振幅 $q$ 的零场角图上独立读两条 $w\to w$ 未归一普通角桥 $P,Q$，则在一列边长 $R^{1+o(1)}$ 的盒内有
$$
           \boxed{\quad
           \mathbb E_q\iint\sum_{i\text{ 在盒内}}T_i(P)T_i(Q)\,
                     d\mu^q_{ww}(P)d\mu^q_{ww}(Q)
                          \ \ge R^{3/8-o(1)} .
                  \quad}                                           \tag{2}
$$
这里及下文含条件角图的下界可在每个 $R$ 所需的充分大偶周期体积上取样。若排除这样的饱和，即由[二荷上指数下界](../returnpath/midpoint.md#二荷时间)得严格 $p>9/8$。

## 一条带窗腿的角表

记 $a_r=X_r/r^3,\ g_r=G(0,re_1),\ \theta_r=B_r/a_r$，$B_r$ 取[逐处费用](../returnpath/pair.md#两个尺度的比较)的包络。在重复取样的记号中 $D$ 是一列趋于无穷的参考尺度，$R$ 和距离档 $r$ 至多为 $D$ 的固定幂。写
$$
    R=D^{t+o(1)},\quad r=D^{s+o(1)},\quad
    a_R=D^{-\lambda v+o(1)},\quad a_r=D^{-\lambda m+o(1)},
                  \quad\theta_r=D^{-\lambda h+o(1)}.
$$
此处 $m,h$ 是衰减指数。星号允许任给小幂 $D^\epsilon$。给出第一平面平方振幅 $q$ 后以帽表示含实际半径的圆周图平均。记
$$
 \begin{aligned}
    L_i&=\widehat{z_i\bar z_w},\qquad
    H_i=\widehat{z_i^2\bar z_w^2},\qquad
    K=\widehat{z_i^2\bar z_j^2},\qquad
    K^X_{ij}=\mathbb E[s_i^3s_j^3\mid q],\\
    Y_{ji}&=\widehat{z_j^2\bar z_i\bar z_w},\qquad
    B_{ij}=\widehat{z_i^3\bar z_j^2\bar z_w}.
 \end{aligned}
$$
$w$ 是支在 $Re_1$ 周围小盒内、用 $\sqrt{a_R}$ 归一的正体窗。对 $i\in Q_{R/4}$，$r\le |i-j|_\infty<2r$，写 $\mathcal I$ 表对点对以 $(R^3r^3)^{-1}$ 作计数，对振幅按原律乘 $K^X_{ij}$ 作积分。

设 $0\le s\le t$。有
$$
             \boxed{\qquad
       \mathcal I(Y_{ji} L_i^3),\ \mathcal I(Y_{ij} L_j^3)
                       \ \lesssim_* D^{-\lambda(m+s+t)} .
                   \qquad}                                         \tag{3}
$$
确实两个角乘积都随振幅递增，$K^X_{ij}$ 递减，用[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)把后者以 $C a_r$ 代替。此处使用 $N=3,4$。按[一访公式 (5)](../traceaxis/active.md#普通链的绝对时间)，
$$
             Y_{ji}=2\int T_j\,d\mu^q_{iw}.
$$
由[真实盒占时 (3)](../returnpath/pair.md#一条实桥在任意小盒的时间)，在初始振幅律下除任给负幂例外，任意 $i$ 和边长 $O(r)$ 的盒 $U$ 都有
$$
               \sum_{j\in U}Y_{ji}
                       \lesssim_* r^{p_0}L_i+D^{-A}.
$$
$A$ 可预取任意大。对给定 $q$ 后的例外桥积分，先在物理桥上用任给负幂，再按振幅 Markov 即可，全部窗端、盒及 $i$ 只用多项式求和。与[高响应点的盒占时](level.md#从两点到一组点)一样，
$$
          \sum_{i\in Q_{R/4}} L_i^4\le G_q(w,w)\sum_{i\in Q_{R/4}} H_i
                         \lesssim_* R^{p_0}.
$$
这里 $G_q(w,w)$ 是同表窗二点，用条件 Jensen 和原窗任意阶矩去掉任给负幂例外。把盒扩大到 $D^{t+o(1)}$ 仍只损任给小幂。这样先沿 $j$ 求和，再对 $i$ 求和，未乘可见核的总量至多 $C_*r^{p_0}R^{p_0}$。交换两点也一样，这就给出 (3)。全部例外项用窗总质量的固定幂支付。

## 热项不用平方和

[双角和差](../slow/angle.md#有限图)给 $K^2 L_i^2\le B_{ij}Y_{ji}$。对每枚窗腿各自应用，再用 Cauchy 求和即可。交换两点后相乘，得到
$$
             (K L_i L_j)^5
                  \le K B_{ij}B_{ji}\, (Y_{ji}L_i^3)(Y_{ij}L_j^3).
                                                                    \tag{4}
$$
因而可将右边五个括号或单表分别用 $\mathcal I$ 积分，乘起来开五次方。固定点升半径如[旋转流的有限星比较](current.md#热项的一份三荷)，先将热项上界的升半径撤回为 $C\mathcal I(KL_iL_j)$，只改固定常数。

若 $s<t$，由[三腿和五腿的价格 (5)](scale.md#取样和三条直线)
$$
        \mathcal I(K)\lesssim_* D^{-\lambda(4h+3m)},\qquad
        \mathcal I(B_{ij}),\ \mathcal I(B_{ji})
                    \lesssim_*D^{-\lambda(5h+3m+v/2)} .
$$
这里两格点均与窗相距 $R$ 量级。加上 (3)，(4) 右边合并后的衰减幂以 $\lambda$ 为单位至少为
$$
       (14h+11m+v+2s+2t)/5\ \ge\ (13s+3h+v+2t)/5
$$
因为 $m+h\ge s$。减去[旋转流正底 (3)](scale.md#取样和三条直线)允许的 $(t+5s)/\lambda$，余量至少为
$$
                     \boxed{\quad
              \frac{t-s+9h-3(t-v)}{15}.
                      \quad}                                       \tag{5}
$$

## 先定上增长，再定下增长

由[两次磁窗 (1)](scale.md)已有 $x=\limsup_R\log_R X_R<21/16$。反设 $x>9/8$，写 $d=1-(3-x)/\lambda\in(0,1/10)$。取磁增长较快的一列 $D$，$a_D=D^{-\lambda(1-d)+o(1)}$。这次在 $D^2$ 以后取首个 $g_R\ge c a_R$ 的二进 $R$，如[首个合格磁窗 (2)](scale.md#选择磁窗)得
$$
                t\ge2,\qquad v\ge2(1-d)+3(t-2)/2 .
$$
特别 $t-v\le2d$。

若 $s\le1$，(5) 的分子至少 $1-6d>0$。若 $1<s<t$，由 $\theta_r\lesssim_*\theta_D$ 有 $h\ge d$，分子至少 $3d>0$。若 $s\ge t$，直接使用[远壳 (8)](scale.md#磁窗与第二点相遇)，在那里第一点每根额外腿可取 $\max\{t-v,d\}$，第二点二荷时取 $(t-v)_+$，仍有严格余量。这与旋转流的正底矛盾。结合 $x\ge p$ 得 $x=9/8$。

再设 $y=\limsup_R(-\log_R a_R)/\lambda>1$。按[衰减最快的磁窗](border.md#选一列磁盒)取 $D=R,\ t=1,\ v=y$ 且 $g_R\asymp a_R$。此时 (5) 在 $s<t$ 自动有严格余量。$s\ge t$ 时同一[远壳 (8)](scale.md#磁窗与第二点相遇)仅计 $16v/5$ 及距离比的额外费用就已足够，不用任何 $\theta$ 费用。故 $y=1$。这就证明 (1) 的盒和部分。

## 所有合格磁窗上的远距饱和

从任意趋于无穷的尺度列可取相距至多因子 $R^{o(1)}$ 的合格二进磁窗，具体地可以向更大半径取。因为 $X_r=r^{9/8+o(1)}$，在 $R$ 至 $R^{1+\epsilon}$ 之间不可能始终 $X_{2r}\le2 X_r$，再令 $\epsilon$ 缓降。以下取任意这样的合格窗 $g_R\asymp a_R$，仍取 $D=R$，现在 $t=v=1$。

按[旋转流正底](scale.md#取样和三条直线)，某一档必有
$$
      R^3 r^3\min(1,r/R)^2\,\mathcal I(K L_iL_j)\ge R^{-o(1)} .        \tag{6}
$$
按 (5) 只能有 $s\ge1$。若 $s>1$，[远壳 (8)](scale.md#磁窗与第二点相遇)中每一条接到 $j$ 的边可多收 $\lambda(s-1)$ 的实际衰减幂，因 $a_r=r^{-\lambda+o(1)}$；那里只用了 $s-1$，故有严格余量。因此 $s=1$。

在 $r=R^{1+o(1)}$，(3) 成立，且 $\mathcal I(B_{ij}),\mathcal I(B_{ji})\lesssim_* R^{-7\lambda/2}$。后者只需按每条边计费，可见腿必互接，至多另有两条格点间的边，去窗的腿按盒和求和付 $C_*\sqrt{a_R}$，窗可碰到任一点。因此 (4)、(6) 及 $16\lambda/5=6$ 迫使
$$
        \mathcal I(K)\ge R^{-3\lambda-o(1)} .
$$
由[保留一根实轴](current.md#热项的一份三荷)，$K^X_{ij}K$ 的无条件均值正是三荷二点的六分之一。将位移投到轴上，三荷二点在 $r$ 处于是有同阶下界。为传回任意预定半径 $R_0$，先从 $R_0^{1+\epsilon}$ 以上取合格窗至多 $R_0^{1+2\epsilon}$，固定 $\epsilon>0$ 时对应的 $r$ 仍大于 $R_0$。用轴向单调后送 $\epsilon\downarrow0$。由[两端球谐的对数凹性](../../longitudinal-zero/terminal.md#球谐的维数移动)，各阶乘固定规范因子后对数凹，故一次、二次的同阶下界也得到。上界由 $a_r$ 和同一对数凹性即得。至此证明 (1)。

最后 (6) 的 $K^X_{ij}$ 可同样以确定权 $C a_r$ 代替。取 $r$ 作分离尺度，盒及窗相对该尺度允许增至 $R^{o(1)}$ 倍，窗权仍至多为 $R^{o(1)}r^{-3}/\sqrt{a_r}$。这里需要的只是[远距响应的取样证明](level.md#取样后的角荷)，其中格点边付 $R^{-\lambda+o(1)}$，去窗腿付 $R^{-\lambda/2+o(1)}$，位置数至多 $R^{6+o(1)}$。其后的[高响应点和盒占时](level.md#从两点到一组点)各式也只变任给小幂。因此相同取样给出 $|S|=R^{15/8+o(1)}$、$L_i=R^{-3/16+o(1)}$ 和 $H_i=R^{-3/4+o(1)}$ 于 $i\in S$，振幅概率至少为 $R^{-o(1)}$。一访公式立即给 (2)。

本页把三、四分量的等号问题局限到真实的远距饱和。对更高分量，(3) 尚缺保留可见实轴时的一行占时估计。

## 高分量的一项有限图判据

以下条件尚待证明。对零场铁磁圆周图、平方半径至多一及非负窗 $w$，取两枚不同格点 $i,j$，置
$$
         D_{ij}(w)=\int T_i(P) T_j(P)\,d\mu^q_{ww}(P) .
$$
若在本页所用的图和窗上能得到
$$
           Y_{ji} L_i^3
                   \ \lesssim_*\ A_{ww}\, D_{ij}(w),                 \tag{7}
$$
其中 $A_{ww}=\widehat{z_w\bar z_w}$，则 (1) 对相应的任意固定有限 $N\ge3$ 成立。这里 $D_{ij}$ 的三条弧共用同一份时间预算。等价地，按标记 $i$ 偏置后，想把下述两个命中均值作比较。由 $H_i=2\int T_i\,d\mu^q_{ww}$，$Y_{ji}=2\int T_j\,d\mu^q_{iw}$，(7) 的含义为
$$
        \frac{L_i^4}{H_i A_{ww}}\,
           \frac{\int T_j\,d\mu^q_{iw}}{\mu^q_{iw}(1)}
                  \ \lesssim_*
           \frac{\int T_i T_j\,d\mu^q_{ww}}{\int T_i\,d\mu^q_{ww}}
$$
于分母正处。左侧第一因子至多一，但在大跳的两端允许接近同幂的一。

确实先用单窗高矩将 $A_{ww}$ 换成任给小幂。将 $K^X_{ij}D_{ij}(w)$ 平均回物理图，可见实轴供给第二条 $i,j$ 内边，去窗腿分别从两点伸出。由[三组磁腿 (1)](../returnpath/triangle.md#两处多条内边和共同体积窗)的 $n=2,u=v=1$，在 $s<t$ 得
$$
          \mathcal I(Y_{ji}L_i^3)\lesssim_*
                   B_r^2 B_R\lesssim_* D^{-\lambda(2s+t)} .
$$
换点同理。故 (4) 后的衰减幂至少为
$$
             (14h+9m+v+4s+2t)/5\ge (13s+5h+v+2t)/5 ,
$$
足够推出 (5)。在全部尺度的 $a_R$ 已定以后，$s=t$ 只需在 (7) 中对四条实际边用逐边磁费用，也仍给出 (1) 所需的三荷下界。该判据没有将 $K^X_{ij}$ 从平均中拿出，也没有推出更高分量的确定权饱和。
