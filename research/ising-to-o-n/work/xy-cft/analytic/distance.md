# 在精确边际弧上比较同参场的横向误差

**条件推导，待复核。** 取[秩一的解析不动弧](selection.md)的非退化情形。记原格方差单位场律为 $\mu_t$，实速度为 $v$，$w=|v|$，$Y,Z_t$ 仍表示[修正表及未修正表](drift.md#结论)。以下只用一条实际访问中从 $P$ 到另一不动场的非退化子弧。允许访问时间顺序相反。对不动弧写
$$
           Z(Q(s))=\mathcal Z(s),\qquad
          \mathcal Z'=\mathcal U(\mathcal Z),\qquad
                         D(\mathcal Z)=0 .                          \tag{1}
$$
取[反射表](pair.md#正定的有限反射表)中的一枚固定线性读数 $x$，使 $x(B(Q(s)))$ 导数在所取弧上有共同正下界。必要时缩小弧并改变符号。

## 同一参数及中央区间

按[单个实零点的估计](../comparison/stop.md#结论)，在任意固定的内部子弧上，可将实段取为同号、非零速度的段。以
$$
                         dq=v(t)\,dt
$$
作为有向参数，正反都可。由[原格与解析解的比较](selection.md#有限阶与全退化)，平移原点后，任一严格内部的固定闭区间 $I$ 最终都在值域内，且 $Y(t(q))\to\mathcal Z(q)$、$B_{t(q)}\to B(Q(q))$ 一致。可将 $I$ 稍放大仍有这些性质。其上 $\sup a\to0$。以下在 $I$ 中估计，所有与端点的正余量都在稍大的区间中保留。

先有
$$
                      \sigma(t)\le C_K w(t)^K
                              \quad\text{对每个固定 }K.             \tag{2}
$$
为此只需 $w(t)> p(t)^{-7}$，其中 $p(t)=h_I^{\rm time}(t)$ 表到原始实段两端的较小距离。为避免混淆，此处 $I$ 是参数区间，$h_I^{\rm time}$ 一律用产生 $\sigma$ 的原始时间区间。将两端删至深度 $H\to\infty$，在保留段用[标量引理](../comparison/stop.md#朝近端估计)的 $p=H+\min(t-l-H,r-H-t)$。若有 $w(t)\le p(t)^{-7}$，该引理 (4) 直接从此时刻向近端给出一侧总位移 $O(H^{-6})$，条件为相应增长率不超过 $1/p(t)$。若增长率较大，向另一侧先走稳定段，再由同文[相反方向](../comparison/stop.md#在另一方向先走稳定段)给同一结论。两种论证的起值上界都是 $C_0p^{-7}$，不要求严格为零。与 $I$ 两侧尚有固定正的速度积分矛盾。$p(t)\le t$，故 (2) 成立。

令 $s(t)$ 由
$$
                     x(B(Q(s(t))))=x(B_t)
$$
唯一给出。对任意预设的固定参数余量 $0<\eta<\eta_*$，置
$$
    d_\eta(t,Q)=\|Z_t-Z(Q)\|_\eta
               +\sum_{\epsilon=-1,0,1}
                          \|B_{t+\epsilon c}-B(Q)\|,\qquad
    \delta(t)=d_\eta(t,Q(s(t))) .
$$
则 $\delta\to0$ 一致，且
$$
            w(t)\le C\delta(t),\qquad
            \delta(t)\le C\inf_{s}d_\eta(t,Q(s)).                  \tag{3}
$$
首式用[两尺度强检测 (6)](pair.md#配对和速度的解析读出)及 (2)。第二式用 $|s(t)-s|\le C\|B_t-B(Q(s))\|$ 与 (1) 的局部 Lipschitz 性。故同参和在这条弧上取最近点可互换常数。

## 相对传递和根的大小

对任意 $\eta<\eta'<\eta_*$，可把 (2) 中的真实表方程所需空间损失全安排在 $\eta$ 与 $\eta'$ 之间，必要时预先再取小 $\nu$。有固定 $h_0>0$，对所有 $q_0\in I$，$t_0=t(q_0)$，$\delta_0=\delta(t_0)$，在 $|q-q_0|\le h_0$ 上有
$$
 \boxed{\begin{aligned}
     |v(t(q))|+
       \|Y(t(q))-\mathcal Z(s(t_0)+q-q_0)\|_{\eta'}
                                       &\le C\delta_0 ,\\
     |D(Y(t_0))|                       &\le C\sqrt{w(t_0)\delta_0}.
 \end{aligned}}                                                    \tag{4}
$$
此外在 $|q-q_0|\le c_2\sqrt{w(t_0)/\delta_0}$，速度模位于 $[w(t_0)/2,2w(t_0)]$。$c_2>0$ 固定小。

事实上由 (2)，在 $q$ 参数中[真实表方程](drift.md#结论)成为
$$
                  Y_q=\mathcal U(Y)+O(w),\qquad
                  v_q=-D(Y)+O(w).                                  \tag{5}
$$
首式按数表范数读取，取损失严格小于 $\eta'-\eta$。由[短段比较 (2)](selection.md#小长度比较)，首行的数表差至多 $C(\delta_0+h_0\sup w)$，因为初端修正只有 $O(w(t_0))$。由 $D(\mathcal Z)=0$，第二式积分给
$$
                 \sup w\le w(t_0)+C h_0(\delta_0+\sup w).
$$
缩小 $h_0$ 即得第一行。以上比较也可以在 $\eta'$ 之前的一层先完成，供下一次微分使用。

对 $D(Y)$ 求导。$DD(Y)\mathcal U(Y)$ 在 (1) 的真弧上为零，在稍大参数空间对数表局部 Lipschitz。由第一行和 (5)，
$$
                         |\partial_q D(Y)|\le C\delta_0 .
$$
故对 $|\tau|\le h_0$，
$$
       v(t(q_0+\tau))=v(t_0)-D(Y(t_0))\tau
                     +O(w(t_0)|\tau|+\delta_0\tau^2).             \tag{6}
$$
这里先用 $|D(Y)|\le C\delta_0$ 得 $w(t(q_0+\tau))\le w(t_0)+C\delta_0|\tau|$。把 $\tau=\pm c'\sqrt{w(t_0)/\delta_0}$ 代入 (6)，$c'$ 小到落在 $h_0$ 内。因两边同号，得到 (4) 第二行。再用较小的 $c_2$ 即有速度可比区间。

## 同一份磁场上的多尺度两点检验

多取一组固定探针对，允许以任意正倍率放大。对 $\theta>0$ 定义
$$
     d_{\eta,\theta}(t,Q)=d_\eta(t,Q)+
              \sup_{u\ge0}\frac{\|B_{t+u}-B(Q)\|}{(1+u)^\theta},
       \qquad \Delta_\theta(t)=\inf_s d_{\eta,\theta}(t,Q(s)).
$$
这是同一份格场在放大后的磁窗上读取，每层的二点单位、抹窗仍用该层本身。每一读数有共同上界，因此在任何趋于不动场的时刻列上，用固定紧区间的收敛再令时间尾趋零即可。也可改成只取整数 $u$。取代分母为 $1+\log(1+u)$ 时记作 $\Delta_{\log}$。两种量在上述内部区间均一致趋零。对 $0<\theta<1$ 有
$$
 \boxed{\qquad
          w(t)\le C_\theta
                        \Delta_\theta(t)^{(3-\theta)/(1+\theta)},
      \qquad
          w(t)\le C\,\Delta_{\log}(t)^3
                             \log^2(e/\Delta_{\log}(t)).
       \qquad}                                                     \tag{7}
$$
这是对只用有限尺度的 (3) 的加强，代价是多读一族放大后的两点测试。

确实在 (4) 给出的可比区间内向时间正方向走，取参数长度
$h=c_2\sqrt{w(t)/\delta(t)}$。所需时间 $u$ 满足 $u\asymp h/w(t)$。在整段上[反射表微分 (3)](pair.md#不改数表时的导数)给
$$
                       \frac{d}{dq}x(B_{t(q)})\ge c_3>0 ,
$$
因 $Z_t$ 靠近不动弧，而在其上 $\widehat H$ 正是弧的真实导数。故首尾两枚 Gram 的距离至少为 $c_3' h$。无论选哪一不动场作对照，两枚中至少一枚离它的 Gram 达到此距离的一半。因此
$$
         \Delta_\theta\ge c h(1+u)^{-\theta}
             \ge c' w^{(1+\theta)/2}\delta^{-(1-\theta)/2}.
$$
由 (3) 有 $\delta\le C\Delta_\theta$，代入得第一式。对数情形同理，
$w\le C\Delta_{\log}^3\log^2(e/w)$。若 $w\le\Delta_{\log}^3$ 已足，否则可把右边的对数换成 $3\log(e/\Delta_{\log})$，得第二式。若只取整数 $u$，在可比时间段的后一半选一个整数即可，因为 $u\to\infty$ 一致。

这里的多尺度距离相对于**一个固定的**比较场测量。虽然可在开始时取最近参数，随后各倍率不能各自重新选择不动场。若把 $\delta$ 的位置直接代入 (7)，目前只有 (3) 的一次方控制。
