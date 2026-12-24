# 先把反号腿送到无穷，再平均同号腿

**研究推导，待复核。** 三维最近邻零场球面模型，固定有限 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。令 $z=s^1+\mathrm i s^2$，$V(x,y)=\langle z_x\bar z_y\rangle$，$g_R=V(0,Re_1)$，$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$。先送热力学极限。取 W 下 $1<\rho<3/2$ 的一列二荷纪录，连续普通核为牛顿核。用[互离同号腿](../paint/product.md)的单点系数 $a_m$，特别
$$
          a_0=a_1=1,\qquad a_2=\alpha\lim b_R/g_R>0,\qquad
          \alpha=1/\sqrt2 .
$$
取非负非零光滑外环带窗 $f$，令 $w_R=f(\cdot/R)/V(0,f(\cdot/R))$。下文可在这列的任意进一步子列上再把可数多个固定位置的极限取齐。

## 判据

置
$$
      H_m(x_1,\ldots,x_m)=
        \lim_R\frac{\langle z_{x_1}\cdots z_{x_m}\bar z_{w_R}^{\,m}\rangle}{m!},
      \qquad D(x-y)=1-H_2(x,y).
$$
窗参数按多线性延拓。$D$ 是平移不变的半正定核，逐点非负。记它在零频的原子为 $\gamma$，即
$$
        \gamma=\lim_{l\to\infty}\frac1{|Q_l|^2}\sum_{x,y\in Q_l}D(x-y).
$$
则对任意 $m\ge2$，
$$
    \boxed{\quad
       a_m=0\quad\Longrightarrow\quad
       \gamma\ge\frac1{m-1}.
       \quad}                                                        \tag{1}
$$
若另有 $\limsup_R Rg_R>0$，则 $\gamma=0$，从而
$$
       \boxed{\qquad a_m>0\quad\text{对每个固定 }m,\qquad
           \vartheta=a_4/a_2^2>0 .\qquad}                            \tag{2}
$$
在这个附加假设下，[同图接触极限](../plateau/return.md)因而是布朗交点局部时间的严格正倍数。判据 (1) 本身允许 $R g_R\to0$，此时本页没能排除零频原子。

## 固定有限位置

固定反号源 $\bar z_{w_R}$，考察
$$
             F_R(u)=\langle \exp(z_u+\bar z_{w_R})\rangle .
$$
在零处的 $m$ 阶导数恰是 $H_m$ 在取限前的表。对非负窗，导数非负且至多为各个一阶导数之积，见[同号 Rayleigh](../reconnect/pin.md#钉点后的同号源)。各固定 $x$ 有 $V(x,w_R)\to1$，固定格移 $a$ 有 $V(x,|w_R(\cdot+a)-w_R|)\to0$，由光滑外窗平移及轴值单位的普通分离核即得。故各固定位置表都可取共同子列，$0\le H_m\le1$。把 $w_R$ 平移的误差可在负腿逐根作差，对各项用[逐对抽取](../../large-charge/labelexchange.md#多标签交换)付异号普通二点积的有限和，其中必有一项因子为上述差窗的响应。故 $H_m$ 平移不变，$H_m(x,\ldots,x)=a_m$。

任取固定位置表，还有
$$
              H_m(x_1,\ldots,x_m)=0\quad\Longleftrightarrow\quad a_m=0 .
                                                                    \tag{3}
$$
确实一枚正标签移到相邻格点，两边质量相互控制，常数只依赖 $m,N,\beta_*$。对每个确定的负端表，在[有源重数估计](../reconnect/wired.md#从出盒转到次数)中，平面净流总正荷至多 $m$，其证明不需要正标签位于同一处。按平面及其余实色展开，对任一指定边两端的总度数取固定充分大截断，保留至少一半质量。把旧正标签移到邻点，添一枚使净荷相合的平面有向边副本。边阶乘和强度只付固定常数，旧端的平面振幅幂不变，新端多二次。给定各色幂后，新端球面积分的比为 $(1+d)/(N/2+d+D'/2)$，其中 $2d$ 是原平面振幅幂，$D'$ 是原来其余实色的幂之和。这个比有固定正下界。删去新副本恢复原表。两向比较后可以按 $w_R$ 积分，再沿各条固定格路把正端全部移到零点，即得 (3)。这里沿路的常数不能随 $x_j$ 趋远使用。

由同号对数 Hessian 的[半正定性](../traceaxis/exchange.md#正交亏损的符号)，$D$ 半正定，且 $0\le D(x)\le D(0)=1-a_2$。取 Hilbert 空间向量 $e_x$ 的内积为 $D(x-y)$，平移给一组酉算子。对任意有限支撑格点概率 $u_l$，若每个固定格移 $a$ 都有 $\sum_x |u_l(x+a)-u_l(x)|\to0$，则
$$
               \sum_x u_l(x)e_x\longrightarrow e_*,
               \qquad \|e_*\|^2=\gamma ,
                                                                    \tag{4}
$$
其中 $e_*$ 是 $e_0$ 在平移不变子空间上的正交投影。事实上按这些权平均的算子都是压缩，在不变向量上为恒等，在所有平移差上趋零，而这些差张成不变子空间的正交补的稠密子空间。取盒平均给出 $\gamma$ 的定义，或用联合谱定理即得零频原子的说法。

## 一元整函数的次数

对每个固定有限支撑概率 $u$，有
$$
       F(tu)=\lim_R F_R(tu)=
              \sum_{k\ge0} H_k(u,\ldots,u)\frac{t^k}{k!}
              =e^{a t}\prod_j(1+\lambda_j t),\qquad
                 a,\lambda_j\ge0,\quad a+\sum_j\lambda_j=1 .        \tag{5}
$$
极限在复紧集上一致，系数上界已在上节给出。乘积由[非负方向的实根逼近](../../continuity/cone-source.md#平面荷的逼近系数)及[一次斜率取限](../reconnect/pin.md#单窗极限里的零点)取得。若 $a_m=0$，由 (3) 所有 $H_m$ 都为零，故 (5) 是次数至多 $m-1$ 的多项式。于是
$$
        \left\|\sum_x u(x)e_x\right\|^2
             =1-H_2(u,u)=\sum_j\lambda_j^2\ge\frac1{m-1}.
$$
取 (4) 即证 (1)。

还可将 (4) 同时提升到所有固定阶。对 (4) 中任意一列概率 $u_l$，$F(tu_l)$ 趋于同一个整函数，混合不同的这些列亦然。为证，写 $\|v\|_D^2=\sum_{x,y}v(x)v(y)D(x-y)$，对任意固定有限支撑 $p\ge0$，由[三阶符号](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)有
$$
             0\preceq-\nabla^2\log F(p)\preceq D.
$$
只需在各次使用的有限支撑上对 $F_R$ 取限。给定两个概率 $u,v$，$\partial_{u-v}\log F(0)=0$，沿零到 $p$ 的线段积分得
$|\partial_{u-v}\log F(p)|\le\|u-v\|_D\|p\|_D$。故对 $t\ge0$，
$$
      |\log F(tu)-\log F(tv)|\le t^2\|u-v\|_D .
$$
由 (4) 即得正轴上的共同极限。复紧集上一致收敛由指数主控及唯一性，混合腿先作凸组合再极化。特别当 $\gamma=0$ 时，(5) 中斜率平方和趋零，所以该整函数就是 $e^t$，每个固定阶的混合导数均趋一。

## 普通振幅有正上极限时

此时 $R g_R$ 在所用牛顿列上有严格正极限。确实，[遍历态的红外涨落](../../continuity/ergodic.md#结论)给任一非零非负光滑磁窗在 $R^{-5/2}$ 权下的方差全列收敛，而沿所用二荷纪录，方差还等于 $R g_R$ 乘一个趋于严格正数的因子。后者由普通磁二点的窗极限得到。

取内半径 $r$ 与外半径 $R$ 都在上述共同列上，$R/r\to\infty$。则 $R g_R/(r g_r)\to1$ 且 $b_R/g_R$ 与 $b_r/g_r$ 之比趋一。令 $l\ge0$ 为光滑紧支概率密度，$u_r(x)=l(x/r)/\sum_y l(y/r)$。由[两条远桥的相对质量 (2)](../arrival/square.md#结论)的光滑外窗版，
$$
                 \frac12\left\langle z_{u_r}^2\bar z_{w_R}^2\right\rangle
                         \longrightarrow1 .                          \tag{6}
$$
核对单位时，内磁窗权为 $l(\cdot/r)/(r^3\sqrt{g_r})$，每根外腿分母 $V(0,w_R)/\sqrt{g_r}=1/\sqrt{g_r}$ 正好消去这项普通磁单位，而 $r^{-3}\sum l(y/r)\to1$。

对每个 $r$ 先把 $R$ 选得足够大，使 (6) 左边与 $H_2(u_r,u_r)$ 相差至多 $1/r$，且 $R\ge r^2$。因此 $H_2(u_r,u_r)\to1$。此处先固定 $r$ 时 $u_r$ 支撑有限，实际移动正端的代价不要求随 $r$ 一致。用 (4) 即得 $\gamma=0$，证明 (2)。
