# 同向相切、反向相切和一条尖射线

**原格恒等式及条件极限，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[共同角胞平均](../modular/mean.md)，使用[水平力](../modular/force.md#平面轮廓)和[孤立圆角](cap.md)。把右边界的曲率允许换号或集中为一条直射线。下文把历时读数与末端读数分开。后一种读数有一个在右半径降到零时才出现的差值，等于[零角质量](../selection/prefix.md#选择前缀)的一半。

## 两种力

对 $0<b,c\le 1/16$，$R>0$，$r\ge0$，$x\ge0$，写
$$
  q_{R,b}(x)=
  \begin{cases}
     R-\sqrt{R^2-x^2} &x\le R\sin b,\\
     x\tan b-R(\sec b-1)&x>R\sin b.
  \end{cases}
$$
$r=0$ 时规定 $q_{0,c}(x)=x\tan c$。设 $\epsilon=\pm1$。取左半段 $y=-q_{R,b}(-x)$，右半段 $y=-\epsilon q_{r,c}(x)$，$J$ 是两段合成的图形下方。$A$ 保持左半段、右半段换成水平线，$B$ 保持右半段、左半段换成水平线。各点切线角按从左向右走记为 $\phi$ 和 $-\epsilon\theta$，其中 $0\le\phi\le b$，$0\le\theta\le c$。右尖射线时 $\theta=c$。用弧长 $dl$，$h$ 是边界单点的条件熵增量。定义
$$
 \begin{aligned}
 F^\epsilon_{b,c}(R,r)
   &=\epsilon\int_{x<0}\sin\phi\,[h(J)-h(A)]\,dl\\
   &=\int_{x>0}\sin\theta\,[h(J)-h(B)]\,dl\ \ge0 .                    \tag{1}
 \end{aligned}
$$
$\epsilon=+1$ 表示左右都是凸弧，$\epsilon=-1$ 时是[双肩](../modular/fillet.md#公式)的一凸一凹，$F^-_{b,b}(R,r)=I_b(R,r)$。

为证第二式，由[互补增量和斜率 (1)](../modular/complement.md#无限轮廓的互补增量和两端的斜率)，$\int h\,dx$ 只依赖两端斜率，且为两个端点函数之差。作一个小的共同坐标转动后，所有轮廓仍是单值图形。于是 $\int h\,dy$ 也有同一性质。各自的绝对可积性来自直线的半圆盘尾。将 $J,A,B$ 和全水平线以 $+,-,-,+$ 的符号相加，$dy$ 版正给 (1)。非负性及以下单调性只用包含关系，
$$
     F^\epsilon_{b,c}(R,r)
       \quad\text{随 } b,c\text{ 不减，随 } R,r\text{ 不增。}
$$
固定左段时用第一式，固定右段时用第二式。特别 $F^\epsilon_{b,c}(R,r)\le F^\epsilon_{b,c}(R,0)$。锐化另一侧不改变已固定段上的积分权。

## 同一只圆盘上的两段

设 $R=e^t$，$g(t)=Y(t)-X(t)$，$W_{2b}(t,\theta)$、$U_{4b}(t)$ 用[单肩误差](../modular/solo.md#误差)的记号，区别于双肩作功。则
$$
 \boxed{\quad
  R F^+_{b,b}(R,R)=\frac1{\cos b}
        \left[\tfrac12\int_0^b J_\infty(R,\theta)\,d\theta
                + U_{4b}(t)-\tfrac{1-\cos b}{2}g(t)\right] .
 \quad}                                                             \tag{2}
$$
其中涉及 $U_{4b}$ 的应用只取 $4b\le10^{-6}$。

事实上 $J$ 恰为一只总开角 $2b$ 的孤立肩。由对称性和斜率公式，$\int_{x<0} h(J)\,dx=s_*\sin b/2$。$A$ 在负半段的 $\int h(A)\sin\phi\,dl$ 为 $s_*(1-\cos b)/2$，由[孤立读数 (2)](../modular/complement.md#无限轮廓的互补增量和两端的斜率)。在 (1) 中用
$\sin\phi=\tan b\cos\phi-\sin(b-\phi)/\cos b$，末项只在弧上非零。由此
$$
 F^+_{b,b}(R,R)
     =\frac1{\cos b}\left[
         \frac{s_*}2(1-\cos b)
            -R\int_0^b\sin(b-\phi)h(J,z_\phi)\,d\phi\right].
$$
将 $\theta=b-\phi$ 改为从外端量的圆心角，用 $2R^2 h_D=R s_*+g(t)$，即得 (2)。

沿[一份好前缀](../selection/prefix.md#选择前缀)，使用 $T_i,R_i=e^{T_i},\langle\cdot\rangle_i$、$j_0$ 和[两种末端量](../selection/work.md#前缀上的三项分解) $p_*,\alpha$。这里和下文均需 $\liminf P_k/k<\infty$，此条件现由[全尺度压强](../cofinal/bound.md)保证。可把 $Y+X+\sum_j\sup_{\lambda\in I_j}U_\lambda$ 和下文需要的可数份可用费用一并加入末端 $o(T_i)$ 的要求。由 (2)，
$$
 \boxed{\quad
 \lim_{b\downarrow0}\limsup_i\langle e^t F^+_{b,b}(e^t,e^t)\rangle_i
   =\lim_{b\downarrow0}\liminf_i\langle e^t F^+_{b,b}(e^t,e^t)\rangle_i
   =j_0/2 .
 \quad}                                                             \tag{3}
$$
对单肩误差，可先取二进 $b$ 并使每个固定角的均值有极限。由[角带和 (1)](../modular/solo.md#误差)可求和，故缩角时消失。对 $J_\infty$ 用极限测度在 $[0,b)$ 和 $[0,b]$ 的两侧界，$g$ 的系数趋零，最后用单调性。

在末端却有不同结论。对固定的充分小 $b,c>0$ 以及任意固定 $p,q>0$，
$$
 \boxed{\quad
   \lim_i\frac{p R_i}{T_i} F^+_{b,c}(pR_i,qR_i)=0,\qquad
   \lim_i\frac{p R_i}{T_i} F^-_{b,c}(pR_i,qR_i)
                           =\frac{p}{p+q}p_* .
 \quad}                                                             \tag{4}
$$
第一项上盖可把两半径都改为 $\min(p,q)$ 以下的一份固定有理倍数，把两开角都增到一个固定小角。将末端要求加进全部正有理倍数的平移，再用 (2)。第二项把两开角分别夹到同一小角，应用[任意固定半径比的实角读数](../selection/work.md#前缀上的三项分解)。两式不需要在末端把 $Y$ 的时间平均代入单点公式。

## 第二个半径取零

对固定 $0<b\le 1/128$，$0<u<b/4$ 有原格式
$$
 \boxed{\quad
     \int_0^u R F^\epsilon_{b,v}(R,0)\,dv
           =A_u(t)+\frac{\epsilon u}{2\pi}
                         [D_*(R)-C(t)]+O_b(L_b(t)) .
 \quad}                                                             \tag{5}
$$
$L_b$ 是[可用费用](corner.md#局部式)。证明让一条水平射线的起点在固定圆上移动，这样水平力直接成为扣周长熵差的角导数。

### 移动水平线的端点

先固定 $B_0\in\{b/2,3b/2\}$，这里 $B_0$ 只表示左端角度。画圆心为 $(0,-R)$、半径 $R$ 的圆，用
$$
 z(w)=(-R\sin w,R(\cos w-1)),\qquad
 e(w)=(\cos w,\sin w).
$$
取圆弧从 $z(B_0)$ 走到 $z(w)$，左端用切线延长，右端用水平线向右延长，$|w|\le u$。右端转角为 $w$，保留的圆弧角度为 $\beta=B_0-w$。坐标转到右端切线水平，整图正是 (1) 中 $R,0,\beta,|w|,\epsilon=\operatorname{sgn} w$ 的组合。

在充分大方框内取原坐标的图形下方，记扣周长后的熵为 $S_*(w)$，只取它相对于 $w=0$ 的差在大框趋无穷时的极限。由[转平端点的截断论证](../modular/fillet.md#转平两端)，活动的右横线速度 $-R\sin w$ 乘其 $h$ 的积分给熵变分，方框处另有 $s_*/2$ 乘这一速度，恰与方框右边长度变化的扣项抵消。此处左边界固定，活动横线以外的圆弧只截短或加长，法向速度为零。紧参数区间的绝对可积上盖仍用单点界和水平尾的半圆盘。圆弧长度和横线长度的导数之和为 $R(\cos w-1)$。由[角的总积分](corner.md#局部式)，
$$
      -R\sin w\int_0^\infty K(\pi-w,l)\,dl
                      =\tfrac12s_* R(\cos w-1).
$$
扣去这项后，按 (1) 第二式，有
$$
          \partial_w S_*(w)
              =-R\,\operatorname{sgn}(w) F^{\operatorname{sgn}w}_{B_0-w,|w|}(R,0).
                                                                    \tag{6}
$$
导数指差值的原始函数，按几乎处处参数理解。公式也可在 $w$ 的单侧直接积分到零。

### 从尖点算同一份熵差

把弧换成两根相切的线段，新增顶点在 $z(w)-R\tan(\beta/2)e(w)$。此时两个有号转角依次为 $\beta,w$。顶点距离和左右活动边的局部余量都有固定倍数 $R$ 的下界，常数可依赖 $b$，$w=0$ 为平角标记。对两个顶点之间的斜边及右侧横线用[角度变分](corner.md#角度变分)，横线无限远部分用半圆盘尾，左侧切线法向速度为零。端点截断同 (6)，因此扣周长熵差为
$$
             -A_\beta(t)-A_w(t)+A_{B_0}(t)+O_b(L_b(t)).
$$
将左顶点圆回去，右端切点正好在第二个转角处。圆角改变量仍是 $E_\beta(t)+O_b(L_b(t))$。具体地，照[同向圆角的折线](cap.md#同向的圆角一直圆到内切盘)扩大待削区。以该角的两切点连线方向为横轴、圆心为原点，切点横坐标为 $\pm d$，$d=R\sin(\beta/2)$。左、右射线均向两端单值延续，故在 $-d<x<d$ 内当前尖角图形与孤立尖角完全一致。两图即使不嵌套，也可先取交再比较两次。距任一切点的横距为 $\rho$ 时，折线只移动 $O(\rho^2/R)$，当前活动边与切点有正比于该段长度的余量。逐段相消即可，并不要求切点另一侧是同一直线。

[固定角的方形基准 (5)](work.md#固定角的方形基准)可在 $\beta\in[b/4,2b]$ 上取共同费用。事实上该处只需两个外侧二进角夹住整个区间，(1) 中的局部项按[固定倍率的上盖](cap.md#同向的圆角一直圆到内切盘)处理。因而两份改角给
$$
 \begin{aligned}
 S_*(w)-S_*(0)
    &=-A_\beta(t)-A_w(t)+A_{B_0}(t)+E_\beta(t)-E_{B_0}(t)+O_b(L_b(t))\\
    &=-A_{|w|}(t)-\frac{w}{2\pi}[D_*(R)-C(t)]+O_b(L_b(t)).
 \end{aligned}
$$
取 $w=\epsilon u$，与 (6) 比较，就得到 (5) 左边的开角 $b$ 换为 $B_0-\epsilon v$ 的版本。两种 $B_0$ 分别在整个积分段中使它小于、大于 $b$，由开角单调性夹出 (5)。

## 两个方向有相同的跃差

在上述同一列上，加入一组固定角所需的末端费用即可。于是对任意固定的充分小 $b>0$，
$$
 \boxed{\begin{aligned}
 \lim_{c\downarrow0}\limsup_i\frac{R_i}{T_i}F^+_{b,c}(R_i,0)
   &=\alpha-p_*/2=j_0/2,\\
 \lim_{c\downarrow0}\limsup_i\frac{R_i}{T_i}F^-_{b,c}(R_i,0)
   &=\alpha+p_*/2=p_*+j_0/2 .
 \end{aligned}}                                                     \tag{7}
$$
两个 $\limsup$ 均可改为 $\liminf$。事实上将 (5) 除以 $u T_i$，用 $(D_*(R_i)-C(T_i))/(\pi T_i)\to -p_*$ 及 $A_u(T_i)/T_i\to a(u)$。由 $F$ 关于第二个开角不减，用区间 $[0,c]$ 和 $[c,2c]$ 的均值夹住单点。再送 $c\downarrow0$，$a'_+(0)=\alpha$，[三项分解 (3)](../selection/work.md#前缀上的三项分解)给出所列右端。第一开角只需在可数个固定值上安排末端，再由单调性夹逼。

若第二半径先取 $qR_i$，在 (4) 中先令 $i\to\infty$ 再令 $q\downarrow0$，两侧依次为 $0,p_*$。若像 (7) 那样直接取尖射线，两侧都多出 $j_0/2$。因此零角质量还可由这两个几何极限是否交换来检验。

另由[反角阶梯的转矩比较](../selection/torque.md#在已选前缀上的后果)，在所述前缀条件下 $\alpha=j_0=p_*=0$，故两种接合的这份跃差都消失。这一消去不需要先取 (7) 的极限。
