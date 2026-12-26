# 额外首根的响应缺口与真实终点在总变差中对齐

**研究推导，待复核。** 用[前缀的秩一方向](../spur/direction.md)及[首根上冲时的双臂损失](../spur/barrier.md)。固定有限整数 $N\ge2$，任意有限铁磁图列、零场，实色 $X=\sqrt2 s$，每腿含实际半径，$V_q(g,f)=\langle X_g^1 X_f^1\rangle_q$。初图 $G(f,f)=1$，$d=1-\langle(X_f^1)^4\rangle/3\to0$，$f,w\ge0$，$G(w,f)>0$ 任意弱。从 $w$ 到 $f$ 读一条归一普通桥，$\mathcal H_t$ 只读已走的物理前缀。用 $q_t,q_*$ 表当前及最终平方半径，$b$ 为真实终点，记
$$
     P_t(g)=V_{q_t}(g,f),\qquad
     M_t(g)=\mathbb E[V_{q_*}(g,f)\mid\mathcal H_t],\qquad
     L_t(g)=\mathbb E[g_b/f_b\mid\mathcal H_t] .
$$
$g$ 只在 $f>0$ 处取值。$\|\nu\|_f=\sup_{|g|\le f}|\nu(g)|$，即按 $g=f\mathbf1_{\{j\}}$ 的各项取绝对值再加。$a_t$ 为[当前首根参数](../spur/single.md)。

## 结论

有
$$
 \boxed{\qquad
         \sup_t\|P_t-M_t-a_t L_t\|_f
                    \xrightarrow{\mathbb P}0 .
             \qquad}                                                \tag{1}
$$

所以给定 $\delta>0$，在 $a_t\ge\delta$ 时，非负测度 $P_t-M_t$ 归一后的分布与 $L_t$ 一致接近，允许按每份路径再挑任意一批终点格点。和固定窗公式的区别在于保留了 $M_t$，未将它替成 $G(\cdot,f)$。

## 当前表的带腿配分

未读完时固定当前资料，省下标 $t$，以 $i$ 表活动点，$h=V_q(i,f)>0$。记 $D=P-M$，于是 $D(g)\ge0$ 于 $g\ge0$，见[双窗导数 (1)](drift.md#结论)，且 $L(g)=V_q(i,g)/h$。在这张图上设
$$
  z=(X^1+\mathrm i X^2)/\sqrt2,\qquad
  Z(u,v)=\langle \exp(z_u+\bar z_v)\rangle_q,\quad
  Z_q(s)=Z(\sqrt s f,\sqrt s f).
$$
对非负外腿 $g$，$P(g)>0$ 时置
$$
      Q_g(s)=\mathbb E^q_{gf}Z_{q-T}(s),
      \qquad \partial_{v_g}Z=\sqrt{s}\,P(g)\,Q_g(s).
$$
$Q_i$ 同理，偏导在 $u=v=\sqrt s f$ 取值。后式是[正腿配到同一负窗 (4)](../traceaxis/exchange.md#全部负腿取真实终点窗)交换荷号。任一相乘的响应若为零，整项取零。以下误差对每个固定 $s>0$ 在全部前缀一致依概率趋零。凡断言对 $0\le g\le f$ 一致者，都是在同一事件上一致。

由[首根结论](../spur/single.md)及其证明，
$$
 \begin{aligned}
       Z_q(s)&=e^s(1+a s)+o_{\mathbb P}(1),\qquad
       Q_i(s)=e^s+o_{\mathbb P}(1),\\
       P(f)&=1+a+o_{\mathbb P}(1),\qquad
       D(f)=a+o_{\mathbb P}(1).
 \end{aligned}                                                       \tag{2}
$$
其中 $M(f)=1+o_{\mathbb P}(1)$ 用[弱腿末图恢复](../unmarked/extra/weak.md#结论)和鞅极大不等式。$a$ 一致紧。当 $a<\delta$ 时，(1) 的范数已由 $2\delta+o_{\mathbb P}(1)$ 上控，读完后也由末图亏损趋零。以下在 $a\ge\delta$ 上取未结束的前缀。

## 将首根留数写成后段缺口

对任意 $0\le g\le f$，有
$$
               P(g) Q_g(s)
                   =e^s\{P(g)+a s M(g)\}+o_{\mathbb P}(1) .         \tag{3}
$$
记 $V=P(f)$、$d_q=V^2-\langle (X_f^1)^4\rangle_q/3$。当 $P(g)>0$，以 $D_g(f)=V-Q_g'(0)$ 记由 $g$ 启动的同窗缺口。由[双臂比较 (3)](../spur/barrier.md#任意弱起端桥上的结论)，
$$
   \frac{D(g)}{P(g)}
     =1-\frac{B(i,g)}{hP(g)}
     =\frac{D_g(f)}{\sqrt{d_q}}+o_{\mathbb P}(1),
             \qquad 0\le D(g)\le P(g).
$$

$B(i,g)$ 是一对 $i\to f,\ g\to f$ 的共表桥质量，等于 $h M(g)$。这里 $\sqrt{d_q}=a+o_{\mathbb P}(1)$。由[同向单腿交错](../traceaxis/tilt.md#与普通源相同的交错)，去掉各自的第一因子，$Z_q,Q_g$ 的指数前因子相同，剩下根参数的总和之差至多 $Z_q$ 第二根参数，平方和均为 $o_{\mathbb P}(1)$。因此 $Q_g$ 去首因子后也趋于 $e^s$，其首根参数为 $a-D_g(f)+o_{\mathbb P}(1)$。乘回 $P(g)$ 即得 (3)。这一比较的误差对全部非负外腿共用，$P(g)\le P(f)$。

## 保留两种混号插入

约定 $\mathbb E_t$ 是给定当前前缀的条件期望，$Q_{*,g}$ 表在整桥末图重算的带腿配分。对 $\partial_{u_i} Z$ 再取沿 $v_g$ 的导数，新增的负腿或直接配到 $i$，或留在后段读完的余图。由同一个[带腿恒等式](../traceaxis/exchange.md#全部负腿取真实终点窗)，
$$
 \frac{\partial_{u_i}\partial_{v_g} Z}{h}
       =\mathbb E_t\!\left[\frac{g_b}{f_b}\,Z_{q_*}(s)\right]
          +s\,\mathbb E_t\!\left[V_{q_*}(g,f)\,Q_{*,g}(s)\right].
                                                                    \tag{4}
$$
这里 $Z_q$ 都按所在图的零场配分归一。具体地，先令 $v$ 任意，则 $\partial_{u_i}Z$ 是读完一条 $i\to v$ 的未归一桥后在末图取 $Z(u,v)$ 的积分。

式 (4) 右侧一致等于
$$
                       e^s\{L(g)+sM(g)\}+o_{\mathbb P}(1).
$$
确实由末图恢复及单腿交错，$Z_{q_*}(s)$ 和末图的全部 $Q_{*,g}(s)$ 趋于 $e^s$，后者同时介于一和 $Z_{q_*}(s)$。对误差可在条件平均以前用
$$
      |Z_{q_*}(s)-e^s|
        +s V_{q_*}(f,f)\sup_{g:V_{q_*}(g,f)>0}|Q_{*,g}(s)-e^s|.
$$
它的一次范数趋零。所需一致可积性来自[末图的全阶磁矩](../spur/change.md#只用末态的证明)及
$\mathbb E Z_{q_*}(s)^k\le \mathbb E Z_{q_*}(k^2 s)\le e^{k^2s}$
于正整数 $k$。对这个单一非负误差的条件平均用鞅极大不等式即可。这一步允许挑选单点或任意终端子集。

最后用[混号两源的逐项符号 (1)](../../center-plane/charge.md#全图的二阶符号)，
$$
       0\le h^{-1}\{Z\,\partial_{u_i}\partial_{v_g}Z
                        -(\partial_{u_i}Z)(\partial_{v_g}Z)\}.
$$
以 (2)–(4) 代入，除去 $e^{2s}$，得到
$$
 \begin{aligned}
  0&\le(1+a s)\{L(g)+sM(g)\}-s\{P(g)+a s M(g)\}
                                      +o_{\mathbb P}(1)\\
   &=L(g)+s\{aL(g)-D(g)\}+o_{\mathbb P}(1).
 \end{aligned}
$$

取 $0\le g\le f$ 的上确界，$D-aL$ 的正部质量至多 $1/s+o_{\mathbb P}(1)$，有号总质量为 $o_{\mathbb P}(1)$。先在固定 $s,\delta$ 取极限，再增大 $s$、减小 $\delta$，得 (1)。

## 路段上的支配

记
$$
      d\Theta_t=\frac{V_{q_t}(i,f)}{q_t(i)^{3/2}}\,dt,\qquad
      \varepsilon=\sup_t \|P_t-M_t-a_t L_t\|_f .
$$
则对任意 $0\le g\le f$，沿路绝对连续的 $P_t(g)$ 满足
$$
   |dP_t(g)|\le C_N \sqrt{L_t(g)\{P_t(g)-M_t(g)\}}\,d\Theta_t.
$$
这是[双窗导数 (1)](drift.md#结论)，实轴的常数缩放只改 $C_N$。在 $a_t\ge\delta>0$ 的任何时段上有
$\delta L_t(g)\le P_t(g)+\varepsilon$。所以任意同段两时刻 $u,v$ 都有
$$
 \boxed{\qquad
       \delta L_v(g)\le P_v(g)+\varepsilon
            \le e^{C_N|\Theta_v-\Theta_u|/\sqrt\delta}
                         (P_u(g)+\varepsilon).
       \qquad}                                                      \tag{5}
$$
这也允许事后选择测试。若 $\Theta$ 的增量有界，则本段内所有真实终点预报同时由段初一份磁测度上控，容许总变差小误差。这里尚未控制有额外根的路段在这个时间参数下的长度，亦未排除首根上冲。
