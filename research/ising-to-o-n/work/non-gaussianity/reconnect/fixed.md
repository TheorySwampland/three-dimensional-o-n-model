# 固定比例间隙的三腿远反射

**研究推导，待复核。** 采用[整段反端](far.md#结论)的三维最近邻、固定有限 $N\ge2$ 和[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先取热力学极限。这里用[六阶累积量](../summable/average.md#六阶)比四阶多出的半次幂，消去[格点镜射](turn.md)所需的对数距离比。以下常数可以很大，但都与区间位置、长度和小量的大小无关。

## 结论

设 $u,b$ 为充分大的二进半径，$b\ge u$，$p$ 为支在 $Q_{u/1000}$ 的格点概率。用 $V,z,L,w_t,\eta_t,\widehat\eta_b$ 同[整段反端](far.md#结论)，用 $S_p,T_p,h_D$ 同[保留二次导数](hessian.md#结论)。置
$$
      \delta=w_b-w_u,\qquad S=S_p(\delta,\delta),\qquad
                   Y=z_p^2\bar z_\delta-2V(p,\delta)z_p .
$$
存在固定 $C_0$，使二进 $D\ge C_0 b$ 时，六个距离为 $D$ 的坐标整面上有
$$
     \boxed{\quad
        D\,\|Y\|_\Theta^2
           \lesssim T_p(\delta,\delta,h_D)
                    +(b/D)^{1/16}\left(S+\widehat\eta_b^2\right).
           \quad}                                                   \tag{1}
$$
$h_D$ 的质量为 $O(D)$，高度为 $O(D^{-2})$，在半径 $2D$ 附近的固定比例壳上有相应下界。常数不要求普通磁振幅的下界。这里 $T_p$ 的两个有号方向相同，故该项非负，且
$$
                   T_p(\delta,\delta,h_D)
                      \lesssim S\sqrt{S_p(h_D,h_D)} .
$$
在 (1) 中没有需要对每次二进分割合并另付的加性常数。

## 单个光滑外块

令 $u\le t<b$，$\delta_t=w_{2t}-w_t$，$s\ge C_1t$ 为二进，$C_1$ 足够大。取
$$
          P=\sqrt t\,p,\qquad A=\delta_t/\sqrt t,\qquad
                           Q(y)=s^{-5/2}f(y/s).
$$
$f$ 为实光滑函数，支于 $a\cdot y\ge c,\ |y|\le C$，$a$ 为任一带号坐标方向。支撑和定标光滑界固定。写
$$
       J=z_P\bar z_A z_Q
                     -V(P,A)z_Q-V(Q,A)z_P .
$$
六个方向距原点 $d\ge C_2 s$ 的任一整面上有
$$
     \boxed{\qquad
          \|J\|_{\Theta_d}
             \lesssim\sqrt{s/d}\,(t/s)^{1/4}(\eta_t+\eta_s) .
          \qquad}                                                   \tag{2}
$$
只需在一个充分大的固定倍数 $d=C_2s$ 上证明，取 $C_2$ 为二的幂。其余由[六面传播](../../continuity/prediction.md#结论)得出，因为 $J$ 的均值为零。为清楚起见，$C_2$ 在下面大尺度比的证明中固定，然后才选 $\eta_s$ 中盒及间隙的几何常数。

### 大尺度比时只旋转固定次数

记 $a_*=\max(\eta_t,\eta_s)$，$r=t/s$。先设
$$
                              a_*\ge r^{14}.
$$
在一个方向上，对 $H=z_P\bar z_A-V(P,A)$，由[前侧传递](../arrival/front.md#结论)，
$$
       \|H z_Q\|_{\Theta_d}
                    \lesssim x\sqrt{1+\log(2+\log_+(1/x))},
                      \qquad x=\eta_t\sqrt r .
$$
其它方向有常数上界，见[外块逐行估计](far.md#不同方向的外块)。用[格点镜射 (1)](turn.md#一个方向的估计传到六个方向)取固定 $k$ 使 $\rho_k\le 1/200$，取 $C_2$ 容许这 $2k$ 次半径折半。于是所有方向
$$
       \|H z_Q\|_{\Theta_d}
          \lesssim (a_*\sqrt r)^{59/60}
          \le a_*\,r^{1/4}.
$$
最后一步因 $59/120-14/60>1/4$。由[同一外块的收缩估计](far.md#不同方向的外块)，
$|V(Q,A)|\,\|z_P\|_{\Theta_d}\lesssim \eta_t\sqrt r$，即得 (2) 对这部分的结论。

### 小尺度比时保留四阶和六阶的区别

余下 $a_*<r^{14}$。记单腿 $X=z_P,\ U=\bar z_A,\ W=z_Q$，加撇号表示镜射加复共轭。用[整词平移 (2)](../plateau/spread.md#整体平移)在尺度 $s$ 将 $J$ 平移平均，所用概率高度 $O(s^{-3})$，支撑半径可取 $s/100$。只需估计两份独立平移后的反射配对的平均。下文的二点、四点估计对每一对平移分别成立，六阶累积量在平均以后估计。

所有六阶累积量来自两份完整的三腿词。按[整词的 Fourier 展开](../plateau/maximum.md#固定点与整词平滑)，每侧 $P$ 在尺度 $s$ 平移后是高度至多 $C\sqrt r\,s^{-5/2}$ 的普通窗，可带有两份频率相位。$Q$ 的展开绝对系数和有界，$A$ 的展开要损失 $C r^{-5/2-4}$，因为在尺度 $s$ 上写出 $s^{5/2}A$ 的母窗，它的四阶以内导数至多为这个数。这里格点 $L$ 用二次导数在一格内的积分表示。故每侧的总损失至多 $C r^{-6}$。对[六枚普通窗的累积量 (2)](../summable/average.md#六阶)求和，得到
$$
           C r^{-12}d_s^{3/2}\le C r^2 a_*^2 .                     \tag{3}
$$
此处多余的一次 $a_*$ 被用来克服不等尺度的平移展开。

现在处理其它分拆。两侧各扣了全部内部二点配对乘剩余一腿，所以含某个同侧二点块的分拆逐项抵消。纯二点分拆及一个二点乘一个四阶累积量时，二点块都跨面。含 $U$ 的跨面二点只能是 $U,U'$，由总势一次范数 $O(t^{5/2})$ 及[分离二点能量](../summable/laplacian.md#离开原点的界)，
$$
                       |\langle U U'\rangle|
                                        \lesssim r^5 e_s^2.
$$
其余跨面二点一致有界，且
$|\operatorname{cum}(X,W,X',W')|\lesssim1$，例如同侧两正腿、对面两负腿，按非负窗逐行估计。故含 $U,U'$ 二点块者均已足够小。

若二点块不含 $U$，剩余四阶累积量每侧各有一个 $U$ 和一枚 $X$ 或 $W$。在当前镜面上有
$$
    \begin{aligned}
         \|XU-\langle XU\rangle\|_{\Theta_d}^2
                                       &\lesssim r\eta_t^2 ,\\
         \|WU-\langle WU\rangle\|_{\Theta_d}^2
                                       &\lesssim r\eta_s^2 .
    \end{aligned}                                                    \tag{4}
$$
第一式为[中性读数传播 (2)](../arrival/front.md#中性读数传到近面)。第二式再单独按尺度 $s$ 整体平移这**两枚**标签，只有 $W$ 需要作 Fourier 展开。$A$ 的总绝对质量至多 $C\sqrt t$，平移平均后连同相位的高度为 $O(\sqrt r\,s^{-5/2})$。四阶累积量故为 $O(r d_s)$，同侧二点与所扣常数相消，纯跨面二点仍含 $U,U'$，得 (4)。以上估计在第一轮的任一对小平移后不变，因为间隙仍是 $s$ 的充分大倍数。

因此所余四阶累积量由 (4) 的反射 Cauchy 以及扣掉的纯跨面配对控制，至多 $C r a_*^2$。这对 $X$ 与 $W'$ 的混合也成立。代回反射平方和 (3)，得到小尺度比的 (2)。这样避免将四阶项一概按 $r^{-12}d_s$ 估计。

## 合并各尺度的光滑比较窗

按[整段反射的取窗](far.md#净一荷记录上的最大值)，现将 $R$ 选为 $D$ 的一个**固定**小二进分数，使 $R\ge C_3 b$，$C_3$ 足够大；选 $D/R$ 时先满足 (2) 在所有所需方向和外块上的间隙。对 $r_R(y)=R^{-3}f_0(y/R)$，$f_0$ 为固定支撑、有一致光滑界的任意实母窗，写
$$
       J_t(r_R)=(z_p\bar z_{\delta_t}-V(p,\delta_t))z_{r_R}
                                           -V(r_R,\delta_t)z_p .
$$
如[近区处理 (4)](far.md#反端附近的部分)，半径 $O(t)$ 的部分在 $\sqrt D\|J_t(r_R)\|_\Theta$ 上付 $C(t/R)^3\eta_t$。其余用**光滑**的二进分割和六个坐标方向的光滑分割，在每个 $s$ 上分出固定数目的 $s^{5/2}R^{-3}Q$。于是由 (2)
$$
      \sqrt D\|J_t(r_R)\|_\Theta
         \lesssim (t/R)^3\eta_t+
                \sum_{C_1 t\le s\lesssim R}
                   (s/R)^3(t/s)^{1/4}(\eta_t+\eta_s).
$$
同一估计适用于距离不小于 $D/2$ 的半整面和整面，用略近的整面和同向正转移即可。对 $u\le t<b$ 求和，$(s/R)^3(t/s)^{1/4}=(t/R)^{1/4}(s/R)^{11/4}$，得到
$$
    \sqrt D\left\|\sum_{u\le t<b}J_t(r_R)\right\|_\Theta
       \lesssim (b/R)^{1/4}(\widehat\eta_b+\widehat\eta_R)
       \lesssim (b/D)^{1/8}\widehat\eta_b .                         \tag{5}
$$
这里用 $\eta_t\le(b/t)^{1/8}\widehat\eta_b$、$\eta_s\le \max(R/s,s/R)^{1/8}\widehat\eta_R$ 和 $\widehat\eta_R\le (R/b)^{1/8}\widehat\eta_b$。

## 最后的净一荷记录

在 $D-1/2$ 半整面上作[整词的平移和最大值估计 (6)](far.md#净一荷记录上的最大值)，用 (5) 代替该处的 (5)。可以取非负的 $r_R$ 覆盖 $\sum_x\mu(x)\tau_x p$，且每次所需格步差仍在上述实母窗族内。于是净一荷的 $T_x^\circ$ 满足
$$
       \limsup_{\rm 盒长\to\infty}\int
                         \max_x|T_x^\circ|^2\,d\omega
                                   \lesssim (b/D)^{1/4}\widehat\eta_b^2 .
$$
再用[保留两次导数的 (2)–(5)](hessian.md#保留同一张缝上的两次求导)。其中 $\sqrt D\,\tau_{-x}(\theta q)$ 的高度至多 $C D R^{-3}\lesssim D^{-2}$，因为 $D/R$ 是固定数，且支在半径 $2D$ 附近的规定壳内。故直接用 $T$ 的非负性，以 $T_p(\delta,\delta,h_D)$ 的常数倍上控，无需把窄窗另作平滑。混合项的
$(b/R)^{1/4}\lesssim (b/D)^{1/4}$，当然也可放宽为 $(b/D)^{1/8}$。由整体平移下界及正转移压缩，得到 (1)。
