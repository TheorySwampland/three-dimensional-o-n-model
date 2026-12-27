# 同一张原格面上的小概率可以保留任意接近一次的幂

**原格研究推导，待复核。** 三维临界自由 XY，$p$ 为全格真律。沿用[真实壁预测](remote.md#任意三以下幂)的 $m_u$ 和[单镜任意幂传递 (11)](../screen/crossbox.md#任意幂的传递)。此页不需要任何能谱假设。中心在格点，取第三坐标为时间，$Q_r$ 为原格半宽 $r$ 的立方体，所有半径取整数。

## 正算子给平方根改进

给 $0\le F\le1$，只读 $Q_r$ 内的真角和私有数。私有数先取平均。对任一 $s\ge 2r$，在时间 $-s,s$ 的全格面上定义实算子 $B_s$，
$$
             \langle u,B_s v\rangle=E_p[u(X_{-s})F v(X_s)],
$$
上下两面均平移回同一张原格面，$X_t$ 为该面全部角。假设 $B_s$ 自伴且半正定。这在 $F$ **只读零面**时成立，由[单层正乘法](../locality/slice.md#单层乘法的正性)。也允许有限正组合或有界逐点极限
$$
              F=\sum_j C_j(X_0) U_j\,\vartheta_0 U_j,
                       \qquad C_j\ge0 ,
$$
其中 $U_j$ 是过去侧含零面的实读数，$\vartheta_0$ 为零面反射，只要仍有 $0\le F\le1$。确实给定整张零面后，两侧独立且互为镜像。一般正厚度事件的两面核即便自伴也未必半正定。

任意固定 $0<\beta<1,\ A>0$，$H\ge2$。有
$$
 \boxed{\qquad
         m_{\lfloor Hr\rfloor}(F)
                       \le C_{\beta,A}\big(p(F)^\beta+H^{-A}\big).
       \qquad}                                                     \tag{1}
$$
同样上盖适用于 $F$ 在以原点为心、半宽至少 $4\lfloor Hr\rfloor$ 的任一有限自由盒中的均值。确实先投影到 $\partial Q_{\lfloor Hr\rfloor}$ 再切出定义该 $m$ 所用的四倍盒即可。其它坐标轴作时间也成立。

先取 $s\ge 32r$，$u=\lfloor s/8\rfloor$。有
$$
       \|B_s\|\le C m_u(F),\qquad
       t_s(F)^2=\langle 1,B_s^2 1\rangle
                    \le C p(F)\,m_u(F),                            \tag{2}
$$
其中 $t_s$ 为时间 $s$ 单镜的反射范数。对第一式，按[整层重复取根](../locality/triple.md#中间一次正厚度插入)在间距 $2s$ 的位置放 $n$ 份同一读数。由最近邻性质，各份先分别投到自己的 $u$ 壁，再[同时切四倍盒](../transmission/finite.md#一份真场上的多盒)，所有切口各只付一个固定常数，得到
$$
                  \langle 1,B_s^n 1\rangle\le(Cm_u(F))^n .
$$
两面核保正，故任一有界实 $v$ 有 $\langle v,B_s^n v\rangle\le\|v\|_\infty^2(C m_u(F))^n$。谱 Jensen 后取根，令 $n\to\infty$ 得第一式。$t_s(F)^2=\|B_s^*1\|_2^2$ 是在整面上的条件预测平方。由 $0\le B_s^2\le\|B_s\|B_s$ 得 (2) 的第二式。

对所有 $A$ 同时作 $\beta$ 的归纳。以 $\beta=0$、上界一出发。假设 (1) 对 $\beta$ 已成立。对 $s\ge r\sqrt H$，用 $2A$ 以上的任意大幂，例如 $4A$，(2) 给
$$
            t_s(F)\le C_{\beta,A}
                     \big(p(F)^{(1+\beta)/2}+H^{-A}\big).
$$
小 $H$ 可统一放大常数。当 $s<r\sqrt H$ 时只用 $t_s\le1$。给[单镜到整壁 (11)](../screen/crossbox.md#任意幂的传递)取幂 $2A+2$，即得 (1) 对 $(1+\beta)/2$ 成立。有限次便达到任意给定的小于一的幂。这种提高依赖 (2) 中的一次真实均值，仅有保正的三维插入时不能照用。

## 在无非磁三次底时对整批根求和

取[秩一穿越推导](../trial/rank.md#从基点到内部固定参照)的谱条件改为 $D(P)>3$。任取 $3<\alpha<D(P)$，用[有高度余项的两端式](../trial/rate.md#两段传播)中的小邻域和深度 $T$。在该邻域的访问中，若 $F$ 满足前节正算子条件，$0\le G\le1$ 只读 $Q_R$ 以外，$H=R/r\ge2$，内外私有数相互独立，则
$$
 \boxed{\qquad
       p(FG)\le C_{\alpha,\beta,A}
                \left(p(F)p(G)+H^{-\alpha}p(F)^\beta+
                                      H^{-A}+e^{-cT}\right).
       \qquad}                                                     \tag{3}
$$
确实先取 $\alpha<\alpha'<D(P)$ 后选 $\xi>0$ 足够小使 $(1-\xi)\alpha'>\alpha$。在 $rH^\xi$ 用 (1)，空间余项取大于 $2A/\xi$ 的幂。余下步骤按所引两段传播，不变地先传完整预测，再逐步扣去有界磁列。那一证明的 $z$ 只用作首个中间壁的一阶上盖，现可改用 $C(p(F)^\beta+H^{-2A})$。短深度时同样把终端壁改到 $r e^{T/C_0}$ 并减小 $c$。

例如在[整盒的地方项 (1)](../trial/weight.md)中，若每一处 $V_i$ 可按上述 $F$ 处理，或者被固定幂对数多个这样的 $F$ 之和上盖，每项在真实律中均值至多 $d^{\rho-\kappa}$，则[两个半径](../trial/rank.md#两个半径)只须
$$
         0<x,\qquad x+\rho/(2\alpha)<y_0<y<\rho/3,\qquad
                         H=b^k\asymp d^{-x}.
$$
选 $\beta$ 充分近一，$\kappa>0$ 充分小使 $x(\alpha-3)>\rho(1-\beta)+\beta\kappa$。各处支撑半宽以当前细格胞宽为单位不超过 $\mathscr L^C$。在近处投掉受影响的固定多枚末层字母，保留事件概率至多 $C\pi$。远处保留原测试。对实际侧求和，按距离壳及 (3) 得
$$
 \sum_i p(V_i\mathbf1_\Gamma)\le
      C\mathscr L^{C'}\left(R^3d^{\rho-\kappa}\pi+
                     d^{\beta(\rho-\kappa)} H^{3-\alpha}\right)
                      +O(d^{10})=O(\pi d^{c_1}),
                        \qquad R=\lfloor d^{-y}\rfloor .
$$
这里 $c_1>0$，$\Gamma,\pi$ 为[对数峰](../rarity/peak.md#只留下很小的事件)，$T/\mathscr L\to\infty$。外圈可沿用原证明。

目前 [T5 的地方坏事件](../trial/pair.md#三种检验)读三维体积内的报告，未验证它们有这样的正算子上盖。谱条件放宽到 $D(P)>3$ 的此项应用仍以该上盖为前提。原格面上事件的 (1)、(2) 本身无条件。
