# 直连桥典型切口的单侧、双侧避锥价格

**研究推导，待复核。** 在[单调时间权](select.md#带权逐胞结论)的三维零场最近邻四分量球面、同温偶周期端点极限、W、真面长空带、宽二荷纪录 $3/2<\rho<2$、严格向外幂、正二荷比、无死亡和有效图条件下，按该页的实际直连桥测度 $\mu$ 和时间、空间单位取值。$X_t$ 是桥位置，$X_s^{\mathrm{sum}}$ 是磁盒和。设
$$
   Y_{d,e}(x)=\{y:d\le|x-y|_2<2d,\ e\cdot(y-x)>cd\}.
$$
记 $L_t^-$ 为时间 $t$ 以前的占时、$L_t^+$ 为其后的占时，均在**实际步列**上读。

## 结论

任给 $0<\xi<1/4$，可以固定 $c>0$ 和 $V,C_\xi<\infty$。对固定二进 $0<r<1/4$ 和 $\sigma\in\{-,+\}$ 设
$$
 \begin{aligned}
     H_{r,t}^{\sigma}
       &=\sup_{|e|=1}\exp\left\{-V
               \sum_{\substack{r\le d\le1\\d\ {\rm 二进}}}
           \frac{X_s^{\mathrm{sum}} L_t^\sigma(Y_{d,e}(X_t))}
                         {X_{\lfloor ds\rfloor}^{\mathrm{sum}}}\right\},\\
     b_{r,s}
       &=C_\xi r^{-\xi}
                       \sqrt{X_{\lfloor rs\rfloor}^{\mathrm{sum}}/
                                                  X_s^{\mathrm{sum}}}.
 \end{aligned}
$$
取一侧或两侧组成集合 $I$，记 $l=|I|$，两侧可以各选方向。$J(t)$ 是整条路上同一份非增或非减的 $[0,1]$ 权，允许事后选定。对单位格胞 $C=[0,1)^3$ 和 $D_B=[0,B)^3$，
$$
 \boxed{\quad
   \lim_{B\to\infty}\limsup_s\ \sup_J
      \frac1{B^3}\sum_{a\in D_B\cap\mathbb Z^3}
       \left[
          \int d\mu\int_{X_t\in a+C}J(t)
              \left(\prod_{\sigma\in I}H_{r,t}^{\sigma}- b_{r,s}^l\right)dt
       \right]_+=0 .
     \quad}                                                         \tag{1}
$$
还可把每侧的 $H$ 换成指示，要求存在方向使**该侧全部真格步**均避开所列锥壳。这是因为无格步即无时间，第一步与最后一步均可纳入限制。即使只在给出整条轨迹和切口后才决定方向也成立。按[宽纪录](../twoplane/regular.md#结论)，$b_{r,s}\lesssim_\xi r^{(3-\rho)/2-\xi}$。

例如任意整条路径筛选 $J\in[0,1]$，若在 $D_B$ 保留的切口质量至少为 $\delta B^3$，$\delta>0$ 固定，则在这些切口上按 (1) 的次序可用 $b_{r,s}^l$ 加一致小量。对有真面入口的条件试验，后段的 $P$ 臂已经包括在 $\mu$ 中，毋须付[单臂测度](../forecast/greed.md#在入口选择)所需的后段响应倍数。

## 连续上界和乘积

沿共同子列写 $U_0=\alpha G$，$\widehat U_0(k)=1/\psi(|k|^2)$，$\Phi(d)=1/\psi(d^{-2})$。在[连续锥估计](../frame/propagate.md#以真实终点为中心的锥势)取 $H\equiv1$。说明这一步如何用于本页的读数。用单侧参考钟 $\mathbb P$，记 $L$ 为其占时。对任意非负紧支连续势 $v$，其各阶有序矩为
$$
       \int\prod_{i=1}^k U_0(y_i-y_{i-1})v(y_i)\,d\mathbf y ,
                           \qquad y_0=0 .
$$
因势有界、$G$ 局部可积，每阶至多为 $C_v^k$。与换时布朗运动的同阶式一致，所以参考钟满足[首标记公式](../growth/cone.md#常数项与首个时间标记)
$$
                 \mathbb E_{\mathbb P} e^{-L(v)}
                         =1-\Pr_0(\tau<\partial).
$$
$\tau$ 为按 $v$ 响铃的首个标记，$\partial$ 为过程寿命。这里无死亡，首标记可以不存在。

由[比较到达和死亡](../growth/cone.md#比较到达和死亡)，按所引连续锥估计给定的有限方向网取连续势 $v_j$，可令
$$
                 \mathbb E_{\mathbb P} e^{-L(v_j)}
                              \le C_\xi' r^{-\xi}\sqrt{\Phi(r)}.
$$
具体只在首铃可发生的 $|x|\le 2$ 区域取 $H=1$，以外可截断。由于 $\Phi(d)\asymp \lim_s X_{\lfloor ds\rfloor}^{\rm sum}/X_s^{\rm sum}$，且各个 $v_j$ 在本方向锥的稍小内部、每档至多 $C_\xi'/\Phi(d)$，固定充分大 $V$ 后有
$$
               H_{r,t}^\sigma\le
                    \sum_j e^{-L_t^\sigma(v_j(\cdot-X_t))}.
$$
这里 $r$ 先固定再令格距趋零，网数与 $r$ 无关。右端只读一份相对切口的连续局部测试。对 $I$ 取乘积送入[带权逐胞式](select.md#带权逐胞结论)，独立参考钟给单侧均值的 $l$ 次方。选定 $C_\xi$ 含方向网和比较常数即得 (1)，因为全盒的一访除以 $B^3$ 先在格距极限趋于一。

本式允许在同一座 $D_B$ 内使用依赖整份路径的旧势，例如按先前各粗段已经选定的非负势 $v$ 取 $J(t)=\exp[-L_t^-(v)]$。误差按整盒一次质量计。先前若只留任意小比例，或各子胞分别有取决于自身历史的不同旧势，还不能据此直接连乘。
