# 一根薄带和一根异侧长斜翼的可和上界

**原格定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$，按[同一转角和格胞平移](../modular/mean.md)取平均。用[无限轮廓的互补](../modular/complement.md)、[局部角式](../secant/corner.md)和[水平力](../secant/platform.md)。本页从远方送入一根有限高度的斜翼。把左端和右端的斜率分开后，可分别控制间距和角度的求和。这给出[原异侧尝试 (7)、(10)](same.md#直线两侧也能分离)所需的平均小量，没有使用其中挖去空隙的链式不等式。

## 结论

取 $P=\{y<0\}$，$r=e^t>0$，$0<h\le2^{-10}$。同一放置下取任意有界测试
$$
     A\subset\{x<0,\ -hr<y<0\},\qquad
     B\subset\{x>r,\ 0<y<hx\}.
$$
总长度没有上界。令 $\mathcal I(h,r)$ 为给定 $P\setminus A$ 后 $A$ 与 $B$ 的条件互信息的共同上盖。可以取同时将两份测试在上述区域内各截于 $|x|<M$，再令 $M\to\infty$ 的增极限。事实上扩大 $A$ 时同时从条件删去新增部分，扩大 $B$ 时保持条件不变，两次都由链式公式给出上界。无限给定的含义同[平直的试验](same.md#平直的试验)。令 $h_n=2^{-n}$，$\ell=\log2$。有
$$
 \boxed{\qquad
    \sum_{n\ge10}\frac1{h_n}
               \int_{-\infty}^{k\ell}\mathcal I(h_n,e^t)\,dt
                                \lesssim k+1\qquad(k\ge1).
       \qquad}                                                       \tag{1}
$$
也有单档估计
$$
             \int_{-\infty}^{k\ell}\mathcal I(h,e^t)\,dt
                         \lesssim\frac{h(k+1)}{1+|\log h|}.
                                                                    \tag{2}
$$
须注意 $\mathcal I(h,r)/h$ 没有直接使用关于 $h$ 的单调性。(2) 从下面的共同上盖另证。若两个有界测试都只在高 $hr$ 的带内，则在相距 $r$ 后立刻适用。右侧改成从 $x_0\ge r$ 开始，高至多 $h(r+x-x_0)$ 的斜翼也成立。允许的两侧交换见[四份条件信息](#四份条件信息)。

## 两个不同角的水平力

给 $0<a\le b/2,\ b\le1/16$，取下方图形，边界为
$$
          y=\tan a\,\min(x,0)+\tan b\,(x-R)_+,\qquad R>0 .
$$
称联合图形为 $J$，只留左段、只留右段的分别为 $J_l,J_r$。记边界根增量为 $p$。在共同的左射线上从顶点量距离 $l$，右射线也从各自的顶点量。由[投影的相消](../secant/join.md#两种力)，
$$
 F_{a,b}(R)
    =\sin a\int_0^\infty (p_{J_l}-p_J)\,dl
    =\sin b\int_0^\infty (p_J-p_{J_r})\,dl\ge0 .
$$
左式在左射线上，右式在右射线上。具体地，$\int p\,dy$ 只依赖两端的切线角，按 $J-J_l-J_r+P$ 相加即得。这个等式允许中间有一段水平线，也允许将任一外射线改成到一定高度后水平的轮廓，读成相应段的 $p\,dy$ 积分。轮流固定一侧，另一侧左方降低或右方升高只使力增加。比较前选择同一个中间切点，作单侧图形时在另一侧用水平线延伸。特别，$F_{a,b}$ 随 $R$ 不增。令
$$
   c_a=\int_0^\infty K_a(l)\,dl=\tfrac12 s_*\tan(a/2),
             \qquad K_a(l)=K(\pi-a,l).
$$
$R=0$ 时左射线上的联合读数为 $-K_{b-a}$，故
$$
      0\le F_{a,b}(R)\le\sin a\,(c_a+c_{b-a})\lesssim ab .          \tag{3}
$$

写 $C_{a,b}(u,v)=\int_u^v F_{a,b}(R)\,dR$，用[角矩](polygon.md#结论) $m_a,A_a$。存在与 $a,b$ 无关的[可用费用](../secant/corner.md#局部式) $L$，在 $R\ge1$ 时
$$
 \boxed{\qquad
    C_{a,b}(0,R)=A_a(\log R)+A_b(\log R)-A_{b-a}(\log R)
                                  +O(a L(\log R)).
       \qquad}                                                       \tag{4}
$$
即使 $a/b$ 趋零，误差仍带较小角 $a$。下面只在一只紧三角形上变动，避免相减两份无穷远端的角矩。

### 两根外射线的交点

置 $q=b-a>0$，$\sigma_*=s_*/2$。两根外支线的交点为 $O$，在两个顶点的右方。将 $O$ 固定，把两条外支线从交点分别向左、向右延伸，单独给出转角 $q$ 的凹角下侧 $J_0$。两顶点分别在 $O$ 沿对应支线向左的距离
$$
               u=R\frac{\sin b}{\sin q},\qquad
               v=R\frac{\sin a}{\sin q}.
$$
于是 $J\subset J_0$，相差恰为两顶点和 $O$ 构成的三角形。相对上沿长度增加 $R+v-u$。置
$$
             D=S(J_0)-S(J)+\sigma_*(R+v-u) .
$$
这里在同一大框内取两个熵再让框趋于全平面。只差一个有界集，其条件熵按穷竭取极限，单点界与有限面积控制平均。对每一条下面的变分，两个外端始终不动，故只需[有限活动边的扫掠](straight.md#转平两端)。具体地，参数在紧段上时，全部改变在共同有界集内，新增或删去格点后作格胞积分，得到根增量乘法向速度的线积分。并列穿越及端点不另出面积项。以单点界乘扫过面积作支配，有限框穷竭后仍有绝对连续性和积分式。

先固定两外支线的方向，让 $R$ 由零增大。中段以速度 $H=\sin a\sin b/\sin q$ 向下，沿段从左端量 $l$，写读数为 $p_{\rm m}(l)$。由[端斜率](../modular/complement.md#无限轮廓的互补增量和两端的斜率)，在原来的 $x,y$ 坐标里 $\int p_J dx=\sigma_*(\sin a-\sin b)$。扣掉两根外射线的投影，得
$$
 \begin{aligned}
 \int_0^R p_{\rm m}(l)\,dl
      &=\sigma_*(\sin a-\sin b)
           -\cos a\left(c_a-\frac{F_{a,b}(R)}{\sin a}\right)
           -\cos b\left(-c_b+\frac{F_{a,b}(R)}{\sin b}\right)\\
      &=c_a-c_b+\frac{F_{a,b}(R)}H .
 \end{aligned}
$$
使用 $\cot a-\cot b=1/H$。又
$$
     H(c_a-c_b)+\sigma_*
           \left(1+\frac{\sin a-\sin b}{\sin q}\right)=0 .
$$
故 $\partial_R D=F_{a,b}(R)$，起点为零，$D=C_{a,b}(0,R)$。

### 固定左顶点转动中段

另取一条路径，固定 $O$、两条外支线和刚才的 $u$。左顶点不动。由左支线起，令中段向下转 $\theta$，从零到 $a$。右端的转角为 $\gamma=q+\theta$，中段长为
$$
            w=u\frac{\sin q}{\sin\gamma}
                       \ \in [R,2R] .
$$
这里用 $\sin b/\sin q\le2$。当 $\theta=0$ 时两图相同。在当前中段上往下的法向速度是 $l$，长度差的导数为
$$
     \frac{d}{d\theta}
             \left(w+\frac{u\sin\theta}{\sin\gamma}-u\right)
                                      =w\tan(\gamma/2).
$$
所以
$$
     \partial_\theta D
                  =\int_0^w l p_{\rm m}(l)\,dl+w c_\gamma .
$$
按[局部角式 (2)](../secant/corner.md#局部式)，左半用 $K_\theta(l)$，右半用 $-K_\gamma(w-l)$，误差合计 $O(L(\log R))$。相合半径只看中段长度和两个真正的折点，交点 $O$ 在右边界的直线上，不是第三个折点。将右半常数项的 $K_\gamma$ 积分延至无穷，与 $w c_\gamma$ 相消。余下两份一阶矩的上端均可改成 $R$，费用只用[半圆盘尾和固定倍率](polygon.md#端点的局部误差)。故
$$
      \partial_\theta D=m_\theta(\log R)+m_{q+\theta}(\log R)
                                       +O(L(\log R)).
$$
从零积到 $a$ 得 (4)。同一条路径也给出无误差的下界
$$
      C_{a,b}(0,R)\ge A_b(\log R)-A_{b-a}(\log R).
$$
确实 $p_{\rm m}(l)\ge -K_\gamma(w-l)$，只需把条件放大到右端孤立的凹角。代入变分即有 $\partial_\theta D\ge m_\gamma(\log w)\ge m_\gamma(\log R)$。

## 每一档只用一只共同的末端

令
$$
       a_{n,j}=\arctan(4h_n\,2^{-j}),\qquad b_n=\arctan(16 h_n),
                \qquad n\ge10,\ j\ge0 .
$$
有 $a_{n,j}\le b_n/2$。对 $K\ge1$ 为整数，写 $A=2^K$，则
$$
    \sum_{n\ge10}\frac{C_{a_{n,j},b_n}(0,A)}{a_{n,j}}
                                     \lesssim K+1 ,                 \tag{5}
$$
一致于 $j$。固定 $j$ 时可把 $a_{n,j}$ 换成任意 $0<a_{n,j}\le b_n/2$。

这里用[全尺度压强上盖 (2)](../cofinal/bound.md)给 $P_K\lesssim K+1$。选一个 $T\in[K\ell,2K\ell]$，使 (4) 中的 $L(T)\lesssim 1$，对全部角只选一次。对 $n\le K$，由 $F\ge0$ 及 (4)，
$$
       \frac{C_{a_{n,j},b_n}(0,A)}{a_{n,j}}
           \le 2m_{b_n}(2K\ell)+C .
$$
由[角矩的求和 (4)](torque.md#用一条固定阶梯同时控制所有小角)，合计至多 $C(K+1)$。对 $n>K$ 用 (3) 得上盖 $C 2^{K-n}$，这证明 (5)。并且对单个 $n$ 有
$$
       \frac{C_{a_{n,j},b_n}(0,A)}{a_{n,j}}
                          \lesssim\frac{K+1}{1+n}.                 \tag{6}
$$
若 $n\le K$，用上述角矩的单档界。若 $n>K$，用 $2^{K-n}\lesssim(K+1)/(1+n)$。把 $h_n$ 换成 $h$，其中 $h_{n+1}<h\le h_n$，上述单档界仍成立。

## 从远方移入一根有限高度的翼

固定 $h,r$ 和有限测试 $A,B$。把 $B$ 放大到
$$
       B_{r/2}=\{x>r/2,\ 0<y<\min(2h(x-r/2),M)\},
$$
其中 $M$ 为充分大的有限高度。把下标 $r/2$ 改成 $D\ge r/2$ 即为 $B_D$。沿 $D$ 增大，$B_D$ 递减，两个有限参数间的差有界。令 $P_A=P\setminus A$。链式公式给
$$
 \begin{aligned}
     I(A:B\mid P_A)
       &\le I(A:B_L\mid P_A)
                   +I(A:B_{r/2}\setminus B_L\mid P_A B_L),
                                  \qquad L>r/2 .
 \end{aligned}
$$
首项随 $L\to\infty$ 消失。事实上 $A$ 有界，远端在以 $A$ 为中心、半宽为 $L$ 固定小倍数的方框之外。沿[有限框互补 (8)、(9)](same.md#直线两侧也能分离)给定下半面扣 $A$ 时，先在框内读剩余下半面，整框纯化包含其余给定及远端，纯性将上盖换成给定框内上半面后的同一带对整个纯化的条件信息。由[原格的平带起步 (2)](../action/start.md#小高度的起步)，取二进框，带的相对厚度为 $O(hr/L)$，代价至多 $C(hr/L)P_{\lceil\log_2 L\rceil+C}\to0$。这一步对固定测试用尽远端。

第二项沿 $D$ 减小按格点进入次序展开。运动边界只在 $D<x<D+M/(2h)$ 有竖直速度 $2h$。在此段先读给定 $P_A B_D$ 与 $P B_D$ 的两份单侧根增量之差，下面扩大 $A$ 后整图是折线，才改用 $p$。有限变动集的条件熵可对给定侧取有限穷竭，再由格胞移动和有界收敛得到此式。因 $A$ 在 $x<0$，实际只须取一列确定的矩形测试，任意测试再由包含关系上盖。

在 $2^{j-1}r\le D\le2^j r$，把左测试放大到顶点在 $D/2$、斜率角为 $a_{n,j}$ 的整个左下翼，这里用 $h=h_n$。确实在 $x=0$ 已有深度 $D\tan(a_{n,j})/2\ge hr$。给定更少，第一份单侧读数只增，差仍非负。此时对运动的右边界积分就是水平力。再固定左侧，把右翼的斜率角从 $\arctan(2h)$ 放大到 $b_n$，同时去掉高度限制，力只会增大。两折点的间距为 $D/2$。所以令 $L\to\infty$ 后有
$$
   \mathcal I(h_n,r)\le
      2\sum_{j\ge0}C_{a_{n,j},b_n}(2^{j-2}r,2^{j-1}r).
                                                                    \tag{7}
$$
这里没有把无界左翼的条件熵本身作为两份差各自取极限。它只进入非负的有界活动边读数，也就不需要长翼截线上的无穷远误差。

将 (7) 按 $t=\log r\le k\ell$ 积分。每个间距在第 $j$ 档最多读 $\ell$ 长度，故右端至多为
$$
       2\ell \sum_{j\ge0} C_{a_{n,j},b_n}(0,2^{k+j}) .
$$
除以 $h_n$ 后 $a_{n,j}/h_n\le4\cdot2^{-j}$。代入 (5) 并求和，用 $\sum_j 2^{-j}(1+k+j)\lesssim k+1$ 得 (1)。用 (6) 同样得 (2)。核对量词，(1) 对所有角档同时成立，(2) 在每个固定小角成立。这两式未给出 $h$ 的额外正幂，也未证明[角带差的异侧上界](power.md#改成异侧)。

## 两边都允许跨过参考线

可以分别指定左端的厚度和右端的斜率。令 $0<d\le h\le2^{-10}$，取有界的
$$
             U\subset\{x<0,\ |y|<dr\},\qquad
             V\subset\{x>r,\ |y|<hx\}.
$$
在 $U,V$ 以外给定下半面。令 $\mathcal B(d,h,r)$ 表
$$
                I(U:V\mid P\setminus(U\cup V))
$$
在把两块测试按前述方式扩大到两条完整带时的上盖。两条带内的任意其余条件也可以处理，只须把它们先并入 $U,V$，再由链式公式移入条件或舍去。对任意指定的 $0<d_n\le h_n$，有
$$
 \boxed{\begin{aligned}
     \sum_{n\ge10}\frac1{d_n}
       \int_{-\infty}^{k\ell}\mathcal B(d_n,h_n,e^t)\,dt
                                     &\lesssim k+1,\\
       \int_{-\infty}^{k\ell}\mathcal B(d,h,e^t)\,dt
                        &\lesssim \frac{d(k+1)}{1+|\log h|} .
 \end{aligned}}                                                     \tag{8}
$$
这里左端可比右端窄任意倍，所付是左端的实际厚度。

### 四份条件信息

将 $U,V$ 在直线下、上的两份分别记为 $U^-,U^+$ 和 $V^-,V^+$。按先下后上的次序展开，条件为 $D=P\setminus(U^-V^-)$。四份是
$$
 \begin{aligned}
         I(U^-:V^-\mid D),&\qquad I(U^-:V^+\mid P\setminus U^-),\\
         I(U^+:V^-\mid P\setminus V^-),&\qquad I(U^+:V^+\mid P).
 \end{aligned}
$$
第一项按[有限框的互补 (9)](same.md#直线两侧也能分离)至多为 $I(U^-:V^-\mid P^c)$。第三项等于 $I(U^+:V^-\mid P^c\setminus U^+)$。为说明后一个等式，先在大框中把两半面换成 $P_0,P_1$，用纯化 $Z$。有限框的第一种给定方式按纯性等于给 $P_1\setminus U^+$ 及 $Z$，与不给 $Z$ 的值之差的绝对值不超过
$$
   I(U^+:Z\mid P_1\setminus U^+)
          + I(U^+:Z\mid(P_1\setminus U^+)V^-).
$$
两者均由[两带对外 (8)](same.md#直线两侧也能分离)上盖。固定 $U,V$ 有界，令框趋于无穷时相对高度为固定高度除以框半径，两项由平带起步趋零，其余按穷竭取极限。这样只须估计一份同侧和一份异侧，薄端都在左方。

### 两种角度的积分

异侧证明中的 (7) 只须将左角改成 $a_{n,j}=\arctan(4d_n\,2^{-j})$，因其余条件只用 $4d_n\le4h_n$。依然有 (5)、(6)，故 (8) 的两式均适用。

同侧用[一根薄带对一根斜翼 (2)](power.md#一根薄带对一根斜翼)中已证明的上盖，左角上端改成 $4d_n\,2^{-j}$，右角固定为 $4h_n$。为明确这里没有用该页的异侧猜想，写
$$
       r_j=2^{j-2}r,\quad q_z(l)=q(u,4h_n,z,l),\quad c_n=8h_n .
$$
该页的逐段移开和长臂截断证明原样给出上盖
$$
     \sum_{j\ge0}\int_0^{4d_n\,2^{-j}}\!du\int_0^\infty
                           l[q_{r_j}(l)-q_{3r_j}(l)]\,dl .
$$
只改左侧被测集的包含关系即可。按[支线平移 (2)](same.md#两条折线的比较)，$q_z(l)\le K_{c_n}(l)$，$q_{3z}(l)\ge q_z(l+2z)$。取 $T=2^{k+j+2}$，在 $l\le T$ 上先按 $dt=dr_j/r_j$ 从负无穷积至 $k\ell$，相消后至多付 $(\log3)m_{c_n}(\log T)$。在 $l>T$ 上先积 $l$，由平移和 $K_{c_n}$ 递减，至多付
$$
         \int_T^{T+2r_j} lK_{c_n}(l)\,dl
              +2r_j\int_T^\infty K_{c_n}(l)\,dl
                 \lesssim r_j\int_{T/2}^\infty K_{c_n}(l)\,dl .
$$
再对 $t$ 积分并将距离分档，两部分合计的上界为
$$
          C\sum_{i\ge0}2^{-i}
                         m_{c_n}((k+j+i+3)\ell).
$$
乘 $4d_n\,2^{-j}$ 后对 $j$ 求和。对 $n$ 用[角矩求和](torque.md#用一条固定阶梯同时控制所有小角)或单档上界，分别给 (8) 的两式。对非二进 $h$ 用较大的相邻二进宽度，左端 $d$ 不变。这只损失固定常数。
