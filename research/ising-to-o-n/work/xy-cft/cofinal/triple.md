# 用三份分离检测保留短臂的小梯度

**研究推导，待复核。** [一端两组检测](menu.md)可以改成一次完整的三槽读数。只须以其中两槽的普通信息选择条件槽，不必以目标条件信息选取。这样可以在两场间直接比较**同一张三槽矩阵态**，在短臂上获得额外一份接近线性的长度幂。

## 只按第一槽阶数计费

给三槽矩阵态 $\rho$，记
$$
       C_\rho=I_\rho(X:B\mid Z)
             =I_\rho(X:BZ)-I_\rho(X:Z),\quad
       d=\dim X,\quad L_d(q)=1+\log d+\log_+(1/q).
$$
$Z$ 可为一维。任给同阶数另一矩阵态 $\sigma$，令 $u=d_{\rm B}(\rho,\sigma)\le1$ 为 Bures 距离，则
$$
 \boxed{\quad
    |C_\sigma-C_\rho|\le C\big[
        u\sqrt{C_\rho L_d(C_\rho)}+u^2 L_d(u)\big] .
       \quad}                                                       \tag{1}
$$
零乘对数按连续值取。这里 $C$ 在右边作为绝对常数，不依赖另两槽的阶数。用增大常数后的同一式也可取 $1<u\le\sqrt2$，这时只须用 $C_\rho,C_\sigma\le2\log d$。

取共同纯化 $\xi,\zeta$，使 $\|\xi-\zeta\|=u$。对 $\xi$，将两项普通信息的中心化向量分别记为 $G_{BZ},G_Z$。后一项把 $B$ 当作纯化的附加因子。则
$$
             \|G_{BZ}-G_Z\|^2\le C C_\rho L_d(C_\rho).              \tag{2}
$$
确实两项相对熵的参考取各自两个边缘的乘积。$X:Z$ 的态与参考是真正从 $X:BZ$ 同时丢掉 $B$ 得到的，故[两槽图的预解读数 (3)](score.md#同一份预解读数)可直接用于这个遗忘映射和恒等纯化之差。具体地，将较小代数的预解极值算子嵌入大代数，线性及两项二次读数不变。它距大代数极值解在第一槽的向量差平方至多为两上确界之差，按预解参数的对数积分至多 $C_\rho$。有限系统可有核，逐个正参数用[输出上给出的谱公式](score.md#同一份预解读数)，在余角取零，配方仍成立。

两份矩阵态都有 $d^2$ 倍[归一化迹乘第二边缘](../modular/matrix.md#单个乘积参考)的支配。在 $|t|>2\log d$ 上，两份预解向量扣除同一标量后有[相对谱指数尾](score.md#积分和两端)。在 $|t|\le C_0 L_d(C_\rho)$ 内使用积分 Cauchy，外面直接积尾，$C_0$ 足够大即得 (2)。减去真空分量只会缩小差的范数。$C_\rho=0$ 时两向量按预解积分已相等。再对两份态分别用[端点的一阶式 (1)](first.md#一份共同纯化中的梯度)，比较的是 $\xi,\zeta$ 本身，不是另取的边缘最优纯化。两次相减后线性项受 (2) 及 $2u$ 控制，余项为 $O(u^2 L_d(u))$。

## 固定阶数和检测区域

取[一端两组检测](menu.md)中的有界两处改动，记其物理条件信息为 $C=C(P,Y)$。任给 $\tau>0$，存在三片两两正离的规则开区与三个矩阵阶数
$$
          U\Subset A,\quad V\Subset B,\quad W\Subset D,\qquad
                               d,e,f ,
$$
同时适用于该文的全部场与外部效果。$D$ 为空时 $W$ 换为空、$f=1$。三片各自作一份保幺完全正读数 $\Phi,\Psi,\Theta$，分别记输出为 $X,B_*,Z$，联合矩阵态为 $\rho$。令
$$
  m(\Phi)=\sup_{\Theta'} I(X:Z'),\qquad
           q(\Phi,\Theta)=m(\Phi)-I(X:Z).
$$
上确界只用 $W$ 中同一个阶数 $f$，$m(\Phi)$ 是该份检测的普通信息上确界，与角势 $m(P)$ 以自变量区分。写 $\mathcal T_a(P,Y)$ 为 $q(\Phi,\Theta)\le a$ 下全部可得的 $\rho$。则
$$
 \begin{aligned}
    &\rho\in\mathcal T_a(P,Y)\quad\Longrightarrow\quad
                          C_\rho\le C+\tau+a,\\
    &\sup_{\rho\in\mathcal T_{\tau}(P,Y)} C_\rho\ge C-2\tau .
 \end{aligned}                                                       \tag{3}
$$
只用普通的 $X:Z$ 两槽评选 $\Theta$。没有对各 $\Phi$ 的未知条件信息要求预先知值。

先按[有界片的连续性](menu.md#有界几何下的连续性)选 $U,d$，使对每一场和外部效果，某一 $\Phi$ 有
$$
                I(X:DB)-I(X:D)\ge C-\tau .
$$
再选 $V,W,e,f$，使对**每一** $\Phi$，存在一对 $\Psi,\Theta$ 同时满足
$$
         I(X:B_*Z)\ge I(X:DB)-\tau,\qquad
         I(X:Z)\ge I(X:D)-\tau .                                  \tag{4}
$$
对单份 $\Phi$ 存在这样的读数。用[共同有限输出 (4)–(5)](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)，先在 $D,B$ 逐片同时逼近两份所需读数。即使两片相接，有限输出联合后再处理仍能逼近 $DB$ 中固定的有限读数。$D,B$ 各端都能分别缩入紧内规则开区，固定矩阵数下的值连续。统一选取沿用[取得统一阶数](menu.md#取得统一阶数)的反例列。对 $\Phi_i$ 作压缩，在极限场选两份精度严格高于 (4) 的读数。两片内的紧支撑实现同时传回，三片彼此正离，故与原 $\Phi_i$ 的联合态收敛。$I(X:DB),I(X:D)$ 收敛则用同一页的矩阵端固定结论。故 (4) 可统一。

对于一般 $\rho$，右侧的普通信息由 $I(X:Z)\ge I(X:D)-\tau-a$ 及 $I(X:B_*Z)\le I(X:DB)$ 控制，得到 (3) 第一行。再取前述选出的 $\Phi$ 和 (4) 中一对读数，由 $I(X:Z)\le I(X:D)$ 得第二行。整外部普通项可以直接用[完整外部的有限读法](menu.md#整外部项还可不限制效果半径)，此时 $W$ 空，$V=B$，$q=0$。若要求 $V$ 也有界，则采用该文要求效果更远的版本。

## 有余量的两场匹配

对两份合格读数 $(P,Y),(Q,Y')$，令
$$
     u(P,Y;Q,Y')=\sup_{\rho\in\mathcal T_\tau(P,Y)}
                   \inf_{\sigma\in\mathcal T_{2\tau}(Q,Y')}
                                                     d_{\rm B}(\rho,\sigma)
$$
并记两方向较大者为 $u$。对 $\mathcal C=\max(C(P,Y),C(Q,Y'))+3\tau$，有
$$
  \boxed{\quad
    |C(P,Y)-C(Q,Y')|\le5\tau+
                   C_0[u\sqrt{\mathcal C L_d(\mathcal C)}
                                             +u^2 L_d(u)] .
     \quad}                                                        \tag{5}
$$
确实从大者的近上确界出发，由 (3) 可先取 $\rho\in\mathcal T_\tau$，再用匹配距离选另一场的 $\sigma\in\mathcal T_{2\tau}$。$q L_d(q)$ 单调不减，(1) 和 (3) 给 (5)。实际上只须从小的那一份信息取 $\mathcal C=C_{\rm small}+3\tau$，因为 (1) 可在匹配后的 $\sigma$ 一端展开。

固定精度及所选几何、阶数时，当两列沿超滤压到同一场和同一效果，$u$ 趋零。对变动的 $\Phi,\Psi,\Theta$ 作单次压缩，各矩阵态同时收敛。对同一 $\Phi$ 的 $m(\Phi)$ 也收敛，因 $\Theta'$ 可同时用弱压缩取上界并用强星实现取下界。在另一列由极限作强星实现，原代价 $\le\tau$ 的对最终代价 $<2\tau$，足以让两边联合态任意接近。以反例列即可得到所有输入端同时的结论。整外部项用[纯化替换 (4)](menu.md#整外部项还可不限制效果半径)消去效果同远端测量的相接。

## 对实际势差的费用

在[两场势差 (2)](actual.md#全部端点只读有界矩阵)中，各个 $\ell,j$ 改取上述三槽试验。要求 $0<\tau\le h_N^2$。令
$$
   u=\max_{\ell,j}u_{\ell,j},\qquad
   \Lambda=1+N+\max_\ell\log d_\ell .
$$
则对所有允许的共同外部效果 $Y$，
$$
 \boxed{\begin{aligned}
 |m(P)-m(Q)|\le C_b\big[
       &h_N\log(e/h_N)+\tau/h_N
              +r^b\|Y\|+(1+N)\|r^{D_{\rm p}}J'Y\|^2\\
       &+(1+N)^{3/2}\sqrt\Lambda\, u
                              +h_N^{-1}u^2(\Lambda+\log_+(1/u))\big].
 \end{aligned}}                                                     \tag{6}
$$
这是对真实矩阵态的估计，不再含开缝或截去接触点的误差。对短角 $h$，(5) 可以用 $Q$ 的真空值加 $3\tau$ 上盖 $\mathcal C$，即至多 $Ch^2\log(e/h)$。这给出的平方根项带一份 $h\sqrt{\log(e/h)}$，抵消了原系数 $2\pi/h$ 的负幂。逐档求和及[半径系数 (4)](cancel.md#各半径上的同一个补片方向)即得 (6)。固定起始各项可用统一常数上盖。

也可直接在 (6) 取
$$
        u=\max_{\ell,j} u_{\ell,j}\sqrt{1+\log d_\ell},
                         \qquad \Lambda=1+N .
$$
确实在各项先吸收 $\sqrt{1+\log d_\ell}$，余下的正对数按 $x^2(1+\log_+(1/x))$ 的单调性处理。特别给 $d_0\downarrow0$，取
$$
   h_N\asymp d_0^{1+\epsilon},\quad
   \tau\le h_N^2,\quad r=d_0^\rho,\quad b\rho>1+\epsilon.
$$
便有如下充分条件，
$$
    \|r^{D_{\rm p}}J'Y\|\le C d_0^{1/2+\epsilon},\qquad
       \max_{\ell,j} u_{\ell,j}\sqrt{1+\log d_\ell}
                                   \le C d_0^{1+\epsilon}
       \quad\Longrightarrow\quad
                 |m(P)-m(Q)|\le C' d_0^{1+\epsilon/2}.
$$
这比直接对两个普通互信息分别作 Lipschitz 比较少付一份最短角的倒数。此页尚未从原格的相对割线取得这些真实矩阵试验在变动精度下的匹配。
