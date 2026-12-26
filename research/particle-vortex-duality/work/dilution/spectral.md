# 真实连续点单极的整条质量带

**研究定理，推导待复核。** 取原 GG 的[连续单侧真空或热压强可微点](../current/unique.md#结论)。正整数 $k$ 的逐点定标单极二点记为 $S_k(D)$，两端空间位置相同、物理时间相隔 $D>0$。使用[点词反射空间](../current/visible.md#点词与谱底)和[点单极整体旋转](../radial/rotation.md#结论)，后者依赖直管重构及正历史比较。以下能量用物理时间的转移生成元，区别于磁径向伸缩生成元。

## 谱读数

把正端置于离反射面 $D/2$ 处，位置为零，除以 $\sqrt{S_k(D)}$，得到单位向量。其时间能量 $E$ 和二维空间动量 $P$ 的联合谱概率记为 $\Pr_{k,D}$，不变质量记为 $m=(E^2-|P|^2)^{1/2}$。它们都是这份点向量中的谱读数，不要求存在孤立粒子。

取 $M(t)=M_{A,1}(t)$ 为[单位反荷对的距离费用](smooth.md)，本文 $t>0$ 是距离变量，模型质量参数固定。记 $h=h_*$ 为物理平台半宽。对 $T>0$ 固定，$D=T\sqrt k$，$k\to\infty$，有速度 $k^{3/2}$ 的好大偏差，质量 $m/k$ 的率为
$$
     \boxed{\qquad
        I_T(x)=T x-M(T)+\sup_{t>0}\{M(t)-t x\} .
     \qquad}                                                       \tag{1}
$$
$E/k$ 有完全相同的好率。$I_T$ 在 $(h,\infty)$ 有限，在 $h$ 以下为无穷，唯一的零为 $M'(T)$。联合 $(E/k,P/k)$ 的好率为
$$
 \boxed{\qquad
     J_T(y,p)=I_T(x)+T(y-x),\qquad x=\sqrt{y^2-|p|^2},\
                                                    y\ge |p|  .
 \qquad}                                                           \tag{2}
$$
锥外取无穷。$m/k$ 和 $E/k$ 都指数集中到 $M'(T)$，$P/k$ 集中到零，全部固定阶矩也收敛。每个 $x>h$ 都能在适当的 $T$ 被检出。这不保证任一固定 $k$ 的谱已覆盖整条质量半轴。

## 只用分离点的正谱

由时间转移与两维空间平移的交换，对每个 $k$ 存在正测度 $\nu_k$，使
$$
       S_k\big(\sqrt{D^2+|z|^2}\big)=
                \int e^{-D E+i z\cdot P}\,d\nu_k(E,P),
           \qquad D>0,\quad z\in\mathbb R^2.                       \tag{3}
$$
确实对固定 $D$ 右边用 $\Pr_{k,D}$ 乘 $S_k(D)$，增加时间时同一测度乘对应负指数，由此可去掉热权。左边已用整体旋转。$\nu_k$ 支在 $E\ge0$，每个严格正时间的 Laplace 积分都有限，不要求 $\nu_k$ 在无穷远只有多项式增长。

为交代壳坐标的归一，在 (3) 上作 $D\partial_{z_j}-z_j\partial_D$，由径向性得到
$$
           \partial_E(P_j\nu_k)+\partial_{P_j}(E\nu_k)=0
                                                        \qquad(j=1,2)
$$
的分布等式。这里先选空间动量紧支光滑测试，对 $E$ 的 Laplace 变换在右半平面解析，且在正实轴恒零。沿任一竖线作 Fourier 反演即得。故测度沿两个提升流不变，用紧支光滑函数沿流微分即可。空间动量模若大于能量，可用旋转后的一次提升将能量推到负轴，所以支撑在正锥中。

在锥上除原点以外用 $(m,P)$ 坐标。令 $E=\sqrt{m^2+|P|^2}$，则
$$
             d\nu_k=a_k\delta_0+
                      d\sigma_k(m)\frac{d^2P}{2\pi E},\qquad a_k\ge0 .
                                                                    \tag{4}
$$
确实取 $\chi(E^2-|P|^2) f(P)$ 作测试，提升导数落在 $f$ 上给 $E\partial_{P_j} f$。可先使 $f$ 避开 $P=0$，并用在所读锥段恒一的能量截断。于是 $E\,d\nu_k$ 对 $P$ 的导数为零，在连通的穿孔平面上给 Lebesgue 测度。系数是 $m$ 的非负测度，由任选一份支在该平面上的单位积分非负 $f$ 提取即可。$\chi$ 避开零时可用全部 $f$，故 $m>0$ 上没有额外的 $P=0$ 项。只剩原点单列。

因为 $d^2P/E=dE\,d\theta$，(4) 给
$$
       S_k(D)=a_k+D^{-1}\int e^{-Dm}\,d\sigma_k(m).
$$
在第二部分，给定 $m$ 后 $E-m$ 是参数 $D$ 的指数变量，动量方向是独立均匀角。第一部分在 $\Pr_{k,D}$ 中有质量 $a_k/S_k(D)$。因此对每个 $\tau<D$，
$$
 \begin{aligned}
   \mathbb E_{k,D} e^{\tau E}&= S_k(D-\tau)/S_k(D),\\
   \mathbb E_{k,D} e^{\tau m}&=
      \frac{a_k+(1-\tau/D)(S_k(D-\tau)-a_k)}{S_k(D)} .
 \end{aligned}                                                     \tag{5}
$$
两者之比在 $1$ 和 $1-\tau/D$ 之间。

## 任意质量带的下界

在[单点大磁荷结论 (1)](../match/pointlaw.md#取极限的次序)取 $L=\sqrt k$，允许每个 $k$ 已先取相应连续点单极，见[逐点定标式](../determinant/absolute.md#结论)。对固定 $T,t>0$，
$$
    \lim_{k\to\infty} k^{-3/2}
           \log\frac{S_k(t\sqrt k)}{S_k(T\sqrt k)}=M(T)-M(t).
                                                                    \tag{6}
$$
两端用的整数荷为同一个 $k$，所有逐点因子消去。也可对任一 $k$ 的有限个分离读数选择足够准确的格距对角列，再直接用单点大荷结论。

记 $s=k^{3/2}$，$X=m/k$ 或 $E/k$，由 (5)–(6) 对 $\theta<T$ 有
$$
       \lim s^{-1}\log\mathbb E_{k,D}\exp(s\theta X)
                 = M(T)-M(T-\theta)=:\Lambda_T(\theta).
                                                                    \tag{7}
$$
右边在整个开区间连续可微，导数像包含 $(h,\infty)$，见[距离费用的正则性](smooth.md#结论)。勒让德变换就是 (1)，在 $x>h$ 取到上确界。$x<h$ 时用 $M(t)/t\to h$ 得无穷。$I_T$ 是下半连续凸函数，故 $I_T(h)=\lim_{x\downarrow h}I_T(x)$，允许为无穷。唯一零由 $\theta=0$ 处的可微性给出。

补足概率论步骤。一个固定正 $\theta<T$ 给指数紧性。用各点所需的有限 $\theta$ 作 Markov 估计，在紧集上取有限覆盖，得到闭集上界，率的次水平集也有界。给定 $x>h$，选 $\theta$ 使 $\Lambda'_T(\theta)=x$。按 $\exp(s\theta X)$ 正规化倾斜。在倾斜下用 $\theta\pm\epsilon$ 两次估计，由可微性知任一 $x$ 邻域的补集有严格负的上指数。还原倾斜，取半径趋零，得到开集下界 $-I_T(x)$。端点 $h$ 由右逼近。这一证明也适用于先后取限，只需 (7) 的上下极限按同一次序给相同值。

## 从质量到动量

给一个通用的换算。令 $s\to\infty$ 为大偏差速度，$X=Dm/s$ 已有好大偏差，率 $I$ 的有限域包含 $(b,\infty)$、包含于 $[b,\infty)$，其中 $b\ge0$，且 $I(b)$ 为右极限。则 $(Y,Q)=(DE/s,DP/s)$ 的好率为
$$
 \mathcal J(y,q)= I(x)+y-x,\qquad
                   x=\sqrt{y^2-|q|^2},\quad y\ge |q|,              \tag{8}
$$
在锥外取无穷。这只用 (4)。非原点部分恰是 $X$ 的子概率、独立的参数 $s$ 的指数变量 $Z$、独立的均匀单位向量 $\omega$ 经
$$
                  (X,Z,\omega)\mapsto
                   (X+Z,\sqrt{Z(2X+Z)}\,\omega)
$$
的像。把子概率放大为 $X$ 的全概率，由乘积上界和连续映射得上界，原点部分受 $\Pr(X=0)$ 控制，亦满足。乘积上界在紧集上由有限矩形覆盖即得，紧集外由前两坐标的指数紧性控制。开集下界先看 $x>b$，取相应乘积邻域，第一坐标避开 $0$，所以子概率与全概率相同，另外两项的下指数合计至少 $-(y-x)$。$x=b$ 从右侧逼近，保持 $Z$ 和 $\omega$ 不变即可。应用到 $D=T\sqrt k$ 时，先用 $I(x)=I_T(x/T)$，再把 $Y,Q$ 同除以 $T$，就是 (2)。

最后 $|P|\le E$，(7) 取正参数还控制所有固定阶矩的尾部，故得到所述矩收敛。

## 不除以二点的能带

沿用 (4)。令 $\tau_k$ 为将 $\nu_k$ 按 $E/k$ 投影的测度，$\zeta_k$ 为将 $\sigma_k$ 按 $m/k$ 投影后再加 $a_k\delta_0$。两者在紧集上有限。记 $\Theta$ 为[绝对点费用](../determinant/absolute.md#结论)中单位荷和负单位荷的两个 $\Theta$ 之和，置
$$
                  B(x)=\Theta+\sup_{r>0}\{M(r)-rx\}.
$$
任取 $\xi_k=\tau_k$ 或 $\zeta_k$，紧集 $K$ 和开集 $O$ 满足
$$
     \limsup k^{-3/2}\log \xi_k(K)\le-\inf_K B,\qquad
     \liminf k^{-3/2}\log \xi_k(O)\ge-\inf_O B .                   \tag{9}
$$
确实按 $D=T\sqrt k$ 倾斜回去会乘 $\exp(k^{3/2}T x) S_k(D)$。第二份测度对 (4) 的非原点部分还多乘 $D$，与原点一起只差次指数因子。用紧集上的有限覆盖和单点邻域下界，结合 $k^{-3/2}\log S_k(D)\to -M(T)-\Theta$ 即得。特别地对任意 $x>h$，
$$
                  \lim k^{-3/2}\log \xi_k([0,x])=-B(x)
$$
由 $B$ 非增且在 $(h,\infty)$ 连续。并且 $M(T)+\Theta=\inf_{x\ge h}\{B(x)+Tx\}$，可用 $x=M'(T)$ 取等。

记 $q=(4\pi C)^{-1}$、$\alpha=\eta(3/2)/(4\pi)$、$\lambda=\sqrt{4\pi}\alpha$，$P(V_1)$ 和 $c(1)$ 用[单位分离偶极的行列式](../determinant/field.md#结论)。则
$$
    B(x)=-2\sqrt{qx}-\alpha\log x+
             \alpha\log q+\lambda P(V_1)+2 c(1)+o(1)
                                         \qquad(x\to\infty).      \tag{10}
$$
确实[点簇压缩](../localcost/collapse.md#结论)给 $M(r)+\Theta=-q/r+2\alpha\log r+\lambda P(V_1)+2c(1)+o(1)$。最优 $r$ 满足 $M'(r)=x$，故 $r\sim\sqrt{q/x}$，见[距离导数](smooth.md#回到距离)。对 $-q/r-rx$ 用最大值上界和 $r=\sqrt{q/x}$ 下界，两边的对数项相差 $o(1)$。式 (10) 的质量参数完全消去，先送荷量再送归一的能量或质量上限。
