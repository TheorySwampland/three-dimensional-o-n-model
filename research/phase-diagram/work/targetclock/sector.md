# 一处真实小盒同时改变一荷与二荷的上界

研究推导，待复核。固定有限 $N\ge2$，在三维最近邻磁化率端点 $\beta_*$ 的零场偶周期极限上取
$$
    z=s^1+\mathrm i s^2,\quad g_j=\langle z_0\bar z_{j e_1}\rangle,
    \quad b_j^2=\langle z_0^2\bar z_{j e_1}^2\rangle,\quad
             B(l)=\max_{j\le l}(j/l)^\rho b_j .
$$
取 $3/2<\rho<2$ 和二进半径 $T$ 满足 $B(T)\le C_* b_T$。不加 Wick 假设。写 $a_l=l^{-3}\sum_{x\in Q_l}\langle z_0\bar z_x\rangle$。以下使用[二荷纪录与普通增长 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md#结论)
$$
       a_T\asymp g_T,\qquad
       a_s\le C(T/s)^\rho g_T,\qquad
       B(s)\le C(T/s)^\rho b_T\qquad (1\le s\le T).
                                                                    \tag{1}
$$
第二式由该处的 $X_s/X_T$ 得到。普通点对在任意 $cT$ 到 $C T$ 间的距离都有 $G(x,y)\asymp_{c,C}g_T$。用[轴向固定倍数比较 (6)](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md#二荷纪录处的普通轴值)及[格点旋转 (1)](../neutrality/rotation.md#结论)即可，旋转误差相对轴值为小量。由近邻正下界和 (1)，$g_T,b_T\gtrsim T^{-\rho}$。

## 给定局部实改动

记 $C(P)$ 为一张平衡角表的期望，$+x,-x$ 各表示一个 $z_x,\bar z_x$。若在格盒 $D$ 内作正耦合的实改动，令 $J^-=\beta^2/J$ 为对数键强的反向改动，$\Lambda_+,\Lambda_-$ 分别为 $J,J^-$ 相对于原态的概率密度，$Z_+,Z_-$ 为由初态键能均值中心化的相对配分。设
$$
              \|\Lambda_+\|_4+\|\Lambda_-\|_4+ Z_+ + Z_-+
       \|\beta/J\|_\infty+\sum_e(J_e-\beta)^2\le C_1 .       \tag{2}
$$
简记 $\Lambda=\Lambda_+$。若改动的支撑距每个标签至少 $s$、$1\le s\le T$，且 $\operatorname{diam}(D)\le c_0 s$，可取 $c_0$ 为足够小的固定常数。支撑指实际改动使用的全部自旋。点对、双荷对、一个双荷与两个普通端，分别记为
$$
 G(x,y)=C(x-y),\qquad K(x,y)=C(2x-2y),\qquad H_x(u,v)=C(2x-u-v).
$$
设各中心互距在 $[cT,C T]$。对 $J$ 有
$$
 \boxed{\qquad
        G_J(x,y)\le C_2 (T/s)^{C_2}g_T,\quad
        K_J(x,y)\le C_2 (T/s)^{C_2} b_T^2,\quad
        H_{J,x}(u,v)\le C_2 (T/s)^{C_2} b_T g_T .
        \qquad}                                                    \tag{3}
$$
只要 $s$ 在固定有界范围内，由 $g_T,b_T$ 的下界直接可得，所以下面取 $s$ 充分大。若 $D$ 到标签的实际距离至少 $c' s$ 也可用，只需减小 $c_0$。

## 预测到坐标及斜面

在距一枚双荷至少 $c' s$ 的任一坐标整面或面对角整面 $\Sigma$，有
$$
                  \|\mathbb E[z_x^2\mid\Sigma]\|_4\lesssim B(s).    \tag{4}
$$
用[二荷真面预测 (1) 的证明](../../../ising-to-o-n/work/non-gaussianity/frame/layer.md#单层内的实权)。说明两处扩充。

* 在该文单层 $p$ 次矩及多层矩中将半径换成 $s$，右侧改用 $B(s)$。因为每端到最近其它标签的距离先截短至 $s$，再按[逐腿权 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md#分离多点)和 $B(d)\le(s/d)^\rho B(s)$ 计费，完全不需要 $s$ 也是纪录。选足够大的固定偶数 $p>4$ 使 $\rho-1<1-1/p$，便满足[多层物理矩递推 (1)](../../../ising-to-o-n/work/large-charge/mergepair.md#命题)。
* 面对角取跨两层的转移，用层内格基作两维平均，物理距离与格基距离可比。若点与目标层奇偶不同，最后再走一次相邻层条件期望。该文从单层平均回到点的高阶差分使用[对角层的谱锥](projection.md#格上估计)，反射二范数由任意位移的二荷上界 $K(x,y)\le b_{|x-y|_\infty}^2$ 控制，可先将距离缩小固定倍数。于是 (4) 对这些面也成立。

普通点对应四范数至多 $C\sqrt{a_s}$，见同一[整层磁预测 (1)](projection.md#格上估计)。任取两处中心，按[两条投影同时有间隙](holder.md#一张表在同一个空带内)选法向，使两处到 $D$ 分别有 $c' s$ 的投影间隙。若它们在同侧，对磁点组合作一次反射，四个中心均互距至少 $c''s$，普通端按 $C\sqrt{a_s}$ 计，二荷按 $C B(s)$ 计。若在两侧，分别投到空带内的一张整层，在真实中间条带上对两组及 $\Lambda$ 用 Hölder。总之 $G_J\lesssim a_s$，$K_J\lesssim B(s)^2$。

## 为一个双荷取辅助普通点

令 $w=x+\lfloor\delta s\rfloor e_1$，取 $\delta>0$ 固定且比上述投影间隙小。对 $x,u$ 选择法向后，$w$ 与 $x$ 在同侧。对 $x,v$ 同样。读 $H_{J,x}(u,w)$ 时，若全部在一侧，反射平方是六枚原标签的对应配对，中心间距至少 $c_\delta s$。若只有 $u$ 在另一侧，把 $x,w$ 同时投到一张整面，二范数至多 $C B(s)\sqrt{a_s}$，这也直接用逐腿权。另一侧的 $u$ 用普通点的四范数，$\Lambda$ 付四范数。故两种情形都有
$$
            H_{J,x}(u,w)+H_{J,x}(v,w)\lesssim B(s)a_s .
$$
这里没有对两层任意乘积的高阶预测作假设。

用[对数键强凸性](holder.md#在对数键强中拼接)，将 $\mathcal F$ 的外腿换成 $x-w$，得
$$
                     G_J(x,w) G_{J^-}(x,w)\ge c G(x,w)^2 .
$$
事实上分子的两份未中心化配分乘积至少为原分子平方。分母中，另有 $\sum_e(J_e+J^-_e-2\beta)\langle E_e\rangle$ 的指数费用。由 (2) 及 $J_e+J^-_e-2\beta=(J_e-\beta)^2/J_e$，该项也有界。对反向密度，$x,w$ 可在同侧反射，$G_{J^-}(x,w)\lesssim a_s$。而 $G(x,w)=g_{\lfloor\delta s\rfloor}\gtrsim g_T$。最后的[四标签三角式](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)给
$$
      G_J(x,w)H_{J,x}(u,v)
         \le 2G_J(x,u)H_{J,x}(v,w)+2G_J(x,v)H_{J,x}(u,w) .
$$
合并 (1) 即得 (3)。三角式在有限周期上使用，固定有限改动后再取极限。
