# 非线性终时得分中真正访问过原点的部分

研究推导，待复核。三维最近邻单位球面，$N\ge3$，$\nu$ 为有序点的 $T$ 向纯态。采用[首达得分](stop.md)和[两点访问](sequence.md)，从 $x=R\mathbf e_1$ 跑一条通场路，$y=-x$。读原点 $v=0$，$u=T_v^{\rm path}/q,\ w=T_y^{\rm path}/q$ 为耗时比例，$q=\beta/2,\ \alpha=N/2$，$Q$ 为整条路跑完的余图。记 $\mathfrak d_g$ 为按 $g(w)$ 乘权归一后的均值减去原路均值。$P=P_v(Q)=\partial_v\log H(Q)$ 是[终时得分](balance.md)，$P_*=P_v(q\mathbf1)$ 是普通图的初始得分。先正场取偶周期体积，再撤场。以下系数误差在任一有序紧逆温区间一致。

## 结论

用[扩散速度](speed.md)中的 $a,b_1,d,\eta$，以及 $c_\beta=\nu(s_0\cdot s_{\mathbf e_1})$，
$$
        e=3\beta c_\beta,\qquad
        \delta=N-6\beta(1-c_\beta),\qquad
        qP_*=\alpha-1+e.
$$
在普通实配对图上 $V$ 为原点普通边半度，$L$ 为通过原点的不同通场路数，$\mathbb E V=e,\ \mathbb E L=\eta$。对 $g$ 取任一首达门槛 $\mathbf1_{\{w>t\}}$ 或原耗时 $w$，有
$$
  \boxed{\quad
       q\,\mathfrak d_g\left[\mathbf1_{\{u>0\}}(P-P_*)\right]
          =\frac{\operatorname{Cov}(V,L)}{\pi\rho R}
                                   +O(R^{-1-\epsilon}).
     \quad}                                                         \tag{1}
$$
**三分量**在零磁化集合附近，$\operatorname{Cov}(V,L)\ge c\eta$，$c>0$ 一致。因此这份读数严格为正，包含全部剩余角积分，无需展开耗时。若有退序，真正访问过原点的首项仍然有利，只在原点一次也没碰到的部分中，得分差须为负且在下一精度上压过这一项。

对全部 $N\ge3$ 可以按比例计入是否已经用掉原点。取 $g(w)=w$，
$$
  \boxed{\begin{aligned}
       q\,\mathfrak d_g\left[u(P-P_*)\right]
            &=\frac{d-(\alpha-1+e)a}{\pi\rho R}
                                      +O(R^{-1-\epsilon}),\\
       d-(\alpha-1+e)a
            &=3\beta(b_1-a)+(1-\delta/2)a>0 .
  \end{aligned}}                                                     \tag{2}
$$
三、四分量的第二行至少为 $a/2$。因此[体积和角积分的相消](balance.md)还可在同一个实际得分内部，按已用和未用时间比例作两项严格定号。未用项 $(1-u)(P-P_*)$ 本身一致有界。

## 普通图原点半度的上界

这里只需[周期红外界与格林值](../../../ising-to-o-n/work/ising-ii/random.md) $G_0<0.2529$。任一零磁化点均有
$$
     \boxed{\quad
             e \le \frac N2
                    \left(6G_0-1+\frac{\sqrt6}{2(6+\sqrt6)}\right)
                          <\frac{0.994\,N}{3} .
         \quad}                                                     \tag{3}
$$
确实用点积二点的谱，记 $X(k)=2\sum_{l=1}^3\cos k_l$，积分为对偶环面概率 Haar 测度。零磁化处没有零频原子，谱由 $N/(\beta(6-X))$ 控制。先把非正部分丢掉，得
$$
      e\le\frac N2\int\frac{X_+}{6-X}
           =\frac N2\left(6G_0-1+
                           \int\frac{X_+}{6+X_+}\right).
$$
$X$ 的律对称，正半边条件二阶矩是六。用 $x/(6+x)$ 的凹性即得 (3)。最近邻点积连续，见[共同压强梯度](../pressure/quarter.md#任意键表)的输入，所以在任意固定正紧区间内、离零磁化集充分近时仍有 $e<0.997\,N/3$。对 $N=3$ 只要用 $V\ge L$ 及 $L$ 为非负整数，就有
$$
              \operatorname{Cov}(V,L)
                            \ge(1-e)\eta\ge 0.003\,\eta .
$$
这里是普通图的真实半度，不是给原点再加外腿的半度。

## 访问的原点标记

有限正场中，令 $V^\circ$ 是含指定通场路的整图在原点的半度，与 $V$ 同样计数，但暂把原点场端也算作一条入射半边。对不读原点时间的事件 $F$，若只读步列、配对和其它点时间，则
$$
        q\,\mathbb E_x(F P)
             =\mathbb E_x\left[F(\alpha-1+V^\circ)\right].
                                                                    \tag{4}
$$
这里 $F$ 的使用限于只读指定路径的步列及其余站点的耗时，不读余图的配对。先对绝对时间积分求导，如[得分鞅的卷积](score.md#鞅与改权)。另一边先把原点的所有时间改用比例积分，再对 $q_v$ 微分，含体积元的图权给出 (4)。特别 $F$ 可用 $\mathbf1_{\{u>0\}}g(w)$。

给原点普通边和场端同时乘 $e^{z/2}$，在有限图配对中即插入 $e^{z V^\circ}$。设 $\lambda_z$ 是[两点访问的系数测度](sequence.md)中，把 $p_j$ 换成未改图的 $\mathbb E[e^{zV}\mathbf1_{\{L=j\}}]$ 得到的测度。原点有标记的一点和两点正耗时律满足
$$
 \begin{aligned}
    \mathbb E_x[e^{zV^\circ}\mathbf1_{\{u\in ds\}}]
           &=\frac{d\lambda_z(s)}{2\pi\rho R}
                         +O(R^{-1-\epsilon})d\lambda_0(s),\\
    \mathbb E_x[e^{zV^\circ}\mathbf1_{\{u\in ds,\ w\in dt\}}]
           &=\frac{3\,d\lambda_z(s)d\lambda_0(t)}
                           {2(2\pi\rho R)^2}
                       +O(R^{-2-\epsilon})d\lambda_0(s)d\lambda_0(t).
 \end{aligned}                                                     \tag{5}
$$
这里 $0<s,t<1$，$z$ 在固定复小圆盘。标记在局部实指数上落在原点六条普通边，固定位置撤场时本点场的改变消失。为核对系数，一点用[根密度提取](stop.md#一枚未配对的根)并保留[原点的局部重权](contact.md#从原点整密度取系数)。两点用[连续切口 (4)–(5)](sequence.md#连续切口与无交替的主项)，把原点窗乘上
$$
                \exp\{\beta(e^{z/2}-1)\sum_{j\sim0}s_0\cdot s_j\}.
$$
它是转动标量，故原点窗的混合二次项仍等于相应一点标记的一次项。交换字序时也只在原点加入该标量。交替部分由[局部次数的任意指数矩 (9)](sequence.md#从有序时刻回到全部访问)直接上估，复密度和误差仍由该文的系数证明给出。于是可对 (5) 求 $z$ 导数。也可只取实 $z$ 后按相同的有限窗估计对插入本身求一次导数。

对 $g$ 改权，第一份 $\lambda_z$ 的质量是 $\mathbb E[e^{zV}L]$。故由 (4)–(5) 及[首达主项](stop.md#全部门槛的同一响应)，给定时的首项是未给定时的三倍，作差即为 (1)。

## 不对原点时间作截断

写 $n_v$ 为指定路在原点的访问数，终点也计。固定步列后按全部原点时间分部，或在每次访问处积分 $t_i\partial_{t_i}H(Q)$，得
$$
        q\,\mathbb E_x\big[u P g(w)\big]
                       =\mathbb E_x\big[n_v g(w)\big].
                                                                    \tag{6}
$$
下端有时间因子，上端 $H$ 随 $Q_v\downarrow0$ 消失。取 $g(w)=w$，在 $v$ 选一次访问、在 $y$ 切一次时间，按先后拆分。有限图等式撤场后为
$$
        \mathbb E_x(n_v w)
          =\frac{2\beta}{m}\sum_{j\sim v}
               \nu(Y_xY_vZ_jZ_yT_y+Y_xY_y Z_y Z_v T_j).
$$
若 $v$ 访问在后，有限图还有可能在此终止，附加项有一因子 $h$ 而消失。用[三窗的系数 (3)](sequence.md#三窗的系数)，$Y_vZ_j$ 的混合二阶导和 $Z_v T_j$ 的一次导都是 $b_1$，$Y_y Z_y$ 及 $Z_y T_y$ 的相应系数是 $a$。所以
$$
    \mathbb E_x(n_v w)=\frac{3da}{2(2\pi\rho R)^2}
                              +O(R^{-2-\epsilon}).
$$
又 $\mathbb E_x n_v=d/(2\pi\rho R)+O(R^{-1-\epsilon})$，见[单尾访问数 (2)](speed.md#通场路访问格林函数)的证明。结合 $\mathbb E_x w=a/(4\pi\rho R)+O(R^{-1-\epsilon})$ 和[两点时间](sequence.md#结论)得到 (2) 首式。

## 系数的正号

由[固定一点的响应 (1)](../../../ising-to-o-n/work/phase-diagram/window.md#结论)，有序处 $\delta\le2$，$N=3,4$ 时 $\delta\le1$。$D_{ij}=m^2-\nu(\zeta_i\zeta_j)$ 半正定，其中 $\zeta=T+\mathrm iY$，见[同号荷的负对数 Hessian](../../../ising-to-o-n/work/continuity/cone-source.md)及[径向分部](../thermal/radial.md#结论)。故 $b_1\ge a$。若取等，则六个邻点的 Gram 向量与原点相同，平移后全格相同。由混合性，$D$ 只能为零。

排除 $D_{00}=0$ 的细节如下。单点 $\nu e^{t\zeta_0}$ 有常数项一和非负系数，且为实非正根多项式的局部一致极限，见[同号源的单侧稳定性](../thermal/dissipation.md#正性与单点等式)。把逼近的常数项归一，写成 $\prod_j(1+\lambda_j t)$，$\lambda_j\ge0$。若 $D_{00}=0$，则 $\sum_j\lambda_j^2\to0$ 且 $\sum_j\lambda_j\to m$，故极限为 $e^{m t}$。然而给定原点以外自旋，单点积分只需将局部有界向量场 $B$ 的平方模换成双线性平方 $|B|^2+2t(B_T+\mathrm iB_Y)$，因外腿为零长度复向量。单球面级数或球面对称给一致上界 $C e^{C\sqrt{|t|}}$，与 $m>0$ 矛盾。故 $b_1>a$，证得 (2) 末项。

仍需处置 (1) 中完全绕过原点的一项，或 (2) 中剩余时间比例加权的一项。两式均未比较它们具有相反符号的下一个相对二阶量。
