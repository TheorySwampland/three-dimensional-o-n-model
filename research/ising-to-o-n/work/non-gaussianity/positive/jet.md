# 同点两枚正腿对一次、二次普通插入的响应

**研究推导，待复核。** 取有限零场铁磁单位球面图，固定有限整数 $N\ge2$。沿用[一枚真根的平移平均](../arrival/amplify.md#一枚真根的平移平均)的 $z=s^1+\mathrm i s^2$、$V(P,F)=\langle z_P\bar z_F\rangle$ 及
$$
   S(P,I;F,F)=V(P,F)V(I,F)-\tfrac12\langle z_P z_I\bar z_F^2\rangle ,
           \qquad S_P(F,F)=S(P,P;F,F).
$$
下文 $P,I$ 均为非负窗，$F$ 允许带号。先写出有限图估计，最后列出在尺度平均下只需检验的量。允许 $I$ 是真点，$P$ 可以没有高度上界。取
$$
 \begin{aligned}
    Z_j(x;F)&=\langle z_I^j e^{x z_P+\bar z_F}\rangle,\qquad j=0,1,2,\\
    \frac{Z_2(x;F)}{Z_0(x;F)}
       &=\theta(F,F)-H(F)x+\zeta(F)x^2+O(x^3).
 \end{aligned}                                                       \tag{1}
$$
这里 $\langle z_I^2 e^{\bar z_F}\rangle=\langle z_I^2\bar z_F^2\rangle/2$，故
$$
   \theta(F,G)=\tfrac12\langle z_I^2\bar z_F\bar z_G\rangle,\qquad
   H(F)=V(P,F)\theta(F,F)
                  -\tfrac16\langle z_P z_I^2\bar z_F^3\rangle .
$$
三个系数依次是反端 $F$ 的二、三、四次齐次式。特别 $H$ 对 $P$ 线性。

## 有号反端的两个商

记
$$
          v=V(I,F),\qquad b=S(P,I;F,F),\qquad
          d=\sqrt{S_P(F,F)},\qquad \theta=\theta(F,F).
$$
有 $b\ge0$。在 $v\ne0$ 时，
$$
 \boxed{\begin{aligned}
        &vH(F)-\theta b\ge0,\\
        &|\zeta(F)|\le
          3\left(d+\frac b{|v|}\right)
                    \left(|H(F)|+\frac{|\theta| b}{|v|}\right).
 \end{aligned}}                                                       \tag{2}
$$
另在 $F\ge0$ 时，
$$
                 0\le H(F)\le 2 \theta(F,F)\sqrt{S_P(F,F)}.          \tag{3}
$$

事实上 $\langle\exp(x z_P+t z_I+\bar z_F)\rangle$ 关于 $x,t$ 有实稳定多项式逼近。对[两类荷的逼近](../../continuity/cone-source.md#平面荷的逼近系数)把正端乘 $-\mathrm i$，反端乘 $\mathrm i$，再把反端各参数特化到实轴。两类总次数相等，故所得函数正是上式。设
$$
      R=\frac{Z_1}{Z_0}=v-bx+r_2x^2+\cdots,\qquad
      T=\frac{Z_2}{Z_1}=\theta/v-Bx+t_2x^2+\cdots .
$$
两商均把开上半平面映入闭下半平面。先在实稳定多项式逼近上看，沿 $t$ 在零处分别取对数导数、对一次偏导取对数导数即可。因此 $b,B\ge0$，且 $v^2 B=vH(F)-\theta b$。$b$ 的非负性也适用于 $v=0$，此时只需第一商。

在逼近多项式上用同样记号，$d^2$ 用 $-(\log Z_0)''(0)$ 表示。$Z_0$ 的所有零点倒数平方和为 $d^2$。实有理函数 $R$ 除去一次多项式后只有实轴单极点，留数非负，一次多项式斜率非正。因此
$$
       |r_2|\le bd,\qquad
       |R(x)-v|\le \frac{b|x|}{1-d|x|}\quad(d|x|<1).
$$
于是 $Z_1$ 在 $|x|<1/(d+b/|v|)$ 无零，对 $T$ 作同样的留数比较得
$|t_2|\le(d+b/|v|)B$。分母中零的倒数按无穷大解释。取逼近极限，展开
$$
                   \zeta(F)=v t_2+bB+r_2\theta/v
$$
即得 (2)。当 $v=0$ 时不能照抄对 $T$ 的极点距离估计，此时它在零点自身可以有极点。

对非负 $F$，各 $Z_j$ 的多项式逼近系数均非负。先用连通图、非零窗，三者常数项均正。每次取商的极点与零点交错，且都是负实数。由留数符号，沿负半轴从零向左先遇极点。于是 $Z_0,Z_2$ 的根倒数绝对值按降序分别记作 $\lambda_i,\lambda_i'$，补零后有
$\lambda_i\ge\lambda_i'\ge\lambda_{i+2}$。在零点取对数导数之差，得
$$
      0\le H(F)/\theta(F,F)
         =\lim\sum_i(\lambda_i-\lambda_i')
         \le 2\limsup\sqrt{\sum_i\lambda_i^2}=2d .
$$
这就给出 (3)，一般情形再用连续性。以上各步也适用于固定有限支撑的热力学极限，因所得系数都是有限阶磁矩。

## 平均后出现的四分之三次幂

用 $\mathbb E$ 表对一批窗的平均，允许每项的 $P,I$、非负窗 $U$ 和实窗 $D$ 不同。设 $0<m\le1$，$m^{3/4}\le X_*\le C_0$，$c>0$，并记
$$
                         \delta=m^{1/4}\sqrt{X_*}.
$$
假定逐份有
$$
 \begin{aligned}
     &V(I,U)\asymp1,\qquad |V(I,D)|\le \delta V(I,U)/2,\\
     &S_P(U,U)\lesssim1,\qquad S_P(D,D)\lesssim X_*,\\
     &|\theta(U,U)|\lesssim c,\qquad
       |\theta(U,D)|\lesssim c\sqrt{X_*},\qquad
       |\theta(D,D)|\lesssim c X_* .
 \end{aligned}                                                       \tag{4}
$$
另假定平均满足
$$
 \begin{aligned}
    \mathbb E\big[S(P,I;D,D)+S(P,I;U,U)\big]&\lesssim m,\\
    \sum_{j=1}^3\mathbb E\big|[y^j]H(D+yU)\big|&\lesssim c\sqrt m .
 \end{aligned}                                                       \tag{5}
$$
则
$$
 \boxed{\begin{aligned}
       \mathbb E|H(D)|&\lesssim c\sqrt{X_*}\,m^{3/4},\\
       \mathbb E\sqrt{|\zeta(D)|}&\lesssim\sqrt{cX_*\,m^{3/4}}.
 \end{aligned}}                                                       \tag{6}
$$
常数只依赖 (4)、(5) 的常数及 $C_0$。第二式保留平方根在平均之内。全程不要求 $c$ 与 $m$ 的大小关系。

证明时对 $F=D+yU$ 只用 $y=\pm\delta$ 及 $y=j\delta,\ 1\le j\le5$。在这些点有
$$
   |v|\asymp\delta,\qquad \operatorname{sgn} v=\operatorname{sgn}y,\qquad
   d\lesssim\sqrt{X_*},\qquad |\theta|\lesssim cX_*,\qquad
                         \mathbb E b\lesssim m.
$$
这里 $d,b^{1/2}$ 的三角均由[固定两枚非负正腿的半正定性](../traceaxis/exchange.md#正交亏损的符号)得到。用 (2) 第一式在 $\pm\delta$ 上分别给下界与上界，因而
$$
     |H(D)|\le
      \sum_{\epsilon=\pm1}
       \left(|H(D+\epsilon\delta U)-H(D)|
                  +C cX_*\, S(P,I;D+\epsilon\delta U,D+\epsilon\delta U)/\delta
       \right).
$$
取平均，右端至多 $C c(\delta\sqrt m+X_*m/\delta)$，即 (6) 首式。同一上界也适用于上述各 $y$ 的 $\mathbb E|H(D+yU)|$。现在对 (2) 第二式先开根，再在两个因子之间用 Cauchy，
$$
   \mathbb E\sqrt{|\zeta(D+yU)|}
     \lesssim
       \left(\sqrt{X_*}+\frac m\delta\right)^{1/2}
       \left(c\sqrt{X_*}\,m^{3/4}+cX_*\frac m\delta\right)^{1/2}.
$$
$m/\delta\le\sqrt{X_*}$。对次数至多四的 $\zeta(D+yU)$ 在五个正 $y$ 上插值回零，再用平方根次可加性即得 (6)。

## 二进段内的格点平均

现在取三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态上先取热力学极限。假设 $\limsup_R Rg_R>0$。采用[单桥壳](../reconnect/prefix.md#结论) $v_R$，把正窗各自规范为
$$
      U=\frac{v_r}{V(0,v_r)},\qquad W=\frac{v_s}{V(0,v_s)},\qquad
      D=W-U,\qquad c=\tfrac12\langle z_0^2\bar z_U^2\rangle .
$$
此处 $0$ 作窗时指 $\delta_0$。由[普通增长及二荷标定 (3)](../plateau/drift.md#固定平滑的反射替换)，两个分母都与一可比，$c\sim b_r/(\sqrt2\,g_r)$。以下 $b_R$ 是二荷轴值的平方根。

令 $t,r,s$ 为充分大的二进半径，$2^{13}t\le r\le s$。取支在 $Q_t$ 的任意格点概率 $P$，令 $I=\delta_i$，其中 $i$ 按支在 $Q_t$、高度至多 $C_*t^{-3}$ 的任意概率平均。置 $a=\log_2(2^{13}t)$，$b=\log_2 s$。存在固定非负可和列 $\nu_j$，使只要
$$
    t/r+\sum_{j=a}^b\nu_j\le m,\qquad
           m\log^4(2+b-a)\le C_0 ,                                \tag{7}
$$
且 $m$ 充分小，就有 (6)，其中可以取
$$
 \boxed{\qquad X_*=m^{3/4}+S_P(D,D)
                  +\frac1{2c}\left|\langle z_0^2\bar z_D^2\rangle\right| .
            \qquad}                                                \tag{8}
$$
这没有从右侧消去同点二荷自身的相对增量。$\nu$ 可取[小亏损预算](../reconnect/budget.md#结论)的列，加入[局部读数的通量 (6)](../arrival/weight.md#读出盒缝的局部函数)的单步费用、[同层壳比较 (2)](../summable/random.md#相邻增量和短段)的几何尾和及其有限次平移，固定几何常数按这里的需要放宽。

### 同点的一枚差窗

先证
$$
       |\theta_0(U,D)|\lesssim c\sqrt m,\qquad
       \theta_0(W,W)\lesssim c,\qquad
       \theta_0(U^++W^+,U^++W^+)\lesssim c .                        \tag{9}
$$
下标表真正的根点。$U^+,W^+$ 用 $r,s$ 级固定光滑非负环带包络，取足够大以罩住所用正窗、它们在 $Q_{4t}$ 内的平移及一阶缩放差商。包络可取径向，支在半径的 $[0.8,1.2]$ 倍。

先不作磁规范，设 $r'=\min(s,2^8 r)$。在六张距离 $2^7 r$ 的面上，$z_0^2\bar z_{v_r}$ 的反射范数至多 $C b_r\sqrt r$，由[分离位置估计](../twoplane/envelope.md#分离多点)或[固定窗反射替换 (4)](../plateau/drift.md#固定平滑的反射替换)即得。若 $s>r'$，用局部读数的通量 (6) 得
$$
          |\theta_0(v_r,v_s-v_{r'})|
                         \lesssim r b_r\sqrt m\lesssim c\sqrt m .
$$
若 $s=r'$ 此项为零。

对于 $v_{r'}-v_r$，按同层壳比较 (2) 的证明，将两母窗的连续牛顿势之差按二进环带分割，再取负格点 Laplace。势在半径 $0.9r$ 内为零，在 $R=2^kr$ 级环带的固定阶缩放导数连同函数自身均为 $O(2^{-k})$，这里 $r'/r\le2^8$。在 $R\le2^{12}r$ 的有限几层，每个差窗按[两种几何](../plateau/drift.md#一枚差窗分成两种几何)分片。若两窗可同时与根隔开，它们乘积的反射范数至多 $C R\eta_R$，其中 $\eta_R$ 为该页的四阶亏损与 Laplace 费用开根后的和。根的反射范数至多 $C b_r$。若只隔开差窗，它的反射范数至多 $C\sqrt R\,\eta_R$，另一侧用上段的 $C b_r\sqrt r$，将镜面按所取片调整。两类相加至多 $C c\sqrt m$。

对更远的层，按[近面传到远面](../../continuity/prediction.md#结论)，根与 $v_r$ 的联合反射范数至多 $C c/\sqrt R$。差窗分片的反射范数至多 $C2^{-k}\sqrt R\,e_R$，故付出 $C c\sum_k2^{-k}e_R\lesssim c\sqrt m$。格点离散误差每点至多 $C2^{-k}R^{-4}$。在远层将单个普通点与近簇隔开，得到 $|\theta_0(v_r,\delta_x)|\lesssim c/R$，同层用[普通增长 (3)](../twoplane/regular.md#结论)得相同界，故离散误差合计 $O(c r^{-2})$。这也给出无穷分割的绝对收敛。最后两磁规范之差是 $O(\sqrt m)$，用通量 (6) 于 $z_0$ 即可，故得 (9) 首式。

对 $U,W$ 的非负二次表有 $\theta_0(U,W)^2\ge\theta_0(U,U)\theta_0(W,W)$，见[二荷锥](../tensor/cut.md#余图中的活动端符号)，从而得第二式。用二荷标定 (3) 可将两个同窗上界分别换到 $U^+,W^+$。交叉项在 $s/r\le2^8$ 时仍用同尺度标定，大于时将 $z_0^2\bar z_{U^+}$ 与 $W^+$ 各片隔开，用上段的近簇远反射界。得 (9) 末式。

### 把一次普通插入平移成体积窗

令 $\tau_j$ 表格点平移。把 $I=\delta_i$ 平移到零，$U,W$ 随之平移的点值误差至多 $C(t/r)(U^++W^+)$。利用 (9) 与平面表逐项非负，$\theta_i$ 所有两窗读数与 $\theta_0$ 之差为 $O(c t/r)$。一次磁读数的相应误差为 $O(t/r)$。于是 (4) 由 (7)–(9) 成立，特别 $m/\delta\le m^{3/8}$，取 $m$ 足够小即可使 $|V(I,D)|\le\delta V(I,U)/2$。$S_P(U,U)$、$S_P(D,D)$ 有常数上界，用 $S_P$ 的半范数三角及非负窗的逐对上界即可。

对支于 $Q_{4t}$、高度 $O(t^{-3})$ 的任一非负概率 $q$，由小亏损预算 (2) 及 (7)，
$$
              S_q(U,U)+S_q(W,W)\lesssim m .                        \tag{10}
$$
对 $F=U,W$，$\mathbb E S(P,I;F,F)=S(P,\mathbb E I;F,F)$。将 $P,\mathbb E I$ 再作 $Q_t$ 内的共同均匀平移，$F$ 保持不动。由上面的点值误差和普通四点上界引入至多 $O(t/r)$ 的误差。每份平移后的 $\mathbb E I$ 以及平移后的 $P$ 的均值都受 $Q_{4t}$ 上均匀概率的定倍支配。$S(\cdot,\cdot;F,F)$ 对非负窗逐项非负，故由 (10) 得 $\mathbb E S(P,I;F,F)\lesssim m$。用半范数三角处理 $D$，即是 (5) 第一式。

最后取 $F=W+jU$，$j=0,1,2,3$。各份 $H(F)$ 非负。将 $I$ 平移到零并把平移后的 $F$ 换回 $F$，每项误差不超过 $C c\,t/r$。确实在三枚反端矩中以包络罩各窗后，用 (3) 的非负性得到
$$
       \langle z_{\tau_{-i}P} z_0^2\bar z_{U^++W^+}^3\rangle
         \le 6 V(\tau_{-i}P,U^++W^+)
                      \theta_0(U^++W^+,U^++W^+) \lesssim c .
$$
取平均后，因 $H$ 对 $P$ 线性，普通正端成为 $q=\mathbb E \tau_{-i}P$，它满足 (10) 的范围和高度。由 (3)、(9)、(10)，$\mathbb E|H(F)|\lesssim c\sqrt m$。在上述四个正窗上插值，得到 (5) 第二式。这样证明了 (6) 在 (7)–(8) 下适用。
