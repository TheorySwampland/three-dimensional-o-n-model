# 一枚末段切口的误差空间和端点方向的一阶项

**研究推导，待复核。** 取[逐图上界](../diagram.md)中的零场 W、牛顿平台、可积纪录和 $N\ge3$。不要求 $K_0=K-2\alpha^2G^2$ 消失。初窗 $g$ 固定非负光滑紧支。记 $z$ 为真正的终点，终窗 $h$ 暂作任意测试。沿普通实际时间在 $y$ 取一枚切口。下面给出两类时间读数。

* **前面有一枚标记。** 这是[任意硬势前缀](../../steep/near.md#一个近端的势核)的 $m(z),p(y,z)$。固定非负光滑紧支 $\phi$，在实际时间 $s$ 标 $\phi(I_s)$，此前有任意非负格点势的生存权 $W_s$，可以是避免格点集的指标。$m$ 只有这枚标记，$p$ 还在 $u>s$ 处取 $y=I_u$。不要求势有极限。
* **两段分别加势。** 给定任意非负光滑紧支 $v,w$。设 $W_{s,t}(v)=\exp(-\int_s^t v(I_l)dl)$。在共同聚点上令
$$
  \begin{aligned}
       \int h(z)m(z)dz
           &=\int W_{0,T}(v)d\mu^0_{gh},\\
       \iint a(y)h(z)p(y,z)dy\,dz
           &=\int d\mu^0_{gh}\int_0^T
                    W_{0,u}(v)\,a(I_u)\, W_{u,T}(w)du .
  \end{aligned}                                                      \tag{1}
$$
特别可以取 $v=w$，只按**整条实际桥**的占用加权。$m$ 只由前势 $v$ 决定。密度存在由放开势后的一访公式，两非负窗任取。

## 结论

两种情形都有 $m\in\dot H^1(\mathbb R^3)$。令
$$
                 e(y,z)=p(y,z)-\alpha m(y)G(y-z).
$$
第一种情形沿任一聚点有对硬势一致的界
$$
 \boxed{\quad
     \|\nabla m\|_2^2+
     \iint |\xi|\,|\nu|^2|\widehat e(\xi,\nu)|^2d\xi d\nu
                                      \le C_{g,\phi}.              \quad} \tag{2}
$$
因而对任意固定紧区 $D$ 和 $0<r<1/2$，
$$
  \boxed{\quad
     \iint_{z\in D,\ |y-z|<r}
       \left|p(y,z)-\alpha m(z)G(y-z)\right|^2dy\,dz
                      \le C_D r^3(1+|\log r|).
     \quad}                                                         \tag{3}
$$
第二种情形也有 (3)，常数可以依赖两势。此前[近端式 (3)](../../steep/near.md#一个近端的势核)在积分以后取绝对值，主项用 $m(y)$。这里两种主项都可以，积分内也能取绝对值。在 $r^{-2}$ 单位下的一次绝对误差至多 $C_D r\sqrt{1+|\log r|}$。

两种情形还有一阶的有号读数。给定任意光滑紧支实窗 $\eta$，$\int\eta=0$，置
$$
       c_\eta=\int\frac{\eta(q)}{|q|}dq,\qquad
       d_\eta=\int\frac{q\eta(q)}{|q|}dq .
$$
对每个固定聚点，
$$
 \boxed{\begin{aligned}
  \int\eta(q)p(y,y+rq)dq-\frac{\alpha c_\eta}r m(y)
       &\longrightarrow 0 ,\\
  \int\eta(q)p(z+rq,z)dq-\frac{\alpha c_\eta}r m(z)
       &\longrightarrow \alpha\, d_\eta\cdot\nabla m(z).
 \end{aligned}}                                                     \tag{4}
$$
两行都在局部二阶范数收敛。取奇窗时不用减掉 $1/r$ 的主项。这在实际时间上检验了终点附近一次切口的平均方向，未说明每条桥有逐时刻的漂移。

## 把末段放在不受势的两轴中

采用含 $\sqrt2$ 的实轴 $Y,Z,X$ 及 $D_{ZX}=D_{E_{ZX}+E_{XZ}}$，故 $\mathbb E D_{ZX}(a)D_{ZX}(b)=(a,b)_K/2$。只给 $Y$ 轴加第一种情形的势，记删圈图上的期望为 $\mathcal E$。取
$$
                      A=Y_g D_{YZ}(\phi).
$$
有限图中 $m(h),p(a\otimes h)$ 的读数分别为
$$
           \mathcal E[A Z_h],\qquad
           \mathcal E[A D_{ZX}(a) X_h].                            \tag{5}
$$
这里公式指取极限前的对应积分。确实 $Y,Z,X$ 依次各接唯一的一段。按[单轴删圈](../../twoplane/tilt.md#负二次势和两条路)，只有 $Y$ 段付势。同点切口按[单纯形](../../polar/batch.md#逐项恒等式)拼接。无穷势可先有限再放大。$A$ 的二阶矩放开衰减由零势上控，因全为正的实色配对，格距上极限至多
$$
         G(g,g)(\phi,\phi)_K/2+
                      2\alpha^2 G(\phi p_g,\phi p_g),\qquad p_g=G*g .
$$
$X,Z$ 连同其内部张量的整份联合律则完全不动。因此在原图的极限概率空间，存在一个二阶范数一致有界的线性泛函的代表 $B$，满足
$$
 \begin{aligned}
        m(h)&=\mathbb E[B Z_h],\\
        e(a\otimes h)&=\mathbb E[B\mathcal R(a,h)],\\
        \mathcal R(a,h)&=D_{ZX}(a)X_h-\alpha Z_{a(G*h)} .
 \end{aligned}                                                       \tag{6}
$$
事实上在 (5) 中取有限线性组合后作 Cauchy，另一因子的平方由原图矩取极限，再用 Hilbert 空间表示即可。也可先只在可数测试上做。此处不需要保留删后 $Y$ 的分布。$G$ 能量的对偶立刻给 $\dot H^1$ 的首项。

## 协方差与靠近对角的代价

在原图，由[独立剩余项](../../frequency/residual.md#等式)，写 $D_{ZX}=\alpha{:ZX:}+E$，$E$ 与两个实高斯磁场独立。这给
$$
 \mathcal R(a,h)=
       \alpha\int a(y)h(z){:Z_yX_yX_z:}\,dy\,dz+E(a)X_h .
                                                                    \tag{7}
$$
两项正交。在第一项内两份 $X$ 的配对有两种。交换两根 $X$ 的那项由 Cauchy 至多与不交换的相同，因交换是两份磁能量空间张量积上的等距。用 $K_0\succeq0$ 得到，对任意有限和测试 $F=\sum a_i\otimes h_i$，
$$
   \mathbb E|\mathcal R(F)|^2
       \le C\int F(y,z)F(y',z')K(y-y')G(z-z')
                                      dy\,dz\,dy'\,dz'.             \tag{8}
$$
不交换的一项使用的正核为 $\alpha^2 G^2\otimes G$，第二项为 $(K_0/2)\otimes G$。这里 (8) 右边可直接保留测试的符号。

说明在牛顿平台有谱界 $\widehat K(\xi)\le C|\xi|^{-1}$。由[二荷夹逼](../../tensor/apply.md#结论)及[坐标谱锥](../../tensor/domain.md)，
$$
           |\partial^j K(x)|\le C_j |x|^{-2-j}\qquad (x\ne0).
$$
选最大坐标为正时间 $t$，二荷两点是正谱的 Laplace–Fourier 变换，$|p_i|\le E$。求 $j$ 次导数付 $C_jt^{-j}$ 乘轴上 $K(t e_1/2)$ 即可。将 $K$ 分为光滑二进环带，尺度 $s$ 那一份 Fourier 绝对值至多 $Cs\min(1,(s|\xi|)^{-2})$，用零次及二次导数即可。可绝对求和且上界局部可积，故无原点附加项。由 (6)、(8) 与 Fourier 对偶得 (2)。

在 $z\in D,\ |y-z|\le r$ 的管内，核 $K\otimes G$ 限制以后的行和至多 $C_D r^3(1+|\log r|)$。两对之间相距 $O(r)$ 时分别积 $|x|^{-2}$ 和 $|x|^{-1}$ 给 $C r^3$，更远时每档给 $C r^3$。由 Schur 估计和 (6) 得 (3) 用 $m(y)$ 的版本。换 $m(z)$ 时用
$$
   \int_{|u|\le r}|u|^{-2}
                   \|m(\cdot+u)-m\|_2^2du
                    \le C r^3\|\nabla m\|_2^2 .
$$

## 零均值差分

对任何满足 (2) 的 $e$，有
$$
    \sum_{j\ge0}\left\|
          \int\eta(q)e(\,\cdot\,,\,\cdot\,+2^{-j}q)dq
                         \right\|_2^2\le C_\eta C_{g,\phi}.          \tag{9}
$$
两变量对调也成立。确实左边的每一项在频率 $k$ 处用到
$\int \widehat e(k-\nu,\nu)\widehat\eta(-2^{-j}\nu)d\nu$，略去 Fourier 常数。用 Cauchy 将一个 $|\widehat\eta|$ 留给 (2)，另一个积分
$$
           \int\frac{|\widehat\eta(r\nu)|}{|k-\nu|\,|\nu|^2}\,d\nu
$$
对 $r,k$ 一致有界。换元消去 $r$，原点用 $\widehat\eta(0)=0$ 的一阶零，其余用快速下降即可。交换分母两个幂次也有同样的界。最后 $\sum_j|\widehat\eta(2^{-j}\nu)|\le C_\eta$。证明可先对光滑函数作再由 (2) 逼近，局部积分的识别也可用 (3)。对任意实 $r\downarrow0$，留给 (2) 的因子逐点趋零，得相应单项二阶收敛。代入 $p=\alpha m(y)G+e$，第二行用 $\dot H^1$ 的平移差商，即得 (4)。

## 切口两边都有固定势

对 (1) 给 $Z$ 轴加势 $v$，$X$ 轴加势 $w$。两轴共同删圈，按[逐轴读法](../../scalar/orbit.md#删除量的近零指数)，$m(h),p(a\otimes h)$ 分别为删后 $Z_g Z_h,\ Z_g D_{ZX}(a)X_h$ 的均值。由[有限剂量的换轴](../../scalar/orbit.md#换轴)，两轴和它们内部张量的联合律对原图有一个 $L^{1+\delta}$ 密度，$\delta>0$ 可以依赖两势。只有两轴，$N=3$ 也可用。因此 (6) 仍成立，只是 $B$ 为该密度乘 $Z_g$，先只知 $B\in L^{1+\delta'}$，$0<\delta'<\delta$。磁窗有全阶高斯矩，仍得 $m\in\dot H^1$。若 $K_0=0$，(7) 只有三次高斯齐次项，故各固定高阶范数由二阶控制，(8) 给 (2) 的同样证明。

一般情形需单独处理 (7) 的 $E(a)X_h$。记这一项对联合测试 $F$ 的作用为 $J(F)$。给定 $E$，$X$ 是独立高斯。用 $G=4\pi\int_0^\infty P_t\,dt$，$P_t$ 是 $\Delta$ 热核。按条件方差和 Minkowski，对固定 $q\ge2$，
$$
 \begin{aligned}
     l_{t,u}(y)&=\int F(y,z)P_{t/2}(u-z)dz,\\
     \|J(F)\|_{L^q}^2&\le
                C_q\int_0^\infty\!\!\int
                     \|E(l_{t,u})\|_{L^q}^2du\,dt .                \tag{10}
 \end{aligned}
$$
可先对有限秩测试作。由[二荷的阶乘界](../../frequency/residual.md#阶乘增长)和高斯二次型，
$$
              \|E(l)\|_{L^q}^2\le
                  C_q\iint |l(y)l(y')|\,|y-y'|^{-2}dy\,dy'.       \tag{11}
$$
这里取相应平面复二荷的虚部即可。于是 (10) 的右边至多为 (8) 右边将 $F$ 换成 $|F|$、常数允许依赖 $q$ 的结果。确实取绝对值后仍可积 $u,t$ 恢复 $G$。取 $q$ 足够大与 $B$ 配对，管内行和给 (3)。以上也允许在测试逼近后直接使用光滑的联合核。

## 取值端和切口端的两种差分

还要证明两种方向的 (9)。若直接使用 (11) 处理所有尺度，会损失差分的正负抵消。下面在每一档热核时间上将 (11) 与一次二阶的有号估计插值。写 $\eta_r(x)=r^{-3}\eta(x/r)$，对光滑紧支 $a$，取其中一种测试
$$
    F_r(y,z)=a(y)\eta_r(z-y),\qquad
                   \text{或}\qquad F_r(y,z)=a(z)\eta_r(y-z).
$$
用 (10) 的 $l_{t,u}$，置 $b=\sqrt t$，则对某个 $\delta_q>0$ 有
$$
   \int \|E(l_{t,u})\|_{L^q}^2du
      \le C_{\eta,q} b^{-2}\|a\|_2^2
                         \min\{(b/r)^2,(r/b)^{\delta_q}\}.          \tag{12}
$$

先看第一种。令 $d=\max(b,r)$。因 $\eta$ 的积分为零，
$$
     |(P_{t/2}*\eta_r)(u-y)|
           \le C(r/d)d^{-3}(1+|u-y|/d)^{-6}.
$$
$t\le r^2$ 用母窗大小和热核尾，其余用一次热核导数。乘 $a(y)$ 代入 (11)，先积 $u$，再用 $y,y'$ 核的行和得 $C_q(r/d)^2 d^{-2}\|a\|_2^2$。

再看第二种。由 (11)，先积 $u$，所得上界为 $C_q\|a\|_2^2$ 乘
$$
             \int P_t(x)
                (|\eta_r|*G^2*|\check\eta_r|)(x)\,dx
                   \le C d^{-2},\qquad \check\eta_r(x)=\eta_r(-x).
$$
确实卷积核至多 $C/(|x|+r)^2$。这已处理 $r\ge b$。当 $r<b$，在二阶范数下可改用未取绝对值的 $\eta_r*(K_0/2)*\check\eta_r$，再对卷积结果取模。由上面的二荷导数界和两次消去常数，其模至多 $C r^2/(|x|+r)^4$。对热核积分至多 $C r b^{-3}$。在二阶和 $2q$ 阶之间插值，再对 $u$ 用 Hölder，即得 (12)，例如取 $\delta_q=1/(q-1)$，$q=2$ 时直接用二阶。

对 $r_j=2^{-j}$，任意有限列 $a_j$ 分别放在 $F_{r_j}$ 的同一种位置，(10) 和 (12) 给
$$
         \left\|J\left(\sum_j F_{r_j}\right)\right\|_{L^q}^2
                                    \le C_{\eta,q}\sum_j\|a_j\|_2^2 .
$$
事实上按 $b$ 的二进档分开 $t$ 积分。在每一档先用三角不等式和 (12) 的平方根，档长抵消 $b^{-2}$。对档求和即为 $\|a_j\|_2$ 与可和几何列的卷积的平方和。(7) 的高斯三次项由 (9) 的对偶及固定阶高斯矩有同样结论。由此对偶于 $B$ 得到两种方向的 (9)，常数可依赖 $v,w$。对任意实 $r\downarrow0$，先将 $B$ 截断，用 (2) 的证明处理截断后的二阶系数，尾部由 (12) 积分后的一致 $q$ 阶界去掉。代入 $m$ 的差商，得到 (4)。

## 在此以前的多个有序段

两种权可以合用。在 (1) 的切口 $u$ 以前另加 $k$ 枚有序实时间标记 $s_1,\dots,s_k$，$0\le k\le N-2$。各有一枚固定非负光滑紧支位置窗 $\phi_i$。在到 $s_1$ 和每个 $s_i$ 以前的相应一段各施加自己任意的非负格点势，允许无穷。$s_k$ 到 $u$ 用固定势 $v$，$u$ 以后用固定势 $w$，两者同 (1)。定义 $m$ 时去掉 $u$，最后一段用 $v$ 到真末端。仍有 (3)、(4)，(3) 的常数对前 $k$ 段的格点势统一。若 $v=w=0$，还有 (2)。

确实用 $k+2$ 根互异轴 $Y_0,\ldots,Y_{k-1},Y_k=Z,X$，对各轴施加相应势，取
$
                 A=Y_0(g)\prod_{i=1}^k D_{Y_{i-1}Y_i}(\phi_i).
$
则 (5) 原样成立，每种色恰有唯一配对。$A$ 的任意固定偶次矩一致有界，放开所有衰减即可，因为全展开只含实轴的正配对。先删去 $Z,X$ 两轴的圈再删其余各轴的圈，后面各步都不动 $Z,X$。因此不论前面的势如何，$Z,X$ 和 $D_{ZX}$ 的边缘仍为前节那份两轴律。令其相对原图的密度为 $D$，取共同极限后把 $A$ 对此边缘的条件均值乘 $D$ 即得 (6) 的 $B$。它属于某个 $L^{1+\delta'}$，因为对两轴律用 Hölder 时，只需 $A$ 的固定高矩和 $D$ 在该律下的一个小正次矩。若 $v=w=0$ 则 $D=1$。这就给出全部所需的范数界。紧集上的密度仍由放开衰减的 $k+1\le N-1$ 次参考链上控。

## 一份终点 Laplace 读数

若 $\eta$ 径向且光滑紧支，这一次无须其积分为零。对于光滑紧支实 $h$，两种情形都满足
$$
   \boxed{\quad
     \lim_{r\downarrow0}\frac1r
            \iint\eta_r(y-z)(h(z)-h(y))p(y,z)dy\,dz
       =\frac\alpha6\left(\int |u|\eta(u)du\right)
                           \int m(y)\Delta h(y)dy .
     \quad}                                                         \tag{13}
$$
将 $p$ 拆成主项和 $e$。主项的一阶 Taylor 由奇性消掉，二阶给右侧。误差的一阶项用 (4) 第一行在 $u_i\eta(u)$ 上的消去，余项由 (3) 在一次范数付 $O(r\sqrt{1+|\log r|})$。在 (1) 的 $w=v$ 情形，左端用的是整桥乘 $e^{-L(v)}$ 后按一次实际时间读出真正终点与附近读点的测试差。式 (13) 给了终点 Laplace 算子的局部读法。尚未将 $m$ 认成 $G_v*g$，也未对单独一个方向的二阶差分消去误差。
