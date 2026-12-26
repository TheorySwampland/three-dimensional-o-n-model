# 近展开角的幂次收缩

**暂停异侧步骤及其后果。** [原异侧比较](same.md#直线两侧也能分离)在链式展开时少了一份条件。因此本页 (3) 未证，(1)、(4) 至 (9) 中依赖它的结论均暂按条件推论读取。(2) 及其按间距的角带上盖不经此步，见下文 (5) 的推导。

[两端不等角的独立证明](band.md)已给出异侧长斜翼的平均小量和按二进角档的可和上界，仍未给出原尝试中的角带差与幂次下降。

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，按[共同转角、格胞平移](../modular/mean.md)读数。用该页的 $P_k$ 及 $0<\sigma<1$，令 $\ell=\log 2$。存在 $\rho>0$，对每个 $k\ge1$、$0<b\le1/16$ 有
$$
 \boxed{\quad
       m_b(k\ell)+b^{-1} C_b(0,2^k)\lesssim b^\rho P_k .
       \quad}                                                       \tag{1}
$$
这里 $K_c(l)=K(\pi-c,l)$ 是转角 $c$ 的无限凸角读数，$m_c(t)=\int_0^{e^t} l K_c(l)\,dl$，$C_b$ 是[两相反折点的水平力积分](straight.md#共线起步)。无需压强均值界。幂次可以很小，未作优化。

证明使用[同侧两折线的长臂截断](same.md#长臂截断)、[阶梯熵差的下界](straight.md#转平两端)和[近远两翼的不同参考线](shift.md#先分开左翼的近端和远端)。不使用先前的下降率。关键是把一根斜翼的折点**一直向远处推**，使截断处不再留下与角度无关的费用。

## 一根薄带对一根斜翼

令 $H=\{y>0\}$。取 $0<h\le1/64$，$r>0$，在横轴下方取两个有界的测试区
$$
   A\subset\{x<0,\ -hr<y<0\},\qquad
   B\subset\{x>r,\ -hx<y<0\}.
$$
两者的长度没有共同上界。用[左、右翼和根增量](same.md#两条折线的比较) $U_u,V_{v,x},q(u,v,x,l)$。置
$$
 \begin{aligned}
    d_j&=2^{j-2}r,\qquad v=4h,\qquad a_j=4h\,2^{-j},\\
    \Phi(h,r)&=\sum_{j\ge0}\int_0^{a_j}du\int_0^\infty l
             [q(u,v,d_j,l)-q(u,v,3d_j,l)]\,dl .
 \end{aligned}
$$
每项非负，先允许和为无穷大。则
$$
                          I(A:B\mid H)\le\Phi(h,r).                 \tag{2}
$$

事实上 $B\subset V_{v,2d_0}$。先以 $H_N=H\cup\{x<-N\}$ 为条件，把 $V_{v,2d_0}$ 依次缩成 $V_{v,2d_1},\ldots,V_{v,2d_m}$。由链式公式，
$$
 \begin{aligned}
 I(A:B\mid H)
  \le{}& I(A:H_N\setminus H\mid H)+I(A:V_{v,2d_m}\mid H_N)\\
       &+\sum_{j=0}^{m-1}
         I(A:V_{v,2d_j}\setminus V_{v,4d_j}
                                   \mid H_N V_{v,4d_j}).
 \end{aligned}
$$
固定 $m$ 足够大，使 $d_m$ 超过 $A$ 的直径和距原点距离的百倍。两项首费在 $N$ 充分大时均由[直线带](../action/start.md#小高度的起步)上盖。以 $A$ 的横向中点为心，在尺度固定小倍数的 $d_m$ 读，除 $H$ 外的远端及附加条件均在外框以外，测试相对高度 $O(hr/d_m)$。固定 $r,h,A$，该上盖随 $m\to\infty$ 趋零，因 $P_{\lfloor\log_2 d_m\rfloor+O(1)}=O(d_m^\gamma)$，$\gamma<1$。

第 $j$ 项将左测试放大至顶点在 $(d_j,0)$ 的 $U_{a_j}$ 截于 $x>-N$ 的部分。这是可行的，因为 $d_j\tan a_j\ge hr$。两次右折点相对于该左顶点的距离恰为 $d_j$ 和 $3d_j$。对左边从零转到 $a_j$，如[转角展开 (3)](same.md#两条折线的比较)，得到 $\Phi$ 中的第 $j$ 项，暂时带有左端截线。对 $N$ 从 $L$ 到 $2L$ 平均再令 $L\to\infty$，由[长臂截断 (4)](same.md#长臂截断)可去掉截线。该处的截断长度是 $N+d_j$，固定 $m$ 时只差固定平移，在 (5) 后的消尾估计中把积分区间改成 $[L+d_j,2L+d_j]$ 即可。最后令 $m\to\infty$ 得 (2)。

## 改成异侧

令 $P=\{y<0\}$，$A$ 如上，$B\subset\{x>r,\ 0<y<hx\}$，取 $6h\le1/64$。则
$$
                I(A:B\mid P\setminus A)\le2\Phi(6h,r/3).           \tag{3}
$$
在 $r/3<x<2r/3$ 先挖去横轴下高 $hr$ 的带 $C$。按[直线两侧的比较](same.md#直线两侧也能分离)，左侧至多为
$$
             I(A:C\mid P^c)+I(A:B\mid P\setminus(AC)).
$$
第一项按 (2) 上盖，右侧测试 $C$ 在起点 $r/3$ 的高度要求已满足。第二项以 $P'=\{y<-hr\}$ 为基础，将原条件中 $P'$ 以上的水平带截在 $|x|<L$。对固定 $A,B$，让 $L\to\infty$，该条件互信息趋于未截断的值，因为两个单侧条件熵各自沿嵌套穷竭收敛。

每次截断后，将带在空隙 $C$ 左右的两段分别并入 $A,B$，只会给上界。改用横坐标 $x'=x-r/3$ 和高度 $y'=y+hr$。左边全部落在 $x'<0$，高度至多 $hr$。右边从 $x'>r/3$ 开始，所加的带高至多 $hr$，原来 $x>r$ 的部分高度至多 $h(x+r)\le6h x'$。由反射后的 (2)，仍至多为 $\Phi(6h,r/3)$，与截断长度无关。这给出 (3)。

## 阶梯的每一层

对 $b$ 充分小，有
$$
                  C_b(r,2r)\le4\Phi(48b,r/6).                     \tag{4}
$$
具体用[两次换参考线](shift.md#先分开左翼的近端和远端)的 $d_w,e_w,g_w$，$r\le w\le2r$。先取任意大 $N$，$K=8N$，在 $w<x<N r$ 上分别将
$p_{g_w}-p_{d_w}$、$p_{e_w}-p_{g_w}$ 换到该页的两组有界测试，按 $dx\,dw$ 积分并乘 $\tan b$。两次上界均可用 (3)，尺度 $r/2$，相对高度 $8b$。

* 第一组在原水平线上读，左侧下翼长至多 $2r$、高至多 $r\tan b$，右侧上翼从 $x>r$ 开始，高度至多 $x\tan b$。
* 第二组在倾斜坐标 $X=x\cos b+y\sin b,\ Y=-x\sin b+y\cos b$ 中读。右下测试在 $X>0$，深度至多 $2r\sin b$，左上测试在 $X<-r\cos b$，高度至多 $-X\tan b$。将 $X$ 反向即可。

这一步只用该页在 $Q_{K r}$ 中保持三图不变的构造及链式公式，未采用带有 $K$ 的角度上界。两次截断误差与减掉的远尾由[两侧截断及尾积分](straight.md#只留下两个有界的翼)合计至多
$$
            C b\left[\frac{L(\log(Kr))}K+\frac{L(\log(Nr))}N\right].
$$
对固定 $r$ 令 $N\to\infty$，由局部费用的 $e^{\gamma t}$ 上盖即趋零。这里可取单位时间窗的共同上盖，如[端点的局部误差](polygon.md#端点的局部误差)。故得 (4)。

## 在间距上先求和

简记 $m_c[k]=m_c(k\ell)$。取 $D\ge2$ 为整数，$0<\delta<1/2$，对每个 $k\ge1$ 有
$$
 \begin{aligned}
 \frac{C_b(0,2^k)}b
   \lesssim\sum_{j\ge0}2^{-j}\Big[
      &(1+\delta)m_{512b}[k+j+D]
               -m_{\delta 2^{-j}b}[k+j+D]\\
      &+\sum_{s\ge D-1}2^{-s}m_{512b}[k+j+s+1]\Big] .               \tag{5}
 \end{aligned}
$$
常数独立于 $D,\delta,k,b$，要求 $b$ 足够小使所有几何比较适用。

因为每个距离 $0<w\le2^k$ 都被读到 $\ell$ 长度，
$$
       \ell C_b(0,2^k)\le \int_0^{2^k} C_b(r,2r)\frac{dr}r .
$$
用 (4) 并换到 $\Phi$ 第 $j$ 项，积分变量变为 $x=2^{j-2}r/6$，$0<x\le 2^{k+j}/24$。此项中 $v=192b$，$0<u<192b\,2^{-j}$。令 $q_x(l)=q(u,v,x,l)$。由[支线平移 (2)](same.md#两条折线的比较)，
$$
         K_u(l)\le q_{3x}(l)\le q_x(l)\le K_{u+v}(l),\qquad
                      q_{3x}(l)\ge q_x(l+2x).
$$
在 $l\le 2^{k+j+D}$ 的部分，先按 $dx/x$ 积分。对任意 $U>0$ 有
$$
     \int_0^U [q_x(l)-q_{3x}(l)]\,\frac{dx}x
               \le (\log 3)[K_{u+v}(l)-K_u(l)] .
$$
事实上把下端先截在 $\epsilon$，换元后只余 $[\epsilon,3\epsilon]$ 的正项和 $[U,3U]$ 的负项，再令 $\epsilon\downarrow0$。因此最短距离没有额外对数。乘 $l\,dl$ 积分后，对 $0<u<\delta\,2^{-j}b$ 只用上项 $m_{512b}$，其余用两个角的差。这给 (5) 第一行。

在 $l>L=2^{k+j+D}$ 的部分，先在 $l$ 上用平移不等式。因 $2x<L$，
$$
 \begin{aligned}
   \int_L^\infty l[q_x(l)-q_{3x}(l)]\,dl
      &\le \int_L^{L+2x} l K_{512b}(l)\,dl
                              +2x\int_L^\infty K_{512b}(l)\,dl\\
      &\lesssim x\int_{L/2}^\infty K_{512b}(l)\,dl.
 \end{aligned}
$$
这里先在有限上端相减，舍去未抵消的负项。第二行使用 $K_{512b}$ 随距离不增。再积 $dx/x$，把距离按 $[2^{k+j+s},2^{k+j+s+1}]$ 分段，代价至多是 (5) 第二行的内和。最后对 $u$ 的积分给公共因子 $O(b2^{-j})$。所有非负差均可用 Tonelli，(5) 的右端由 $P_{k+a}\lesssim 2^{\sigma a} P_k$ 收敛。

## 线性收缩

在角度指标 $n$ 充分大时令
$$
               \mathcal M(n)=\sup_{k\ge1}
                            \frac{m_{2^{-n}}[k]}{P_k} .
$$
由[半圆盘上界](polygon.md#结论)可知有界，且随 $n$ 不增。对正整数 $J$ 在 $n\le i<n+J$ 用 (5)，$b=2^{-i}$。根据[转平的原格下界 (3)](straight.md#共线起步)，
$$
              m_{2^{-n-J}}[k]\le \frac{2A_b(k\ell)}b
                                      \le \frac{2 C_b(0,2^k)}b.
$$
固定 $k,j$ 后再对 $i$ 平均。令 $d=\lceil\log_2(1/\delta)\rceil$。第一行中的角带差为两个单调量之差，上端角度指标为 $i-9$，下端角度可再减至指标 $i+j+d$。全部正差的平均至多为
$$
           \frac{9+j+d}{J}\, m_{2^{9-n}}[k+j+D].
$$
先作这个平均，再对 $k$ 取上确界。用 $P_{k+a}\lesssim 2^{\sigma a}P_k$，对 $j$ 有 $(1+j)2^{-(1-\sigma)j}$ 可和。于是
$$
 \boxed{\quad
   \mathcal M(n+J)
    \le C\left[2^{\sigma D}\left(\frac{1+d}{J}+\delta\right)
                           +2^{-(1-\sigma)D}\right]\mathcal M(n-9).
 \quad}                                                             \tag{6}
$$
依次固定充分大的 $D$、充分小的 $\delta$ 和充分大的 $J$，使系数至多为 $1/2$。迭代得 $\mathcal M(n)\lesssim 2^{-\rho n}$，其中可取 $\rho=1/(J+9)$，再用单调性插值。将这份上盖代回 (5)，此时可舍去负号项，两个几何和均收敛，得到 $C_b$ 的结论。固定正下界以上的角度直接估计 $F_b(w)$。在右折点的距离 $c w$ 内，两图都与同一凹角相同，由[局部角式](../secant/corner.md#局部式)，增量差的积分至多为 $C L(\log w)/w$，远段同样使用半圆盘尾。对 $w\ge1$ 积分可用 $F_b(w)\lesssim b L(\log w)/w$，$w<1$ 用 $F_b\lesssim b^2$。由此证毕 (1)。

## 直臂、作功和有限割线

必要时减小 $\rho$，取 $0<\rho<1$。用[每个原格前缀的读数](shift.md#直臂和力可省去全部额外级数)，$0<R,r\le2^k$，$R/r\in[1/\Lambda,\Lambda]$。则
$$
 \boxed{\begin{aligned}
  &\sup_{0<u\le2^k}|E_b(\log u)|/b+
        \int_{-\infty}^{k\ell}\!
           \left[\Delta_b(e^t)/b+U_b(t)
                 +\int_0^b J_\infty(e^t,\theta)\,d\theta\right]dt\\
  &\quad +(R+r)I_b(R,r)+
      \int_{-\infty}^0\big[(R+r)e^s I_b(Re^s,re^s)
         +W_b(Re^s,re^s)+W_b(re^s,Re^s)\big]ds
                      \ \lesssim_\Lambda b^\rho P_k .
 \end{aligned}}                                                     \tag{7}
$$
$U_b$ 在这里为[单肩误差](../modular/solo.md#误差)。上式对它只需 $0<b\le 10^{-6}$，大角用同一定义延拓。另有
$$
 \boxed{\qquad
  0\le \int_{-\infty}^{k\ell}(Y-F_v)(t)\,dt
                   \lesssim v^{\rho/(3+3\rho)}P_k,\qquad 0<v\le1 .
       \qquad}                                                     \tag{8}
$$
这里 $F_v$ 是有限割线，与上节使用的水平力区别。对 (2)、(3) 中实际的两组测试，取 $r=e^t$，在几何条件下可有任意长的有界支撑。由 (5) 的同一积分估计以 $h$ 代替 $b$，有
$$
        \int_0^{k\ell} I(A:B\mid\text{对应条件})\,dt
                             \lesssim h^{1+\rho}P_k .               \tag{9}
$$

说明 (7)。由[两次圆角替换 (4)](shift.md#用两次有方向的圆角替换控制力)和[圆角的下界](tip.md#圆角的单侧上界)，
$$
   2R\int_0^b I_u(R,R)\,du+2E_b(\log R)
       \le C_b(0,2R\tan(b/2))\le C b^{1+\rho}P_k,\qquad
             E_b(\log R)\ge -C b^3P_k .
$$
因此圆角的绝对值和同半径开角平均力均有上盖。由力的角度、半径单调性，先用 $2b$ 控制 $b$，再把两半径都换成较小者。两侧作功积分用[精确的原始函数](tip.md#力和作功)。对 $\Delta_b/b$ 积分用[孤立角公式](../secant/cap.md#孤立的圆角)。在 $0\le\theta\le b/4$，$\tan(b/4)-\tan(\theta/2)\gtrsim b$，故 $\Delta_{b/2}/b$ 上盖常数倍的 $U_b$，也可用 $\Delta_{4b}/b$ 上盖零至 $b$ 的直臂读数。最后对角度 $2^{-j}b$ 的相邻力差用[开角方向 (5)](../modular/angle.md#开角方向)，与[对数半径上的力积分](shift.md#直臂和力可省去全部额外级数)相同，现在直接求几何和。需要开角为 $2b,4b$ 时只对充分小 $b$ 使用，固定正下界以上用原有总量上盖。

对 (8) 使用[圆角割线的平滑比较 (4)](tip.md#有限割线)。取 $n$ 在 $v^{-1/(3+3\rho)}$ 的一倍至二倍，$\eta=n^{-\rho}$，$\phi=\pi/(2n)$。该比较的推导对这里的参数成立，因为 $v\le\eta\tan\phi/4$ 且 $\log(1+v/(2\tan\phi))=O(\eta)$，只需 $v$ 充分小。把时间上盖延至 $-\infty$，可先在 $[-L,k\ell]$ 取光滑上盖再放大 $L$。常数仍一致，因为[全导数余项 (3)](../secant/round.md#固定边数的圆角)在负时间可以直接用该页 (2) 中的 $X+Y+U_{4\phi}$ 的常数倍积分，$X,Y$ 及直边误差 $\mathcal B$ 在该处可积，单肩用 (7)。按 (7)，角项的合计代价为 $C n^{-\rho}P_k$。其余项
$$
            \eta+v n^3\eta^{-2}
              \lesssim v^{\rho/(3+3\rho)}
$$
即得所述幂次。

因此按 $b_j=2^{-j}$ 或 $v_j=2^{-j}$ 读的 (7)、(8) 中各项，允许再乘 $2^{\xi j}$ 后求和，仍只付 $O(P_k)$，其中 $0<\xi<\rho/(3+3\rho)$。所有这些估计先按实际格距成立，并不要求先取平静场或伸缩不动场。
