# 全尺度 Wick 假设下大荷二信号的尺度密度

取三维最近邻铁磁 XY 的零场自由态，$\beta_\chi\le\beta\le\beta_m$。沿用[跨壳比较](transit.md)中的
$$
 r_j=2^j,\qquad D_j=r_j^{-3/2}X_{r_j},\qquad
 \alpha_j=r_j^{3/2}A(r_j e_1),\qquad w_j=r_j^3 K(r_j e_1),\qquad
 M_j=\max_{l\le j}2^{-\lambda(j-l)}\sqrt{w_l}
$$
及 $t_j^*,\tau_j^*$，固定 $0<\lambda<1/2$。$G$ 是点积二点，$X_R,Y_R$ 分别为 $G,K$ 在 $Q_R$ 的和。令
$$
 \Delta(o,z;x,y)=G(x-o)G(y-z)+G(y-o)G(x-z)-c(o+z-x-y).
$$
$\Delta\ge0$，其同盒求和乘 $3/8$ 即同盒第一分量自旋和的负四阶累积量，由[四个外腿](../../switch/identity.md#四个外腿)或直接对共同转角积分可知。

## 结论

假设
$$
 \sum_{o,z,x,y\in Q_R}\Delta(o,z;x,y)=o(R^6 X_R^2),
                       \qquad Y_R=R^{o(1)} .                         \tag{1}
$$
给定任意固定 $0<\delta<1/2$，考虑满足
$$
                         D_n\ge 2^{\delta n}                        \tag{2}
$$
的趋于无穷的 $n$。则存在常数 $a,c>0$ 和 $v_n\to\infty$，对所有这些充分大的 $n$，
$$
 \boxed{\qquad
 \#\big\{j\in [an,(1-a)n]\cap\mathbb Z:
        M_j=\sqrt{w_j},\quad \min(\alpha_j,\sqrt{w_j})\ge v_n
                              \big\}\ \ge\ c n .
 \qquad}                                                            \tag{3}
$$
这些指标均可使用[合格壳上的全部固定倍率比较](../../xy-threshold/dormant/residence.md#结论)。特别是 $Y_{2^n}/n\to\infty$，还可把 $Y_{2^n}$ 换成 $\sum_{j\le n}\Phi(\alpha_j)$ 或 $\sum_{j\le n}\Phi(w_j)$，其中 $\Phi$ 是任意非负、趋于无穷的函数。与[纪录跳跃](../../large-charge/recordjump.md)的对数尺度判据相比，(3) 还指定大信号出现的正密度和这些尺度的局部正则性。

以下证明实际上给出一个定量关系。若下面的 (6) 对距离不超过 $m=m_n\to\infty$ 的全部相关纪录对都已成立，则可取 $v_n=2^{c' m_n}$，$c'>0$ 固定。这里只从 (1) 取趋于无穷的 $m_n$，没有得到它的普适速率。

## 两个磁化率纪录之间

将 $2^{-i}X_{2^i}$ 创历史纪录的指标称为磁纪录，允许平手。除最小指标外均有 $X_{2^i}\ge 2X_{2^{i-1}}$，所以由轴向对数凸性及[位置比较](../../xy-threshold/record.md#纪录上的固定倍率)，
$$
      G(x)\asymp X_{2^i}/2^{3i}
         \quad (b2^i\le |x|\le B2^i),\qquad
                     t_i^*\asymp \tau_i^*,                           \tag{4}
$$
其中 $|x|=|x|_\infty$，$0<b<B<\infty$ 固定。确实外半壳给 $g(2^{i-1})$ 的下界，更小一半处有上界，再用对数凸性。对两个充分大的磁纪录 $i<j$ 有
$$
                    t_j^*\ \ge\ c_0\,2^{i-j} t_i^*.                 \tag{5}
$$
在 (1) 的第一个假设下，任意固定 $m$ 都有
$$
             t_j^*\ \ge\ c_0\,t_i^*
                 \qquad (j-i\le m,\ i\ge i_0(m)).                   \tag{6}
$$
$c_0>0$ 不依赖 $m$。下面写出用到的窗口版本，也可比较[锥内下降估计](../../large-charge/conedrop.md)。

令 $L=2^i,R=2^j$，$S=\{z:L/8\le |z|\le L/4\}$。先取 $o=0$，$R\le|x|,|y|\le 2R$。如果 $t_j^*$ 已大于 $t_i^*$ 的固定小倍数则两式成立。否则用背景 $o-y$ 的[开迹核](../../switch/background.md#定理)
$$
               D_{uv}^{\,y}=c(o+u-v-y)/G(y).
$$
对 $z\in S$，由[三角比较](three-shell.md#不同根的一次损失)
$$
 \begin{aligned}
 D_{oz}^{\,y}&\ge A(z)-G(z)A(y)/G(y)\ge a(L)/2,\\
 D_{ox}^{\,y}&\le A(x)+G(x)A(y)/G(y)\lesssim a(R),
 \end{aligned}
$$
其中 $a(l)=A(le_1)$。此处 $A(z)\ge a(L)$，$A(x),A(y)\le a(R)$，$G(z)\lesssim g(L)$，见[轴向位置比较](relative.md#以访问概率抽点)及 (4)。又由复 Wick 上界
$\sum_{u\in S}D_{uz}^{\,y}\le\sum_{u\in S}[G(u-z)+G(z)G(u-y)/G(y)]\lesssim X_L$。在 $o$ 至 $x$ 的开迹上按 $1/D_{oz}^{\,y}$ 加权各 $z$ 的访问，用二访及 Cauchy–Schwarz，与[有限端窗口 (4)](finite-loss.md#平均窗口)相同，得
$$
          \operatorname{Avg}_{z\in S}D_{zx}^{\,y}
                         \lesssim a(R)/\tau_i^*.                      \tag{7}
$$

取 $x=Re_1,y=-Re_1$。同一总图三种定向数的三角式给
$$
 D_{zx}^{\,y}\ge G(x-z)-G(x)G(y-z)/G(y).
$$
具体由[定向恒等式 (1)–(2)](../../switch/identity.md#四个外腿)，左侧分子是 $[n_P^2]$，右侧乘 $G(y)$ 后是 $[n_P(n_Q-n_R)]$ 或其相反数。取 $L/6\le z_1\le L/5$，$|z_2|,|z_3|\le L/100$，占 $S$ 的固定正比例，右侧至少 $g(R-\lfloor L/8\rfloor)-g(R)\gtrsim (L/R)g(R)$。最后一步用[固定大倍率下降](../../continuity/prediction.md#逐点的尺度比较)与对数凸性。代入 (7) 即得 (5)。

对 (6) 在两份外壳上均匀平均 $x,y$，并将整个构形平移一个均匀的 $Q_R$ 位移。由 (1) 第一式及 $R/L\le 2^m$，此时 $\Delta(o,z;x,y)$ 的平均是 $o_m(g(R)^2)$，因为所选的四点有序组数 $\gtrsim_m R^{12}$，都在 $Q_{3R}$。而 $G(y-o)G(x-z)\gtrsim g(R)^2$，常数不依赖 $m$。故平均 $D_{zx}^{\,y}\gtrsim g(R)$，再由 (7) 得 (6)。

## 长间隙的损失

取两个相邻磁纪录 $s<t$，令 $I=[s,t],\ d=t-s\ge8$，
$$
       \ell_I=\left(\log_2(t_s^*/t_t^*)\right)_+ .
$$
由 (5) 有 $\ell_I\le C d$。区间内 $D_j\le C D_s$，端点 $t$ 只须用 $X_{2^t}\le C X_{2^{t-1}}$。故由[跨壳比较 (1)](transit.md)，
$$
       \ell_I\le C\,[1+\log_2 d+\log_2 B_{s,t}],\qquad
       B_{s,t}^2=1+\sum_{j\ge0}2^{-q\,{\rm dist}(j,I)}(\alpha_j^2+w_j),
                           \qquad 0<q<2\lambda .                    \tag{8}
$$
称 $h$ 为荷二纪录若 $M_h=\sqrt{w_h}$，并记 $u_h=\log_2\sqrt{w_h}$。有
$$
  \log_2 B_{s,t}\le C+\tfrac12\log_2(1+d)+
       \max_{h\ {\rm 荷二纪录}}\big(u_h-\tfrac q4 {\rm dist}(h,I)\big)_+ .
                                                                     \tag{9}
$$
事实上 $\alpha_j+\sqrt{w_j}\lesssim M_j$，$M_j$ 中实现最大值的 $h$ 自身必为荷二纪录。于是
$2^{-q\,{\rm dist}(j,I)/4}M_j$ 以上式最大值的二次幂为上界，这里指以 $2$ 为底的指数。剩余的 $2^{-q\,{\rm dist}(j,I)/2}$ 可求和，至多 $C_q(1+d)$。由 $Y_R=R^{o(1)}$，有 $u_h^+=o(h)$，故最大值可取到。

## 把总下降定位在长间隙

取 $s_0=\lfloor\delta n/2\rfloor,\ t_0=\lfloor(1-\delta/2)n\rfloor$。由[两尺度界](../../infrared/scale.md#结论与临界点)有
$$
  D_{t_0}\gtrsim 2^{3\delta n/4},\qquad
       \max_{j\le s_0} D_j\lesssim 2^{\delta n/4}.
$$
最后一个不超过 $t_0$ 的磁纪录 $b$ 满足 $D_b\ge D_{t_0}$，所以大于 $s_0$。第一个大于 $s_0$ 的磁纪录 $a_0$ 及其以前的全部指标则有 $D_j\lesssim 2^{\delta n/4}$。用[跨壳比较 (1)](transit.md)从固定内端直接到 $a_0$，因 $B_{10,a_0}=2^{o(n)}$，得 $t_{a_0}^*\ge 2^{-\delta n/4-o(n)}$。而 $t_b^*\lesssim\alpha_b/D_b\le 2^{-3\delta n/4+o(n)}$。因此
$$
                        \log_2(t_{a_0}^*/t_b^*)\ge\delta n/3          \tag{10}
$$
对充分大的 $n$ 成立。

由 (6) 取 $m=m_n\to\infty$ 使该式适用于 $[a_0,b]$ 中全部相距至多 $m$ 的磁纪录对。将相邻磁纪录的间隙中长度大于 $m$ 的单独留下。每串连续的其余间隙按顺序尽量合并，使每块总长不超过 $m$。每相邻两块的总长大于 $m$，故这些块共 $O(n/m+1)$ 个，按 (6) 合计正损失 $o(n)$。长度大于 $m$ 的间隙中再去掉 $\ell_I<(\delta/12)d$ 的，所去损失至多 $\delta n/12$。由 (10)，剩余的集合 $\mathcal I$ 满足
$$
            \sum_{I\in\mathcal I}\ell_I\ge \delta n/6,\qquad
            c_\delta d\le\ell_I\le C d,\quad d>m.                    \tag{11}
$$
由 (8)–(9)，每个这样的 $I$ 可指定一个荷二纪录 $h$ 使
$$
               u_h\ge c_\delta\big(d+{\rm dist}(h,I)\big).
                                                                     \tag{12}
$$
由于 $u_h^+=o(h)$，所有这些 $h$ 都在 $[\delta n/3,(1-\delta/3)n]$ 内，且 $u_h\ge c_\delta m$。各 $I$ 完全包含在相应的 $[h-C_\delta u_h,h+C_\delta u_h]$ 内。由 (11)，这些以荷二纪录为心的区间的并长至少 $c_\delta n$。这一步允许很多间隙指定同一个 $h$。

## 计数荷二纪录

置 $z=\tfrac12 c_\delta m$，其中常数取自 (12) 后的 $u_h\ge c_\delta m$。考虑
$$
             P_j=\log_2 M_j+\lambda j
                 =\max_{l\le j}(u_l+\lambda l),
$$
此式把 $u_l=\log_2\sqrt{w_l}$ 也用于非纪录。$P_j$ 只在荷二纪录处增加，每个增量至多 $3/2+\lambda$，因为 $k$ 不增。设 $j_0=\lfloor\delta n/6\rfloor$，记
$$
    \mathcal H=\{j\in[j_0,b']:\ M_j=\sqrt{w_j},\ u_j\ge z\},
                 \qquad b'=\lceil(1-\delta/6)n\rceil.
$$
对每个 (12) 指定的 $h$，若 $[j_0,h]$ 内有 $u_j<z$ 的荷二纪录，取最后一个为 $l$。则
$$
       P_h-P_l\ge u_h/2+\lambda(h-l).
$$
否则取 $l=j_0$，由 $P_{j_0}\le\lambda j_0+o(n)$，$h-j_0\gtrsim_\delta n$ 及 $u_h=o(n)$，也有 $P_h-P_l\gtrsim u_h+h-l$。无论哪一种，全部增加都发生在 $\mathcal H$ 内。因此 $[l,h]$ 内至少有 $c(u_h+h-l)$ 个 $\mathcal H$ 指标。

把该区间两端各延长 $C_\delta u_h$，得到一族长度趋于无穷的区间，$\mathcal H$ 在每一个里面都占固定正比例，且并长至少 $c_\delta n$。逐次取最长者并丢掉与其相交者，所得不交区间的三倍扩张覆盖原来的并集。所以 $|\mathcal H|\gtrsim_\delta n$。由[合格尺度下界](../../xy-threshold/dormant/residence.md#结论)每个这样的指标都有 $\alpha_j\gtrsim\sqrt{w_j}\ge 2^z$，这就证明了 (3)。

本页没有排除 $Y_R=R^{o(1)}$ 而仍有 (3) 的情形。例如单靠次幂上界，不能排除许多尺度上 $w_j$ 随 $j$ 缓慢发散。定量困难已可集中到有固定倍率控制、单壳二荷信号很大的尺度。
