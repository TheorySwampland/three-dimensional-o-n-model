# 齐次场下横向二荷的行和上界

**原格推导，待复核。** 三维最近邻临界自由 XY，假设[非零全格距磁极限 W](../normalization.md)。正场 $h$，$m=M(h)$，$U=\langle\cos 2\theta_0\rangle_h$，$\lambda=hm$，$\chi=m/h$。设 $s$ 充分大，
$$
              c_*a_s\le m\le\epsilon_0 a_s,\qquad hms^3\le1 .
$$
常数可依赖固定的 $c_*>0$，$\epsilon_0$ 取[弱磁化估计](../amplitude/layer.md)所需的充分小常数。由[整层定标](../arm/calibrate.md)，$U\asymp b_s$。有
$$
   \boxed{\qquad
       \Theta_h=\frac{hm}{U^2}\sum_y
                   \langle\sin2\theta_0\sin2\theta_y\rangle_h
                     \ \le C .
   \qquad}                                                         \tag{1}
$$
先用充分大偶周期盒，最后在每个正场取全格极限。上界不要求共形或柱曲率。它没有把常数做成四。

## 先处理普通两端

用[停时损失](damage.md)的记号，$a,b$ 为任意两枚普通端，$B=g_{\min(s,1\vee|a-b|_\infty)}$，$T_*=U/\lambda$。设 $D$ 为一条实路的总时间，多路时取合计。先证明
$$
              \int (D/T_*)^2\,d\mu_{ab}\lesssim B .                \tag{2}
$$
一次矩直接成立。在[中间腿换位](../amplitude/face.md#通过一个中间端换位)中取 $h$ 作中间腿，得
$$
  \int D\,d\mu_{ab}
     =2\sum_y B_y(a,b)
     \lesssim m^{-1}\sum_y [K(a,y)P_y(b)+K(b,y)P_y(a)]
     \lesssim U\chi\lesssim B T_* .
$$
这里 $P_y(i)=\langle\sin2\theta_y\,Y_i\rangle$。用 $\sum_y K(a,y)^2\lesssim m^2\chi$ 和 $\sum_y P_y(b)^2\lesssim U^2\chi$，见[单层平方和](vertical.md#保留二荷的两根端腿)。所用两处只需常数界：距离 $\le s$ 的费用分别为 $O(s^3m^4)$、$O(s^3m^2U^2)$，以外用点态上界乘两个 Ward 行和，故 $q\le1$ 已足够。

对任意[允许的停时](damage.md#两种停时)，读从 $a$ 开始的前缀，记权 $d\alpha$、活动端 $u$、余振幅 $p$。沿用[余图时间 (1)](sparse.md#结论)的 $K,H,\mathcal R,Z_0,W_0$。我们有
$$
            B^{-1}\int\mathcal R\,d\alpha\lesssim1.                 \tag{3}
$$
核对各项如下。

* $K$ 项和 $R_{\rm dir}$ 项分别至多为原桥的零次、一次归一矩，直接接回前缀。
* $R_{\rm field}(t)$ 接回后，放大到从 $a,b$ 各接一枚真正场腿的两臂全程。两条各自总时的二次矩费用为 $C m^2 T_*^2$。先抽所读的那条，再用另一条余图质量至多 $m_V$；单端 $\mu_{a h}$ 按体积平移等同于两场端路按条数读出端点，故由[场路总时矩](path.md#任意固定阶矩)足够。终点附近的时间二次矩费用至多为 $C m^2\Gamma_t^2$，这里计任一条臂在任一实际场端的邻域。若读另一臂的端点，先抽那一臂，余图上用[单端至全场的局部矩](../antibubble/tensor.md#一枚普通横腿保留的行和)。该上界 $C m\Gamma_t^2$ 对任意余振幅仍成立：互离标记的时间切口按原证明用同号二荷的交替表，补满图后用 Ginibre，上界以未削弱的 $m$ 计；分格吸收及有界半径底层不变。若读本臂自己的终点，则在未削弱图上对 $a$ 作体积平均，把路径反读即可。故这一项合计至多 $C m^2\lesssim B$。
* 对 $R_{\rm near}(t)$，接回后是两条普通桥 $a\to i,\ b\to j$，要求 $|i-j|_\infty\le2t$。时间标记在第一桥时先取出该桥，余图中第二桥的质量至多为初始的带场点积 $G(b,j)$，用 Ginibre。对给定 $i$ 有
$$
                 t^{-3}\sum_{|j-i|_\infty\le 2t}G(b,j)\lesssim g_t
$$
由[截断距离比较](exchange.md#固定数目标签的上界)及 $2\Delta<3$。又 $\sum_i \int D\,d\mu_{a i}\lesssim \chi T_*$，直接将 $i$ 加权成场端。标记在另一桥时交换两者。因此
$$
    B^{-1}\int R_{\rm near}(t)d\alpha
             \lesssim \frac{\lambda^2}{B m^2 U}\,g_t\chi T_*
                  = g_t/B\lesssim (s/t)^2.
$$
乘回 $(t/s)^4$ 后可在二幂档求和。这就证明 (3)。

取 $\epsilon$ 充分小且 $M$ 充分大。若 $D^+$ 是停下后的时间，$P_0=B^{-1}\int(K+H)d\alpha$，则
$$
         B^{-1}\int (D^+/T_*)\,d\mu_{ab}
                        \lesssim P_0^{3/4}.                       \tag{4}
$$
没有停下时 $D^+=0$。事实上把[余图时间 (1)](sparse.md#结论)乘 $d\alpha/B$ 积分。在 $d\nu=(K+H)d\alpha/B$ 下有
$$
 \int e^{c Z_0}d\nu+\int W_0d\nu+
                \int [\mathcal R/(K+H)]d\nu\lesssim1
$$
由[损失估计 (1)](damage.md#两种停时)及 (3)，零分母项省去。Hölder 分别留 $1/16,\epsilon,1/M$ 的倒指数给 $(1+Z_0)^2,(1+W_0)^\epsilon,(\mathcal R/(K+H))^{1/M}$，余下至少 $3/4$ 给总质量，得 (4)。

令 $F(t)=B^{-1}\mu_{ab}\{D>tT_*\}$。取到达时间第一次越过 $tT_*/2$ 的到达步作停时。每次停留不超过一，$T_*\to\infty$。对 $t\ge4$，若 $D>tT_*$，则必成功停下，且 $D^+>tT_*/4$。而 $H\,d\alpha$ 接回的前缀也必须有此长度门槛 $tT_*/2$，故由两场臂的总时二阶矩
$$
              F(t)\lesssim t^{-1}[F(t/2)+C t^{-2}]^{3/4}.
$$
先用一次矩 $F(t)\lesssim t^{-1}$ 得 $O(t^{-7/4})$，再代入得 $O(t^{-37/16})$。积分即得 (2)。

## 再处理同点的根圈

取 $a=b=x$，现在从 $x$ 走到第一次到达距 $x$ 为 $s$ 的位置停下，用 $B=U$。若未能停下，整路都在 $Q_s(x)$ 中。无论是否成功，所读前段的平均时间至多为
$$
         \int T_{Q_s(x)}\,d\mu_{xx}
           = 2\sum_{y\in Q_s(x)} B_y(x,x)
           \lesssim s^3 b_s^2 \lesssim U T_* .                    \tag{5}
$$
用[两个指定普通腿 (2)](vertical.md#保留二荷的两根端腿)及 $2D_2<3$，周期盒固定距离时先撤场至周期零场，也可直接用正场二荷二点上界。同一处实桥的两种直配都在正场二荷二点的正项中。以下写
$$
               R=\frac1{U T_*}\int D\,d\mu_{xx}.
$$
在有限盒内 $R$ 有限。此时 (3) 相应改为
$$
             U^{-1}\int\mathcal R\,d\alpha\lesssim 1+R .           \tag{6}
$$
$R_{\rm dir}$ 直接付 $R$；$K$ 的出盒质量至多为 $C U$，见[根闭迹出盒](damage.md#两种停时)。其余两项都要利用两个根位置相同。

* $R_{\rm field}(t)$ 接回两条从 $x$ 至实际场的臂，此时为 $\Pi_{xx}$ 的子测度。先舍弃停时限制，对 $x$ 作平移平均。按[一枚时间截面 (2)](path.md#在一个标记切开)，两臂接成**按时间取样**的全场路。故由[各阶总时间](path.md#任意固定阶矩)和[实际场端的局部矩 (4)](path.md#两项已知的时间控制)，(1) 中此项的未归一积分至多 $C U$。
* $R_{\rm near}(t)$ 接回两条 $x\to i,\ x\to j$ 的共图桥。此时把两条普通桥在带标号的 $x$ 接回，得到真实的 $i\to j$ 桥，在 $x$ 取一个时间标记。对 $x$ 求和给总时间的一次幂，原有的另一次时间用整桥总时间上盖。因此
$$
 \begin{aligned}
  \frac1{VU}\sum_x\int R_{\rm near}(t)\,d\alpha
     &\lesssim \frac{\lambda^2}{V m^2 U^2}
        \sum_{|i-j|_\infty\le 2t} t^{-3}
                     \int D^2\,d\mu_{ij}\\
     &\lesssim \frac{\lambda^2 g_t T_*^2}{m^2 U^2}
                =g_t/m^2\lesssim (s/t)^2 .
 \end{aligned}
$$
这里用了已经得到的普通桥估计 (2)。对同址 $i,j$ 也只用普通桥分母，未循环调用以 $U$ 为分母的待证结论。平移不变性和二进权给出 (6)。

与 (4) 同样使用 Hölder，现在由[根圈损失 (1)](damage.md#两种停时)须为 $W_0$ 项多付 $(1+\sqrt{\Theta_V})^\epsilon$，由 (6) 为最后一项多付 $(1+R)^{1/M}$。加回 (5) 即有
$$
             R\lesssim (1+\sqrt{\Theta_V})^\epsilon
                                 (1+R)^{1/M}.                      \tag{7}
$$

## 合并

由[横向二荷的实路分解](path.md#与横向二荷的关系)，两条直接桥项正是 $4B_y(x,x)$，由[一枚访问式](../arm/pairing.md#一枚访问点)在 $y$ 求和等于 $2\int D\,d\mu_{xx}$。一条直接桥的项由[两场端路二阶时间](path.md#从场端到场端的实色开路有二阶总时间界)给 $O(U T_*)$。若单独估计 $x=y$，其费用至多一，且 $U T_*\gtrsim s^3 b_s^2\to\infty$。故 $\Theta_V\lesssim1+R$。在 (7) 取 $\epsilon/2+1/M<1$ 得 $R$ 和 $\Theta_V$ 均一致有界。固定正场的 $S$ 相关由横向核指数尾控制，过周期极限得 (1)。

若沿一列 $h$ 有 $q\to0$，任取固定 $c>0$，在场 $ch$ 下仍可应用 (1)。确实 $M(ch)\asymp_c m$，按[磁化选半径](../arm/calibrate.md)重取 $s'\asymp_c s$ 满足弱磁化门槛，仍有 $ch M(ch)(s')^3\to0$。常数可在 $c$ 的任一正紧区间内统一选取。
