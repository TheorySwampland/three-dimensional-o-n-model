# 单极移位的集中和长磁树的尾

**研究推导，待复核。** 接[含规范场首阶反项的定层刚度等式](alloy.md#结论)。同一窗口内，固定 $\kappa,\eta>0$，$\lambda=\kappa g^2$，$g\to0$，总裸参数写成
$$
        \nu=m_0-a g^2,\qquad m_0=\max(\nu,0),\qquad
        0\le a\le a_*-\eta,\qquad a_*=(8\kappa+1)G_* .
$$
$a_*$ 此处只表示格点反项系数。允许 $m_0$ 无上界。每层先取偶周期热力学极限。记 $q$ 为任一整数中性表，$\|q\|_1\le M$，其位置与直径可以随 $g$ 改变。所给的常数对全部位置共同，但取热力学极限时先固定该层的 $q$。本页及[有限树展开](modulation.md)、[标记闭桥的主项](sole.md)用于[扣去 Maxwell 后的配分](cuttail.md)。

## 移位后的对数比

用 $D$ 表对偶格梯度，$G_n$ 表去常模的 Green 核，置
$$
     v=-DG_n q,\qquad E(q)=\lim_n\|v\|^2,\qquad
        H_q=e^{E(q)/(2c)} z(q),\qquad c=g^2/(4\pi^2).
$$
此处 $z(q)$ 为真实带荷配分比。沿用[磁树作用](canopy.md#定理) $V_n$，平衡随机实面 $Y=A^{1/2}\widetilde Z$ 用[约束变换](alloy.md#约束坐标的变换)的零调和、无外荷真空，即在 $\operatorname{ran}P$ 上对 $\widetilde Z$ 使用作用
$\|\widetilde Z\|^2/(2c)+V_n(A^{1/2}\widetilde Z)$。则
$$
  \boxed{\quad
      -\log H_q
        =\lim_n E[V_n(Y+v)-V_n(Y)]+O_M(g^{1/8}) .
    \quad}                                                         \tag{1}
$$
若只取期望的任意上下极限，估计也相同。

事实上先按[恢复全部调和流 (6)](saturation.md#离散的调和流)和[实曲率替换 (3)](alloy.md#分出有限程协方差)，$A^{1/2}v=v$，故
$$
                 H_q=\lim_n E e^{-W},\qquad W=V_n(Y+v)-V_n(Y).
$$
移位 $v$ 不必本身具有合法的整数周期。这里已在有限体积对周期格和作比较，只读辅助实作用。由[导数的质量积分](canopy.md#曲率导数和局部性)，有
$$
      \sup_e\|\partial_e V_n\|_\infty\le C,\qquad
      \sup_e\sum_f\|\partial_e\partial_f V_n\|_\infty
                                   \le K=C g^{-5/4}.
$$
第一项常数共同，因为 $\mathcal L_1$ 在 $t=0$ 附近可积。由[周期 Green 梯度界](dynamics.md#投影及加权估计)，将 $v=v_1+v_2$ 按距任一荷点至多 $R$ 与其余位置分开，$R\ge1$，有
$$
                  \|v_1\|_1\le C_M R,\qquad
                     \|v_2\|_2^2\le C_M/R .
$$
对 $v_1$ 产生的力差，用力自身的逐点上界及 Hessian 的绝对列和。对 $v_2$ 只用二次算子范数。取 $R=\sqrt K$，得到
$$
       \|\nabla_{\widetilde Z} W\|^2
                  \le C_M(K R+K^2/R)\le C_M K^{3/2}.              \tag{2}
$$
沿 $e^{-sW}$ 倾斜、$0\le s\le1$，作用仍有 $(c^{-1}-K)I$ 的 Hessian 下界。按[强凸方差界](marked.md#去掉随机预解式)，$\operatorname{Var}_s W\le C_M g^2 K^{3/2}=O_M(g^{1/8})$。积分对数的二阶导数得 (1)。其中线性期望的极限也可由同一局部逼近得到，例如用中心化对称二阶差，先把 $v$ 按二范数截断，再用局部 Hessian 比较和有界收敛。

同一估计说明 $e^{-W}/E e^{-W}$ 与常数一的二范数差至多 $C_M g^{1/16}$，只需把 $s$ 扩到二，Hessian 下界仍至少 $c^{-1}-3K$。这一步涉及积分掉短程涨落后的剩余真空，尚未对所有原格数据给出总变差界。

## 标量均值的差

在任意实面表 $X$ 上，记 $u_x^n(X,m)$ 为[截断不动点](canopy.md#不动点)而非未截断的实际条件均值。记
$f_x^n(X,m)=(\mathscr C u^n)_x(X,m)$，
截断正是[实际下界](forest.md#实际下界与有界改写)中使用的那份。以后 $t\ge0,\ m\ge t,\ \Delta=g^2+\min(t,1)$。对 $j=1,2$，令
$$
       d_{1,y}=\sup_{X,m\ge t,\,\pm}
                     |f_y^n(X\pm v,m)-f_y^n(X,m)|,\qquad
       d_{2,y}=\sup_{X,m\ge t}
                 |f_y^n(X+v,m)+f_y^n(X-v,m)-2 f_y^n(X,m)|.
$$
这里及下文的 $m\ge t$ 逐点理解，$X$ 不受限制。则
$$
        \|d_1\|_2^2\le C_M\Delta^{-15/16},\qquad
        \|d_2\|_1\le C_M\Delta^{-9/8}.                              \tag{3}
$$
同样适用于 $u^n$ 本身。确实值有共同上界，第一、二阶导数的逐标号上确界行和分别至多 $C\Delta^{-5/8}, C\Delta^{-13/8}$，见[行和估计](canopy.md#曲率导数和局部性)。$h,\psi$ 的导数按固定的 $\eta$ 取界，第一阶的平方也在第二阶上界内。所有行列估计按平移共同，包括先对每个 $y$ 和标号取上确界。对一阶差按 (2) 的证明，用值上界代替力上界，$K$ 改为 $C\Delta^{-5/8}$。对二阶差先在 $X+v_2,X-v_2$ 分别删去 $\pm v_1$，再以二阶导数估剩余，得到
$$
      \|d_2\|_1\le C_M(\Delta^{-5/8} R+\Delta^{-13/8}/R).
$$
用 $R=1\vee\Delta^{-1/2}$ 得 (3)。若 $\Delta>1$，在以上各式只需增大常数。

## 长树的对称差

固定一枚小常数 $\alpha>0$，取
$$
                  L_0=\alpha g^{-2}\log(1/g).
$$
在不动点方程右侧只保留有步总长度 $l_{\rm tot}\le L_0$ 和无步项，后接的 $f^n$ 仍保持完整。所得记为 $u_x^{\rm sh}$。给任意表函数 $F$ 写
$$
           \delta_v F(X)=F(X)-[F(X+v)+F(X-v)]/2.
$$
则 (1) 可改写为
$$
        -\log H_q=
          \lim_n\int_{m_0}^{\infty}\sum_x
                           E\,\delta_v u_x^{\rm sh}(Y,t\mathbf1)\,dt+o(1).
                                                                    \tag{4}
$$
仍允许只取上下极限。误差对 $q$ 一致，$\alpha$ 以后可按其它误差预先选小。这里正负号由 $V_n=-\int\sum_x u_x^n+\mathrm{const}$ 及真空反号给出。

说明舍去的长树在 (4) 中绝对可忽略。对任意预先指定的小 $\omega>0$，[主树回返 (5)](trunk.md#回返和有限标号)与[压缩估计 (4)](canopy.md#所有主树的和)中损失的幂可以任意减小。具体取 $Q$ 充分大，使 $3j(1-1/s)$ 及 $3(1-1/s)/2$ 在 $j\le3$ 时均小于 $\omega/10$，再以 $\omega/10$ 吸收对数。枝的指数级数仍先取固定 $K$，后取小 $g$。于是 $u^n$ 的 $j=1,2$ 阶行和上界可取
$$
        C_\omega (1+t)^{-2}\Delta^{1/2-j-\omega}.
$$
只须在[导数方程](canopy.md#曲率导数和局部性)保留这个改进的 $\mathcal L_j$，$g^2\Delta^{-1/2-\omega}=o(1)$ 仍可吸收。总长度指数 $e^{\beta g^2 l_{\rm tot}}$ 的 $\beta>0$ 可不随 $Q$ 减小。因为在[满段的负均值](trunk.md#满段的两种自能)中先按每步留固定倍数的 $\eta$，$Q$ 只改变选择 $g$ 的门槛。对于 $u^n-u^{\rm sh}$ 的两阶导数，只在最外层要求长树，后接的 $f^n$ 仍用改进的行和。因此同一上界另带 $e^{-\beta g^2 L_0}$。

重复 (3) 对称差的分割并沿 $t$ 积分，舍去的长树至多
$$
        C_{M,\omega} g^{\beta\alpha}
             \int_0^\infty (1+t)^{-2}
                       \Delta^{-1-\omega}\,dt
                       \le C'_{M,\omega}g^{\beta\alpha-2\omega}.
$$
取 $2\omega<\beta\alpha$ 即得 (4)。本页需要的额外截断及辅助选择可在构造 $V_n$ 时统一取定，原配分和 $H_q$ 不随这些选择改变。
