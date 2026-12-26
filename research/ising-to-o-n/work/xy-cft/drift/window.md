# 稀疏改边的内盒平滑，显式损失

**研究推导，待复核。** 在[分层开缝](../arm/shell.md)中保留层数、位移和导数的依赖。取三维最近邻 $\beta_\chi$ 自由 XY。固定 $M\ge1,\ C_0\ge1,\ D>0$，设
$$
 \begin{gathered}
    N=2+\log R,\qquad E=2+Y_{\lceil R^{M+4}\rceil},\qquad
    Z=\sqrt N+\log E,\qquad Z=o(N),\\
    Y_t=\sum_{x\in Q_t}\langle z_0^2\bar z_x^2\rangle .
 \end{gathered}
$$
只须所选 $R$ 满足以上条件。在全格中有限改边，$J_e=\beta_\chi-b_e,\ 0\le b_e\le\beta_\chi$。固定最近邻边的任一端作代表点。对集合 $U$ 记 $b(U)$ 为代表点在其中的 $b_e$ 之和。给定 $1\le h\le R^M$，设所有非零改动的代表点及两个普通端 $y,z$ 都在 $Q_{R^M}\setminus Q_h$。对任意 $1\le w\le s$ 假设
$$
 \begin{array}{ll}
       b(U)\le e^{C_0 Z} w\sqrt s
           & U\text{ 是边长 }w,s,s\text{ 的坐标长方体},\\
       b(U)\le e^{C_0 Z} w^{3/2}
           & U\text{ 是宽 }w\text{ 的坐标管道}.
 \end{array}                                                       \tag{1}
$$
则
$$
  \boxed{\qquad
        H_J(0):=\langle z_0^2\bar z_y\bar z_z\rangle_J
             \le e^{C Z} h^{-3/2} [G^J(y,z)+R^{-D}].
  \qquad}                                                        \tag{2}
$$
$C$ 只依赖 $M,C_0,D$ 及模型。允许 $y=z$。与分层开缝的主要差别在于，所作位移比插值所用平面余隙再小一个固定幂。逆序外推时，对误差绝对值的负对数每个分量只需损失固定倍数。

## 参数与局部取值

置
$$
     a=10^{-7},\quad \tau=10^{-10},\quad
     \lambda=e^{-B Z},\quad \mu=\lambda^{1+a},\quad L=\lambda^{-a}.
$$
$B$ 为只依赖固定数据的充分大常数。记 $l=\log(1/\lambda)$。有 $\lambda^{-1}=R^{o(1)}$。取
$$
     J_*=\left\lceil\log(R^M/h)/\log L\right\rceil,\qquad
     S=18(J_*+1).
$$
考虑 $S$ 个标量位移，$k\le C_D(1+N/l)$ 次导数，常数 $C_D$ 可预先任意固定。因 $N\le Z^2$，
$$
     S\le36+18M l/(aB^2),\qquad
     2^S,\ (512/a)^S,\ e^{C_0 Z}\le\lambda^{-\tau}                 \tag{3}
$$
在先取 $B$ 充分大、后取 $R$ 充分大时成立。任一固定次幂的 $N,S,k$ 亦不超过 $\lambda^{-\tau}$。

若 $h\le \lambda^{-1000}$，直接用[普通单访](../../large-charge/twotrail.md#单点次数与访问概率)的 $H_J(0)\le G^J(y,z)$。以下设 $h>\lambda^{-1000}$。取
$$
    d=\lfloor \lambda^{10} h\rfloor,\qquad m=\lfloor \lambda^{-100}\rfloor .
$$
在 $[-d,d]$ 整数点上的次数至多 $m$ 的实多项式空间，用计数内积，令 $g$ 为在零点取值的代表，向外延零。由 Markov 多项式不等式，每个实点的取值泛函范数至多 $C m/\sqrt d$。事实上在最大值附近长 $c d/m^2$ 的一侧区间中多项式模至少为该最大值一半。故
$$
       \|g\|_\infty\le C m^2/d,\qquad \|g\|_1\le C m^2 .
$$
对坐标轴 $e$ 和 $p\in Q_d$ 令
$$
       W=z_p^2-\sum_n g(n)z_{p+ne}^2,\qquad
       \mathcal D(J)=\langle W\bar z_y\bar z_z\rangle_J.
$$
下证 $\mathcal D(J)$ 可达 $O(R^{-D-10M-10})$。

## 在原格上留出带

允许再有至多 $k$ 枚代表点位于 $Q_{R^M}\setminus Q_h$ 的能量读数，与 $0,y,z$ 合称旧点。按[六向移动](../arm/shell.md#分层移动与应当留空的位置)取 $u=hL^j$，$j=J_*,\ldots,0$，每层依次用六个带号坐标方向 $n$。在当前坐标取高度 $t\in[u/2,3u/4]$ 的整数切口，把 $n\cdot x>t$ 一侧的代表点连同所属键刚性平移。位移沿正法向及另两坐标轴正方向的三个分量各为 $[\mu u,2\mu u]$ 中的整数。全部完成后加一张法向 $e$ 的终面，高度为零，不再移动。局部 $W$ 始终不动，普通外腿与能量读数按所在一侧移动。

对每次操作之前已移动或未移动的所有二元历史分别处理。记 $s$ 为该历史首次移动时的层半径，若尚未移动则取 $s=u$。所有外点在终面前都已移动一次以上，因为半径 $h$ 的六次切口已将未动点限在 $Q_h$。设 $V$ 为这段历史中已经发生的位移之和，置
$$
 \begin{gathered}
       D_*=\max(u,\mu s),\qquad c=t-n\cdot V,\\
       \mathcal S=\{x\in Q_{2Ls}: |n\cdot x-c|\le 4\lambda D_*\}.
 \end{gathered}                                                     \tag{4}
$$
在终面处取 $t=u=0$。所用 $Q_{2Ls}$ 覆盖这段历史的原位置，因为未曾移动即留在上一整层六个切口之间。

可以选择切口和位移，使各带都满足
$$
       |c|\le C D_*,\qquad
       |n\cdot A-c|\ge\lambda^{10\tau}D_*
                       \qquad(A\text{ 为任一旧点}).                \tag{5}
$$
首式用 $|V|\le C\mu s$。所有整数选择独立均匀作出。$D_*=u$ 时对 $t$ 条件求和，否则对首次实际移动沿第 $n$ 轴的分量条件求和。固定二元历史，不再条件于其实现，所用变量在 $c$ 中的系数均为 $\pm1$，其区间长至少 $c' D_*$。故每次失败概率至多 $C\lambda^{10\tau}$，用到 $D_*\ge\mu h$。由 (3)，旧点、操作、历史共至多 $\lambda^{-3\tau}$ 种，作并界即可。

## 已留空的图

设 $0\le b'\le b$，并且 $b'$ 在 (4) 的全部带上为零。对任一部分旧能量读数，记其乘积为 $F$，有
$$
  \left|\langle W\bar z_y\bar z_z F\rangle_{\beta_\chi-b'}\right|
                             \le \exp(-\lambda^{-80}).              \tag{6}
$$
下面细列同时依赖层数的损失。全格上写出改边的指数插入，分母始终取原位置的插入期望。每个位移分量可在已选定值左右 $c_1\lambda\mu u$ 的整数区间中改变，$c_1$ 固定充分小。对首次移动于 $s$ 的代表点，累计误差至多 $C c_1\lambda\mu s$，未移动的代表点误差为零。由 (4)–(5)，历史不变，全部代表点及其键在操作前距本步切口至少 $2\lambda D_*$。

按[留空后的反射比较](../arm/shell.md#已留空时的指数精度)，每一步把扰动按至今历史及所在侧分组。同组内刚性平移，组的强度和至多 $C\lambda^{-\tau}(Ls)^{3/2}$，见 (1)。两不同组间距至少 $c_2\lambda\mu\max(s,s')$。若被当前切口分开，由 (4) 立即得到。其余看最后一次分居两侧的操作，当时尚未移动的一组所用层半径不少于其当前的 $s$。那一步增加法向间距，后续两组平移相同。

将当前各组的负扰动指数分别用单组期望归一。单组分母的乘积不超过原位置的共同分母。对当前镜面两边的读数取反射范数，允许向镜面再移动 $\lfloor \lambda u/4\rfloor$ 步，终面则用 $\lfloor\lambda\mu h/4\rfloor$。镜像组也服从上述距离界。[分离负扰动 (4)](../arm/slit.md#分离的负边扰动)的证明给每对组的对数费用上界
$$
 C E \lambda^{-2\tau} L^3 (ss')^{3/2}
               (\lambda\mu\max(s,s'))^{-3}.
$$
确实对数中的逐边混合导数由[能量协方差 (4)](../arm/even.md#三维格的最近位置界)至多为 $C E$ 乘距离的负三次幂。组数至多 $2^{S+1}$，能量读数模至多一。因此两侧反射范数之积至多 $\exp(\lambda^{-12})$，可包括 $W$ 的 $1+\|g\|_1$ 费用。

全部位移都在目标区间内时，在终面对 $W$ 用[同层乘子与传递](../arm/shell.md#已留空时的指数精度)。以 $z_{p+ne}^2$ 替换 $W$ 的读数在 $|n|\le c_3\lambda\mu h$ 有模至多 $\exp(\lambda^{-12})$ 的全纯插值。因为 $p$ 的法距至多 $d$，两侧均有足够传递步数。截 Taylor 级数至 $m$ 阶并用 $g$ 的取值性质，误差至多为
$$
   C(1+\|g\|_1)\exp(\lambda^{-12})
                [d/(c_3\lambda\mu h)]^{m+1}
                           \le \exp(-\lambda^{-90}).
$$

### 各分量逆序回到零

每次移动按正法向、两个切向的次序完成。已归零的后步不移动。由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)和上面的反射范数，单个分量在以零为心、半径 $c_4\lambda u$ 的复盘有上界 $\exp(\lambda^{-12})$ 的全纯插值。切向插值时此前的正法向移动增大了传递长度，先前切向位移为酉算子，参见[窄区间](../arm/shell.md#从窄区间回到零位移)。

假设目标整数区间中的界为 $\exp(-A)$，$\lambda^{-80}\le A\le\lambda^{-90}$。取 $n=\lfloor A/(64l)\rfloor$ 个近乎等距的整数节点，间距至少 $c_5\lambda\mu u/n$，由 $h>\lambda^{-1000}$ 可行。Lagrange 取值至零的系数绝对和至多 $(C/\lambda)^n$，因为第 $i$ 个节点的分母至少为
$$
      (c_5\lambda\mu u/n)^{n-1}(i-1)!(n-i)!,
$$
而分子至多 $(3\mu u)^{n-1}$。在半径 $c_4\lambda u/2$ 的圆上计算插值余项。零点的读数至多为
$$
 \begin{aligned}
   (C/\lambda)^n e^{-A}
       +C\exp(\lambda^{-12})(C\mu/\lambda)^n
          &\le e^{-A/2}+C\exp(\lambda^{-12}-a n l/2)\\
          &\le \exp(-a A/512).
 \end{aligned}
$$
因此每次只须将 $A$ 乘 $a/512$。由 (3) 可以逆序走完 $S$ 次，得到 (6)。

## 留空以前的图

按[逐次开缝](../arm/slit.md#逐次开缝)展开 $\mathcal D(J)$。给定此前已有的 $j<k$ 枚导数键，以它们为旧点的一部分重新选带。在这些带的并上恢复全部扰动。恢复后 $j$ 阶混合导数按矩展开，每项中有一份 (6)，其余矩模至多一，共计至多 $[C(k+1)]^{C(k+1)}$ 倍。
恢复前后的差沿直线积分一次，增加一枚在本层某带中的导数键，其系数至多 $b_e$。因 $k=O(1+N/l)$，全部未及 $k$ 阶的误差即使按 $R^{C_M k}$ 支付键选择也至多 $\exp(-\lambda^{-70})$。

第 $k$ 阶余项的键代表点记为 $A_i$，各用带的参数为 $D_i,s_i,n_i,c_i$。令
$$
   d_i=1\vee \min_{P\in\{0,y,z\}\cup\{A_j:j\ne i\}}
                                 |A_i-P|_\infty .
$$
由 (4)、(5)，有
$$
  c' D_i\le |n_i\cdot A_i|\le C D_i,\qquad
     \operatorname{dist}_\infty(A_i,\{0,y,z,A_1,\ldots,A_{i-1}\})
                                   \ge c'D_i,\quad c'=\lambda^{11\tau}.
                                                                    \tag{7}
$$
特别，$|A_i|_\infty\gg d$。所以在最近距离中将零换成 $W$ 中任一位置，至多损失常数倍。[任意阶边响应 (2)](response.md#三维的显式损失)舍去活动点的距离因子，给第 $k$ 阶导数界
$$
             C\lambda^{-200-3\tau k}\prod_i d_i^{-3/2}.             \tag{8}
$$
这里用 $E^{1/2}\le \lambda^{-\tau}$、$\|g\|_1\le C\lambda^{-200}$，以及 $(k+1)^C\le \lambda^{-\tau}$ 对预先固定的 $C$ 成立。

### 两类位置的费用

沿用[长方体和管道](../arm/shell.md#长方体和管道)的分类。取 $c_*= \lambda^{30\tau}$。若 $d_i\ge c_* D_i$，称为第一类。给定此前全部选择、本次带的编号，在其中求和，由 (1)，
$$
       \sum b_e d_i^{-3/2}
          \le C\lambda^{1-\tau}D_i\sqrt{Ls_i}\,(c_*D_i)^{-3/2}
          \le C\lambda^{1/2-a-46\tau}
          \le\lambda^{0.49}.
$$
用了 $D_i\ge\mu s_i$。第二类取一个最近点 $A_j$，由 (7) 必有 $j>i$，且 $D_j\le d_i/c'<c_*D_i/c'$。沿此指向走下去，所有后继点到 $A_i$ 的距离至多为 $2c_*D_i$。因此后继不再使用 $n_i$ 所在的坐标轴，因为 (7) 的上界至多为 $C c_*D_i/c'<c'D_i/2$，而在该轴上的投影模至少为 $c'D_i/2$。于是每条链至多三点，终于第一类。每点直接前驱至多 $27$ 个，见同一分类中的最大范数装球。第一类至少有 $k/(1+27+27^2)=k/757$ 个。

对第二类，先只指定 $d_i$ 的二进档及 $n_j$ 所在轴。由 $|A_j|_\infty\le2Ls_j$ 和 $|A_j|_\infty\ge c'D_i/2$，
$$
       d_i\ge c'D_j\ge c'\mu s_j\ge (c')^2\mu D_i/(4L).
$$
于是本带的宽度至多 $C\lambda D_i\le \lambda^{-2a-23\tau}d_i$。另一坐标还有 $|n_j\cdot A_i|\le C D_j+d_i\lesssim d_i/c'$。在给定此前各点的条件下，当前位置落在宽至多 $C\lambda^{-2a-23\tau}d_i$ 的管道中，不必指定未来位置。故每档由 (1) 有
$$
                     \sum b_e d_i^{-3/2}\le\lambda^{-4a-50\tau}.
$$
所有分类、带的历史编号、坐标轴及二进档的选择数至多 $\lambda^{-6\tau k}$，见 (3)。每步只用已经给定的带位置作条件求和。代入 (8)，全部 $k$ 阶末项至多为
$$
         C\lambda^{-200}
            \lambda^{k(0.49/757-4a-59\tau)}
                       \le C\lambda^{-200+k/3000}.
$$
取 $k=\lceil 10^6+10^4(D+10M+20)N/l\rceil$，即得所需的 $\mathcal D(J)$ 界。

## 由三轴回到点

沿三轴望远镜，用 $\|g\|_1=R^{o(1)}$，有
$$
         H_J(0)\le C m^6 d^{-3}\sum_{p\in Q_h}H_J(p)
                                   +O(R^{-D-9M}).
$$
按[有限桥的集合矩 (3)](../../large-charge/finitebridge.md#任意集合)取 $p=\lceil N\rceil$ 阶，盒内到达次数之和的该阶矩开根至多为 $e^{C Z}h^{3/2}$。总质量为 $G^J(y,z)$，用[时间切口](../../non-gaussianity/interior/damping.md#二点和一访)或单访及 Hölder，得
$$
           \sum_{p\in Q_h}H_J(p)
                 \le e^{C Z} h^{3/2}(G^J(y,z)+R^{-D}).
$$
此处 $(G^J(y,z)+R^{-D})^{-1/\lceil N\rceil}\le e^D$，所有量可先用有限自由盒再取极限。因 $m^6 d^{-3}\lesssim e^{C Z}h^{-3}$，得到 (2)。
