# 热密度放开后的临界磁压力

**研究定理，推导待复核。** 使用[固定热密度的记号](densityheat.md)，取 $r\in\mathcal R,\ t=\tau(r)$。假设在热密度轴上，充分小的 $u>0$ 满足
$$
       m(r-u)\ge c u^\alpha,\qquad
       \Lambda(r+u)\ge c u^\beta,\qquad
       2\alpha+\beta=2,\qquad 0<\beta<1 .                          \tag{1}
$$
这里 $m(r)=h_*(\tau(r))$，$\Lambda(r)=\lambda_{\tau(r)}(r)$，均由无源质量轴和热折点的[条件小磁源系数](dualheat.md#精确小源系数与起压区)定义。特别 $r$ 是 $\tau(r)$ 左热密度，见[较低一侧的约束 (8)](densityheat.md#输入匹配时)。在 $P$ 可微的区间，$\Lambda(r)$ 就是 $c_e^2$ 乘真实真空 Maxwell 留数。以下说明如何在 (1) 下求**未限制热密度**的恒磁源幂律。尚未证明实际 GG 有满足 (1) 的参数。

## 变分式与热代价

设 $I_t(u)=P^*(r+u)-P^*(r)-tu$。它是基线质量 $t$ 处的[热密度大偏差代价](dualheat.md#真实热密度约束)。若 $P$ 在 $t$ 可微，固定任意充分小的 $\delta>0$，则对充分小 $h$，
$$
  G(t,hn)=\max_{0\le u\le\delta}
                      \{g(r+u,h)-I_t(u)\},\qquad |n|=1,
                                                                    \tag{2}
$$
全部最大点恰为[实际恒源切态](selection.md#导数公式)的热密度减去 $r$。事实上对任意 $y\in\mathcal R$，
$$
      g(y,h)-P^*(y)=\min_s [p(s,hn)-sy].
$$
取 $s=t$ 给 (2) 的上估计，等号恰在 $y\in\partial_t p(t,hn)$。这些斜率都不小于 $r$，因为 $G$ 按质量不减，而 $h\to0$ 时全部趋向 $r$，由凸差商即得。式 (2) 的变分关系本身不需要 (1)。

若 $P$ 在 $t$ 有折点，则 (1) 及[两端系数](left.md#结论)给 $\sigma_+>0$，因右热密度严格大于 $r$。此时普通磁压力在零处有正二次首项，和固定 $r$ 时的 $h^{2/\alpha}$ 阶不同。下文一律假设 $P$ 在 $t$ 可微。

## 不要求精确幂律的定量换算

对每个小 $h>0$，存在唯一趋于零的 $U(h)>0$ 满足
$$
                     I_t(U(h))=h^2 U(h)^\beta .
$$
因为 $I_t(0)=0$，$u>0$ 时 $I_t(u)>0$，且 $I_t(u)\le C u^2$。由凸性有
$$
            \frac{I_t(v)}{v^\beta}
               \ge(v/u)^{1-\beta}\frac{I_t(u)}{u^\beta}
                                        \quad(0<u<v).
$$
特别 $U(h)\ge c_0 h^{1/\alpha}$，且任意固定正 $C$ 有 $U(C h)\asymp U(h)$。

有
$$
 \boxed{\qquad
        G(t,hn)\asymp h^2 U(h)^\beta,\qquad
         0\le r_\mu-r\le C U(h)
                  \quad (\mu\in\mathcal K(t,hn,0)).
        \qquad}                                                     \tag{3}
$$
若沿某条列 $U(h)/h^{1/\alpha}\to\infty$，则所有这些切态还满足 $r_\mu-r\gtrsim U(h)$。对磁密度，任意这些切态均有 $|B_\mu|\asymp h U(h)^\beta$。

确实由[密度轴的双参数式 (7)](densityheat.md#输入匹配时)，
$$
           g(r+u,h)\asymp h^2 u^\beta+h^{2/\alpha} .
$$
下界在 (2) 取 $u=\epsilon U(h)$，上界 $I_t(u)\le\epsilon I_t(U(h))$。因 $\beta<1$，取充分小的固定 $\epsilon$ 得所需正下界。反之，$u\ge C U(h)$ 时 $I_t(u)/(h^2u^\beta)\ge C^{1-\beta}$，而 $h^{2/\alpha}\le C_0 h^2 U(h)^\beta$，故充分大的 $C$ 排除所有这类极大点。代回得上界。若 $U(h)$ 大于 $h^{1/\alpha}$ 的无界增长倍数，则上述下界不能在 $u=o(U(h))$ 达到。最后对径向有限凸函数用零和 $2h$ 处的割线夹住所有磁次梯度，得磁密度的结论。

## 一侧热幂次的等价条件

给定任意有限 $q\ge2$，置
$$
             p=\frac{2q}{q-\beta},\qquad q'=\frac q{q-1}.
$$
则有如下逐项等价，所有小参数均取正，
$$
 \boxed{\begin{aligned}
          G(t,hn)\lesssim h^p
             &\ \Longleftrightarrow\
                    I_t(u)\gtrsim u^q\\
             &\ \Longleftrightarrow\
                     P(t+v)-P(t)-vr\lesssim v^{q'},\\
          G(t,hn)\gtrsim h^p
             &\ \Longleftrightarrow\
                    I_t(u)\lesssim u^q\\
             &\ \Longleftrightarrow\
                     P(t+v)-P(t)-vr\gtrsim v^{q'} .
 \end{aligned}}                                                     \tag{4}
$$
前两列用 (3) 并令 $h^2=I_t(u)/u^\beta$。后两列由一元凸共轭，因为在正半轴的原点邻域任一边的极大点都在另一边的正半轴原点邻域。确实 $v\in\partial I_t(u)$ 等价于 $r+u\in\partial P(t+v)$，且在 $u=0$ 与 $v=0$ 时各自斜率唯一。上界取共轭时试足够小的常数乘相应幂，下界取共轭时用幂函数的全局极大值即可。

双向同阶时，
$$
        U(h)\asymp h^{2/(q-\beta)},\quad
        c_e^2w_{(t+v)+}\asymp v^{\beta/(q-1)},\qquad
            A(t,bn)\asymp b^{p/(p-1)} .
$$
第二式用凸差商得 $P'_+(t+v)-r\asymp v^{1/(q-1)}$，再用 (1) 及密度轴反向界。第三式取磁共轭。若 $q>2$，(3) 给全部切态的热增量也必与 $h^{2/(q-\beta)}$ 同阶。

特别取 $\alpha=\beta=2/3$ 时，固定 $r$ 下已经有 $g(r,h)\asymp h^3$，而普通磁源满足
$$
       \boxed{\quad
       G(t,hn)\asymp h^3
         \quad\Longleftrightarrow\quad
           P(t+v)-P(t)-vr=O(v^2).
                 \quad}                                           \tag{5}
$$
右侧只查较高质量的一侧。热压强的二次下界由强凸性保证。若实际有对数增强
$$
              P(t+v)-P(t)-vr
                      \asymp v^2(\log(1/v))^\gamma,\qquad
                         \gamma>0 ,
$$
则同样得到
$$
 \begin{aligned}
       I_t(u)&\asymp u^2(\log(1/u))^{-\gamma},\\
       U(h)&\asymp h^{3/2}(\log(1/h))^{3\gamma/4},\\
       G(t,hn)&\asymp h^3(\log(1/h))^{\gamma/2}.
 \end{aligned}
$$
首行用小常数乘 $u(\log(1/u))^{-\gamma}$ 试探，大于该值的充分大常数倍后热压强余项已大于 $u v$，因余项除以 $v$ 不减。后两行由定义和 (3)。这说明仅由热密度轴的匹配和无源可微性，不能在推导中忽略允许热密度响应的额外项。上述各式只给同阶，没有取得比值极限。
