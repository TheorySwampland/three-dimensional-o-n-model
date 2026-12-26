# 高斯列上真空的两层宏观圈逐圈相同

**条件定理，研究推导待复核。** 取[小圈时间平方和](dust.md)的全部条件及记号。在固定立方盒 $D$ 取两层 $\alpha,\gamma$ 的圈，不读实色，按各自配对和时间记录正测度
$$
             A_i^R=\frac1{X_R}\sum_{x\in D_R} T_x(i)\,\delta_{x/R},
             \qquad B_j^R=\frac1{X_R}\sum_{x\in D_R}\widetilde T_x(j)\,\delta_{x/R}.
$$
两表分别按总质量递减排列，平手任意可测打破，不足的补零。这里两个角层只共享[无向重数](component.md#共同重图)，给定重数后两套配对和时间相互独立。也可只在格距趋零时把有限自由盒放得足够大。

极限的实单色协方差记 $c\ge0$。增加如下小尺度假设。记 $Q$ 为 $D$ 的二进子胞，边长 $r$，令
$$
        M_r=\frac1{|Q|}\iint_{Q^2}c(x-y)\,dx\,dy .
$$
要求存在一串二进 $r\downarrow0$ 使
$$
               \iint_{Q^2} c(x-y)^2\,dx\,dy\le C M_r^2 .           \tag{1}
$$
那么在任一逐坐标弱收敛的联合分布聚点中，几乎处处有
$$
                \boxed{\quad\{A_i:A_i(D)>0\}
                         = \{B_j:B_j(D)>0\}.\quad}                  \tag{2}
$$
等号计重数，且每份表内不同的非零测度互相奇异。特别，对任意固定连续函数 $f,g$，
$$
         \sum_i A_i^R(f) A_i^R(g)-\sum_j B_j^R(f) B_j^R(g)
                                   \longrightarrow0\quad\text{于 }L^2 .
                                                                    \tag{3}
$$
所以这份按圈读的二次量与其给定重数的条件均值的差在二阶下也趋零。没有要求两张微观配对相等。

例如若沿所取磁场列有 $X_s/X_R\lesssim(s/R)^\rho$ 于 $1\le s\le R$，$\rho>3/2$，则 (1) 自动成立。事实上令 $H(r)=\int_{|v|_\infty\le r}c(v)\,dv$。[尺度估计](../../infrared/scale.md)传到极限给出
$$
    M_r\asymp H(r),\qquad H(r)\gtrsim r^2,\qquad
    c(v)\lesssim r^{-3} H(r)\quad(r/2\le |v|_\infty\le r).
$$
首式用 $H(2r)\lesssim H(r)$。幂历史给 $H(r)\lesssim r^\rho$，取 $3/2<\sigma<\rho$，在每段二进尾上选择 $H(r)r^{-\sigma}$ 最大处。沿这些 $r$，对 $t=2^{-k}r$ 有 $H(t)\le(t/r)^\sigma H(r)$。对各壳累加 $C t^{-3}H(t)^2$，再乘 $r^3$ 即得 (1)。下文只用 (1) 及 $M_r/|Q|\to\infty$，后者从 $H(r)\gtrsim r^2$ 已得。

## 三张等律的表

由[小圈定理](dust.md#一枚条件高斯变量不能留下)，两层可联合取极限，且有
$$
   U=W^\alpha=\sum_i \xi_i A_i,\qquad V=W^\gamma=\sum_j\eta_j B_j,
   \qquad E\sum_i A_i(D)^2=E\sum_j B_j(D)^2<\infty .               \tag{4}
$$
这里条件于所有无色测度，两组符号相互独立且每枚独立公平。等式指固定测试上的二阶收敛。说明取极限的细节。由[交叠的分色式](light.md#交叠的特征函数)，两张表各自的质量平方和被给定无色资料的交叠二阶矩上界，因而有任意固定阶的一致矩界。盒内正测度按总量截断后弱紧，可逐坐标抽取。对任意固定 $\delta>0$，质量超过 $\delta$ 的圈数至多为平方和除以 $\delta^2$，故按序号截断的平方尾由小圈定理和一致可积性消去。余份项一并消失。极限各测度不充给定的胞界，因为对非负连续 $f$ 有 $E A_i(f)^2\le E U(f)^2=2\iint f(x)f(y)c(x-y)^2\,dx\,dy$，另一层类似。由此对所有二进子胞的指示函数也可用 (4)。

由[两层极限](dust.md#另一层恢复正平方)，$(U,V)$ 的联合律为
$$
   U=XX'-YY',\qquad V=XX'+YY',
$$
用四个独立同律的实高斯场表示。还置
$$
   P=\tfrac12({:X^2:}+{:X'^2:}-{:Y^2:}-{:Y'^2:}),\qquad
   S={:X^2:}+{:X'^2:}+{:Y^2:}+{:Y'^2:}.
$$
$U,V,P$ 各自等律，见对 $X\pm X',Y\pm Y'$ 的正交变换。

对二进区域 $F\subset D$ 和边长足够小的 (1) 中的 $r$，定义
$$
            (a*_r b)(F)=\sum_{Q\subset F,\ \mathrm{边长}\ r}
                                \frac{a(Q)b(Q)}{2 M_r}.
$$
则在二阶下有
$$
 \begin{aligned}
             U*_r V&\longrightarrow P,&
             V*_r P&\longrightarrow U,&
             P*_r U&\longrightarrow V,\\
       U*_r U-E(U*_r U)&\longrightarrow S/2 ,
 \end{aligned}                                                      \tag{5}
$$
末行对 $V$ 与 $P$ 也成立。故在 (4) 的空间上可直接用第一式定义 $P$，四表有上述联合律。

核对 (5)。按[重叠恢复](square.md#只保留一次收缩)作 Wick 展开。一次收缩时，如 $U(x)V(y)$ 留下
$$
   c(x-y)\big[{:X(x)X(y):}+{:X'(x)X'(y):}
               -{:Y(x)Y(y):}-{:Y'(x)Y'(y):}\big].
$$
其余照乘，由 $\iint_{Q^2}c=|Q|M_r$ 得到 (5) 的系数。具体的二阶收敛可把每一胞中的两点按 $c(x-y)\,dx\,dy/M_r$ 取权。各胞质量为 $|Q|$，两枚单点边缘密度由 $H(r)/M_r$ 一致控制。不同网格上这类二阶项的内积只涉及两枚协方差的乘积。将 $c$ 用连续函数在局部 $L^2$ 逼近，边缘有界和 Cauchy 保证误差一致趋零，连续情形由胞径趋零即得。

四阶项的方差至多是常数倍
$$
         \sum_{Q,Q'\subset D}\frac{I(Q,Q')^2}{M_r^2},\qquad
            I(Q,Q')=\int_{Q\times Q'} c(x-y)^2\,dx\,dy .
$$
此处两胞均取边长 $r$，用 Wick 配对和 Cauchy 即得。因 $c^2$ 为正定核，$I(Q,Q')\le I(Q,Q)$，故由 (1) 有 $I(Q,Q')/M_r^2\le C$。在几乎处处 $(x,y)$，含它们的两胞又有该比值趋零，因为 $M_r/|Q|\to\infty$。将余下的 $I(Q,Q')$ 写回积分后用支配收敛即得。所有胞上 Wick 展开可先光滑化四个场，再对固定网格取极限。

## 独立符号的系数

写 $\mathcal H$ 为两表无色资料。由 (4) 和 (5)，有一张 $\mathcal H$ 可测的正测度阵 $C_{ij}$，使
$$
                       P=\sum_{i,j}\xi_i\eta_j C_{ij},
               \qquad A_i *_r B_j\longrightarrow C_{ij}.           \tag{6}
$$
确实在每个二进区域上，$U*_r V$ 仅有 $\xi_i\eta_j$ 型的条件系数。该型的闭线性空间在 $L^2$ 下封闭，系数是乘相应符号再取条件期望，故逐个二阶收敛，保留正性及有限可加性。正系数从二进代数延为测度可以先在二进地址空间上取，再投回闭盒。由 $E C_{ij}(F)^2\le E P(F)^2$，胞界同样无质量。

对 (5) 的自乘式抽取 $\xi_i\xi_k$ 等系数。右端 $S$ 无须另假设由 $\mathcal H$ 可测。确实它同时由 $U$ 和 $V$ 各自恢复，两组符号给定 $\mathcal H$ 后独立，故 $S$ 为 $\mathcal H$ 可测。于是对 $i\ne k,j\ne l$，
$$
         A_i *_r A_k\longrightarrow0,\qquad
         B_j *_r B_l\longrightarrow0 .                              \tag{7}
$$
再对 $V*_r P$ 取 $\xi_i$ 的系数，对 $P*_r U$ 取 $\eta_j$ 的系数。得到
$$
        \sum_l B_l *_r C_{il}\longrightarrow A_i,\qquad
        \sum_k A_k *_r C_{kj}\longrightarrow B_j .                   \tag{8}
$$
以上均为每个固定二进区域的二阶收敛。对固定格子，无穷和的系数也可由两因子的二阶展开和条件 Cauchy 直接读取。下文仅用 (8) 中每项非负，不需交换无穷和与 $r$ 极限。

## 同一测度下的密度

对任意一枚 $a=A_i,B_j,C_{ij}$ 有一致界
$$
               E\left[a(D)\sum_Q\frac{a(Q)^3}{M_r^2}\right]\le C_D .
                                                                    \tag{9}
$$
事实上令 $W$ 分别为 $U,V,P$。对 $W(D)W(Q)^3$ 按独立符号展开，所有保留下的项都非负，包括取同一枚四次的项 $a(D)a(Q)^3$。对 $P$，行列符号各自独立即可。可先在有限符号上取条件期望后再作展开，然后以四阶收敛移去截断。又按四个二次 Wick 积的配对，
$$
      E W(D)W(Q)^3\le C I(D,Q) I(Q,Q).
$$
确实配对图是四圈或两枚双边，每种可分成两份完美匹配，Cauchy 后每份均含一对 $D,Q$ 和一对 $Q,Q$。由 (1) 和 $\sum_Q I(D,Q)=I(D,D)$ 得 (9)。

先固定任意有限张 $A_i,B_j$ 及相应的 $C_{ij}$，记这些测度之和为 $\mu$，各自的密度为 $d_a=da/d\mu$。限制在这批中每枚质量或为零、或至少为 $\lambda$ 的事件上。取 $\mathcal H$ 和 $D$ 上的联合测度 $d\mathbb P\,d\mu$，令 $Q_x$ 为包含 $x$ 的胞。由 (9)，
$$
                       h_r(x)=\frac{\mu(Q_x)}{2M_r}
$$
在该联合测度的 $L^2$ 中一致有界，因其二阶积分只用到 $\sum_Q\mu(Q)^3/(4M_r^2)$。沿进一步子列设其弱极限为 $h\ge0$。对所有这批 $a,b$，
$$
              a*_r b\ \longrightarrow\ h\,d_a d_b\,\mu              \tag{10}
$$
在每个固定二进区域上乘任意有界的 $\mathcal H$ 可测变量再取期望的意义下成立。确实将左端写成对 $\mu$ 积分，乘子为 $h_r$ 乘两枚胞密度 $a(Q_x)/\mu(Q_x)$、$b(Q_x)/\mu(Q_x)$，分母零时取零。后二者由二进鞅收敛趋向相应的密度且有界，得 (10)。

写 $a_i=d_{A_i}, b_j=d_{B_j}, c_{ij}=d_{C_{ij}}$。由 (6)–(8) 及 (10)，几乎处处有
$$
     c_{ij}=h a_i b_j,\qquad
     h b_j c_{ij}\le a_i,\qquad h a_i c_{ij}\le b_j,\qquad
     h a_i a_k=h b_j b_l=0\quad(i\ne k,\ j\ne l).                    \tag{11}
$$
在 $c_{ij}>0$ 的地方，前面三式给出 $h b_j\le1$ 和 $h a_i\le1$，故 $c_{ij}\le\min(a_i,b_j)$。又最后两项保证此处只有这一行和这一列的密度可以非零。因此在这批有限指标上，按行求和不超过 $A_i$，按列求和不超过 $B_j$。令 $\lambda\downarrow0$，再扩大有限批，即得几乎处处的测度不等式
$$
                \sum_j C_{ij}\le A_i,\qquad \sum_i C_{ij}\le B_j .   \tag{12}
$$

## 方差迫使每行每列只有一项

由 (4)、(6) 及三张表等律，
$$
     E\sum_i A_i(D)^2=E\sum_{ij} C_{ij}(D)^2=E\sum_j B_j(D)^2 .
$$
(12) 在取质量后再平方求和时只要有一行损失正质量或分成两项就会严格损失，列也一样。故所有非零行和非零列均恰有一项且质量相等。按测度序得 (2)。再用 (11)，两枚不同的非零 $A_i,A_k$ 不能有共同的非零部分。确实取包含各自匹配项的有限批，则在 $a_i>0$ 的地方，由 $c_{ij}=a_i$ 知 $h>0$，故 $a_k=0$。另一层同理。(3) 由 (2)、按序号截断及 (4) 前后的一致矩界得到。

这个结论只比较定标后有正时间的圈。不排除微观细小的绕行，也没有给出触及远集的总时间上界。

## 一圈上的三枚和四枚时间

对 $n=2,3,4$，在 $D^n$ 上有
$$
   E\sum_i A_i^{\otimes n}
      =2\sum_{\pi}\left(\prod_{k=1}^{n}
                    c(x_{\pi(k)}-x_{\pi(k+1)})\right) dx_1\cdots dx_n ,
                                                                    \tag{13}
$$
其中 $\pi$ 取所有从 $1$ 开始的次序，$\pi(n+1)=1$。还有
$$
             E\sum_{i\ne k} A_i^{\otimes2}\otimes A_k^{\otimes2}
                    =\left(E\sum_i A_i^{\otimes2}\right)^{\otimes2}. \tag{14}
$$
例如 (13) 的三次密度是 $4 c(x-y)c(y-z)c(z-x)$，对应[二时缺损式](../recurrent/clock.md#对称部分)两端同点的积分极限。这些式子对原格表先缩放再取弱极限也成立，由 (4) 的截断及一致矩界即可。

事实上按 (2) 的匹配交换符号编号，把 $P$ 写成 $\sum_i\xi_i\eta_i A_i$。令 $U_a$ 等表示第 $a$ 个测试。第三阶用 $E U_1 V_2 P_3$ 即恰取同一枚圈。第四阶用
$$
        E U_1 U_2 U_3 U_4
          -\sum_{\{ab\}\mid\{de\}} E U_a U_b V_d V_e
                  =-2 E\sum_i A_i^{\otimes4}
$$
按相同测试读取，和式取三种划分。将四个实高斯场旋转为 $(X\pm X')/\sqrt2,(Y\pm Y')/\sqrt2$，则每张表是四枚独立 Wick 平方的线性组合。每一枚平方在三表的系数各为 $\pm1/2$，三者乘积为 $1/8$。一枚实 Wick 平方的 $n$ 点连通矩是 $2^{n-1}$ 乘 (13) 中的环和，直接由连通配对得到。故第三阶给 (13)，上式中的四项有相同四阶连通矩，二二项恰抵消，给第四阶。(14) 用 $E U_1 U_2 V_3 V_4$ 扣去同圈的第四阶即可。
