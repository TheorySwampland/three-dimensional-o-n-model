# 多个间隔同时转动的交域

**研究推导，待复核。** 将[单一转角](radial.md#保留每个高度的精度)推广至若干连续的间隔。关键在于每段可独立转动时，控制复高的条带宽度仍是单个交域的宽度，允许各段的实角相差很大。

## 独立条带

设 $\pi/4<a<\pi/2$，$I=[-a,a]$，$K$ 为其内点紧集。固定 $0<\sigma<1/2$。对大 $R$ 有一列函数 $D_j(z_1,\ldots,z_k)$，$j\ge0$，在
$$
                 \Re z_l\in I,\quad |\Im z_l|\le j+H
$$
的邻域全纯，在该积集上一致有界。这里 $H$ 可取依赖于 $a,K,\sigma$ 的充分大常数。假设
$$
 \begin{aligned}
     \sup_{I^k}|D_0|&\le C e^{-cR},\\
     |D_j-D_{j-1}|&\le C \exp(-cR e^{-2j})
        \quad\text{当}\quad \Re z_l\in I,\quad
                         |\Im z_l|\le j-1+H/2 .
 \end{aligned}                                                      \tag{1}
$$
取 $M=\lceil\sigma\log R\rceil+C_0$，$C_0$ 为充分大的固定整数。则对每个 $N>0$，
$$
 \boxed{\quad
 \sup_{x_l\in K,\ |y|\le\sigma\log R}
       |D_M(x_1+iy,\ldots,x_k+iy)|\le C_N R^{-N}.
       \quad}                                                       \tag{2}
$$
在 $K$ 和虚高稍有余量时可取任意固定阶的共同角导数，常数依赖阶数。这里虚高一致。若直接用所有 $z_l=x_l+z$ 的共同条带，它可能很窄。

## 映到同一复变量

取 $\pi/4<a'<a$，记 $\nu=\pi/(2a)$，$\nu'=\pi/(2a')<2$。先设 $y\ge1$。映射
$$
                    w=\sin(\nu\zeta)
$$
把 $|\Re\zeta|<a,\ \Im\zeta>0$ 双全纯映到上半平面，底边对应 $(-1,1)$。由正弦的反函数或边界像即可看出。

给定 $x_l\in K$，令
$$
 u_l=\sin(\nu(x_l+iy)),\qquad
 W=\sinh(\nu(y+B)),\qquad
 A_l=\frac{|u_l|^2}{W\Im u_l},\qquad
 B_l=\frac{\Re u_l}{W\Im u_l} .
$$
选固定 $B>0$ 足够大，则 $0<A_l<1/8,\ |B_l|<1/8$，因为 $\Im u_l\gtrsim_K e^{\nu y}$。取
$$
       \phi_l(\zeta)=\nu^{-1}\arcsin\!\left(
                           \frac{A_l w}{1+B_l w}\right)
$$
用上述逆支。分式保上半平面，在 $\zeta=i(y+B)$ 处恰取 $u_l$，故
$$
   \phi_l(i(y+B))=x_l+iy .
$$
当 $\zeta$ 在底边时，分式落在 $(-1,1)$，各 $\phi_l$ 为实。在 $|\Re\zeta|\le a',\ v=\Im\zeta\ge0$ 上，
$$
            |\Re\phi_l|\le a,\qquad
                 0\le\Im\phi_l\le v+C_1.                            \tag{3}
$$
确实 $v\le1$ 时 $|B_l w|\le\cosh(2)/8<1/2$，而 $v\ge1$ 时 $\Im w\ge c|w|$，故分母模有一致正下界。分式的模至多 $C e^{\nu v}$，用 $|\sin(u+iv')|\ge\sinh v'$ 即得 (3)。

## 相合的传递

取 $2<\kappa<1/\sigma$ 和充分大的固定 $h$，使
$$
      \frac{\sinh(\nu'h)}{\sinh(\nu'(h+1))}\ge e^{-\kappa}.
$$
令 $H\ge2(C_1+h+2)$。对 $D_j(\phi_1(\zeta),\ldots,\phi_k(\zeta))$，(1) 和 (3) 给出 $| \Re\zeta|\le a'$、$0\le v\le j+h$ 时的统一有界性，底边的初始指数精度和 $0\le v\le j-1$ 时的换档精度。故在 $j-1\le v\le j$，
$$
          |D_j(\phi(\zeta))|
          \le C(j+1)\exp[-c'R e^{-\kappa j}\cos(\nu'\Re\zeta)] .
$$
具体在 $j-1\le v\le j+h$ 对对数模用次调和比较，底边的余弦权作零侧边延拓，乘子是
$\sinh(\nu'(j+h-v))/\sinh(\nu'(h+1))$。前一档的底边精度可以先按 (1) 换成 $D_j$，因为 $e^{-2j}\ge e^{-2}e^{-\kappa(j-1)}$，只需将 $c'$ 固定取小。每档的前因子仅增加同一常数。

取 $j=\lceil y+B\rceil$ 且 $C_0>B+2$。在 $\zeta=i(y+B)$ 处已得 (2) 的任意负幂精度，再按 (1) 换到 $M$，总误差至多 $C M e^{-c R e^{-2M}}$。当 $0\le y<1$ 时直接用 $\phi_l=x_l+\zeta$，在固定的较窄矩形中把 $D_0$ 的实轴小量推进到高一处，再换至 $M$，仍满足 (2)。负虚高对称处理。对共同角用小圆上的 Cauchy 估计即得导数说法。

## 相邻时间轴

两根有向时间轴相差 $\pi/4$。对每一个间隔，要求在两盒内的时间投影均为正，则该段实角的共同区间长 $3\pi/4$。先内缩一个固定的小量，共同中点平移至零，即可取 $a>\pi/4$。当数个间隔的长度都至少为 $R$，在转移谱的每段先独立取截止 $E\le c_*e^{-j-H}$。若每个图内的连乘算子在转角所及的范围一致有界，且每段指数的模至多
$$
        C\exp[-cR E e^{-|\Im z_l|}],
$$
那么相邻图的读数差满足 (1) 的第二行。换档时只需逐个改动乘子，被去掉的能带用上式估计。

若在实格位移上去截止后两读法相同，初始指数精度也成立。实角只取上述内缩区间，每个间隔的两个平面坐标各允许 $c'R$ 的小复变动，由谱锥保留统一有界性。在对应的实格上，两图撤去初始截止的代价均为 $O(e^{-c''R})$，于是用[实网格张量插值](../modular/tilt.md#交域估计)取每轴小常数乘 $R$ 个节点得到 (1) 首行。各间隔的格点可在固定陪集中取值，只要两张图采用同一空间位置约定。第三方向位移均可保持不变。
