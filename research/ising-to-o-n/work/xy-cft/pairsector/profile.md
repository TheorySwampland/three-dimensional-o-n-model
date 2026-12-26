# 在给定一条拟光向时的原函数极限

**条件定理，研究推导待复核。** 在[旋度通量的必要等式](angle.md)中仍假定 $B=0$。把
$$
   \delta=\Delta-\tfrac12,\qquad
   1<\tau<2\Delta,\quad
   \epsilon=(\tau-1)/2,\quad
   \kappa=\Delta+\delta/\tau<1
$$
取为[两权共同余量](../pairball/period.md#两个统一余量)及相应指数。这里 $\kappa<1$ 用了 $\Delta<3/4$。此页从带角度的通量中取出一份非零的单变量函数。通量的全部非零量也可能留在过一条割线时不变的项内，尚未由此排除 $B=0$。

## 一份带相位的跳

沿上岸 $u=U+i0,\ v=t^2/u$ 定义
$$
      D_t(U)=t^3\Im\!\big(e^{i\pi\delta}P(z,w)\big),\qquad U>1 .
$$
则有
$$
 \boxed{\qquad
      |D_t(U)|\le C U^{3+\kappa}(1-1/U)^\epsilon,\qquad
      D_*(U)=\lim_{t\downarrow0}D_t(U)\quad\text{存在}.
      \qquad}                                                       \tag{1}
$$
省去相位时，[直接总变差界 (6)](angle.md#还有多少余量)在 $t$ 上要多付 $t^{-\delta}$。下面不仅控制 $t$，还可将 (1) 的极限在求和内部取得。

事实上，按[原函数的导数](../pairball/period.md#结论)和[旋度的两侧公式](../pairball/curl.md#守恒和一侧起始频率)，有
$$
 \begin{aligned}
 \frac{dP}{dU}
     &=(z-w)^2\Big[
      -z'(U)(\partial_z T_{yy}+4\partial_w F)
      +w'(U)(\partial_w T_{yy}+4\partial_z F(w,z))\Big].
 \end{aligned}                                                       \tag{2}
$$
$y$ 为法向，$\partial_z F(w,z)$ 表对当前 $z$ 微分。$U>1$ 时 $\xi=\log((\sqrt U+1)/(\sqrt U-1))+i\pi$，$\eta$ 在正实轴。因此每项取带相位虚部只读 $\sin\pi(h-\Delta)$，其中 $h$ 是分给 $z$ 的平面最低权。给定 $U>1$，在每一个固定 $(h,k)$ 上将 (2) 乘 $t^3$ 后存在有限极限。可在 $g_b(w)=e^{-b\eta}/\sinh\eta$ 的导数中用
$$
         g_b^{(j)}(w)
           =(-1)^j (2j-1)!!\ \eta^{-2j-1}
                          +O_b(\eta^{-2j}) ,\qquad \eta\sim2t/\sqrt U
$$
直接取值，$j=0$ 时首系数为一。因 $w'=O_U(t^2)$，恰抵掉多出的一级微分。

## 全部频率的共同界

对 $U\ge2$，沿用[原通量的次数](angle.md#还有多少余量)，$t^3 dP/dU$ 在扣去两权系数后至多付
$$
      C U^2 (1+h/\sqrt U+k t/\sqrt U)^j
                   \exp(-c h/\sqrt U-c k t/\sqrt U)
$$
的代价，$j$ 为固定整数。现在把 $k$ 上的衰减及多项式合用后直接上盖为常数。按[交叉相位界 (2)](phase.md#交叉正积分)与[螺旋度中心取值](../pairball/mesh.md#用到真实应力)，对 $N\ge M$，
$$
 \sum_{R(M,N)} |c_{hk}\sin\pi(h-\Delta)|
 \le C(MN)^\Delta (M/N)^{1/2}
                 \min\{1,M(M/N)^{\tau/2}\}.
$$
因此对一切 $N\ge M$ 求和得到 $C M^{2\kappa}$，只须在 $N=M^{1+2/\tau}$ 切开，左边用 $\delta>0$，右边用 $\delta-\tau/2<0$。$N<M$ 的和至多为 $CM^{2\Delta}$。此处也适用于 $T_{yy}$ 的系数，在平面上它的两权同 $T_{zw}$，在物理静止系上仍只用螺旋度绝对值不超过二的分量。最后给 $M$ 恢复指数尾，总导数的绝对和至多 $C U^{2+\kappa}$。

对于 $1<U<2$，在所有固定幂 $h$ 之外仍有指数尾，另给 $(U-1)^\epsilon$。如[原通量的近端微分](angle.md#还有多少余量)，总上界为 $C(U-1)^{-1+\epsilon}$。这两个上界都在固定 $U$ 下给出与 $t$ 无关的逐项可和估计。故从 $P(X_0)=0$ 积分到 $U$，由 (2) 逐项取极限得到 (1)。注意此处先对带相位的**导数**求和，再在有限段上积分，不用分别对原函数各项规定基点。

## 固定倾角

令 $Y=2t X=u+v$，定义
$$
           G_t(Y)=\frac{t^3\Pi_t(Y/(2t))}
                              {(1+t^2-Y)^\delta}.
$$
在 $\mathbb C\setminus[1,\infty)$ 的每个紧集，$G_t$ 局部一致收敛，且
$$
 \boxed{\quad
      G_*(Y)=\frac{Q}{32}Y^3+
         \frac{Y^4}{\pi}\int_1^\infty
              \frac{D_*(U)\,dU}{(U-1)^\delta U^4(U-Y)},
                \qquad Q=2q/\pi .
       \quad}                                                       \tag{3}
$$
特别地，对任意固定 $0<u<1$ 和 $z=(1+u)/(1-u)$，有
$$
   \lim_{w\downarrow1}
      \left(\frac{w-1}{w+1}\right)^{3/2}P(z,w)
                     =u^{-3/2}(1-u)^\delta G_*(u).
                                                                    \tag{4}
$$
右侧在 $u\downarrow0$ 相当于 $(Q/32)u^{3/2}$，在 $u\uparrow1$ 时为 $O((1-u)^\epsilon)$。后一估计用 $\epsilon<\delta$ 在 (3) 中单独估计 $U$ 靠近一的部分。

为证 (3)，按 $Y=\pm2t$ 的值和一阶导数对 $G_t$ 作三次 Hermite 插值。按[四个边界数据](angle.md#四个边界数据)，在 $Y=2t$ 这两项均为零，在 $Y=-2t$ 分别为
$$
         Q t^3(1+t)^{-2\delta},\qquad
                  Q\delta t^3(1+t)^{-2\delta-2} .
$$
故插值多项式局部一致趋于 $QY^3/32$。减此多项式后除以 $(Y^2-4t^2)^2$，所得函数在无穷远为 $O_t(|Y|^{-1/2})$。这里用的是原上界 $O_t(|X|^{3+\Delta})$，未要求角平均的进一步增益。割线从 $1+t^2$ 开始，端部至多付距离的 $\epsilon-\delta$ 次幂，仍可积。沿两岸用 Cauchy 公式，实参数换回 $Y'=U+t^2/U$ 后，跳跃除以 $2i$ 是
$$
        ((U-1)(1-t^2/U))^{-\delta}D_t(U).
$$
在每个给定紧集上，(1) 与 $\kappa<1$ 给出统一可积上界，故得到 (3) 和全部固定阶导数的局部一致收敛。(4) 由 $Y=u+t^2/u$ 直接得到。

此项只把确定的双侧极限沿一条边取出。[应力端点](endpoint.md#极限只有两种)仍需区分 $G_*$ 的立方项来自何处。仅看 (3)，$D_*=0$ 时仍可有非零立方项，不能据此单独判定 $B>0$。
