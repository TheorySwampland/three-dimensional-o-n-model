# 同一张表上分开抽出的两份薄面记录

研究推导，待复核。取[中性体积倒数](../shield/volume.md#结论)、[整盒表相对熵](../shield/radial.md#结论)、[任意活动读数的局部化](../shield/local.md#结论)的三、四分量零场及同一好参数。半径平方表律记 $\lambda$。写 $X,Z$ 为两组确定位置，均在 $Q_{CR}$，互距至少 $cR$。每组满足薄面计数
$$
     |\{i:\operatorname{dist}(i,X)\le d\}|+
     |\{i:\operatorname{dist}(i,Z)\le d\}|\le C_0 R^2 d
                              \qquad(1\le d\le R).
$$
例如方盒壁和固定多张 Lipschitz 图。用 $p_X(a)$ 表给定全表后完整自旋在 $X$ 的边缘，含各点实际半径。两块角或符号在给定表后独立，均取自由图。被动角用[弱轴换色](../axis/transverse.md#有限图)及[同向壁的被动磁化](../shield/radial.md#两种硬壁单点)识别，任意有限记录不受取极限时的被动远边界影响。下述张量积指给定表后独立抽样。

## 结论

对任意固定 $\eta>0$，
$$
 \boxed{\quad
   \|\lambda[p_X(a)\otimes p_Z(a)]-
                  \lambda[p_X(a)]\otimes\lambda[p_Z(a)]\|_{\rm TV}
                          \lesssim_\eta R^{-1/2+\eta}.
        \quad}                                                      \tag{1}
$$
允许在两侧作任意分别的私有处理。此处测度变差在表平均**以后**取，测试可联合读取两端。与[单个有界测试 (2)](../shield/local.md#结论)相比，不能只把对应估计中的测试取上确界。本页用两次条件协方差和逐坐标揭示。式 (1) 没有说真实的整组自旋在两端独立。

下文同时使用一种非等比约定。若两组各为固定数目的薄片，直径或互距介于 $R^\sigma$ 与 $CR$ 之间，取最小分离距离 $s$，各侧可用围住自身的有限多盒，距对侧至少 $c s$。在证明中只要 $R/s$ 不过大即可，具体在末节给出保留的固定幂损失。$\sigma>0$ 预给。

## 坐标揭示与测度值的协方差

设 $\xi$ 为表律或给定一部分半径后的表律，有格条件。每个位置给定其它各处的分布相对 Beta 先验有共同双向界。用全变差范数，$f,g$ 为给定表后的两份概率核。设 $H,G$ 是有界非降表函数，对 $a\le a'$ 有
$$
 \begin{aligned}
  \|f(a')-f(a)\|_{\rm TV}&\le C[H(a')-H(a)],\\
  \|g(a')-g(a)\|_{\rm TV}&\le C\left[G(a')-G(a)+
                         \sum_{i\in A}\mathbf1_{\{a_i\ne a'_i\}}\right].
 \end{aligned}
$$
$A$ 为有限集。则
$$
     \boxed{\quad
       \|\operatorname{Cov}_\xi(f,g)\|_{\rm TV}\le C'
           \left[\operatorname{Cov}_\xi(H,G)
              +\sum_{i\in A}\operatorname{Cov}_\xi(H,a_i)\right].
       \quad}                                                      \tag{2}
$$
左侧为取张量积的协方差。为证明，先对有限输出划分，逐个揭示未给坐标。对当前坐标 $j$ 取两个独立条件值 $t,t'$ 后排序，已揭示的共同历史不变，其余坐标作[有序最大耦合](../enhancement/band.md#只付同阶的对数)。对未给且不同于 $j$ 的 $i\in A$，改动概率至多为条件均值增量的固定倍。故 $f$ 的两个条件边缘之差的变差至多为 $C\Delta_j H$，$g$ 的相应上界为
$$
        C'\left(\Delta_j G+\sum_{i\in A,\ i\ne j}\Delta_j a_i
                                   +\mathbf1_{\{j\in A\}}\right),
$$
其中 $\Delta_j F$ 是两个条件值下 $F$ 的条件均值之差，按大减小。若 $j\in A$，在对 $t,t'$ 积分时还有
$$
             E\Delta_j H\le C E[(t'-t)\Delta_j H]
                                 \qquad(t'\ge t).
$$
确实将单调函数拆成阈值增量。跨阈值的两个条件均值相差有统一正底，只用 Beta 先验的双向界。这给出 $i=j$ 的项。每个鞅层上的协方差是条件增量张量积平均的一半。以第一上界乘第二上界，均为非负量，按同一个鞅协方差分解求和，得 (2)。无限坐标对有限输出用条件鞅收敛，最后放开可数生成的有限划分。只在这一步对输出取变差，未假设含确切半径的点质量核有共同密度。

## 对齐密度给单调上盖

对位置集 $X$ 写
$$
     H_X^P(a)=\log p^P_{a,X}(0),\qquad
     H_X^Q(a)=\log p^Q_{a,X}(0),\qquad G_X=H_X^P-H_X^Q,
$$
其中仅角的密度以归一 Haar 或公平符号为参考，$0$ 指各角全对齐或符号全正。$H_X^P$ 非降，$H_X^Q$ 非升。由[增边的对齐极值](../shield/local.md#条件方差的比较)，$a\le a'$ 时
$$
       \|p_X(a')-p_X(a)\|_{\rm TV}
         \le C\left[G_X(a')-G_X(a)+
                           \sum_{i\in X}\mathbf1_{\{a_i\ne a'_i\}}\right].
                                                                    \tag{3}
$$
第二块反向使用同一密度上盖。符号图用两份符号的半和、半差展开，固定符号有正负时任意增边的导数至多全正固定的导数。确切地，将一份固定全正，一份固定指定符号，把两份符号写成半和与半差，普通边总和分别只连同类坐标。固定点为两种坐标上的正单位向量，待比较的点积之差是异类交叉项，系数全正。展开后每点积分非负。若两端半径相同，(3) 可去掉最后一项。

取 $U,V$ 分别为含 $X,Z$ 的稍大盒或有限盒并，$X,Z$ 到各自外侧、$U,V$ 之间的距离至少 $c'R$。例如用边长 $cR/100$ 的格盒并再各扩一层。条件于 $a_U$ 时，$G_X$ 在 $\xi=\lambda(\cdot\mid a_U)$ 上的振荡至多为常数，允许去掉任意预定负幂的 $a_U$ 例外。活动角用[原表角环带](../enhancement/beam.md#结论)的固定分片，见[条件方差](../shield/local.md#条件方差的比较)。被动角用[弱轴硬壁](../shield/radial.md#两种硬壁单点)和固定表增边。具体地，从 $U$ 外全删到外侧齐向，$H_X^Q$ 的改变量可由把两端各接一只同向根的自由能交项上盖，即
$$
              C\sum_{i\in X,\ j\in\partial_{\rm in}U}
                      \sum_{k\sim i} w_j C^Q_a(k,j)
$$
在有相应半径权时可保留 $w_k$。可先将 $X$ 固定为给邻点的有界正场，在删去 $X$ 的自由被动图上，以给 $X$ 后接外壁的配分增量减去原外壁增量。后者至少为删去 $X$ 后的外壁增量，于是只余两份有界正场的混合差。由[正场响应](../../../ising-to-o-n/work/lee/response.md)或[实向量比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)及被动正场横向界，上盖为两场与零场被动二点的配对。符号用 GHS。同样可只从固定 $X$ 后增加外壁时逐位置估磁化差。按[厚层换色 (1)](../passage/belt.md#单表代价)其表平均指数小，故所需振荡界成立。

设 $G$ 为任一非降函数。在上述好 $a_U$ 上，用独立双样本比较协方差时须注意 $G$ 及 $H_X^P$ 未必沿同一条全序排列。改用格条件，因 $H_X^P$ 振荡有限，$e^{H_X^P}-c\,\xi(e^{H_X^P})H_X^P$ 非降，可直接取协方差。对 $H_X^Q$ 反向。得
$$
     0\le\operatorname{Cov}_\xi(G_X,G)
      \le C\left[\frac{\xi(G e^{H_X^P})}{\xi(e^{H_X^P})}
                         -\frac{\xi(G e^{H_X^Q})}{\xi(e^{H_X^Q})}\right].
                                                                    \tag{4}
$$
右端在每个条件都非负。按 $a_U$ 的原律平均，所得两份表律记 $\lambda_X^\uparrow,\lambda_X^\downarrow$。两者在 $U$ 上都是原边缘，而
$$
       \lambda^{Z{\rm 轴}_X}\preceq\lambda_X^\downarrow
            \preceq\lambda\preceq\lambda_X^\uparrow
            \preceq\lambda^{X{\rm 轴}_X}.
$$
两端分别是把位置集 $X$ 硬钉在被动或活动的全正方向。确实条件倾斜只固定对应块的角，取消外层 $a_U$ 边缘的固定后再把 $X$ 上该块的半径提至一，依[真实硬端次序](../shield/local.md#从上倾斜返回真实硬端)及格条件即得。以下硬端的方位均用文字说明，以免与位置集混淆。


## 倾斜只在已给邻域以外生效

记 $E_U$ 为给定 $a_U$ 的条件期望，$E_V$ 同理。以下两式是关键，
$$
 \begin{aligned}
  E\,\operatorname{Cov}(G_X,G_Z\mid a_U)
        +\sum_{i\in Z}E\,\operatorname{Cov}(G_X,a_i\mid a_U)
                     &\lesssim_\eta R^{-1+\eta},\\
  E\,\operatorname{Cov}(G_Z,E_U G_X\mid a_V)
        +\sum_{i\in X}E\,\operatorname{Cov}(G_Z,a_i\mid a_V)
                     &\lesssim_\eta R^{-1+\eta}.                   \tag{5}
 \end{aligned}
$$
两式里条件变量总是含括第一项的同侧邻域。可对坏表只付粗界 $O(R^4)$，因 $0\le H_X^P,H_X^Q,H_Z^P,H_Z^Q\lesssim R^2$，由局部有限能量即得。

先看首行。由 (4)，比较 $\lambda_X^\uparrow,\lambda_X^\downarrow$ 对 $G_Z$ 和 $a_i$ 的均值。两表在 $U$ 上相同，按原律先抽这一部分，其余作条件有序最大耦合。对任一 $i\notin U$，$l_i=\operatorname{dist}(i,X)$，有
$$
      \Pr(a_i^\uparrow\ne a_i^\downarrow)
           \le C E(a_i^\uparrow-a_i^\downarrow)
                              \lesssim l_i^{-3}\log^{18}(2l_i),
                 \qquad l_i\ge c'R .                               \tag{6}
$$
由[中性体积倒数 (1)](../shield/volume.md#结论)和两种真实硬端给出。$Z$ 上求和已足够支付半径项。

要估计 $G_Z$，写 $d_i=1+\operatorname{dist}(i,Z)$，$m_i=\max(1,\lfloor \min(l_i,d_i)/100\rfloor)$。采用 $a_i=\sin^2 t_i$ 的坐标，在两份表之间任意中间值，$G_Z$ 关于 $t_i$ 的导数非负，且至多
$$
    C\big(B_i^P(a^\uparrow)^2+B_i^Q(a^\downarrow)^2\big),            \tag{7}
$$
其中 $B_i$ 为半径 $m_i$ 内盒上相应块全正外界时本点及邻点的最大单位磁化，$m_i$ 小于十则取一。证明即[远壁局部导数 (3)](../shield/radial.md#远壁的局部导数)。两点点积导数中各角的自由值及在 $Z$ 全钉时的值都在同一局部自由与全正值之间，差至多为本地两个磁化之积。$d_i$ 很小时用导数的粗常数。由[两种硬壁正矩 (4)](../shield/radial.md#两种硬壁单点)，在 $m_i$ 大时，(7) 右侧除去概率 $O(m_i^{-A})$ 的事件后至多为 $C m_i^{-1+\eta'}$，$A$ 任意预定，$\eta'>0$ 任意小。确实比较用的真实硬端距此局部盒有固定倍余量。

逐坐标积分，每个 $t_i$ 总变程至多 $\pi/2$，只有改动位置需付。对于 $i\in Q_{C'R}$，$C'$ 固定足够大，$d_i\le R^\kappa$ 的位置取常数，其余在上段取 $A>20/\kappa$。由 (6) 和薄面计数，总量至多为
$$
          C R^{-3}\log^{18}(2R)
             \left[R^{2+\kappa}
                    +\sum_{R^\kappa<u\lesssim R} R^2 u^{\eta'}\right]
                              +O(R^{-10})
$$
按二幂 $u$ 求和。远于 $C'R$ 的位置有 $m_i\asymp l_i\asymp |i|$，相同计算用三维体积，得 $O(R^{-1+2\eta'})$。先在给定表后的有限自由角图上对边缘对齐密度作此计算，靠外图边缘的盒可先与图相交再补回。固定 $X,Z$ 后角密度有统一上下界，送自由极限即可。取 $\eta',\kappa$ 足够小，证得首行。


次行先将 $X,Z$ 交换，得到 $\lambda_Z^\uparrow,\lambda_Z^\downarrow$。现在**只保留这两张表的 $U$ 边缘**，各自按原律 $\lambda(\cdot\mid a_U)$ 重抽余表，所得记为 $\widehat\lambda^\uparrow,\widehat\lambda^\downarrow$。因此 (4) 右侧对 $E_U G_X$ 的比较，恰是 $G_X$ 在这两张重抽表下的均值差。两表仍有有序耦合且逐点改动概率至多为均值差的固定倍。先按给定 $a_V$ 的耦合只生成 $U$ 坐标，再在给定 $U$ 的原律上用有序最大耦合。对未给点的比较有两种上盖。

* 在 $U$ 及其 $c'R/4$ 邻域，在两种真实 $Z$ 端的极端之间。事实上 $\lambda_Z^\uparrow$ 相对 $\lambda$ 的密度不必在 $V$ 内非降，但其 $U$ 边缘被全钉 $Z$ 的活动硬端表支配。用原条件核重抽，其结果被直接全钉的全表支配，因为固定角增权递增，$Z$ 处半径再提到一。下端反向。故改动概率至多 $C R^{-3}\log^{18}(2R)$。
* 在其余各处，给定 $a_U$ 以后，外部表的局部边缘被以该点为心、半径为到 $U$ 距离的固定小倍数的两种硬壁夹住。故改动概率至多 $C l^{-3}\log^{18}(2l)$，$l=\operatorname{dist}(i,U)$。

两种比较均有相应的局部磁化高矩。按同一求和对 $G_X$ 得次行。注意次行中从 $U$ 外重抽是必需的，若把实际的 $Z$ 硬端一直留到 $Z$ 附近，该处不再有 (6) 的半径小量。

## 两次条件分解

对测度值协方差写
$$
 \begin{aligned}
    \operatorname{Cov}_\lambda(p_X,p_Z)
       ={}& E\,\operatorname{Cov}(p_X,p_Z\mid a_U)\\
         &+ E\,\operatorname{Cov}(E_U p_X,p_Z\mid a_V)
                         +\operatorname{Cov}(E_U p_X,E_V p_Z).
 \end{aligned}                                                      \tag{8}
$$
第一行给定 $a_U$ 后，(3) 的 $X$ 端不再有半径改动项，故由 (2) 及 (5) 首行控制。第二行的条件项反过来把 $Z$ 当成 (2) 的第一端。对 $E_U p_X$，在两份有序的 $a_U$ 上，先有序耦合两份以 $U$ 为条件的余表，再用 (3)，可取 $G=E_U G_X$，同样只多 $X$ 处半径的改动次数。因此用 (5) 次行。最后两份边缘核分别只读 $U,V$ 的半径，故由[隔开两盒表的变差](../shield/radial.md#结论)及信息处理，末项至多为 $C R^{-1/2+\eta}$。由此证 (1)。

## 间距较小的薄片

若只有最小间距 $s$ 而外径上界为 $CR$，$s\ge R^\sigma$，则减小正数 $c$ 后有
$$
      \|\lambda[p_X\otimes p_Z]-\lambda[p_X]\otimes\lambda[p_Z]\|_{\rm TV}
                          \lesssim (R/s)^C R^{-c}.                 \tag{9}
$$
只须预先取一个固定的 $\sigma$，例如 $1/2$。取宽度 $\asymp s$ 的 $U,V$，用 $O((1+R/s)^3)$ 个小盒并。厚度 $u$ 的内边层计数至多 $C(R/s)^3s^2u$ 在 $u\le s$ 时成立。故[整盒表熵的逐位置论证](../shield/radial.md#两向熵和)只多固定幂 $(R/s)^C$。在 (6)–(7) 中把近处的距离下界换成 $c's$，对 $d_i\gtrsim s$ 用宽度 $s$ 的局部盒，最坏用 $R^3$ 位置计数，仍只多固定幂。远处 $|i|>C'R$ 仍照旧。所有角图分片的好表事件可同时取。

最后，(4) 中不能直接付出振荡的指数。活动角和被动角在好表上的振荡均至多为 $D=C(1+R/s)^C$，由逐片上盖和被动换色。对 $H=H_X^P,H_X^Q$ 分别先按 $e^{tH}$ 倾斜，$t=(1+D)^{-1}$。此时 (4) 左侧相应各项至多右边相应均值差的 $C/t$ 倍。再将 $t$ 提至一，因 $H$ 单调，且 $t$ 倾斜后的条件表仍有格条件，差只增。后一格条件由 $0,1$ 两端未归一密度的几何插值，指数分别 $1-t,t$。故前述硬端及重抽比较不变，所损仅为固定幂 $(R/s)^C$。这证 (9)。
