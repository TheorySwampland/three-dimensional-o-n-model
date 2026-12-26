# 在真实跳跃处剪开以后的一枚开迹

**条件定理，研究推导待复核。** 用[右连续的宏观圈及跳跃强度](right.md)。取全空间，平等选择两个方向。按计数取一枚真实跳跃，沿所选方向记跳跃的末点和起点为 $y,x$，$z=y-x$。跳跃本身不占时间，余段仍有原整圈占据 $A$ 及总时长 $m$。

给定跳跃两端，这一段的占据按**开迹**的预解式读取。具体地，令 $J$ 是[离零的跳跃测度](right.md#网格读数的逐层误差)。对 $\lambda>0$ 及连续非负紧支 $v$，
$$
 \boxed{\quad
       \int e^{-\lambda m-A(v)}
          \sum_{t:X_{t-}\ne X_t}\delta_{(X_{t-},X_t-X_{t-})}
                      \,d\mathcal I
               =2 R_\lambda^v(x,x+z)\,dx\,J(dz) .
        \quad}                                                     \tag{1}
$$
这里 $R_\lambda=(C^{-1}+\lambda)^{-1}$ 是[全空间预解式](space.md#扩大盒中的预解式)，$R_\lambda^v=(C^{-1}+\lambda+v)^{-1}$。在 $J$ 所读的位置，$R_\lambda(x,y)$ 使用热核 $\int_0^\infty e^{-\lambda t}p_t(y-x)\,dt$ 的版本，$R_\lambda-R_\lambda^v$ 用下面给出的连续版本。这一约定避免预设 $J$ 有密度。(1) 读的是全段占据和总时长，段内的先后顺序不在此式内。

## 预解式的连续差

由非负势的预解式恒等式，
$$
 R_\lambda-R_\lambda^v
     =R_\lambda\sqrt v\,(I+\sqrt v R_\lambda\sqrt v)^{-1}
                                                 \sqrt v R_\lambda .
$$
$R_\lambda$ 的卷积核局部平方可积，故上式核为两个连续变化的 $L^2$ 向量通过中间算子的配对，在紧集上连续有界。还需
$$
                     \int_0^\epsilon t p_t(0)\,dt\to0 .             \tag{2}
$$
确实 $g=\widehat c$ 在 $|k|>1$ 上平方可积。在[高频估计](space.md#扩大盒中的预解式)中保留 $g(k)\lesssim H(2^{-j})$ 于 $|k|\asymp 2^j$，而
$\sum_{j\ge0} 2^{3j}H(2^{-j})^2<\infty$。最后一式将 $H$ 按二进壳求和，每壳用体积平方根乘该壳的 $c$ 二范数，再用几何可和列的卷积界。故对 $t e^{-t/g(k)}$ 先在 $(0,\epsilon)$ 积分，高频由 $g(k)^2$ 支配，低频直接估计，得到 (2)。并有 $0\le p_t(x)\le p_t(0)$。

## 用一段极短的时间检测跳跃

取非负连续紧支 $\Phi(x,y)$，支撑离对角线有正距离。按[两枚切口](arc.md)在整空间记两标间第一弧的时长为 $l$，第二弧的时长 $b=m-l$，第二弧占据为 $L_2$。在每圈上对两标按时间积分，定义
$$
 \begin{aligned}
    F_s(v)&=\int_0^m dr\int_0^m dl\ s^2e^{-sl}
            \Phi(X_{r/m},X_{(r+l)/m})\,
                    e^{-\lambda b}\big(1-e^{-L_2(v)}\big).
 \end{aligned}
$$
时标按圆周取，第一弧按给定方向走。则逐样本
$$
              F_s(v)\longrightarrow
                   e^{-\lambda m}(1-e^{-A(v)})
                            \sum_{t}\Phi(X_{t-},X_t).               \tag{3}
$$
确实对固定 $l\downarrow0$，$r$ 积分除以 $l$ 后有该极限。取有限分割使各段振荡小于支撑间隙的三分之一，只有分割点左侧长 $l$ 的区间可能贡献。用左右极限及 $A(v)-L_2(v)\le l\|v\|_\infty$ 即得。再用 $s^2 l e^{-sl}dl$ 是集中到零的概率律。

取无末项 $1-e^{-L_2(v)}$ 的版本 $F_s^*$。先在 $\delta\le m\le L$ 上，它按 $d\mathcal I$ 一阶收敛到 (3) 去掉同一末项后的读数。事实上已有逐点收敛及非负性，只需验证积分收敛。由[全空间两时式 (5)](space.md#从弧占据到固定时刻)，所求积分为
$$
 2\iiiint_{\delta\le l+b\le L}
    \Phi(x,y) s^2 e^{-sl} p_l(y-x) e^{-\lambda b}p_b(y-x)
                                             \,dl\,db\,dx\,dy .
$$
$l\ge\delta/2$ 的部分由 $p_l$ 一致有界及 $p_b$ 一阶界知趋零。其余在 $b$ 积分后是 $y-x$ 和 $l$ 的连续函数，可把 $[\delta-l,L-l]$ 换成 $[\delta,L]$，误差趋零。这里用到了
$$
                    s^2 R_s(z)\,dz\longrightarrow J(dz)
                                  \quad\text{在离零处},
$$
由 $p_l/l$ 的极限和[半群二阶界](space.md#扩大盒中的预解式)直接得到。故恰恢复[跳跃计数式 (1)](right.md)，验证了所需一阶收敛。

因 $0\le F_s(v)\le F_s^*$，(3) 在同一时长限制下也按一阶收敛。撤去限制。对 $m<\delta$，先用 $1-e^{-L_2(v)}\le b\|v\|_\infty$，则 $b$ 积分至多为 (2) 中的小量乘常数，$l$ 的积分在离零紧集内一致有界。对 $m>L$，$b>L/2$ 的部分用 $e^{-\lambda b}$ 和 $p_b(0)$，$l>L/2$ 的部分用 $s^2e^{-sl}$ 和 $p_l(0)$，两者均趋零。由 Fatou 极限读数亦有相同尾界。

## 跳跃的剩余时间

由两弧各自加势的[预解式 (1)](arc.md#两枚切口)，
$$
        \int F_s(v)\,d\mathcal I
             =2\iint\Phi(x,y)s^2 R_s(x,y)
                                  (R_\lambda-R_\lambda^v)(x,y)\,dxdy .
$$
确实先在大盒内计算再取穷竭即可。切口测试支撑固定，时间分段由[接合](space.md#接合和有限时长)给出，左边可用该支撑内圈时间平方和支配。右边 $R_{n,\lambda}$ 在固定盒上强平方收敛，含 $v$ 的项在余差式中仅需 $v$ 支撑上的逆算子，故也局部强平方收敛。由连续差和离零极限，发送 $s\to\infty$ 后得到
$$
     2\iint\Phi(x,x+z)
                         (R_\lambda-R_\lambda^v)(x,x+z)\,dx\,J(dz).
$$

为从总计数中扣除此式，注意 $R_\lambda(z)$ 在离零处确为连续有限值。在 $|z|\ge\delta$ 处对 $p_{t/2}*p_{t/2}$ 至少一段须跨过 $\delta/2$，故
$$
       p_t(z)\le 2 p_{t/2}(0)\int_{|u|\ge\delta/2}p_{t/2}(u)\,du
                       \le C_\delta\, t\,p_{t/2}(0).
$$
小时间用 (2)，大时间用 $e^{-\lambda t}$ 即得。因而 (3) 与总计数之差给 (1)。

特别在 $s>0$ 给每个跳跃按整圈时间再加折扣 $e^{-sm}$，则给定跳跃的两端后，剩余占据的条件 Laplace 变换就是 $R_s^v(x,y)/R_s(x,y)$。这里的入口系数只由 $J$ 控制。仍需检验临界原格是否真的允许这样的入口。
