# 横向缓变的管场与小窗平方误差

**研究推导，待复核。** 取三维最近邻单位球面，$N\ge3$，$\beta\in\mathcal D_N$，$G$ 是零场偶周期极限中的点积，$X_R=\sum_{|x|_\infty\le R}G(x)$，$g(r)=G(r e_1)$。置
$$
       a=\frac{37-\sqrt{203}}{22}=1.034190\ldots,\qquad p=3-a .
$$
则
$$
 \boxed{\qquad
       \limsup_{R\to\infty}R^{p}g(R)>0,\qquad
       \limsup_{R\to\infty}R^{-a} X_R>0 .
          \qquad}                                                  \tag{1}
$$
相对[按行损失](loss.md)，这里让管场在横向缓慢下降，利用[小窗估计](slack.md)及[磁化沿时间的集中](string.md)再压低误差。对三、四分量已经有[较好的指数](../disorder/stiff.md)，本页的用处主要在五分量起。

## 横向缓变

已有序时显然，设体磁化为零。反设 $r^p g(r)\to0$。按[选择纪录](../disorder/crest.md#选择局部上界)，取无界半径列 $R$，以 $\ell=R^p g(R)\to0$ 记该处读数，则对每个 $d\ge1$，
$$
             d^p g(d)\le\ell\max\{1,(R/d)^{1/4}\}.
$$
写 $i=(z,j)$，$z\in\mathbb Z^2$ 为横截面位置，$j\in\mathbb Z$ 为时间。取 $l\ge R$，用场 $t u_i X_i$ 倾斜唯一平移不变零场态，其中
$$
 \begin{gathered}
    u_{z,j}=b(z)\mathbf1_{1\le j\le l},\qquad
                      b(z)=(1+|z|_\infty/R)^{-6},\\
    S=C_0\ell R^a,\qquad \gamma=\frac{5(3+a)}{22},\qquad
     M=R^{-\gamma},\qquad t=M/S,\qquad
      \delta=S M^{6/5},\qquad n=\lceil R^{3-2a}\rceil.
 \end{gathered}
$$
$M$ 此处为参数。场可和，故可先按有限支撑计算再取极限。$S\gtrsim R$ 由切面下界，$\delta\to0$ 因 $a-6\gamma/5<0$。用[磁化差](slack.md)的记号，$K(i,j)=G(j-i)/N$，$T$ 为管场下横核，$m_i$ 是真实纵向均值。写 $k=Ku$，$\Delta_i=t k_i-m_i\ge0$，则
$$
 \begin{gathered}
           k_i\le S,\qquad\sum_i k_i^{16/5}\le C l R^2 S^{16/5},
      \qquad 0\le m_i\le M,\\
             \sum_i u_i\Delta_i\le C l R^2 M\delta .                 \tag{2}
 \end{gathered}
$$
前两式可把 $b$ 上估为 $C\sum_{r\ge0}2^{-6r}\mathbf1_{\{|z|_\infty\le 2^r R\}}$。对每个半径 $R'=2^r R$ 用[长管的一行卷积](../disorder/tube.md#反设与长管场)，一行上界至多 $C\ell (R')^a$，其 $16/5$ 次幂之和至多 $Cl (R')^2(\ell (R')^a)^{16/5}$。理由是第三坐标按 Young 卷积使用，横向近区用 $p+1/4<3$，远区用 $(p-1)16/5>2$；这些界也允许 $R'>l$。对上述半径求和只付常数。最后一式是[在同一场上微分 (2)](../disorder/average.md#有限图的微分式)先用 $0\le u\le1$，再从场零到 $t$ 积分所得。具体地，用 $m_i(v)\le v k_i$ 和同号荷上界将 $\sum u_i(m_i(v)-v m_i'(v))$ 上估为 $C v^{11/5}\sum_i k_i^{16/5}$，除以 $v^2$ 后积分，最后乘 $t$。在零场全格加有限支撑场的微分应用，见[固定支撑的无限图](../disorder/probe.md#固定支撑的无限图)。此处截断 $b$ 后再取极限，右端的求和仍有同一界。

## 磁化差在管轴方向和横向的变化

记 $B_R=\{|z|_\infty\le R\}$，$I=B_R\times\{1,\ldots,l\}$。固定 $R$ 先送 $l\to\infty$。由[各层的平方平均 (2)](string.md#由一根线上的场强扰动得到集中)，每个 $z$ 上的 $\Delta_{z,j}$ 在 $j$ 的平方平均下收敛到某个 $\bar\Delta_z$。线性项 $t k_{z,j}$ 的相同收敛性只需全时间方向求和有限，因而远离两端时趋于同一个值。(2) 及 $b$ 在 $B_{2R}$ 上的固定正下界给
$$
                 \sum_{z\in B_{2R}}\bar\Delta_z\le C R^2 M\delta.
$$
又有
$$
       |\bar\Delta_z-\bar\Delta_{z'}|\le C M |z-z'|_\infty/R
                       \quad(|z-z'|_\infty\le R).                   \tag{3}
$$
事实上将 $b$ 作该横向平移，它的每个值至多改变相对比例 $C |z-z'|_\infty/R$，沿两表间的线段，相对改变量也服从同一上界。磁化的方向微分用纵向协方差的绝对值不超过横核，再用场乘横核的行和恰为磁化，因此导数至多是上述相对变动率乘 $M$。固定 $l$ 可先作共同窗口内的截断再取极限。$t k$ 的变化由非负性同样控制，即证 (3)。

利用 (3)，若 $z\in B_R$ 处 $\bar\Delta_z=uM$，则半径 $c uR$ 内都至少为 $uM/2$。该球的点数至少为 $c' u^2 R^2$，即使所给半径小于一也成立。故
$$
       \max_{z\in B_R}\bar\Delta_z\le C M\delta^{1/3},\qquad
       \limsup_{l\to\infty}\frac1{l R^2}\sum_{i\in I}\Delta_i^2
                                    \le C M^2\delta^{4/3}.           \tag{4}
$$
另有每个短时间片的估计。令 $I_j=B_R\times\{j,\ldots,j+2n\}$，限于 $I_j\subset I$。则
$$
      \limsup_{l\to\infty}\frac1l\sum_{j:I_j\subset I}
               \left(\sum_{i\in I_j}\Delta_i\right)^2
                            \le C(R^2 n M\delta)^2 .                 \tag{5}
$$
确实此处 $R,n$ 固定，时间平移固定步数不改变平方平均的极限。将每个 $\Delta_i$ 换成其 $\bar\Delta_z$ 后，直接用横截面总和。

## 两种时间误差

在近时差取 $E^c=\{(i,k)\in I^2:|i_3-k_3|\le n\}$，$E$ 为远时差。则
$$
 \boxed{\begin{aligned}
    \limsup_{l\to\infty}\frac1{l R^2}\sum_{E^c}T_{ik}
             &\le C(n R^{2-p}+R^2 n M^2\delta^2),\\
    \limsup_{l\to\infty}\frac1{l R^2}\sum_E T_{ik}^2
             &\le C(n^{3-2p}+M^2 n R^{2-p}+S M^2\delta^{4/3}).
 \end{aligned}}                                                       \tag{6}
$$
第一式用[小窗的最后一式 (1)](slack.md#用磁化与零场线性响应的差控制小窗)对每个 $I_j$ 的指示表估计。除靠近管端固定层数的点对，每对近时差都至少计入 $n$ 次，故求和后除以 $n$。$K$ 部分在每一层上使用 $G(x)\le C(1+|x|_\infty)^{-p}$，一次和至多 $C n R^{2-p}$，平方差部分由 (5) 给出。第二式在 $I$ 中用[平方误差 (2)](slack.md#同一位置集内的平方误差)，本处最小实际场为 $c t$，末项由 (4) 支付。远时差的原核平方和在每行至多为 $C n^{3-2p}$，所需近时差的原核一次和已算过。此处均在有限长管的同一份律中取平方后求和。

## 转动及量级

横截面势取 $\phi(z)=(1-8 |z|_\infty/R)_+$，在时间平均后的任意极限 $\nu$ 上定义
$$
     \mathcal W=\frac{t^2}2
             \sum_{i\in B_R\times\{0\}}
             \sum_{k\in B_R\times\mathbb Z}
          b(i')b(k')(\phi(i')-\phi(k'))^2\nu(Y_iY_k).
$$
$i',k'$ 为对应的横向位置。按[按行开方差 (2)](loss.md#在管内收取总损失)，原式中的场指示换为表 $u$，误差平方和改成 $u_i u_k$ 加权，由 (2) 总共至多 $C l R^2 S\delta$。因此该页[转角下界 (5)](loss.md#取纪录及时间窗)仍得 $\mathcal W\ge c t^2 R^2 S$。这里只在 $I$ 内选点对，权 $b$ 有固定下界。实际上固定时差不超过 $2R$ 的部分已经足够，沿时间平均时不用交换无限和与下极限。

[管场转动 (5)、时间截断 (6)](../disorder/tube.md#转动与时间截断)的真实场右侧按 $b$ 加权，非负的角差平方只需保留上述被测范围。时间平均的反射符号由[一串层势](string.md#一串不同的层势)保证，梯度的每个端点仍在 $B_R$ 内。近处的角流差逐项由[三条路的比较](null.md)给出 $CM^2$ 乘两条边间的横核之和，三分量用[两块比较 (3)](../disorder/stiff.md#正场下的两类路径)；完全横向的远项付同一对端点的横核平方和。把 (6) 用到这些项，得
$$
      \mathcal W\le C M^2\left[
             1+nR^{2-p}+R^2 nM^2\delta^2
                    +M^{-2} n^{3-2p}+S\delta^{4/3}\right].
$$
无穷时间和只在非负的上界上作 Fatou，紧邻点偏移只读横向。与下界比较，左侧除 $M^2$ 后至少为 $c R^2/S=c'\ell^{-1} R^{2-a}$。右边括号中每项至多为 $O(R^{2-a})$，因为
$$
 \begin{aligned}
      3-2a+2-p&=2-a,\\
      2+(3-2a)-2\gamma+2(a-6\gamma/5)
            &=5-22\gamma/5=2-a,\\
      2\gamma-(3-2a)^2 &=2-a,\\
      a+\tfrac43(a-6\gamma/5)&<2-a .
 \end{aligned}
$$
第三式用 $22a^2-74a+53=0$。故 $\ell\to0$ 不可能，证得轴向结论。盒和的结论再由[轴向局部平均 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)推出。
