# 镜对实际字母事件下两向删边密度的同壁高度

**研究推导，待复核。** 使用[反例窗口 (1)–(2)](../activation/velocity.md#先选反例列)、[地方高比事件及中间壁 (3)–(5)](../activation/pair.md#真实内壁的全部中间尺度)及[实点制备 (1)–(3)](../activation/profile.md#结论)。$P$ 为原格全格自由态，包含试验用的私人资料。固定 $0<\theta<x$，以细字母格长为一，$s=d^{-\theta+o(1)}$ 为制备的壁距，$L=\log(e/d)$，$\gamma=\rho/2$。按同一份物理极限取下界，必要时缩小到子列。本页保留实际的字母事件及任意给定小指数下的幂次误差，另见[单荷正底的两向振幅](../extended/reciprocal.md)。

## 一对镜像

高比事件 $V$ 的半宽为 $d^{-o(1)}$，实际概率 $d^{\rho+o(1)}$，置
$$
              M=m_s(V)=s^{-3}d^{\gamma+o(1)} .
$$
取固定充分大的 $K$，沿第三轴放两枚相距 $2Ks$ 的反射位置，取一张整数格面 $\Pi$ 作中面，内读数互为反射，记为 $V_1,V_2$，两次私有数独立。取整时保持反射。令 $S_i$ 为第 $i$ 处半宽 $s$ 的原格真壁，$W_i=P(V_i\mid S_i)$，壁上的一对删边密度为 $u_i,v_i$。$u_i$ 以四倍盒外切，$v_i$ 以二分之一盒内切，均相对当前真壁边缘。则
$$
       \boxed{\qquad P(V_1V_2)\asymp M^2,\qquad
             \nu=\frac{\mathbf1_{V_1}\mathbf1_{V_2}}{P(V_1V_2)}P .
         \qquad}                                                     \tag{1}
$$
上界用[两处自由盒切开](../transmission/finite.md#一份真场上的多盒)。下界由所引[高比制备](../activation/profile.md#双向有界的所有壁)，$\mathbf1_V/M$ 的非零正底点在固定热距下有严格正反射平方。其原格[整面向量与热步 (2)](../pairball/radial.md#结论)给同一内测与镜像的配对。由给两壁后的分隔，$\nu$ 在两内盒之外恰为 $W_1 W_2 P/P(V_1V_2)$，含两壁本身。

## 同一张壁上的四个量

对任意固定小 $\eta>0$，除去 $\nu$ 质量至多 $d^{c_\eta}$ 的例外，两端同时有
$$
 \boxed{\qquad
     d^{-\gamma+\eta}\le u_i,v_i\le d^{-\gamma-\eta},\qquad
     s^{-3}d^\eta\le W_i,\ P(V_{3-i}\mid S_i)\le s^{-3}d^{-\eta}.
       \qquad}                                                      \tag{2}
$$
逗号表示区间对所列各量分别成立。以下在第一壁写 $W=W_1,\ G=P(V_2\mid S_1)$，$u=u_1,\ v=v_1$。有
$$
           W\le C M v,\qquad G\le C M u,\qquad P(uv)\le C .          \tag{3}
$$
首式用[两次内切口 (1)](../stress/trim.md#一步截断)，$s/16$ 处的 $m$ 由制备的固定比例上盖至多 $CM$。次式先在第二壁换成 $W_2$，再同时切两只四倍盒，对第一壁任意非负测试积分。末式为[同点两权 (1)](../pairball/wall.md#两端)。于是 $d\nu_{S_1}/dP_{S_1}=WG/P(V_1V_2)\le C u v$。

### 两个预测的下界

令 $A=\{G\le s^{-3}d^\eta\}$，$U=G\mathbf1_A$。由 (3)，
$$
          PU\le d^{\rho+o(1)},\qquad
          m_s^*(U)\le C M,\qquad \|U\|_\infty\le s^{-3}d^\eta .
$$
取 $0<\omega<\min(\theta/4,\eta/40)$，从 $s$ 向内传到 $t=s d^\omega$ 的壁。用[反向真实预测 (1)](../extended/egress.md#成对的两项估计)第二行，$\epsilon<\eta/10$，$A_0\omega>2\rho$，得
$$
      m_t^*(E[U\mid S_t])
              \le C\left(d^{\rho+o(1)}+d^{A_0\omega}M+
                              d^{\gamma-\epsilon}s^{-3}d^\eta\right)
                 \le M d^{\eta/2}
$$
对充分小的 $\eta$。$S_t$ 指第一中心的壁，对偶范数是以真边缘配对的 $\|\,\cdot\,/u_t\|_\infty$。而[中间壁的上盖 (4)](../activation/pair.md#真实内壁的全部中间尺度)给 $m_t(V_1)\le M d^{-3\omega+o(1)}$。故
$$
               P(WG\mathbf1_A)\le M^2 d^{\eta/2-3\omega+o(1)} .
$$

对 $A'=\{W\le s^{-3}d^\eta\}$，令 $U'=W\mathbf1_{A'}$。改在**第二中心**使用同样的估计。在 $S_2$ 上
$$
                  \big\|E[U'\mid S_2]\big\|_\infty
                         \le s^{-3}d^\eta,\qquad
                  m_s^*(E[U'\mid S_2])\le C M
$$
分别由上确界及两处切盒。$P U'\le d^{\rho+o(1)}$ 不变。从第二中心的 $s$ 向内传至 $t$，末端配 $m_t(V_2)\le M d^{-3\omega+o(1)}$，得到
$$
                 P(WG\mathbf1_{A'})\le M^2 d^{\eta/2-3\omega+o(1)} .
$$
由 (3) 也得到 $u,v$ 的下界，先按较小的 $\eta$ 使用上述估计。

### 预测及密度的上界

任给小 $\epsilon>0$，可将 $W_1,W_2$ 截在 $h=s^{-3}d^{-\epsilon}$ 并仅损失任意预定高幂 $d^J$ 的 $P$ 质量，见[同一截幅 (1)](../activation/spread.md#两种律的同一截幅)。$G^\circ=E_P[W_2\wedge h\mid S_1]$ 至多 $h$，且 $G-G^\circ$ 的 $P$ 一阶至多 $d^J$。因 $\nu\le C M^{-2}P$，可假定 $G\le2h,\ W\le h$，仅损失任意高幂。若 $v\ge d^{-\gamma+\eta/4}$ 且 $u>d^{-\gamma-\eta}$，则 $uv>d^{-\rho-3\eta/4}$。由 (3) 末项，这一事件的 $P$ 质量至多 $C d^{\rho+3\eta/4}$。以 $W G\le2 h^2$ 计费并选 $2\epsilon<\eta/2$，除以 (1) 的质量得固定正幂。$v$ 的上界同理。这证明了 (2)。

## 双切的直接含义

第一壁真边缘在同时切开四倍外盒和二分之一内盒后，恰与 $uv\,dP$ 成正比，因给定该壁后两组删边因子独立。由 (1)–(3)，两端的本壁分布均受这份双切自由边缘的共同常数倍上盖。因此 (2) 的交事件在该自由边缘有**固定正下界**，而在未删的真壁上至多 $d^{\rho-2\eta}$ 乘常数。另一方面，只读距两端有正比例间隙的固定小方盒时，$\nu$ 在该盒的全部真角上受当地有余量的单只自由盒边缘乘常数上盖，直接同时切开该盒及两端的小壁。由[单只自由盒的反向估计 (1)](../entropy/iterate.md)，这种小方盒不能独自读出相同的指数稀有性。

特别，若在全部真角事件上直接把[单孔试验](cavity.md#单个带孔试验)的内外双切改成固定倍余量并要求反向一致可积，就会一并排除本页的正底。这说明只将其中一处切口的预测在 $d^{-o(1)}$ 高度截断，拿不到 (2) 所在部分。字母试验本身及更长的孔内余量仍可能有更强的结论。
