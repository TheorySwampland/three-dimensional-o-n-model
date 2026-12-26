# 平移通量在原函数中的对数系数

**条件定理，研究推导待复核。** 采用[平面混合谱](plane.md)的三维临界自由 XY、W、H、(P)、四点共形及坐标约定。令 $t>0$ 表第二实坐标，$z=x+it,w=x-it$，写
$$
       V(x,t)=\frac{L(r,s)}{\sinh r\sinh s}=U(x,t)+iY(x,t),
       \qquad F(z,w)=\partial_z^2 V(x,t).
$$
这里 $\partial_z=(\partial_x-i\partial_t)/2$。本页的 $c_{h,k}$ 采用[式 (8)](plane.md#变成指数和)，即[另一份频率表示](../pairsector/endpoint.md#结论)中系数的相反数。

## 固定一只实窗

取任意实 $f\in C_c^\infty(\mathbb R)$，在 $1$ 附近等于一，在 $-1$ 附近等于零。则
$$
   \boxed{\quad
       I_f(t)=\int_{\mathbb R}f(x)Y(x,t)\,dx
                 =a_f+\frac{q}{2\pi}\, t\log t+b_f t+O_f(t^2)
                 \qquad(t\downarrow0).
         \quad}                                                     \tag{1}
$$
更加精确地，扣去所写对数项后有单侧光滑延拓。此处只读与两磁腿的配对，不需把它们的角模投影推广到高阶磁词。在 $B>0$ 的分支，(1) 所需的全部响应由一个 $(h,k)=(5/2,1/2)$ 项提供。尚待排除 $B=0$ 时其它频率合计产生同一系数。

## 沿一根圆柱移去硬核

位置为 $(x,t,0)$，磁点在第一轴 $-1,1$。沿用 $F$ 中的磁点归一，记带迹应力与这对磁腿的配对为 $A=T_{xx}$、$J=T_{xt}$ 等，故 $J=-2\Im F$。旋转第二、第三坐标时 $t$ 是半径，$J$ 是第一轴与径向的混合分量。由[分离点守恒及单应力 Ward](../separated/sensor-ward.md#一般速度与接触)，有
$$
     \partial_t(tJ)=-t\,\partial_x A,\qquad
     Q(t)=2\pi t\int f(x)J(x,t)\,dx,\qquad
     Q'(t)=2\pi t\int f'(x)A(x,t)\,dx .
$$
末式的 $f'$ 在两点附近都为零，故右端单侧光滑且 $O_f(t)$，得到有限的 $Q(0+)$。

设 $\chi$ 为近零恒一的光滑紧支径向截断，测试第一轴速度 $f(x)\chi(t/\epsilon)$。先用光滑磁窗集中在两磁点，再在固定 $\epsilon$ 下取点。速度在各窗附近为常数，速度梯度与磁点留有正距，普通分离点核即可取极限。右端只平移右腿，归一后为 $-q/2$。左端 $f'$ 的项为 $O_f(\epsilon^2)$，另一项正是
$$
            \int_0^\infty Q(t)\chi'(t/\epsilon)\,\frac{dt}{\epsilon}.
$$
送 $\epsilon$ 到零，得 $Q(0+)=q/2$。指示整带的 $2\pi t$ 是三维空间中的圆周长。

## 离开磁点的弱边值

在远离 $\pm1$ 的任一开段上，$V,\partial_z V$ 作为 $x$ 的分布，关于 $t$ 有到零的全部单侧导数。事实上由[混合系数上界 (2)](plane.md#一个混合核)，两者在任意较小紧段上至多为 $t^{-1}$ 的固定次幂。区间 $(-1,1)$ 内这是因为 $\Re r=\Re s\asymp t$，而 $\sinh r,\sinh s$ 离开零。区间外可直接延拓。另一方面 $F$ 在这些位置由[应力与点磁腿的联合光滑性](../stress/trace.md#取常数项的近似)可穿过 $t=0$。记 $D=\partial_z V$。两条关系
$$
         \partial_t V=2i D-i\partial_x V,\qquad
         \partial_t D=2i F-i\partial_x D
$$
给出所需弱延拓。具体地，若二者对任意紧支测试的配对为 $O(t^{-m})$，两条时间导数仍有同一幂界，只需对测试再作一次空间导数。从正时间积分回来可将 $m$ 降一，起始取一非整数上界，故有限次后导数可积且原配对连续到零。再用同一两式反复给出全部导数。

于是
$$
 \begin{aligned}
   \frac{Q(t)}{2\pi t}
         &= \int f J
          =\frac12 I_f''(t)-\partial_t\int f' U
                                -\frac12\int f''Y ,\\
   I_f''(t)&=\frac{q}{2\pi t}+\text{单侧光滑项} .
 \end{aligned}
$$
这就证明 (1)。弱延拓只用 $f',f''$，未将整个谱和式逐项带到磁点上。

## 指数和的求和顺序

写 $d=h+k-1,\ m=h-k$。设
$$
 R(t,\theta)=\operatorname{arsinh}(t/\sin\theta),\qquad
 K_f(t;d,m)=-\int_0^\pi
      f(\cosh R\cos\theta)\,
         \frac{\sin(m\theta)e^{-dR}}
                      {\sqrt{t^2+\sin^2\theta}}\,d\theta .
$$
对 $t>0$，$I_f(t)=\sum c_{h,k}K_f(t;d,m)$，绝对收敛。事实上取 $r=R+i\theta,s=R-i\theta$，有
$$
      x=\cosh R\cos\theta,\qquad
      -\frac{dx}{d\theta}=
         \frac{\sinh^2 R+\sin^2\theta}{\sqrt{t^2+\sin^2\theta}},
      \qquad |\sinh r|^2=\sinh^2R+\sin^2\theta .
$$
这些式子直接给积分，且 $R\ge\operatorname{arsinh}t$。令
$$
           {\cal L}_t K=
       \frac{K(4t)-3K(2t)+2K(t)}{2t\log2} .
$$
由 (1)，
$$
 \boxed{\qquad
     \lim_{t\downarrow0}\sum_{h,k} c_{h,k}{\cal L}_t K_f(t;d,m)
           =\frac q{2\pi}.
       \qquad}                                                       \tag{2}
$$
在每个固定模上有
$$
       \lim_{t\downarrow0}{\cal L}_t K_f(t;d,m)=-d m,
        \qquad |{\cal L}_t K_f(t;d,m)|\le C_f d |m| .              \tag{3}
$$
先看极限。除端点任一小固定邻域外，被积函数关于 $t$ 光滑。靠近两端点处令 $u=\sin\theta$，则 $\cosh R\cos\theta=\pm\sqrt{1-u^2}\sqrt{1+(t/u)^2}$；负号对应左磁点。局部被积式是
$$
     -\,\frac{\sin(m\theta)}{u\sqrt{1-u^2}}\,
        f\!\left(\pm\sqrt{1-u^2}\sqrt{1+(t/u)^2}\right)
        \frac{e^{-d\operatorname{arsinh}(t/u)}}{\sqrt{1+(t/u)^2}}
          \,du .
$$
对右点，第一因子含符号为 $-m+O_m(u^2)$。后两项的乘积记为 $g(u,t/u)$，其关于第二变量 $v$ 的零阶及一次 Taylor 系数为 $1,-d$。左点的两系数均为零。故右点常系数部分的积分含
$$
           m d \int_t^{u_0} (t/u)\,du
                        =-m d\,t\log t+O_{d,m}(t).
$$
为精确识别有限差分的极限，在 $u<t$ 中令 $u=t a$，所得积分除以 $t$ 后有极限。在 $t\le u\le u_0$ 中扣去常数及线性两项后也令 $u=t a$，余项除 $t$ 后的被积函数受 $C_{d,m}a^{-2}$ 支配。原常数和线性两项中 $O_m(u^2)$ 的余量直接积分到零。故整个余项为常数加线性项再加 $o(t)$，足以推出极限。

为证统一界，用 $|\sin(m\theta)|\le|m|\sin\theta$，$m=0$ 时恒为零，否则 $d\ge |m|\ge2$。将积分限于 $\sin\theta\le d t$，三项分别以 $C_f |m|$ 乘区间长度上盖即可。余下区域对 $t$ 作二阶 Taylor 估计，常数和一次项均消去。各被积式的二次导数由 $C_f |m| d^2/\sin^2\theta$ 控制，因 $t'/\sin\theta\le4/d$ 于 $t'\in[t,4t]$。这一区域的 $\sin^{-2}\theta$ 积分至多 $C/(d t)$，得 (3)。

特别在 $\sum |c_{h,k}|d|m|<\infty$ 时，(2) 化为 $\sum c_{h,k}d m=-q/(2\pi)$。若 $B>0$，由[单项识别](../pairsector/endpoint.md#极限只有两种)恰有 $c_{5/2,1/2}=-\Delta/(4\pi)$，代入取 $d=m=2$ 确得这一数。一般情形并未取得绝对可和性，须使用 (2) 指定的求和次序。
