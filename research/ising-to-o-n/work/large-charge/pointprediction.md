# 由三个晶格方向的平均恢复单点预测

三维最近邻铁磁单位球面模型，无外场。固定有限整数 $N\ge2$，采用[周期磁化率端点](../continuity/endpoint.md)的平移不变态，即沿偶周期立方体趋向全空间的临界态，端点为
$\beta_*=\inf\{\beta>0:\sup_L\chi_L(\beta)=\infty\}$，$L$ 取偶数。XY 也可以直接采用自由磁化率端点 $\beta_\chi$ 的自由态。以下用这些态的零场有限图逼近、立方对称、坐标及面对角反射正性，全空间读数固定后才增大 $R$。不需要把不同端点等同。令
$$
 \Pi=\sigma(s_x:x_1=0),\qquad
 G(x)=\langle s_0\cdot s_x\rangle,\quad Q_r=[-r,r]^3\cap\mathbb Z^3,\quad
 X_r=\sum_{Q_r}G,\quad B_r=\sum_{Q_r}G^2,\quad
 a_r=X_r/|Q_r|,\quad b_r=(B_r/|Q_r|)^{1/2}.
$$
记 $U_R(F)=\mathbb E[F(s_{Re_1})\mid\Pi]$。由[整层 Markov 性](../ising-ii/plane.md)，给定整个过去半空间 $x_1\le0$ 与给定 $\Pi$ 相同。本页只讨论物理自旋的条件期望。

## 结论

写 $s=(s^1,\dots,s^N)$。对任意整数 $R\ge1$ 和实数 $p\ge2$，
$$
 \boxed{\quad \|U_R(s^1)\|_p\le C p^2\sqrt{a_R},\qquad
         \|U_R(s^1s^2)\|_p\le C p^{5/2} b_R .\quad}                  \tag{1}
$$
第二式由旋转和线性组合适用于任意固定无迹二次型。常数可依赖 $N$ 和模型，无需普通二点幂律或任何向内增长条件。若 $X_l/X_R\le C_0(l/R)^\rho$ 对 $1\le l\le R$ 成立，$\rho>0$，则
$$
 \Pr\{|U_R(s^1)|\ge c\sqrt{a_R}\}\ge c .                            \tag{2}
$$
这里的 $c$ 可另依赖 $C_0,\rho$。端点的 $X_R\ge cR$ 确保 $\rho=1$ 有无穷多个这种二进半径。沿这样的半径，给定过去所得单点磁化的自然量级在固定概率上就能达到。

对 XY 另有以实际荷二和定标的全阶结论。令 $z=e^{i\theta}$，
$K(x)=\langle z_x^2\bar z_0^2\rangle,\ k(r)=K(re_1),\ Y_R=\sum_{Q_R}K$。则
$$
 \|U_R(\cos 2\theta)\|_p\le C p^{C}\sqrt{Y_R/|Q_R|}.                 \tag{3}
$$
在[单尺度条件](localcost.md)下还可以去掉全部内壳。具体地，设 $R=2^j,\ w_i=2^{3i}k(2^i)$，假设
$$
 X_l/X_R\le C_0(l/R)^\rho\quad(1\le l\le R),\qquad
 w_i\le C_0 2^{\sigma(j-i)}w_j\quad(0\le i\le j),
 \qquad 0<\rho\le2,\quad 0<\sigma<\rho/4 .
$$
则对每个固定 $2<p<4$，
$$
 \boxed{\quad
 \|U_R(\cos 2\theta)\|_p\le C_p\sqrt{k(R)},\qquad
 \Pr\{|U_R(\cos 2\theta)|\ge c\sqrt{k(R)}\}\ge c .
 \quad}                                                              \tag{4}
$$
此处常数允许依赖 $C_0,\rho,\sigma$。即使 $R^3 k(R)/Y_R$ 很小，仍有同一个估计。这一步使用[四层引理](crossingfour.md)，只需要小于等于 $R$ 的二点数据。全文的 $p$ 范数均关于原始平稳概率。

## 一个消矩平均

给定正整数 $h,d$，在 $[-h,h]\cap\mathbb Z$ 上取实权 $\omega$，使
$$
 \sum_j\omega_j P(j)=P(0)\quad(\deg P<2d),\qquad
 \|\omega\|_2\le C\sqrt{d/h},\qquad \|\omega\|_1\le C\sqrt d .          \tag{5}
$$
若 $h<2d$ 取 $\delta_0$。否则令 $l=\lfloor h/d\rfloor$。对 $t=1,\ldots,l$，在节点 $jl+t$，$-d\le j\le d-1$ 上按 Lagrange 公式插值到零，再对 $t$ 平均。这 $l$ 组互不相交。记 $a=t/l$，$a<1$ 时一个系数的绝对值为
$$
 \frac{a(d-a)((d-1)!)^2\prod_{i=1}^{d-1}(1-a^2/i^2)}
 {|j+a|(j+d)!(d-1-j)!}
 \le \frac{C}{1+|j|}.
$$
确实分母的阶乘积至少是 $d!(d-1)!$，分子至多 $C a(1-a)d!(d-1)!$，$d=1$ 直接算。$a=1$ 时取节点零。故每组系数的二范数有绝对上界。平均后得 (5)，末式由 Cauchy–Schwarz 给出。

取三个整数方向
$$
 v_1=e_1,\qquad v_2=e_1+e_2,\qquad v_3=e_1+e_3 .
$$
在 $Re_1+\sum j_i v_i$ 上放乘积权 $\Omega_h=\prod_i\omega_{j_i}$，位置映射一一对应。写 $F_x=F(s_x)$，
$$
 T_h=\mathbb E\Big[\sum_x\Omega_h(x)F_x\ \Big|\ \Pi\Big],\qquad
 \|\Omega_h\|_2\le C(d/h)^{3/2},\qquad \|\Omega_h\|_1\le C d^{3/2}.
$$
当 $h=1$ 且 $d\ge1$ 时按上述规则 $T_1=U_R(F)$。

## 用面对角反射控制误差

以下 $R$ 充分大，$h\le c_*R$，绝对常数 $c_*$ 足够小。假定在 $R/16\le |x|_\infty\le 4R$ 上
$$
 |\langle F_0 F_x\rangle|\le C A^2 .                                 \tag{6}
$$
将证明
$$
 \|U_R(F)-T_h\|_2\le C (C_* h/R)^d A .                              \tag{7}
$$

记 $\vartheta$ 为时间零面反射，$D=\delta_{Re_1}-\Omega_h$。两侧给定整层后条件独立，反射对称，故误差的平方是
$$
 \sum_{x,y}D(x)D(y)\langle F_{\vartheta x}F_y\rangle .
$$
只在 $y$ 端使用消矩。把三个方向的乘积平均与恒等的差写成三项望远镜和。固定其余方向的位移后，只要估计 $C(j)=\langle F_{\vartheta x}F_{y_0+jv}\rangle$，其中 $v$ 是三个方向之一，$y_0$ 在 $Re_1+Q_{3h}$。将其平移写成 $\langle F_0 F_{w+jv}\rangle$，则 $w\in 2Re_1+Q_{6h}$。

在反射面 $v\cdot x=b=\lfloor R/2\rfloor$ 上取反射正性空间，正侧取 $v\cdot x\ge b$，记反射为 $\theta_b$。平移一个 $v$ 诱导正自伴收缩 $T$。确实平移的反射型对称，平移一步的二次型是关于 $v\cdot x=b+|v|_2^2/2$ 的反射型，坐标是半整面，对角是整面。收缩由反射 Cauchy–Schwarz 迭代
$\|T f\|^2\le\|f\|\|T^2 f\|$ 和有界读数各次平移的范数有界得到。先在有界局部函数上做，零范数亦由同式保持，再完备化。取 $m=\lfloor R/4\rfloor$，则
$$
 C(j)=\langle [F_{\theta_b 0}], T^{m+j}[F_{w-mv}]\rangle .
$$
两个向量的反射平方范数分别在位移 $2bv/|v|_2^2$ 和 $2(v\cdot(w-mv)-b)v/|v|_2^2$ 上取二点值。由上述 $w$ 的范围和 $h\le c_*R$，均落在 (6)，故两范数均至多 $C A$。

对谱参数 $\lambda=e^{-E}\in(0,1]$，把 $e^{-jE}$ 展到 $2d-1$ 阶，用 (5) 得
$$
 \left|\lambda^m-\sum_j\omega_j\lambda^{m+j}\right|
 \le C\sqrt d\, e^{-(m-h)E}\frac{(hE)^{2d}}{(2d)!}
 \le C\sqrt d\left(\frac h{m-h}\right)^{2d}.
$$
$\lambda=0$ 时为零。最后一步用 $e^{-x}x^n/n!\le1$。另两方向及 $x$ 端的权只损失 $d$ 的固定次幂，可吸收入 $C_*^{2d}$。取平方根得 (7)。这一做法不要求切向无穷体积 Fourier 乘子的正则性。

## 三维平均的矩界和插值

下表的每一行满足 (6) 和下式，$p\ge2$，
$$
 \|T_h\|_p\le C p^\alpha (d R/h)^{3/2} A .                            \tag{8}
$$

| $F$ | $A$ | $\alpha$ |
|---|---|---|
| $s^1$ | $\sqrt{a_R}$ | $1/2$ |
| $s^1s^2$ | $b_R$ | $1$ |
| XY 的 $\cos 2\theta$ | $\sqrt{Y_R/|Q_R|}$ | 固定常数 |

先补证一般分量第一行的 (6)，避免假定一般 $O(N)$ 有 XY 的位置单调性。令 $g(t)=G(te_1)$。轴向正转移给出 $g$ 递减、对数凸。沿位移最大坐标的中垂整面或半整面用反射 Cauchy–Schwarz，有 $0\le G(x)\le g(|x|_\infty)$。非负性由有限图球面矩展开给出。下证 $g(r)\le C a_r$。

为此先令 $F=s^1$，以 $A=\sqrt{g(\lfloor R/16\rfloor)}$ 使用 (7)，其假设已由上一句保证。取 $d=1,h=\lfloor\delta R\rfloor$，其中 $\delta>0$ 固定而充分小。因 $\|\Omega_h\|_2^2\le C h^{-3}$，支撑内普通二点矩阵行和至多 $X_R$，由条件 Jensen 得
$$
 \sqrt{g(2R)/N}=\|U_R(s^1)\|_2
 \le C_\delta\sqrt{a_R}+C\delta\sqrt{g(\lfloor R/16\rfloor)} .
$$
对任意充分大 $r$ 取 $R=\lfloor r/2\rfloor$，用 $g(r)\le g(2R)$，且 $a_l/a_r\le |Q_r|/|Q_l|$ 对 $l\le r$ 成立。除以 $\sqrt{a_r}$ 后，右边递推项的系数至多 $C_N\delta$，可选为小于一半。归纳即得 $g(r)\le C a_r$，初始有限段用 $X_r\ge1$。取 $r=\lfloor R/16\rfloor$ 得第一行的 (6)。

第二行用[四腿界 (1)](../continuity/cut.md)取 $a=b=0,\ i=j=x$，得 $\langle F_0F_x\rangle\le G(x)^2/N^2$，又 $a_R\le b_R$。第三行用 $K(x)\le k(|x|_\infty)$ 与 $K(x)\ge k(|x|_1)$。这里及下文各量在固定倍率下的求和上界均可从这些位置比较推出。

对 (8)，先用条件 Jensen 去掉条件期望。第一行由[单侧荷源界 (2)](../phase-diagram/charge.md)在第一、二分量平面上取相同非负源，得实单分量加权和的次高斯矩界，XY 用[复配对](../sector/matching.md)即可。有符号权在偶矩展开中由绝对值权控制，因实分量单项式矩非负。任意实权 $f$ 支在当前小盒时，其绝对值权二次型由行和至多为 $C X_R\|f\|_2^2$。第二行用[无迹二次场矩界 (1)](tensorpressure.md)，其平方核行和至多 $C B_R$。第三行用[荷二矩界 (2)](hardycharge.md)，付 $C p^C\sqrt{Y_R}\|f\|_2$。以上三种有限权估计在固定位置过热力学极限，最后令 $f=\Omega_h$ 即得 (8)。

现令 $d=\lceil 4p\rceil$，$h_0$ 为不超过 $c_* R$ 的最大二次幂，减小 $c_*$ 使 $C_*c_*<1/2$。由 (7) 控制 $T_h-T_{h/2}$ 的二范数，由 (8) 控制其 $2p$ 范数，按 $1/p=\lambda/2+(1-\lambda)/(2p)$ 插值，$\lambda=1/(p-1)$。对 $2\le h\le h_0$ 的二进半径得到
$$
 \|T_h-T_{h/2}\|_p
 \le C p^{\alpha+3/2}(h/R) A .
$$
这里用 $4\le d\lambda\le 10$，故 $C_*^{d\lambda}$ 有一致上界。将这些差相加，再对 $T_{h_0}$ 用 (8)，得到 (1)、(3)。有限个小 $R$ 可由原点二点值和 $F$ 有界吸收。

为证 (2)，令 $g(t)=G(te_1)$，由整层 Markov 性和旋转不变性，$\|U_R(s^1)\|_2^2=g(2R)/N$。取固定 $\delta>0$ 使 $C_0\delta^\rho<1/2$。删去 $Q_{\lfloor\delta R\rfloor}$ 后仍有一半磁质量，轴向递减和位置比较给 $g(\lfloor\delta R\rfloor)\ge c a_R$，且 $g(\lfloor\delta R/2\rfloor)\le C_\delta a_R$。轴向反射谱使 $g$ 对数凸，外推到 $2R$ 得 $g(2R)\ge c' a_R$。结合 (1) 取 $p=4$ 及 Paley–Zygmund 得 (2)。对有限个小半径，$g(2R)>0$ 由 $X_l\to\infty$ 与 $G(x)\le g(|x|_\infty)$ 保证。取 $X_{2^j}/2^j$ 的上纪录，若上纪录有限，由 $X_l\ge c l$ 和比值全局有界也能取无穷多个半径。这是 (2) 中选尺用到端点临界性的地方。

## 以当前壳而非累积和定标

在 (4) 的假设下置 $A=\sqrt{k(R)}$。由向内比较有 $k(\lfloor R/16\rfloor)\le C k(R)$，故 (6) 仍成立。以下换用四范数估计
$$
 \|T_h\|_4\le C d^{3/2}(R/h) A .                                    \tag{9}
$$
在真实的无限层 Markov 链上，反射对称与半整面反射正性分别给出可逆性和正谱。对支撑直径至多 $R$ 的任意实横向权 $f$，令 $q_f=\sum_u f(u)\cos(2\theta_{(0,u)})$。由[单尺度证明 (4)–(5)](localcost.md#正转移在有限时间区间的控制)的四层估计和[四阶预测引理](crossingfour.md)，
$$
 \|P^t q_f\|_4\le C R A (R/t)^{1/2+\sigma/\rho}\|f\|_2,\qquad 1\le t\le R .
$$
具体而言，该证明中只取一个物理副本、直接在全空间做逐腿估计。四层间隔至少 $t$ 时，一根最近邻边用横向核 $C A(R/(t+|u|_\infty))^{3/2+\sigma/\rho}$，限于 $|u|_\infty\le R$。它的二范数至多 $C R A(R/t)^{1/2+\sigma/\rho}$。逐叶用 Cauchy–Schwarz，二环用平方核行和。同层用 $t=1$。因此具备四阶预测引理的全部输入，$\sigma/\rho<1/4$ 保证指数严格小于 $3/4$。这里的逐腿估计在临界点使用了滑动红外比较及普通二点下界。未调用改变符号基底后与原条件期望之间的任何等价。

$\Omega_h$ 占至多 $6h+1$ 层，每层距界面至少 $R/2$。对大于 $R$ 的时间用收缩。按层取三角不等式和 Cauchy–Schwarz，横向二范数之和至多 $C\sqrt h\,\|\Omega_h\|_2$，故有 (9)。给定 $2<p<4$，以 $\lambda=4/p-1>0$ 将 (7) 和 (9) 插值，选固定整数 $d>2/\lambda$，和上节一样求和，得到 (4) 的范数界。再由轴向对数凸及 $k(R/2)\le C k(R)$，
$$
 \|U_R(\cos 2\theta)\|_2^2=k(2R)/2\ge c k(R).
$$
取 $p=3$，用 Hölder 去掉小于 $c'\sqrt{k(R)}$ 的事件即得概率下界。

(1) 的第二项对一般分量仍用普通二点的平方和。要得到 (4) 的一般分量版本，需要把分离四层的二次张量矩按张量自身的二点值估计。即使在 XY，(4) 也没有给出 $Y_R$ 的正幂增长或非高斯性。
