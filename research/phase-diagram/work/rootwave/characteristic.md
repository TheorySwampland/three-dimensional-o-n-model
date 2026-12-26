# 固定化学势比例时同面两荷源的非线性变分极限

研究推导，待复核。三维最近邻单位球面，固定 $N\ge2$ 和有序逆温，记 $m=m_*(\beta)>0,\ \rho=\rho_*(\beta),\ A=m^2/\rho,\ \lambda=m/\rho$。取物理周期盒 $\mathbb T_a^3=(\mathbb R/a\mathbb Z)^3$，$\mathrm{Av}$ 为归一化积分。令 $r=a/L$，$L\to\infty$，在整格上对 $X,Y$ 平面沿第一格向加实化学势 $\mu$，$\mu/r\to u\in\mathbb R$。记 $z=X+\mathrm iY$。每点施加
$$
              r^2[p(rx)z_x+q(rx)\bar z_x],
$$
其中 $p,q$ 为物理周期盒上的连续严格正函数。写 $F_r(p,q)$ 为相对零场无偏移的每点增压除以 $r^2$，先在边长为 $2L$ 倍数的周期立方体取体极限。

## 结论

有
$$
 \boxed{\qquad
       \lim_{r\downarrow0}F_r(p,q)
        =\frac{\rho u^2}2+
              \inf_\theta\mathrm{Av}\left[
                 m(p e^\theta+q e^{-\theta})
                           +\frac{\rho}2|\nabla\theta|^2\right] .
       \qquad}                                                      \tag{1}
$$
$\theta$ 可取实光滑周期函数，也可取 $H^1$。后者先截断到含全部 $\tfrac12\log(q/p)$ 的紧区间，逐点势能和 Dirichlet 积分都不增，再作光滑逼近。极小点唯一。结论对固定有限维正源表族的参数可求任意固定阶导数。特别是同面场的慢波极限，除常数项之外全部与 $u$ 无关。这里的两种实正源对应 $X$ 上实场和 $Y$ 上纯虚场。可在正源附近解析延拓到同面实场的小扰动。

### 上界

记 (1) 的右端为 $G(p,q)$。对任一光滑 $\theta$，用逐点荷平衡把源改为 $p e^\theta,q e^{-\theta}$，各边偏移相应加上或减去 $\theta$ 的格差。所得偏移除以 $r$ 后有界且慢变。平方和平均中的交叉项为零，因为原偏移恒定。用[慢变偏移上界 (1)](fold.md)得
$$
                   \limsup F_r(p,q)\le G(p,q) .
$$

### 极限的局部导数

固定 $r$ 和周期源，体压强极限由[切边与换缝](fold.md#反射时保留的量)得到。固定格点余类的单荷均值是压强对相应系数的导数乘以一胞内格点数。极限存在，因为两类源在右半平面时配分无零点，在紧集可沿复直线用取模得到的对数实部上界及实中心下界作正规族。实中心下界用角展开先保留无场项再合并反号流即可。这里的体极限对每个 $L$ 分别取。

记读数为 $a_r^+=\langle z_x\rangle,\ a_r^-=\langle\bar z_x\rangle$。从任意 $r\to0$ 的列都可抽子列，使 $F_r$ 和 $a_r^\pm$ 同时对每份连续正表收敛。单荷在周期盒上用格点值，收敛指一致收敛到连续函数。确实，按[插入的对数收缩 (3)](insert.md#单荷的对数收缩)，$(\log a_r^+,\log a_r^-)$ 对 $(\log p,\log q)$ 在最大范数下为一倍 Lipschitz。平移表即平移读数，所以单荷对空间也有同样的连续模量。常数 $p=q=1/2$ 时读数都趋于 $m$，压强收敛到 $m+\rho u^2/2$，由[方向选择](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)及场凸性即可。于是用可分性与一致连续性同时抽取，压强差沿两张表间的线段积分。记子列极限为 $F,a^\pm$，有
$$
       d F=\mathrm{Av}\,[a^+\,d p+a^-\,d q],\qquad
             0<a^\pm,\qquad a^+a^-\le m^2\quad\text{逐点}.           \tag{2}
$$
最后一式由[局部乘积界 (2)](insert.md)及极限连续性，先在每个 $L$ 取充分大的周期即可。另有 $a^\pm(c,c)=m$，适用于每个常数 $c>0$。

以下还要对 $W=(\log a^-,\log a^+)$ 作为 $U=(\log p,\log q)$ 的函数使用
$$
             \|W(U+D)+W(U-D)-2W(U)\|_\infty
                               \le C\|D\|_\infty^2                   \tag{3}
$$
于 $\|D\|_\infty\le1$，常数与 $U$ 无关。在有限周期考察源为 $\exp(U+\zeta D)$ 的一复参数族。$|\zeta|\|D\|_\infty<\pi/2$ 时两类源实部正，因此每个单荷均值有正实部，由[定向两源锥管及稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)取对数导数即可。其对数的虚部在 $(-\pi/2,\pi/2)$，故沿实轴二阶导数模至多 $C\|D\|_\infty^2$。积分再传极限得 (3)。

## 选择增加两荷的方向

先令初始表 $p,q$ 光滑。沿 $s\ge0$ 解
$$
        \dot p_s=a^-(p_s,q_s),\qquad
        \dot q_s=a^+(p_s,q_s),\qquad (p_0,q_0)=(p,q).                \tag{4}
$$
用 $U_s=(\log p_s,\log q_s)$，即逐分量 $\dot U_s=\exp(W(U_s)-U_s)$。最大范数的局部 Lipschitz 性给局部解。任意两解的对数表距离不增，在达到最大正差的位置，$W$ 的差不超过这一正差，所以两速度之差非正，反向同理。此处及下文，紧空间上取最大值后的右上 Dini 导数可用所有取到最大值处的时间导数上界，直接由时间导数的连续性得到。与常数解 $p_s=q_s=1+ms$ 比较，得
$$
       c(1+s)\le p_s,q_s\le C(1+s),\qquad
                     c\le a^\pm(p_s,q_s)\le C .                     \tag{5}
$$
后一式用 $W$ 的收缩和常数解上的单荷 $m$。故解全程存在。

由 (2)，沿 (4) 有
$$
      \frac d{ds}F(p_s,q_s)=2\,\mathrm{Av}\,(a^+a^-)
                                  \le 2m\,\mathrm{Av}\sqrt{a^+a^-}.
$$
在 $G$ 的每个固定 $\theta$ 处，沿相同轨道的导数却至少是右端，由算术几何平均。先对任意区间积分，再取 $\theta$ 的下确界，故
$$
                       G(p_s,q_s)-F(p_s,q_s)
                   \quad\text{关于 }s\text{ 非减}.                   \tag{6}
$$

### 轨道的空间正则性

将解与自己的平移比较，$\|U_s(\cdot+v)-U_s\|_\infty\le C|v|$。对中心二阶差 $\Delta_v^2$，令 $D_s=\|\Delta_v^2 U_s\|_\infty$。由 (3) 在两份平移表的中点使用，再对中点与原表使用一倍 Lipschitz 界，得
$$
                    \|\Delta_v^2 W(U_s)\|_\infty\le D_s+C|v|^2 .
$$
这里 $W$ 与平移对易。取 $D_s$ 的带符号极大处，$\Delta_v^2(W-U_s)$ 乘该符号后至多为 $C|v|^2$。指数的二阶差等于中心值乘指数内函数的二阶差再加 $O(|v|^2)$ 乘中心值，因为一阶差有前述 Lipschitz 界。该中心值 $\dot U_s$ 为 $O((1+s)^{-1})$。所以
$$
          \partial_s^+ D_s\le C|v|^2/(1+s),\qquad
                 D_s\le C|v|^2\log(2+s),
$$
$\partial_s^+$ 表示右上 Dini 导数。令
$$
                   \phi_s=\tfrac12\log(q_s/p_s).
$$
故 $\|\nabla\phi_s\|_\infty\le C,\ \|\Delta\phi_s\|_\infty\le C\log(2+s)$，按弱导数理解。后一式可先对任意光滑卷积使用差分界，再传分布极限。

## 强场端用未偏移的真实场

以下对任一连续正表 $p,q$，记 $B=2\sqrt{pq},\ \phi=\tfrac12\log(q/p)$，取任意 $0<\alpha\le\min B$。把两种源均改成 $r^2 B/2$，偏移变成齐次 $\mu$ 加 $\phi$ 的格梯度，记为 $b$。有
$$
  F(p,q)\ge m\,\mathrm{Av}\,B+\frac{\rho u^2}2
      +\frac{\rho}2\sum_k
           \frac{\lambda\alpha |k|^2}{\lambda\alpha+|k|^2}
                                      |\widehat\phi(k)|^2 .          \tag{7}
$$
求和频率为物理周期盒上的 $k\in(2\pi/a)\mathbb Z^3$，使用平均归一的 Fourier 系数。

为证 (7)，给定全部平面外坐标 $w$，记条件圆周图在场强 $r^2 B$ 下的偏移对数增量为 $G_w(b;B)$。场腿用角零的外部标签。由[条件角图的偏移单调性 (2)](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，有 $G_w(b;B)\ge G_w(b;\alpha)$，逐条增加场腿即可。于是在**无偏移、齐次实场 $r^2\alpha X$** 的真实自旋律下使用 Jensen，得有限周期的下界
$$
     F_r(p,q)\ge F_r(\alpha/2,\alpha/2)
       +M(0,r^2\alpha)\,\mathrm{Av}(B-\alpha)
       +\frac1{r^2V}\,\mathbb E_{0,r^2\alpha}G_w(b;\alpha).
$$
这里所有右端读数取同一有限周期。条件增量至少是偏移方向零点方差的一半，按[整数流比较 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)。条件均值逐表为零，故再平均给真实角流方差。在此齐次背景下，$\phi$ 的格梯度可挪到场腿。与恒偏移的交叉项因平移不变及常量场角无效而消失。恒偏移贡献在体极限后为 $\rho(r^2\alpha)\mu^2/(2r^2)\to\rho u^2/2$。梯度部分若 $\phi$ 为三角多项式，则在体极限后为
$$
      \frac\alpha2\sum_k
          [M(0,r^2\alpha)-r^2\alpha\widehat T_{0,r^2\alpha}(rk)]
                                           |\widehat\phi(k)|^2 .
$$
由[正场横向谱](../thermal/correction.md#结论)，方括号趋于 $m |k|^2/(\lambda\alpha+|k|^2)$。一般连续 $\phi$ 可用一致逼近，因为此二次型由 $\alpha\|\phi\|_\infty^2/2$ 控制，使用非负角流方差和无偏移时横向自旋协方差半正定即可。场的其余两项极限为 $m\,\mathrm{Av}\,B$。这证明了 (7)。

用 (7) 于轨道 $(p_s,q_s)$，取 $\alpha=c(1+s)$ 满足 (5) 的要求。$G(p_s,q_s)$ 则在 $\theta=\phi_s$ 取上界。于是
$$
        0\le G(p_s,q_s)-F(p_s,q_s)
           \le\frac{\rho}{2\lambda\alpha}\,
                          \mathrm{Av}|\Delta\phi_s|^2
           \le C\frac{\log^2(2+s)}{1+s}.
$$
与 (6) 合用即知 $G=F$ 于初始表。由连续性或一致光滑逼近推广到全部连续正表。对 $G$ 的连续性可用前述极小点的截断。子列极限唯一即证 (1)。

## 参数导数

对固定有限维的连续源方向，把基表在正实域局部作复扰动。在小复多圆盘内两种源的实部保持正，有限周期的对数增量按 $r^2 V$ 除后实部有一致上界。事实上平面角展开允许把全部场系数的模放大到 $C r^2$，再由齐次偏移实场的单点导数界及 $g(\mu)=O(\mu^2)$ 即得，也可直接对偏移取模用 $\cosh\mu-1=O(r^2)$。在实中心有相应下界。缩圆盘用正规族及实开集的唯一性即得导数结论。

特别地极小点 $\theta$ 的一阶变分给 $a^+=m e^\theta,\ a^-=m e^{-\theta}$，这里以 $p$ 的导数对应正荷。因而局部单荷读数本身一致收敛，(2) 的乘积界在这个极限中逐点饱和。对 $p=e^f/2,\ q=e^{-f}/2$ 的小实波，(1) 的被积势能是 $m\cosh(f+\theta)$，二阶即给[倾斜平面内的横向谱](active.md#倾斜平面内横向谱的三维极限)的周期波版本。
