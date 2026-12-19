# 任意温度下三维 Ising 转移对数的算子范数局域性

考虑有限正方格横层，包括自由横边界。本文给出所有 $0<\beta<\infty$ 的各向同性 Ising 模型上的转移对数局域性估计，也允许横边的独立削弱和符号改变。导数、局部分解和跨体积误差均在普通算子范数下估计，指数常数不依赖横层大小。

作为比较，[《Construction of the three-dimensional Ising conformal field theory》第 17 章，定理 17.3、17.4](https://hexagonmath.org/pdf/2612.02399v2#page=103) 在覆盖临界点的参数带 $e^{4\beta}\le63/25$ 给出了实时间传播和逐键局域性。那里的两 resolvent 恒等式 (17.11) 抽取最外点的非对角部分。下面改用极分解搬到另一切面的单个有界变换，对远键微分。每条路径进入下一点时，才恢复到一部分强度的那条边仍计入下一步的系数。这样不用临界温度的数值上界。

## 设定和结论

写
$$
 X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad R=ZX.
$$
在有限横层 $\Lambda$ 上，各点空间是 $\mathbb C^2$。取
$$
\begin{aligned}
 V&=\bigotimes_{x\in\Lambda} e^{\gamma X_x},&
 B&=\sum_{e=\{x,y\}}J_eD_e,\qquad D_e=Z_xZ_y,\\
 T&=e^{B/2}V e^{B/2},&
 H&=-\log T,\qquad \tanh\gamma=e^{-2\beta_{\rm v}} .
\end{aligned}
$$
$e^{\gamma X}$ 与竖向 Ising 转移 $(e^{\beta_{\rm v}\sigma\sigma'})_{\sigma,\sigma'=\pm1}$ 相差一个正标量。这里只去掉该标量，不随横键变化另作真空归一。任取 $|J_e|\le b$，$b>0$，并假定
$$
 b\sinh\gamma \ \le\ \frac{403}{2000}.
\tag{1}
$$
后面证明对所有 $\beta>0$，$\beta_{\rm v}=b=\beta$ 均满足 (1)。

记 $L_e=\partial_{J_e}H$。则对各横边有
$$
 \|L_e\|\le C,\qquad
 \|L_e(J)-L_e^{\Lambda'}(J|_{\Lambda'})\|
 \le C e^{-c r}.
\tag{2}
$$
这里 $\Lambda'$ 包含横层内距 $e$ 不超过 $r$ 的所有点，保留其诱导边，其算子在外部张量恒等。$c>0$、$C<\infty$ 可依赖 $\beta_{\rm v},b$。特别地
$$
 H=-\gamma \sum_x X_x+\sum_e h_e,\qquad
 h_e=J_e\int_0^1 L_e(tJ)\,dt
\tag{3}
$$
是精确的自伴加和。每个 $h_e$ 与 $L_e$ 都有按 (2) 速度收敛的热力学极限。可将每条边项分给两端各一半，得到按点标记的局部能量。单点项和边项对远处任意有界算子的交换子有同样的指数尾。

## 同时使用两个切面

以 $\operatorname{Ad}_A(W)=AWA^{-1}$ 表示相似变换。沿用 [channel](../../ward/flux/channel.md) 的记号，令
$$
 e^{B/2}V^{1/2}=T^{1/2}Q,\quad
 \mathbf T=\operatorname{Ad}_T,\quad
 u=\tfrac12(s+\log\mathbf T),\quad
 M_s=-\tanh u,\quad N_s=\operatorname{sech} u.
$$
$Q$ 为酉矩阵。$s\in\mathbb R$，谱函数先在 $T$ 的本征基上按能量差定义。$N_s$ 在普通算子范数下为收缩，因为
$$
 N_s(W)=\int_{\mathbb R}
     \operatorname{sech}(\pi t)e^{ist}T^{it}WT^{-it}\,dt .
\tag{4}
$$
傅里叶公式由 $v=e^{2\pi t}$ 后的 Euler 积分得出。不要求 $M_s$ 是算子范数收缩。

取支在固定小区域 $A$ 的任意 $W$，$\|W\|\le1$，且 $W$ 不随耦合改变。设
$$
 Y=M_s W,\qquad U=Q^*N_s(W)Q,\qquad
 \mathcal F=\operatorname{Ad}_{V^{1/2} e^{B/2}}.
$$
于是
$$
 U=e^{s/2}\mathcal F(W+Y)
   = e^{-s/2}\operatorname{Ad}_{V^{-1/2}e^{-B/2}}(W-Y).
\tag{5}
$$
事实上 $e^u(I+M_s)=e^{-u}(I-M_s)=N_s$。

若 $P$ 与 $W$ 对易，计算 (5) 的两个交换子再相加，得到
$$
\begin{aligned}
 [P,Y]&=N_s\left(Q[S_0(P),U]Q^*\right),\\
 S_0(P)&=\tfrac12
  \left(\operatorname{Ad}_{V^{1/2}e^{B/2}}(P)
        -\operatorname{Ad}_{V^{-1/2}e^{-B/2}}(P)\right).
\end{aligned}
\tag{6}
$$
这是 [channel](../../ward/flux/channel.md) 式 (6) 的另一切面版本。直接核对时，$e^u[P,Y]$ 等于 $Q[\mathcal F(P),U]Q^*$，$e^{-u}[P,Y]$ 等于第二个相似作用的交换子乘负号。对 $P=Z_x$，$S_0(Z_x)=-\sinh\gamma\,R_x$。令
$$
 r_x=\sup_{\|P_x\|\le1}\|[P_x,U]\|,\qquad
 a_x=\|[Z_x,Y]\|,
$$
其中 $P_x$ 为该点的任意矩阵。由 (4)、(6) 有
$$
 r_x\le2,\qquad a_x\le \sinh\gamma\, r_x\quad (x\notin A).
\tag{7}
$$

## 远键变分的有界表达式

对于不接触 $A$ 的横边 $e$，有精确等式
$$
\boxed{\quad
 \partial_{J_e}Y=\tfrac12 M_s[D_e,Y],\qquad
 \partial_{J_e}U=\tfrac12 Q^*N_s([D_e,Y])Q .
 \quad}
\tag{8}
$$
第一式来自 [modular](modular.md) 式 (3)，因 $[D_e,W]=0$。具体地 $\partial_{J_e}\mathbf T=(\operatorname{ad}_{D_e}\mathbf T+\mathbf T\operatorname{ad}_{D_e})/2$，微分 $M_s=(I-e^s\mathbf T)(I+e^s\mathbf T)^{-1}$ 即得。第二式直接微分 (5) 的第一个表达式，因横向相互作用相互对易，
$$
 \partial_{J_e}U
 =\tfrac12 e^{s/2}\mathcal F(I+M_s)[D_e,Y].
$$
由 $e^u(I+M_s)=N_s$ 得证。这个步骤把极分解酉矩阵和谱乘子的变化同时计算，没有对极分解的导数单独取范数。

因 (4)，第二式给出
$$
 \|\partial_{J_e}U\|\le \tfrac12(a_x+a_y),
 \qquad e=\{x,y\}.
\tag{9}
$$
后面的空间收缩只用到 (7)、(9) 和完全删去一点的关联边后 $r_x=0$。最后这点由 $T$ 在该点张量分解得到，因为 $W$ 在该点为恒等，$Q$ 也随张量积分解。

## 含一条未加满边的递推

用缺失边的强度零补到度数四，令 $p_i=|J_{\{x,y_i\}}|/b\in[0,1]$，$1\le i\le4$。在 $x$ 的关联边上用 $tJ_{\{x,y_i\}}$，$0\le t\le1$，其余边不动。距 $A$ 至少两步时，(7)、(9) 给出
$$
 \frac{d}{dt}r_x(t)
 \le a\sum_{i=1}^4 p_i\big(r_x(t)+r_{y_i}(t)\big),
 \qquad a=b\sinh\gamma,\qquad r_x(0)=0.
\tag{10}
$$
$r_x$ 是有限维线性映射的范数，故沿此路径局部 Lipschitz，微分不等式几乎处处成立。若 $p_i=0$，无需定义对应的邻点量。

取单调递增正权
$$
 w(p)=67468+25779p+5780p^2+973p^3,\qquad 0\le p\le1 .
$$
令 $m_n$ 为所有允许的横边背景、所有距 $A$ 至少 $n$ 的点 $x$ 及其任一条标记关联边 $i$ 上 $r_x/w(p_i)$ 的上确界。也可取所有实 $s$ 及所有 $\|W\|\le1$。从 $m_1\le2/w(0)$ 开始。若 $x$ 距 $A$ 至少 $n+1$，令 $n\ge1$，则
$$
 r_{y_i}(t)\le m_n w(tp_i)
$$
因为在 $y_i$ 处可选通往 $x$ 的边作为标记。设 $x$ 自己标记的边强度为 $p$，其余三条边至多为一。积分 (10) 并用单调性，
$$
r_x(1)\le m_n (\mathcal T_a w)(p),\qquad
(\mathcal T_a w)(p)=a\int_0^1 e^{a(3+p)(1-t)}
                      \big(3w(t)+p w(tp)\big)\,dt .
\tag{11}
$$
所以证 $\mathcal T_a w\le q w$，$q<1$，就有 $m_{n+1}\le q m_n$。保留 $tp_i$ 在这里重要，直接把邻点强度按已加满计算会得到较差的 $e^{4a}-1$。

**有理校验。** 在 (1) 下由单调性只需 $a=403/2000$。指数的自变量小于一，以八次 Taylor 多项式加 $3z^9/9!$ 上界 $e^z$。写 $w(p)=\sum_{j=0}^3 w_j p^j$。在 (11) 中积分后上界为
$$
 \sum_{n=0}^9\sum_{j=0}^3
 \frac{c_n a^{n+1}w_j j!}{(n+j+1)!}
 (3+p)^n(3+p^{j+1}),\qquad
 c_9=3,\quad c_0=\cdots=c_8=1 .
$$
把所有三次以上的 $p$ 幂换成 $p^3$。四个系数依次小于
$67184,25681,5759,970$，都小于 $0.997$ 倍的相应 $w_j$。例如下列有理运算给出完整比较。

~~~python
from fractions import Fraction
from math import comb, factorial

a = Fraction(403, 2000)
w = [67468, 25779, 5780, 973]
d = [0] * 4
for n in range(10):
    for j, v in enumerate(w):
        u = (1 if n < 9 else 3) * a**(n + 1) * v * factorial(j) / factorial(n + j + 1)
        for k in range(n + 1):
            c = u * comb(n, k) * 3**(n - k)
            d[min(k, 3)] += 3 * c
            d[min(k + j + 1, 3)] += c
assert all(x < y < Fraction(997, 1000) * z
           for x, y, z in zip(d, [67184, 25681, 5759, 970], w))
~~~

由此
$$
 r_x\le C e^{-c\operatorname{dist}(x,A)}
\tag{12}
$$
对所有 $s$ 及背景一致成立。式 (6) 还把结论传回任意物理点矩阵，因为 $S_0(P_x)$ 只涉及 $x$ 和它的紧邻，其有限 Pauli 展开系数总和至多 $C\|P_x\|$。故
$$
 \|[P_x,Y]\|\le C\|P_x\|e^{-c\operatorname{dist}(x,A)}
 \qquad (x\notin A).
\tag{13}
$$

**各向同性的数值范围。** 置 $z=4\beta$。有
$$
 4\beta\sinh\gamma=\frac{z}{\sqrt{e^z-1}}.
$$
右侧在唯一正根 $z_*=2(1-e^{-z_*})$ 处取最大值。正根唯一性由右侧减左侧严格凹、初导数为正、在二点为负得到。$z_*>1.592$，因为 $\sum_{j=0}^{10}(1.592)^j/j!>2/(2-1.592)$。最大值平方为 $z_*(2-z_*)<1.592\cdot0.408<0.806^2$，即 (1)。这部分不需要任何临界耦合的外部估计。

## 跨体积稳定与逐键读数

这里 $W$ 取一条边或一个点的算子，故下文常数不含区域面积。先记录有界支撑上两个初等的能量估计。

* 对每个固定整数 $j$，$\mathbf T^j W$ 的算子范数一致有界。事实上 $\mathbf T^{\pm1}$ 是三次局部相似作用的复合，每次横向对角因子中只有接触当前支撑的边起作用。每次竖向因子只在当前支撑内共轭。固定次后仍为固定范围，相应条件数的乘积有统一上界。对固定有界的实指数也成立，用三线定理插值，因 $\mathbf T^{it}$ 为等距作用。
* 有精确关系
$$
 M_s-I=-e^{s/2}N_s\mathbf T^{1/2},\qquad
 M_s+I=e^{-s/2}N_s\mathbf T^{-1/2}.
\tag{14}
$$
因此 $\mathbf T^j Y=M_s\mathbf T^j W$ 在 $j=0,\pm1$ 时对全体 $s$ 一致有界。取第一式处理 $s\le0$，第二式处理 $s\ge0$。并有
$$
 \|Y+\tanh(s/2)W\|\le C e^{-|s|/2}.
\tag{15}
$$

对任意远边 $f$，置 $Z'=[D_f,Y]$，$l=\operatorname{dist}(f,A)$。由 (7)、(12)，$\|Z'\|\le C e^{-c l}$。另一方面 $\|\mathbf T^{\pm1}Z'\|\le C$，因为相似作用保乘积，并且上面的固定步估计对 $D_f$ 与 $Y$ 分别适用。由三线定理，
$$
 \|\mathbf T^{\pm1/2}Z'\|\le C e^{-c l/2}.
$$
再用 (14) 和 (8) 的第一式即得
$$
 \|\partial_{J_f}Y\|\le C e^{-c l/2}
 \quad\text{对全体实 } s.
\tag{16}
$$
这一步没有用 $M_s$ 在任意输入上的算子范数界。对 $A$ 周围的球与其外的连边逐条删去时，每个中间背景仍满足 (1)，故沿路径积分 (16) 并用平面格距离计数，得到 $Y$ 的跨体积误差 $C e^{-c' r}$。完全断开后，小区域外的转移因子对 $W$ 的相似作用平凡，$M_s W$ 确实就是小区域版本张量恒等。相同方法适用于任意包含 $r$ 邻域的 $\Lambda'$，因为需要删去的边距 $A$ 至少 $r$，各距离上的总数按至多多项式增长。

最后对 $W=D_e$，物理层的对数导数为
$$
 L_e=-\psi(\log\mathbf T)W,\qquad
 \psi(z)=\frac z2\coth\frac z2,\qquad \psi(0)=1.
$$
在 $T$ 的本征基上用 $\partial T=(D_eT+TD_e)/2$ 和对数差商即可。对任意实 $z$，
$$
 \psi(z)=\frac14\int_{\mathbb R}
   \left(1-\tanh(s/2)\tanh((s+z)/2)\right)\,ds .
$$
对于 $z\ne0$，被积式乘上 $\tanh(z/2)$ 是两个双曲正切之差，积分为 $2z$。零点由直接积分核对。因此
$$
 L_e=-\frac14\int_{\mathbb R}
          (W+\tanh(s/2)Y)\,ds .
\tag{17}
$$
由 (15)，被积式有可积的一致指数尾。比较两个体积时，$|s|\le r$ 用 (16) 的跨体积结论，$|s|>r$ 用上述尾界，减小指数吸收一次幂即得 (2)。沿 $tJ$ 积分给 (3)，最近邻各项以外没有额外常数。若改为令真空能量为零，则只需另加一个体积相关标量。逐项到热力学极限时，在局部算子的交换子中标量消失。

## 输出的范围

整个证明给普通算子范数下的指数逼近，不需要先压到低能态。因而可在每个 $h_e$ 上按逐步扩大的支撑作望远镜差，将其写成支在各半径球内、范数指数下降的项。任意固定点的相互作用和中，带空间距离的任意固定多项式权仍绝对收敛。这足以使用通常的实时间 Lieb–Robinson 估计，例如 [Nachtergaele、Sims 与 Young 的一般框架](https://arxiv.org/abs/1810.02428)。它没有自行把层矩阵换成等成本的 Euclidean 随机场读数，也没有给出场论标度极限。

(8) 的微分结构只需正转移与对易的横向相互作用。定量放大在 (7) 使用了 $Z$ 的半步竖向共轭差恰为 $\sinh\gamma$ 乘一个范数一的单点算子。在圆周转子中，单点动量无界，乘以 $e^{i\theta}$ 的半步共轭差也无界。因此此处的有界标量递推不能无条件用于三维 XY。
