# 两类荷的压强及虚参数处的几何平均

**研究推导，待复核。** 用[独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)。这里无须 W，图、温度和固定正负背景都可以变化。结论要用在[整层上任意固定词的中心化](center.md)，其要点在于局部多项式可以有零点。

## 有限表

任意有限零场铁磁球面图，固定 $N\ge2$，$z=X+\mathrm i Y$。$U_a$ 是非负窗的 $z$ 腿，$V_b$ 是非负窗的 $\bar z$ 腿，分别有标号。$Z$ 是一批固定的平衡角腿之积，$\pi Z>0$，令 $L(H)=\pi[ZH]/\pi Z$，并置
$$
 F(p,q)=L\left(\prod_a(1+p_a U_a)\prod_b(1+q_b V_b)\right),
                  \qquad G_{ab}=L(U_a V_b).
$$
每个标号在这里都只取零次或一次，允许重复位置。把全部标号分组，一组可含两种或一种符号。$F_i$ 表仅开第 $i$ 组的变量，**仍留全部背景**。对非负实参数有
$$
 \boxed{\qquad
    \left|\log F(p,q)-\sum_i\log F_i(p_i,q_i)\right|
                 \le \sum_{a,b\text{ 异组}}p_a G_{ab}q_b .
                    \qquad}                                       \tag{1}
$$
还可在有限图的局部极限上使用。这里不要求 $G$ 对称。

按[多仿射稳定性](../reconnect/exchange.md#全体标号的齐次多仿式)，$F(p,-q)$ 是实稳定多项式。等价地 $F(-\mathrm i p,-\mathrm i q)$ 实稳定，因为平衡使这两式完全相同。在任意实点，只要 $F>0$，$\log F$ 对不同标号的混合二阶导数在同号时非正，异号时非负。这来自实稳定的二变量 Rayleigh 判别。所有系数非负，$F(p,0)=F(0,q)=1$。特别
$$
          0\le\log F(p,q)\le \sum_a p_a\partial_{p_a}\log F(0,q)
                                 =\sum_{a,b}p_a G_{ab}q_b ,
                                                                    \tag{2}
$$
首个上界只须逐个开正槽，用多仿射性和同号比较。

只须看两组。写 $D=\log F$，$p,q$ 属第一组，$p',q'$ 属第二组，在另一组的标号上补零。先按正号再按负号作同号比较，
$$
 \begin{aligned}
 D(p+p',q+q')&\le D(p,q+q')+D(p',q+q')\\
              &\le D(p,q)+D(p',q')+D(p,q')+D(p',q).
 \end{aligned}
$$
反向用不同号的混合二阶导数非负，
$$
 \begin{aligned}
 D(p+p',q+q')-D(p',q+q')
       &\ge D(p+p',q)-D(p',q)\\
       &\ge D(p,q)-D(p',q).
 \end{aligned}
$$
配合 $D(p',q+q')\ge D(p',q')$，即得所需另一侧。用 (2) 上控交叉项。依次添入各组，异组点对各收一次，证毕。

## 逐对去掉别组的固定背景

对某一组保留全部可选槽，在另一组再取一对 $U,V$，还没有放入 $Z$。若 $c=L(UV)\ge c_0>0$，记 $F^{+}$ 为将 $UV$ 固定在背景后的本组多项式。对 $0\le p_a,q_b\le T$，
$$
  \left|\log F^+(p,q)-\log F(p,q)\right|
            \le C_{T,c_0}\,\varepsilon,\quad
     \varepsilon=\sum_a L(U_a V)+\sum_b L(U V_b),                  \tag{3}
$$
其中要求 $\varepsilon$ 充分小。这里 $F$ 只开本组。事实上把新对的两个参数取零和一做四项差分。每项除以 $F(p,q)$ 后由 (1) 与新对自己在该点的值相差至多 $(1+c)(e^{T\varepsilon}-1)$。差分得到 $c F^+/F$，比较 $c$ 即得。若要删去一长串别组背景，对每一对用当前还在的背景计算 (3)，故只须新槽与普通背景对之间的跨组二点费用可和。

## 虚轴上的乘积上界

单独列出以下极限步骤。序列参数为 $k\to\infty$，可只取子列。设 $P_k$ 和 $Q_k$ 为同一批变量的多项式，系数非负、常数项正，只含偶数总次，在所有变量实部为正时无零点。允许 $Q_k$ 不用其中若干变量。对每个固定 $T>0$，假定在实立方 $[0,T]$ 的乘积上
$$
       |\log P_k-\log Q_k|=o_T(k),\qquad
          |\log P_k|+|\log Q_k|\lesssim_T k .                      \tag{4}
$$
令 $\theta_k$ 为任一逐项一致有界的实参数列。则对每个固定 $\varepsilon>0$，
$$
 \boxed{\quad
 \limsup_{k\to\infty}\frac1k\left[
      \log |P_k(\mathrm i\theta_k)|-
      \int_0^{2\pi}\log
        |Q_k(\mathrm i\theta_k+\varepsilon e^{\mathrm i u}\mathbf1)|
                                      \frac{du}{2\pi}\right]\le0 .
       \quad}                                                       \tag{5}
$$
这里以零点的对数为 $-\infty$。下文仅在 $Q_k$ 是有界次数的局部因子的乘积时使用。为使 (5) 成立，另假定每个局部因子均有与 $k$ 无关的正的常数项下界、统一有界的次数、系数和变量数，因子数至多 $Ck$，每个因子本身满足同样的偶性、无零点与非负系数条件。常数乘积项只需对数为 $O(k)$。

先在实部有固定正底的复表 $x+\mathrm i y$ 上比较，$x,y$ 的坐标模一致有界。由非负系数，$|P_k|,|Q_k|$ 在任一固定复多盘上至多 $e^{Ck}$。在 $x+z y$ 上取 $k^{-1}$ 倍全纯对数，选定零位值为实数。$\Re z$ 在零附近的固定竖带内，它们的实部上界在紧集上一致，零位有界，故成正规族。由 (4)，极限在一段实区间相等，从而在 $z=\mathrm i$ 相等。实部有负的统一上界时，同时反号即可。这个论证与[高斯压强的续接](../slow/pressure.md#移入开右半平面)相同。

在 $\mathrm i\theta_k+\varepsilon e^{\mathrm i u}\mathbf1$ 的圆周上，除去 $\cos u=0$ 的两点，故有两个对数模除以 $k$ 后之差趋零。$k^{-1}\log |P_k|$ 有统一上界。为控制 $Q_k$ 的负对数，取一个局部因子 $q$，在直线 $\mathrm i\theta+z\mathbf1$ 上分解为至多固定个一次因子。根 $z_j$ 全在虚轴，因为实部严格同号的两侧均无零点。$|q(\mathrm i\theta+\mathbf1)|$ 有统一正底，由系数紧性、常数项下界和 Hurwitz 即可。每份根的比值满足
$$
        \left|\frac{\varepsilon e^{\mathrm i u}-z_j}{1-z_j}\right|
                              \ge c_\varepsilon|\cos u|.
$$
对有界根看实部，其余根看模即可。因此两对数之差除以 $k$ 有可积上界。对 $\log |P_k|$ 用次平均，再用反向 Fatou，即得 (5)。

特别若有 $k$ 个局部因子且各自复表取值模都等于 $c_k$，则
$$
               \limsup_k |P_k(\mathrm i\theta_k)|^{1/k}
                                      \le\limsup_k c_k .             \tag{6}
$$
这里 $Q_k$ 就是这 $k$ 个因子的乘积。因每项在圆周上由 $c_k+C\varepsilon$ 控制，最后送 $\varepsilon\downarrow0$。尤其当局部因子趋向零时，不必先对其倒数给界。

## 在外端附加实横场

对上面的带号乘积，允许另乘任意实横场指数 $e^H$，所用坐标均在 $X,Y$ 平面之外，$\|H\|_\infty=o(k)$。原分母 $\pi Z$ 不变。给定所有横向坐标，平面上的带号表仍有非负条件均值，故每个系数在 $e^{\pm\|H\|_\infty}$ 的因子内。$P_k$ 的偶性不变。由[留横场的稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)先将固定背景逐项微分，再对每个标签截至一次，所需实部为正时无零点仍成立。因而验证 (4) 时可先不看这份横场。这里用的是实横场，未把有号配分作为概率。
