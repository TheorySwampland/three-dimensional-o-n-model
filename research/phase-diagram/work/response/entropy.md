# 用频率子空间的维数控制两个副本的增压

**研究推导，待复核。** 在三维偶周期立方体上，$V$ 为体积。沿用[两个独立副本](../centerstep/repeat.md#三维中两个独立副本)的有界实读数表 $F$ 及其独立同律表 $F'$。原自旋律记为 $\mu$。取
$$
      \frac16\le a<\frac13,\qquad r=\frac1{1-a}.
$$
假设齐次场体增压 $P_F(v)\le C|v|^r$，且对每张零和表 $w$ 有
$\log\mu e^{w\cdot F}\le C(w,(-\Delta)^{-1}w)$。在这里及下文使用该文同样的实场棋盘。则
$$
 \boxed{\quad
   \limsup_{V\to\infty}\frac1V\log\mathbb E e^{t F\cdot F'}
      \le C_a |t|^{1/(1-e)},\qquad
        e=\frac52 a-3a^2,\qquad |t|\le1 .
     \quad}                                                        \tag{1}
$$
在开区间 $1/6<a<1/3$ 上，$e>1/4+a/2$，因而改进[中间频段的估计](../centerstep/band.md)。关键是先对整个低频子空间的投影范数估计，再在一份副本的条件律下用线性源。

## 任意低秩投影

若一列概率 $\nu$ 相对于 $\mu$ 的每点相对熵上极限至多 $d$，实正交投影 $Q$ 的秩除以体积的上极限至多 $b$，则
$$
          \limsup_{V\to\infty} V^{-1}\nu|Q F|^2
                        \le C(d+b)^{2a}.                            \tag{2}
$$
由实场棋盘，对任意 $u$ 有
$$
                  \log\mu e^{u\cdot F}\le C\sum_i|u_i|^r+o(V).
$$
余项对 $u$ 一致，见[齐次场的使用](../centerstep/repeat.md#三维中两个独立副本)。在 $Q$ 像空间的单位球面取半径 $1/2$ 的网，点数至多 $5^{\operatorname{rank}Q}$，由半径 $1/4$ 的不交球比较体积即得。秩为零时直接成立。对每个网点 $v$ 取 $u=s\sqrt V\,v$，右侧至多 $CV |s|^r+o(V)$。故对 $x>0$，
$$
 \mu\{|Q F|\ge x\sqrt V\}\le
      \exp[(\log5)\operatorname{rank}Q+o(V)-c V x^{1/a}].
$$
确实某个网点满足 $v\cdot F\ge x\sqrt V/2$，再优化 $s>0$。尾积分给出
$\log\mu\exp[(c/2)V(|QF|/\sqrt V)^{1/a}]
\le(\log5)\operatorname{rank}Q+o(V)$。
用熵变分及 $2a<1$ 即得 (2)。

## 先给定第二份表

令 $\nu$ 现在是两份自旋上的联合概率，假设每点相对熵
$D(\nu\Vert\mu\otimes\mu)/V$ 的上极限至多 $0<d\le1$。由链式公式，两份边缘各自满足上节假设，给定第二份后的条件熵也有同一平均预算。设
$$
          q=d^{1/2-a}, \qquad Q=\mathbf1_{\{\sqrt{-\Delta}<q\}},
               \qquad J=I-Q .
$$
三维格频率计数给 $V^{-1}\operatorname{rank}Q\le C(q^3+V^{-1})$，而 $q^3\ge d$。由 (2)，
$$
 \begin{aligned}
      \limsup_V V^{-1}\nu|Q F'|^2&\le C q^{6a},\\
      \limsup_V V^{-1}\nu(JF',(-\Delta)^{-1}JF')&\le C_a q^{6a-2}.
 \end{aligned}                                                       \tag{3}
$$
第二行对 $2^j q\le\sqrt{-\Delta}<2^{j+1}q$ 逐壳使用 (2)，每壳至多付 $C(2^j q)^{6a-2}$，求和时用 $a<1/3$。固定 $d$ 后壳数有限。

在给定第二份自旋的条件下，第一份用强度 $s>0$ 的线性源。低频用实场棋盘及 (3)，经熵变分后
$$
       \limsup_V V^{-1}|\nu(F\cdot QF')|
               \le d/s+C s^{r-1} q^{3ar}.
$$
高频源和为零，由假设的高斯上界及 (3)，
$$
       \limsup_V V^{-1}|\nu(F\cdot JF')|
               \le d/s+C_a s q^{6a-2}.
$$
分别优化得到 $C d^a q^{3a}$ 和 $C_a d^{1/2} q^{3a-1}$，两者都是 $O_a(d^e)$。当熵密度趋零时可令 $d\downarrow0$。对大于一的熵密度直接用有界性。最后在 $tF\cdot F'$ 的实际倾斜中沿子列令熵密度收敛，由读数有界该量有界。取 $\sup_{d\ge0}(C_a |t| d^e-d)$ 即证 (1)。

## 四次谐波及定心参数

固定 $N\ge4$，$m_*(\beta)=0$。取 $Q>642/31$ 充分接近端点，这里 $Q$ 改指[易平面指数](../centerstep/join.md)的参数。令 $a=4/Q$，$e$ 如 (1)。对两根正交轴 $X,W$，$z=X+\mathrm i W$，有
$$
          P_{\Re z^4}(t)\le C_Q |t|^{1/(1-e)}\qquad(|t|\le1).
$$
这由[整倍复制与四次谐波的分解](../centerstep/repeat.md#四次谐波)直接用 (1) 于 $F=X^2-W^2$ 和它的旋转，零和高斯上界由[二次读数的酉伸缩](../center/dilate.md)。齐次体压强不依赖周期趋于无穷的方式，故对任意周期长方体，只要相对熵密度上极限至多 $d\le1$，四次谐波的平均读数绝对值上极限就至多为 $C_Q d^e$。这是熵变分取 $|t|=d^{1-e}$ 的结果。

固定 $N\ge5$。在[直接旋转二次场](../centerstep/axis.md#结论)的公式中可取
$$
      \alpha=2a,\qquad \zeta=2e,\qquad
      \eta=e/(1-a),\qquad
      B=\alpha+\frac{2\eta-\alpha(1+\eta)}{3+\eta}.
$$
事实上该文 (4) 正用四次谐波读数，替换后依然有 $2b_2\le\zeta-\alpha$，故同一段内三项平衡成立。于是每点二次输运费用为 $O(t^B)$，这里 $t$ 是角偏移。取 $Q\downarrow642/31$ 得
$$
         e\to0.3709494\ldots,\qquad
         B\to0.4890766\ldots,\qquad
         (\alpha+B)/4\to0.2188423\ldots .
$$
据[费用传递](../centerstep/rate.md#选取截断)，$m=\lfloor N/2\rfloor$ 个平面给
$$
         \frac{2g(t)}{t^2}\le C_\nu\log^{-\nu}(2/t),
           \qquad 0<\nu<\frac{\log m}{\log(1/0.21884)}.
$$
该改进仍不足以由四张平面推出普通自由盒的固定中心结论。
