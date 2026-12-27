# 特殊共形微分的横向与纵向

**固定共形聚点上的推导，待复核。** 在[全部平面的 Radon 积分](radon.md)中，平移、转动和伸缩已经给量纲三。以下计算剩下的特殊共形微分。它的横向部分只用[推进方向的一阶变化](direction.md)，纵向部分只用全群 Casimir。二者都能用[普通零频正平方](../screening/zero.md)精确测量。

## 结论

采用[广义标量的输入](radon.md#输入及结论) $g$，固定每个有限 $N$，另要求读数及任意所需固定阶共形微分有二阶小帽界。该界可随 $N$ 任意增长。特别可取所述的有限表及其紧转动平均。写 $h=g+\Theta g$，$\Theta$ 是平图上的法平面反射。用 $P=P_3$、$P_i$、$K_i$ 表平图上的法向平移、三个平移和三个特殊共形生成元。另记 $L_i$，$i=1,2$，为[混合转动](direction.md#极点变化)，即速度 $\eta\partial_{z_i}-z_i\partial_\eta$。$C_G$ 是[全群 Casimir (1)](../modulus/casimir.md#记号和结论)。该式在平图及原图上给同一算子。

置
$$
       F_i=P^2 L_i h\quad(i=1,2),\qquad F_0=P^2 C_G h,
$$
以及
$$
       d_\perp=Q(F_1,F_1),\qquad d_\parallel=Q(F_0,F_0).
$$
由切向正交群，$Q(F_i,F_j)=d_\perp\delta_{ij}$，$i,j=1,2$。令 $Z=Z_g$ 是[广义标量 (2)](radon.md#输入及结论)。以
$$
       \mathcal K_i f(x)=2x_i x\cdot\nabla f(x)-|x|^2\partial_i f(x)
$$
表几何速度在窗上的作用。对实 Schwartz 窗 $f$，定义
$$
       Y_i(f)= K_i Z(f)+ Z(\mathcal K_i f).
$$
第一项先在光滑磁窗多项式 $W$ 上按
$\langle W, K_i Z(f)\rangle=-\langle K_i W,Z(f)\rangle$
理解。所有真场作用都是按主动变换，故量纲三时应当消去的是上式的和。

对三分量 Schwartz 窗 $b=(b_1,b_2,b_3)$，在每个 $p\ne0$ 将 $\widehat b(p)$ 分成与 $p$ 正交的部分及与 $p$ 平行的部分，记为 $\widehat b_\perp,\widehat b_\parallel$。则 $Y(b)=\sum_i Y_i(b_i)$ 给出真正的普通二阶向量，且
$$
 \boxed{\quad
   \|Y(b)\|_2^2
       =\int_{\mathbb R^3}|p|\left(
           \frac98 d_\perp |\widehat b_\perp(p)|^2
            +\frac1{32}d_\parallel|\widehat b_\parallel(p)|^2
                               \right)\,dp .
       \quad}                                                       \tag{1}
$$
这里及下文用 $\widehat f(p)=\int e^{-ip\cdot x} f(x)\,dx$。测试端可用实配对，计算二阶范数时采用复 Hilbert 空间。

## 横向测试的平面式

先取 $\operatorname{div} b=0$。记
$$
       B(W;n,t)=B_g(W;n,t),\qquad
       \Pi(W;n,t)=B(W;n,t)-B(W;-n,-t)
$$
为[两种取向的端项](radon.md#输入及结论)，不用除二。以 $\mathscr R$ 记 Radon 变换。由于三次导数是奇的，
$$
             \langle W,Z(f)\rangle
                  =\frac12\int_{S^2}\!\int_{\mathbb R}
                      \partial_t^3\mathscr R f(n,t)\Pi(W;n,t)
                                                   \,dt\,dS(n) .   \tag{2}
$$
对紧支测试可直接用原式，Schwartz 测试由截断取得。说明换序时的界。$W$ 及所需固定阶生成元导数有小帽界，球面转动保持该界，平移 $tn$ 的球面 Lipschitz 常数至多为 $1+|t|$ 的固定幂。参数微分也只增加固定阶数和多项式。由[零频的绝对积分 (2)](../screening/zero.md#定义和积分)，$\Pi$ 及所需阶数的参数导数至多按 $|t|$ 多项式增长。因此 (2) 及以下各次分部可用快速尾。

置 $b^*=\mathscr R b$。该向量与 $n$ 正交。确实 $\partial_t(n\cdot b^*)=\mathscr R(\operatorname{div} b)=0$，再用无穷远为零。记 $l(x)=x\cdot b(x)$，有
$$
 \begin{aligned}
     \operatorname{div}_{S^2} b^*&=-\partial_t \mathscr R l,\\
     \sum_i \mathcal K_i b_i&=2x\cdot\nabla l-2l,\\
      \partial_t^3\mathscr R\left(\sum_i\mathcal K_i b_i\right)
               &=-2t\operatorname{div}_{S^2}\partial_t^3 b^* .
 \end{aligned}                                                       \tag{3}
$$
首式把平面积分写成含 $\delta(t-n\cdot x)$ 的积分，在两枚单位切向求导并取迹，所扣的法向项为 $t n\cdot b^*=0$。第二式用散度零。第三式用
$\mathscr R(x\cdot\nabla l)=(t\partial_t-2)\mathscr R l$
及三次微分。于是
$$
 \langle W,Y(b)\rangle
   =\frac12\int\!\!\int \partial_t^3 b^*\cdot
           \left[-\big(\Pi(K_i W;n,t)\big)_i
                           +2t\nabla_{S^2}\Pi(W;n,t)\right] .
                                                                    \tag{4}
$$

对 $v\perp n$，取无穷小转动 $M$，其速度为 $(n\cdot x)v-(v\cdot x)n$。由 (1) 的平面定义，这里指[原端项 (1)](radon.md#输入及结论)，
$$
              \partial_v\Pi(W;n,t)=-\Pi(M W;n,t).
$$
故 (4) 方括号在方向 $v$ 上是 $-\Pi((K_v+2tM)W;n,t)$。将它移到 $t=0$，直接对几何速度作平移有
$$
          \operatorname{Ad}_{\tau_{-tn}}(K_v+2tM)=K_v+t^2 P_v .
$$
切向平移被 $Q$ 消去，再作正转动可取 $n=e_3,\ v=e_i,\ i=1,2$。

在该平图中，将[原球面北图的转动](direction.md#极点变化) $N_i$ 的速度换元，得
$$
                          K_i=-2N_i-P_i,\qquad i=1,2.
$$
这里 $K_i$ 指本页平图的特殊共形，$N_i$ 仍为原球面转动。因 $\Theta$ 与这两个方向的 $K_i,N_i$ 交换，且 $\Theta L_i=-L_i\Theta$，由[改变推进方向 (1)](direction.md#极点变化)得到
$$
 \begin{aligned}
    \Pi(K_i W;e_3,0)
          &=-2 B(N_i(W-\Theta W);e_3,0)\\
          &=\frac{3}{4\pi} Q(W-\Theta W,P^2 L_i g)
            =\frac{3}{4\pi} Q(W,F_i).
 \end{aligned}
$$
第一行把反向测试用 $\Theta$ 表示时还可能带一枚切向反射，由 $g$ 的不变性和 $Q$ 保持该反射即可去掉。由 (4)，取正转动 $k_n e_3=n$，置 $b_i^*(n,t)=(k_n e_i)\cdot b^*(n,t)$，得到
$$
 \boxed{\quad
   \langle W,Y(b)\rangle
      =-\frac3{8\pi}
          \sum_{i=1}^2\int\!\!\int
           \partial_t^3 b_i^*(n,t)\,
               Q(V_{k_n^{-1}}V_{\tau_{-tn}}W,F_i)\,dt\,dS(n).
       \quad}                                                       \tag{5}
$$
该式与切向两枚标架的选择无关。


## 横向项的二次矩

从 (5) 计算普通二阶范数，用[直线谱 (6)–(9)](radon.md#平移谱在一条直线上的限制)的记号 $E(dp)$ 和 $m$。令 $n_p=p/|p|$。有
$$
      Y(b)=-3\pi i\int E(dp)\, |p|
         \int_0^\infty V_{D_s}V_{k_{n_p}}
           \sum_{j=1}^2\big((k_{n_p}e_j)\cdot\widehat b(-p)\big) F_j\,
                  \frac{ds}{s^2}.
                                                                    \tag{6}
$$
中间尺度先截在有限正区间内。事实上与[广义标量的构造 (10)–(11)](radon.md#构造随机变量)同样计算，三次窗导数给 $(-iv)^3$，切向积分给 $(2\pi)^2$ 并限到 $p=vn$，体积换元除 $v^2$。在 $v<0$ 部分要把标架反向。切向标架的变化同时作用于 $b_i^*$ 和 $F_i$ 的向量指标，$\Theta F_i=-F_i$，故恰与 $v$ 的反号抵消。两半轴相加，系数为 $-3\pi i$。

把 $F_i$ 的任意两枚作为输入，谱密度在 $v e_3$ 处是标量阵，因同时施切向正交变换不变。对第一个分量记
$$
               m_{s,t}(p)=m(V_{D_s}F_1,V_{D_t}F_1;p).
$$
沿轴的密度为偶函数。它满足
$$
 \begin{aligned}
   Q(F_1,F_1)&=2(2\pi)^2\int_0^\infty\!\int_0^\infty
                    m_{1,a}(v e_3)\,dv\,\frac{da}{a^2},\\
   l\int_0^\infty\!\int_0^\infty
                    m_{s,t}(l e_3)\,\frac{ds\,dt}{s^2t^2}
          &=\int_0^\infty\!\int_0^\infty
                    m_{1,a}(v e_3)\,dv\,\frac{da}{a^2},\qquad l>0 .
 \end{aligned}                                                       \tag{7}
$$
首式就是所引直线积分，因为 $F_1=P^2 L_1 h$。后一式取 $a=t/s,\ v=ls$，用 $m_{s,t}(p)=s^3m_{1,t/s}(sp)$。绝对可积性也由[直线谱的上盖 (8)](radon.md#平移谱在一条直线上的限制)得到，因为对 $L_1h$ 的相应密度要再乘 $v^4 a^2$ 才是 $m_{1,a}(v e_3)$。

因此尺度截断可在普通二阶中取极限，(6) 的范数平方为
$$
        \frac{9\pi^2}{2(2\pi)^2}d_\perp
                           \int |p|\,|\widehat b(p)|^2\,dp .
$$
这就得到 (1) 的横向部分。


## 纵向测试及两项的正交

记几何标量窗上的表示为 $f\mapsto f\circ a^{-1}$。其微分的符号为几何速度的负号，全群 Casimir 在这份表示上为零，直接代入[微分式 (1)](../modulus/casimir.md#记号和结论)即可。由 $[P_i,K_i]=-2D$，在本图的伸缩 $D$ 下
$$
       C_G=D^2-3D-\sum_{i<j} M_{ij}^2-\sum_i P_i K_i .
$$
[相似协变 (5)](radon.md#输入及结论)的平移、转动、伸缩在 $Z$ 上可微分，故对标量 Schwartz 窗 $a$ 有
$$
           Y(\nabla a)=C_G Z(a)= Z_{C_Gg}(a).                      \tag{8}
$$
首式先在测试上作分布微分。具体地 $-\sum_i P_i Y_i(a)$ 恰为真场与标量窗两份 Casimir 的差。平移与特殊共形的交换子只含伸缩、转动，这两份无误差，故 $-P_jY_i(a)=Y_i(\partial_j a)$。后式用 (2)，将 $C_G$ 从 $W$ 移到 $g$。它与全部群运动及 $P$ 交换，并为形式自伴。可先把 (1) 的平面式作有限参数积分再换序，两个端点的极限由[零频的绝对积分 (2)](../screening/zero.md#定义和积分)及小帽界给出。这里 (1) 的平面式指[原端项](radon.md#输入及结论)。

因此[广义标量的方差 (3)](radon.md#输入及结论)给
$$
              \|Y(\nabla a)\|_2^2
                  =\frac1{32}d_\parallel
                      \int |p|^3|\widehat a(p)|^2\,dp .
$$
该向量与 (6) 正交。确实谱积分在每个方向上移回第三轴时，$C_Gh$ 是切向正交群不变的，而 $F_i$ 是其标准向量。二者沿第三轴的交叉谱密度为零。角方向的取值用[谱密度的角正则性 (6)](radon.md#平移谱在一条直线上的限制)。


对 Fourier 支撑避开零的 Schwartz 三分量窗，普通纵横分解给 (1)。对任意 Schwartz 窗 $b$，从其 Fourier 变换扣去 $\chi(p/\epsilon)\widehat b(p)$，$\chi$ 为一枚光滑紧支截断，在原点附近为一。扣除部分在 (1) 右侧的费用趋于零。按原定义在磁窗测试上也弱趋零，因为扣除部分的
$\int |p|^3 |\widehat b(p)|^2dp$
为 $O(\epsilon^6)$，施一次 $\mathcal K_i$ 后为 $O(\epsilon^4)$。确实 Fourier 侧只有一次微分及一次坐标乘二次微分，在该支撑上至多付 $\epsilon^{-1}$。故由 (1) 的完备延拓所得向量恰给原分布读数。

作为补充，$K_i Z(f)$ 也是普通二阶中的强微分。对光滑球面磁窗多项式 $W$，$V_{\exp(tK_i)}W$ 仍是同类测试，固定有界时间内所需小帽常数有界。对
$\langle V_{\exp(-tK_i)}W,Z(f)\rangle$
微分再积分，所得增量是
$$
       \left\langle W,\int_0^t
                V_{\exp(sK_i)}(Y_i(f)-Z(\mathcal K_i f))\,ds
                                           \right\rangle .
$$
这对普通二阶稠密集成立，故向量相等。除以 $t$ 用强连续性即可。此步没有假定沿特殊共形运动后的紧支测试仍在单一欧氏图内。
