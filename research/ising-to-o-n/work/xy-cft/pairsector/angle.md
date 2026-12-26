# 旋度通量在一条割线上的必要等式

**条件定理，待复核。** 沿用[带迹应力的两磁腿投影](endpoint.md)的设定，在 $B=0$ 分支取[对称原函数 $P$](../pairball/period.md#结论)。取[归一化](cut.md#归一化)
$$
      u=\frac{z-1}{z+1},\qquad v=\frac{w-1}{w+1},
      \qquad uv=t^2,\qquad 0<t<1 .
$$
本页 $t$ 表两段距离的比，$y$ 轴表示原欧氏平面的法向。改用
$$
       X=\frac{u+v}{2t},\qquad X_0=\frac{1+t^2}{2t},
            \qquad \Pi_t(X)=P(z,w).
$$
物理欧氏点上 $X$ 是夹角余弦。写 $J_t(U)=\Im P(z,w)$，取 $u=U+i0$ 的上边值，$U>1$。这次的 $J_t$ 只指原函数，未用[两条割线](cut.md)中 $F$ 的前因子。

## 结论

记 $Q=2q/\pi$，则 $\Pi_t$ 在 $\mathbb C\setminus[X_0,\infty)$ 单值全纯，有等式
$$
 \boxed{\quad
 0= \frac{Q}{4}(2-3X_0+X_0^3)
   +\frac{(X_0^2-1)^2}{\pi}
     \int_{X_0}^\infty
        \frac{\Im\Pi_t(Y+i0)}{(Y^2-1)^2(Y-X_0)}\,dY .
       \quad}                                                      \tag{1}
$$
特别在 $t\downarrow0$，
$$
  \boxed{\quad
   \lim_{t\downarrow0}
          \int_1^\infty
              \frac{t^3 J_t(U)}{(U-1)U^4}\,dU
                    =-\frac{\pi Q}{32}=-\frac q{16}.
       \quad}                                                      \tag{2}
$$
所以要得到 $B>0$，只须在任一列上把该有号积分压到比右边绝对值更小。现有直接上界给左端的绝对积分 $O(t^{1/2-\Delta})$，仍短 $\delta=\Delta-1/2$。这个缺口由[相位](phase.md)缩小到单侧权靠近 $\Delta$ 的高自旋谱，详见下文。(1) 及 (2) 只在假定 $B=0$ 后使用。若 $B>0$，在 $X_0$ 不可使用相同零边界条件。

## 全纯域与次数

两个 $u$ 根交换等价于交换 $z,w$，故对称性给出单值性。$u,v$ 同为负实数时，$z,w$ 位于开线段。按[过段解析](segment.md#真原格给带内收缩)对 $T$ 的全部张量分量作同一证明，允许对位置再取导数，所以 $P_z,P_w$ 可从两边共同延到段上。两支原函数在此只可能差一常数，取 $z=w$ 用[两段常值](../pairball/period.md#结论)的内段即可。变元 $X$ 在 $u=\pm t$ 处有简单分支，对称全纯函数穿过两个分支点仍然全纯，可在局部坐标 $\log(u/(\pm t))$ 只取偶幂。由
$$
         P_z=(z-w)^3 C(z,w),\qquad P_w=-(z-w)^3 C(w,z)
$$
得到
$$
      \Pi_t(1)=\Pi_t'(1)=\Pi_t'(-1)=0,\qquad \Pi_t(-1)=Q .          \tag{3}
$$
在 $X=X_0$，$u$ 的大根趋于一，$z$ 趋于无穷，$w$ 仍在一以外。由[两权的共同余量](../pairball/period.md#两个统一余量)及该文的显式式 (1)，在整个开缝邻域 $\Pi_t=O_t(|X-X_0|^\epsilon)$，$\epsilon>0$。事实上各项有 $(z-w)^3g_a''(z)=O_a(|z|^{-a})$ 等上界，大 $a$ 的固定次多项式费用可用剩余指数衰减吸收。

还需 $\Pi_t=O_t(|X|^{3+\Delta})$ 于无穷远。选 $|u|$ 大的根。关键是先用[总三阶微分的公式](../pairball/curl.md#守恒和一侧起始频率)
$$
          (z-w) C(z,w)=-\partial_z T_{yy}-4\partial_w F .           \tag{4}
$$
这里两个张量分量均指与同一磁点对的配对。若直接将 $C$ 按总四阶导数上盖，会多付一整次。对 $|u|$ 大且先避开负轴，有
$$
 \begin{aligned}
   |F|+|T_{yy}|+|F(w,z)|&\lesssim_t |u|^{3+\Delta},\\
   |P_z|+|P_w|&\lesssim_t |u|^{4+\Delta}.
 \end{aligned}
$$
确实 $\Re\xi,\Re\eta\gtrsim_t |u|^{-1/2}$，两份 $\sinh$ 的倒数各付 $O_t(|u|^{1/2})$，每次微分付 $O_t(|u|)$，剩下[二幂块的总费用](../pairball/plane.md#一个混合核)是 $O_t(|u|^\Delta)$。趋近负轴只多 $|\cos(\arg u/2)|$ 倒数的固定幂，过轴时对两个导数用[小圆次均值](cut.md#两侧的-laurent-系数)。因为 $dz/du,dw/du=O_t(|u|^{-2})$，沿射线积分得所需增长。起点在一条固定大圆上，允许两岸的极限。

## 四个边界数据

将 $\Pi_t$ 减去三次插值多项式 $Q(2-3X+X^3)/4$，按 (3) 除以 $(X^2-1)^2$。所得函数在无穷远为 $O_t(|X|^{-1+\Delta})$，故 Cauchy 公式只留 $[X_0,\infty)$ 上的差。对实 $X<X_0$ 取值再送至 $X_0$，端点的 $\epsilon$ 余量保证右端绝对可积，便得 (1)。

换回 $Y=(U+t^2/U)/(2t)$。有
$$
 \frac{(X_0^2-1)^2\,dY}{(Y^2-1)^2(Y-X_0)}
    =\frac{(1-t^2)^4}
           {(1-t^2/U^2)^3(1-t^2/U)}\,\frac{dU}{U^4(U-1)} .
                                                                    \tag{5}
$$
第一因子对 $U\ge1$ 一致为 $1+O(t^2)$。

## 还有多少余量

先取 $0<t<1/2$。用[中心取值](../pairball/mesh.md#用到真实应力)对 $F,T_{yy}$ 的高低频块作平方根增益 $\sqrt{\min(M,N)/\max(M,N)}$。令 $\epsilon=(\tau-1)/2$ 为上述共同余量。对整个 $U>1$ 有
$$
               |P(z,w)|\lesssim
       t^{-3-\delta} U^{3+\Delta}(1-1/U)^\epsilon .                 \tag{6}
$$
说明细节。在 $U\ge2$，$\sqrt U,\sqrt U/t$ 是 $h,k$ 的有效长度，故按二幂求和时比同权上盖多 $\sqrt t$。例如 $M\le N$ 的块代价为 $M^{\Delta+1/2}N^{\Delta-1/2}$，两幂都严格为正，反序可仍用此式。各固定次频率比多项式可吸收到指数尾中。因而
$$
   |F|\lesssim t^{-1-\delta} U^{3+\Delta},\qquad
   |T_{yy}|\lesssim t^{-3-\delta}U^{3+\Delta},\qquad
   |F(w,z)|\lesssim t^{-5-\delta}U^{3+\Delta}.
$$
这些幂次也可直接用[微分前因子](cut.md#归一化)计算。对 $T_{yy}$，两侧各有一次导数。$z,w$ 导数分别再付 $U,U/t^2$。在 (4) 及交换式中代入，乘 $|z-w|^2$ 并用
$|dz/dU|\lesssim U^{-2},\ |dw/dU|\lesssim t^2 U^{-2}$，得
$$
                  |dP/dU|\lesssim t^{-3-\delta}U^{2+\Delta}.
$$

在 $1<U<2$，$w$ 端的有效长度为 $1/t$，$z$ 端各阶固定权多项式均可吸收，另给起始频率的 $(U-1)^\epsilon$。依次对 $F,T_{yy},F(w,z)$，比上述三个 $t$ 上界另得 $(U-1)^{3+\epsilon},(U-1)^{2+\epsilon},(U-1)^{1+\epsilon}$。每次 $\partial_z$ 再乘 $U-1$，每次 $\partial_w$ 再付 $t^{-2}$。由于 $|z-w|\lesssim (U-1)^{-1}$，$|dz/dU|\lesssim(U-1)^{-2}$，得
$$
                    |dP/dU|\lesssim t^{-3-\delta}(U-1)^{-1+\epsilon}.
$$
从 $P(X_0)=0$ 沿上岸向右积分即得 (6)。因此 (5) 的 $O(t^2)$ 余项乘 $t^3$ 后确实为 $O(t^{2-\delta})$，证明 (2)。

(6) 直接给绝对积分损失 $t^{-\delta}$。在 $h$ 离 $\Delta+\mathbb Z$ 有固定距离的高低块上，另有[相位增益](phase.md)。暗含的实质问题是，整个割线的跳中含 $\sin(\pi(h-1/2))$，而该增益对应 $\sin(\pi(h-\Delta))$。两者相差一个固定且非零的相位。
