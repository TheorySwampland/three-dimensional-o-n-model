# 任意分量数的不可和点都有严格超过一次幂的盒和

研究推导，待复核。固定 $N\ge3$，三维最近邻铁磁单位球面，$\beta\in\mathcal D_N$。令 $G(x)$ 为零场偶周期局部极限中的点积二点，$X_R=\sum_{|x|_\infty\le R}G(x)$。则
$$
     \boxed{\qquad
        \limsup_{R\to\infty}R^{199/100}G(R e_1)=\infty,
             \qquad
        \limsup_{R\to\infty} R^{-101/100} X_R=\infty .
          \qquad}                                                    \tag{1}
$$
对于 $N=3,4$ 另有[较大的指数](stiff.md)，对于 $N=2$ 已有[更强的全尺度下界](../../../ising-to-o-n/work/infrared/inverse.md)。本页不要求有关于温度的单调性。结论只给出无界的尺度列，未证明 $\beta_*=\beta_c$。

与[两转动平面的差](stiff.md)相比，此处只沿一根切向坐标作反射截断。沿这一方向加长管场，使零场核按管内一行可和。对正场横向二点使用[局部齐向源的平方误差](probe.md)，并将两转动平面的角流差中剩下的横向路径再切开一次。这样不需要任意分量数下的半径 FKG。

## 反设与长管场

已有序时 (1) 直接成立。否则零场平移不变态唯一。由[轴向比较及盒平均 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，只需反证
$$
           G(x)\le C (1+|x|_\infty)^{-p},
                      \qquad p=199/100.
$$
沿用该文的切面下界，
$$
            G(r e_1)\ge c(1+r)^{-2}.
$$
一般位置在下文只需要壳和的下界，见[窗口的选法](#窗口的选法)。

写 $x=(x',x_3)$，$x'\in\mathbb Z^2$，$B_R=\{|x'|_\infty\le R\}$。对 $L\ge R$ 及 $A=B_R\times\{0,\ldots,L\}$，在零场态上加 $t\sum_{i\in A}X_i$。取
$$
       S=C_0 R^{3-p},\qquad M=R^{-19/20},\qquad
             t=M/S,\qquad \delta=S M^{6/5}\asymp R^{-13/100}.
$$
$C_0$ 取充分大的常数。对 $K_{ij}=G(i-j)/N$，$k_i=\sum_{j\in A}K_{ij}$，有
$$
       \sup_i k_i\le S,\qquad
       \sum_i k_i^{16/5}\le C |A| S^{16/5}.
$$
第一式在管轴方向将全部整数求和，所得横向核至多为 $C(1+|x'|_\infty)^{1-p}$。为证第二式，固定 $i'$，对 $i_3$ 用卷积的 $\ell^{16/5}$ 估计，将 $k_i$ 的范数上界写成 $(L+1)^{5/16}$ 乘
$$
       b(i')=C\sum_{j'\in B_R}(1+|i'-j'|_\infty)^{1-p}.
$$
在 $B_{2R}$ 内它至多为 $C S$，外面至多为 $C R^2 |i'|_\infty^{1-p}$，而 $(p-1)16/5>2$。故[局部探针 (1)](probe.md#结论)可用。

取 $n=\lceil R^{19/20}\rceil$。在固定 $R$ 下让 $L\to\infty$，用[长管平均](rod.md)的任一聚点 $\nu$。它满足沿第三轴的平移不变性，且单层读数的任意时间自相关非负。记 $T_{ij}=\nu(Y_iY_j)$，$Y\perp X$，其余零均值横轴的二点相同。沿同一平均和子列，保留原有限长管上的 $T_{ij}^2$ 的平均极限 $U_{ij}$，不把它写成平均核的平方。为方便，记
$$
   A_\infty=B_R\times\mathbb Z,\qquad
   \mathop{\sum\vphantom{A}}_{i}^{*}=\sum_{i\in B_R\times\{0\}} .
$$
则对 $i,j\in A_\infty$，
$$
 \begin{aligned}
    0\le T_{ij},\qquad t\sum_{j\in A_\infty}T_{ij}&\le\nu X_i\le M,\\
    T_{ij}&\ge cG(i-j)-b_i, &
                \sum_i^* b_i&\le C R^2 M^2\delta,\\
    U_{ij}&\le C G(i-j)^2+ E_{ij}, &
            \sum_i^*\sum_{j\in A_\infty} E_{ij}
                          &\le C R^2 S M^2\delta.                     \tag{2}
 \end{aligned}
$$
这里 $b_i,E_{ij}$ 非负且沿时间平移不变。确实可在每个固定时差上同时取各误差的平均极限，管端附近固定长度在平均中消失。所有误差可取一致有界，因为 [探针式 (4)](probe.md#混合二阶导数的平方根)中 $d_i\le2S$。对时差求和只须 Fatou。第一行的左侧不等式由有限长管共同转动后同样使用 Fatou。

## 四个同号端点

以下 $Z$ 是第三根轴，与 $X,Y$ 正交。先在有限图上取非负场 $h_i X_i$，$h_i$ 可为零。对两条近邻键 $ij,kl$，置
$$
          H_{ik;jl}=\langle (X_iX_k-Z_i Z_k)Y_jY_l\rangle.
$$
它非负。事实上在实配对图中 $Y_j,Y_l$ 必须互连。$X_i,X_k$ 互连的项恰好被 $Z_i,Z_k$ 相消，余下两外腿各通到场腿。记两条边的距离用某个端点间的最大模距离 $d=|j-l|_\infty$。有 $d$ 充分大时的比较
$$
     H_{ik;jl}
       \le \frac{C\,\|m\|_\infty^2}{d}
             \sum_{a\in\{i,j,k,l\}}
             \sum_{d/16\le |z-a|_\infty\le 2d}T_{az}^2.             \tag{3}
$$
这里 $T_{az}=\langle Y_aY_z\rangle$，$m_i=\langle X_i\rangle$，最外系数还可把上确界缩到四个标记端点。内和实际只需对距 $j$ 至多 $d/2$ 的点，故在管内可以避免用到管外读数。$d$ 有界时直接用 $C\max_{a\in\{i,j,k,l\}}m_a^2$。

确实取 $d/4$ 至 $d/3$ 之间的每个整数半径，在 $j$ 至 $l$ 的路首次出盒时取下穿过的有向边 $uv$。将边的两端改成负荷 $\bar z_u,\bar z_v$，这里暂用 $z=Y+\mathrm i Z$ 表示横向复坐标。另把 $X_i,X_k$ 各自连到的两枚场腿提出，改成两枚有标号的 $\bar z(h)$，并把原来四个外标记都换成 $z$。四段的两端均为异号，收缩给 $2^4$。标号选择消去阶乘，指定 $uv$ 后可唯一恢复原图，槽权相对只另有普通边系数。放宽连接限制得到的项全非负。应用[逐项配对上界 (1)](../../../ising-to-o-n/work/phase-diagram/wick.md#一从生成函数到每一个系数)，所得上界为常数乘
$$
      \operatorname{per}
         \left(T(a,b)\right)_{a=i,j,k,l\ ;\ b=u,v,h,h},
           \qquad T(a,h)=\sum_bT_{ab}h_b=m_a .
$$
两份移动端都是场，恰好给出两次磁化。余下两条固定端配对都必须跨过正比例距离，用乘积不超过平方和的一半。对半径平均，每条穿越键至多被一个半径用到，即得 (3)。有界距离情形也可以只取出两枚场腿，保留 $Y_j,Y_l$ 的配对后用绝对上界一，或按下述直接证明。

在任意距离，另插入未参与的 $Y_j,Y_l$ 时，保留它们接通的约束可按路径时间先抽走 $X_i,X_k$ 的两条通场路。余图的 $Y_j,Y_l$ 带缩放半径，绝对值至多一。已抽出的两条路求和恰为
$\langle X_iX_k-Z_i Z_k\rangle\le m_i m_k$，见[同号开链上界](../../../ising-to-o-n/work/phase-diagram/slot.md#三不同开链的全阶比较)。这证明有界距离的处理，也涵盖 $j=l$。路径时间的点权见[反向前缀](charge.md#反向前缀)，此处无需用到余图核的单调性。以上各式先在周期盒上取固定管场，再传至全格。

## 窗口的选法

取 $\phi(x')=(1-8|x'|_\infty/R)_+$。先记沿时间的每层转角代价下界
$$
        \mathcal W=\frac{t^2}2
           \sum_i^*\sum_{j\in A_\infty}
                    (\phi(i')-\phi(j'))^2 T_{ij}.
$$
则
$$
                             \mathcal W\ge c t^2 R^3 .             \tag{4}
$$
确实只用 $|i'|_\infty\le R/32$，并令 $j=i+x$，其中 $R/4\le|x|_\infty\le R/2$ 且 $|x'|_\infty=|x|_\infty$。这时窗差绝对值有一致正下界。由[每个切面都不收缩](../../../ising-to-o-n/work/continuity/cut.md#切面)，每个这样半径的整壳上 $G$ 的和至少为常数，否则二点可和。再由立方对称，所取那部分壳至少占整壳的三分之二。因此 $G$ 的内和至少为 $cR$。在 (2) 的第二行，误差在 $i$ 的全层均摊后至多为 $C R^3 M^2\delta=o(R)$，因 $R^2 M^2\delta\asymp R^{-3/100}$。代回即得 (4)。

## 转动与时间截断

对相邻有向边 $e=ij$ 定义
$$
        J_e^{AB}=\beta(A_iB_j-B_i A_j),\qquad
        B_e^{AB}=\beta\,\nu(A_i A_j+B_i B_j),
$$
其中 $AB$ 取 $XY$ 或 $ZY$，每条边只取正格向。$\nu$ 是管场 $t\mathbf1_{A_\infty}$ 的 Gibbs 态，因为对任意固定有限窗，平均中穿过管端的项比例趋零。由单层势的具体形式，$\nu$ 也保持所有横向反射。对任意有限支撑实函数 $\psi$，令 $\nabla_e\psi=\psi_i-\psi_j$，则
$$
 \begin{aligned}
 &\sum_e B_e^{XY}(\nabla_e\psi)^2
     -\nu\!\left[\left(\sum_e(\nabla_e\psi)J_e^{XY}\right)^2\right]\\
 &\qquad=t\sum_{i\in A_\infty}\psi_i^2\,\nu X_i
              -t^2\!\sum_{i,j\in A_\infty}\psi_i\psi_j T_{ij}\\
 &\qquad\ge\frac{t^2}2
               \sum_{i,j\in A_\infty}(\psi_i-\psi_j)^2 T_{ij}.      \tag{5}
 \end{aligned}
$$
第一步是对场作局部转角，分别保持自旋变量及跟随转角换元，取配分比的负二阶导数，见[转动恒等式 (5)](stiff.md#单个频率)。等式可先在包含支撑和近邻的固定有限窗内给定外自旋，平均时用未取对数的配分比，故没有条件均值项。第二步用 (2) 的首行。改为 $ZY$ 转动时原场不变，第一行严格等于零。

取 $\psi(x)=\phi(x')\mathbf1_{1\le x_3\le H}$。记 $E_s$ 为第 $s$ 层内沿一、二格轴的正向边，写
$$
       g_e=\phi(i')-\phi(j'),\qquad
       F_s^{AB}=\sum_{e\in E_s}g_e J_e^{AB},\qquad
       c_{AB}(a)=\nu(F_0^{AB}F_a^{AB}) .
$$
两类 $c_{AB}(a)$ 对任意整数 $a$ 都非负，由[长管反射符号 (1)](rod.md)。式 (5) 与其横向版本中，全部角流和的 $L^2(\nu)$ 范数至多 $O_R(\sqrt H)$，竖直边仅出现在两端，范数至多 $O_R(1)$。因此将两式相减并除以 $H$，可略去竖直边，误差趋零。右端用 Fatou 后下界是 $\mathcal W$。由[同号开链上界](../../../ising-to-o-n/work/phase-diagram/slot.md#三不同开链的全阶比较)，
$|B_e^{XY}-B_e^{ZY}|\le C M^2$，又 $\sum_{e\in E_0}g_e^2\le C$。故
$$
 \begin{aligned}
     \mathcal W
      &\le C M^2+
        \liminf_{H\to\infty}\sum_{|a|<H}
          (1-|a|/H)[c_{ZY}(a)-c_{XY}(a)]\\
      &\le C M^2+\sum_{|a|\le n}|c_{ZY}(a)-c_{XY}(a)|
                      +\sum_{|a|> n} c_{ZY}(a).                    \tag{6}
 \end{aligned}
$$
最后一步只对远时差去掉 $XY$ 项。接下来两个和的估计都可从有限长管的逐项上界取平均极限得到。

## 按壳求和

记 $e=ij\in E_0,\ f=kl\in E_a$。只需考虑两个 $g$ 都非零的情形，此时四端横坐标都在 $B_{R/8+1}$ 内，且 $|g_e g_f|\le C/R^2$。完全横向的[四腿比较 (4)](stiff.md#正场下的两类路径)在任意分量数和非齐次单轴场下成立。因而
$$
     |\nu(J_e^{ZY}J_f^{ZY})|
                      \le C\sum_{v\in e,\ w\in f}U_{vw}.
$$
对每个 $v$，每个 $w$ 的重数有界，$|w-v|_\infty>n$ 时 $G(w-v)^2$ 的总和是 $O(n^{3-2p})$。用 (2)，
$$
               \sum_{|a|> n} c_{ZY}(a)
                     \le C\big(n^{3-2p}+S M^2\delta\big).          \tag{7}
$$

对 $|a|\le n$ 的差，展开后只有四项是 (3) 的形式，各用相应的 $i,j,k,l$ 排序。取其中一项，按 $d=|j-l|_\infty$ 的二进壳 $D\le d<2D$ 求和。$d$ 有界的若干壳共至多 $C M^2$。其余壳有 $D\le C R$，并且 $d\le R/4+2$，因 $n=o(R)$。故 (3) 内和所需各点 $z$ 都在管内。固定外端 $v\in\{i,j,k,l\}$，(3) 所用的平方和至多为
$$
     C D^{3-2p} + \sum_{z\in A_\infty} E_{vz}.
$$
固定 $e$ 后满足壳和时间条件的 $f$ 至多有 $C D^2\min(D,n)$ 条。若 $v\in f$，先将两边同时平移使 $f$ 在第零层，再固定 $f$ 数 $e$，上界相同。用 (2) 对第零层的所有外端求和，$\sum |g_e g_f|$ 估计中的 $R^{-2}$ 抵消了层内点数的阶。综上，
$$
 \begin{aligned}
    \sum_{|a|\le n}|c_{ZY}(a)-c_{XY}(a)|
      &\le C M^2\left[
        1+\sum_{D\le CR}D\min(D,n)
                        (D^{3-2p}+S M^2\delta)\right]\\
      &\le C M^2(1+n R^{4-2p}+ n R S M^2\delta).                   \tag{8}
 \end{aligned}
$$
末步用 $4-2p>0$，和遍历二的正整数幂。

将 (4)、(7)、(8) 代入 (6)，除以 $M^2$ 即得
$$
      R^3/S^2
          \le C\left(1+n R^{4-2p}+ n R S M^2\delta
                                +M^{-2} n^{3-2p}+S\delta\right).
$$
以 $R^{1/1000}$ 为底，左边的幂是 $980$，右边各项的幂依次为 $0,970,930,969,880$。这与 $R$ 可任意大矛盾，证毕。
