# 任意两枚远磁腿的共同两臂极限

**条件推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$，假设[磁场有非零全格距极限](../normalization.md)，不预设共形。于是
$$
            a_s=X_s/s^3,\quad b_s^2=K(se_1),\quad
       \theta_s=a_s/b_s,\qquad
                  1<q=2\Delta<D_2<3/2 .
$$
$a_s,b_s$ 分别正规变化于 $-q,-D_2$，$\theta_s$ 可取代以前的 $\Theta_s$。见[真二荷全列](../pole/harmonic.md#结论)及[二荷指数](../pole/exponent.md#一个固定倍率序列决定真二荷指数)。最后严格小于三半用[无条件二荷幂增长](../endpoint/power.md)与正规变化。每个二进半径都可使用[联合纪录](slope.md)的普通历史、二荷历史和 $\Theta$ 的过去幂界，且[同壳范数](meridian.md)中 $H_s/w_s$ 有界。这里把联合纪录作为这些估计的简称，不需要指标本身落在某个预选子表。

取从 $x$ 出发的同图两条有编号普通臂，终点 $y,y'$ 可相同，两种配偶指派均保留。设
$$
        c R\le |y-x|,|y'-x|\le C R,\qquad Q=y+y',
                \qquad m_Q=C(2x-Q).
$$
两臂都读到各自首次到达 $x+\partial Q_h$，不读出口的当次停留，含此前全部实际时间。按总质量 $m_Q$ 归一，所得前缀律记为 $\Pi_Q^h$。

存在两条无限臂的概率律，记同一读取的边缘为 $\Pi_\infty^h$，使
$$
 \boxed{\qquad
            \|\Pi_Q^h-\Pi_\infty^h\|_{\rm TV}
                         \lesssim_{c,C}(1+\log(R/h))^{-1/2}
                              \qquad(1\le h<cR).
         \qquad}                                                    \tag{1}
$$
这给出普通桥上一枚真时间标记向两侧读的共同极限。它不是两份独立的单臂。此处两枚负端与根的距离可比，彼此距离任意，结论包括各方向和全部正混合。

## 两端宽度与平移

置 $d=1\vee |y-y'|$。有
$$
                m_Q\asymp M_R=b_R^2\theta_d .                     \tag{2}
$$
对分离固定比例 $R$ 的两端用[分离三点](../../embedding/association/harmonic-bridge.md#结论)，对 $d/R\to0$ 且 $d\to\infty$ 用[任意中间宽度 (1)](../pole/mesoscopic.md#结论)首行。$d$ 有界时在 $y$ 附近将负腿合拢，只用[有界荷换位](../../embedding/energy.md#有界电荷的局部换位)。按子列即得统一常数。

当 $|z-x|\lesssim s\ll R$，有某个固定 $\epsilon>0$ 使
$$
            C(2z-Q)=m_Q+O\big(M_R(s/R)^\epsilon\big).             \tag{3}
$$

若 $d\le cR/8$，取一张分开 $x,y$ 的中间坐标面。两侧的反射平方范数分别至多 $C b_R^2,C b_R^2\theta_d^2$，用[双端裂腿 (3)](../pole/history.md#结论)，且当面向两侧分别移动小固定倍 $R$ 时仍然成立。由[联合谱锥](../../ward/flux/cone.md)在空带中用 $1-e^{-lE+i p\cdot v}$，$l,|v|\lesssim s$，费用 $O(s/R)$。法向取增加距离的方向，因而可用 $|1-e^{-lE+i p\cdot v}|\lesssim sE$ 和余带的 $e^{-c'R E}$。这同时给出
$$
                      N_{\rm ref}(Q)\lesssim b_R^2\theta_d^2       \tag{4}
$$
于上述移动范围。

其余几何中 $d\asymp R$。把 $z$ 平移至 $x$，分两次移动 $Q$ 的腿。固定另一腿 $y'$，由[同一锚点的三角 (3)](../pole/split.md#裂腿三角和短段)
$$
 \left|\frac{C(2x-y-y')}{G_{xy}G_{xy'}}-
             \frac{C(2x-u-y')}{G_{xu}G_{xy'}}\right|
                  \le\frac{C(2x-y-u)}{G_{xy}G_{xu}} .
$$
对 $|u-y|\lesssim s$，右侧至多 $C \theta_s/\theta_R$，由 (2)。再由[普通相对梯度](../../large-charge/relativegradient.md)及 $\theta_s/\theta_R\lesssim(s/R)^\epsilon$ 得 (3)。

## 小孔及任意宽度的远腿

对普通桥 $\mu_{yy'}$，总质量为 $G(y-y')$，有
$$
       \mu_{yy'}\{\gamma\cap(x+Q_h)\ne\varnothing\}
                       \lesssim b_R\theta_d\sqrt{h/R}
                                     \qquad(h\ll R).               \tag{5}
$$
若 $d\le cR/8$，照[根闭迹命中小盒 (2)](root.md#根闭迹命中小盒)，在[混合触面](../../embedding/association/probe-mirror.md#混合界)的条件比较中保留两点 $y,y'$，得左侧至多
$E|E(z_y z_{y'}\mid s_{x+Q_h})|$。用同一反射 Cauchy，外端按 (4)。其余 $d\asymp R$ 时直接用[小盒命中 (1)](../../non-gaussianity/transport/box.md)。

$v$ 在 $x$ 的小固定倍 $R$ 盒 $D$ 内，取 $\Gamma_R=R^3 b_R$，则
$$
          \int T_D^2\,d\mu_{yy'}\lesssim
                                       b_R\theta_d\Gamma_R^2 .     \tag{6}
$$
为给出此处宽度的一致性，取 $\rho>3/2$ 充分接近三半，$B_l=b_R(R/l)^\rho$。对奇数 $n$ 枚互距至少 $l$ 的标记，交替给正负双荷，第一个为负。设其位置为 $v_i$，$I$ 为奇位，$k=(n+1)/2$。断开后的磁矩上界为

$$
     C\left(Q-2\sum_{i\in I}v_i+2\sum_{j\notin I}v_j\right)
                    \lesssim_n b_R\theta_d B_l^n .                 \tag{7}
$$
按[保留两枚远腿的交换](scarce.md#近标的高次矩)，辅助表是 $y-v_1$，并给其余奇位各放一枚短偶极 $p_i-v_i$。其长度为 $\lfloor l/M_0\rfloor$，$M_0$ 是充分大的常数，先设 $l$ 充分大。短偶极二点为 $D'\asymp a_l$，总分母至少 $c_n a_R (D')^{k-1}$。由 $y'$ 换出有两种情形。
$$
 \begin{array}{c|c|c}
     \text{伙伴}&\text{只余 }y &\text{保留 }Q\\ \hline
       v_i,\ i\in I & C_n a_R B_l^{n-1}
          &C_n M_R\big((D')^{k-1}+\theta_R B_l (D')^{k-2}\big)\\
       p_i & C_n a_R B_l^n & C_n M_R\theta_R (D')^{k-2}
 \end{array}
$$
中列由[单远端 (6)](../drift/visits.md#一条辅助远边和-n-1-枚短偶极)。末列用 $F(Q,2v_i)\lesssim M_R$，$F(Q,v_i+v_j)\lesssim M_R\theta_R$，及第一行再从 $y'$ 向 $y-v_i$ 的一次交换，正如[同壳粗界 (2)](meridian.md#两个标记分开的粗界)。
两列乘积除回分母即得 (7)，用到 $B_l\ge b_R$ 及 $D'\gtrsim a_R$。有界 $l$ 时抽出 $Q$ 及其两枚近伙伴，费用至多 $C M_R\theta_R\lesssim b_R\theta_d$，又 $B_l\gtrsim1$。

按[格胞递推](../drift/visits.md#从格胞返回磁矩)，底层用 $\int T_v\,d\mu_{yy'}\lesssim M_R$ 及 $T_v\le1$。取 $n$ 足够大有
$$
     \int T_D\,d\mu_{yy'}\lesssim b_R\theta_d\Gamma_R,\qquad
     \int T_D^n\,d\mu_{yy'}\lesssim b_R\theta_d\Gamma_R^n .
$$
二者插值得 (6)。在 $z\sim\pi_s$ 处标记，$\pi_s$ 取[真中介混合](barycenter.md)所用的概率窗。由 (5)、(6) 和 Cauchy，
$$
     \operatorname{av}_{z}\sup_p
         [C(2z-Q)-C^p(2z-Q)]
         \lesssim s^{-3} b_R\theta_d\Gamma_R (h/R)^{1/4}
         = M_R (R/s)^3 (h/R)^{1/4}.                               \tag{8}
$$
上确界只在 $x+Q_h$ 内减小振幅。

## 同一批内壳

在[前缀 Gram 展开](barycenter.md#在前缀上积分的-gram-矩阵)中固定 $Q$ 并取新的 $M_R$。(3)、(8) 给出 $(e,\mathbf1_E V_s)$ 的相应误差。异壳中两项 $J_1,J_3$ 与[真终点版](root.md#保留外端的额外二荷因子)一样，需
$$
          F(Q,2v)\lesssim M_R,\qquad
          F(Q,z+w)\lesssim M_R\theta_t
$$
于 $z,w$ 在 $x$ 的 $O(t)$ 盒时。前者是 (2)，后者由[原格两端界 (3)](../pole/history.md#结论)直接得到。同壳范数中当 $|z-w|\lesssim l$ 时右边可改为 $C M_R\theta_l$，故[同壳计算](meridian.md)中每个含 $Q$ 的项也可用新 $M_R$。亦即两条普通腿若未拆开，读数保留 $b_R^2\theta_d$，已经拆开的两项各付 $a_R$，而辅助分母仍含 $a_R$。因此对任意 $\lambda_s$ 有
$$
   \left\|\Pi_Q^h-\sum_s\lambda_s\nu_s\right\|_{\rm TV}^2
       \lesssim \sum_s\lambda_s^2+
          \sum_s\lambda_s\left[(s/R)^\epsilon+(R/s)^3 (h/R)^{1/4}\right].
                                                                    \tag{9}
$$
这里 $\nu_s$ 只取决于 $x,h,\pi_s$，与 $Q$ 无关。

设 $a=\log(R/h)$ 充分大，$a'=\log(R'/h)$ 且 $a\le a'\le (1+1/100)a$。取全部满足
$$
                0.95a\le\log(s/h)\le 0.96a
$$
的二进 $s$ 等权。在 $R,R'$ 上 (9) 的右边都至多为 $C/a$。故在这两个尺度上的任意两组远端有
$$
                     \|\Pi_Q^h-\Pi_{Q'}^h\|_{\rm TV}
                                      \lesssim 1/\sqrt a .
$$
沿 $a$ 的几何列直接求和，直到任意给定的更大 $a'$ 为止。因此其总变差极限存在，给出 (1)，不要求用来取极限的端点方向收敛。

各整数 $h$ 的读取相互投影相容，单个半径的步列几乎处处有限。由可数射影极限得到两条无限步列及其实际时间，每条都达到任意大距离。这里的无穷远律由所有这些前缀唯一确定，未加关于其它 Gibbs 边界的唯一性断言。
