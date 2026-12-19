# 中层条件下的角曲率损失与回返

本页在同一幅随机图上表示平板压强差和两倍长度的角曲率损失。一个读数是左端逐标号平方和，另一个是其和在给定中层角后的方差。对二进长度块比较时，分母中只需双对数的平方以上增益，原因是角曲率损失本身可沿尺度求和。这里没有证明该增益。

## 一幅条件图

取横截面 $B_R$，面积 $M$。柱长 $2r$，$r\ge2$，两端都有整层横边和同强度 $u>0$ 的逐点纵场。记中层角为 $\varphi$。在这个对称柱中先按 Gibbs 律抽取 $\varphi$，再只看左半柱。左端层记为 $L$，中层为 $H$。在左半柱上以 $+$ 表示 $H$ 全固定为零角，以 $\varphi$ 表示固定到指定角。横边在 $H$ 上计半权，对条件期望无影响。记 $m_i=\langle X_i\rangle$，$K_{ij}=\langle Y_iY_j\rangle$，其中 $X=\cos\theta,Y=\sin\theta$。在对称柱中的期望用上标 $\mathrm{sym}$。令
$$
 T_r(u)=-\left.\partial_\theta^2\log Z^{r,+}_{u,\theta}\right|_{\theta=0},
 \qquad
 T_{2r}(u,u)=-\left.\partial_\theta^2\log Z^{2r,\mathrm{sym}}_{u,\theta}\right|_{\theta=0}.
$$
两个角导数都只转动左端场。有限截面全固定时的总曲率记为 $t_r$，见[平板](../large-charge/slab.md)。

取两份独立的半柱角 $\theta=\alpha-\delta$、$\theta'=\alpha+\delta$，分别服从 $+$ 和 $\varphi$ 条件。内点用环面满射换元，$H$ 处直接取 $\alpha=\delta=\varphi/2$。不计 $H$ 内的定值因子，指数为
$$
 2\sum_e J_e\cos\nabla_e\alpha\cos\nabla_e\delta
  +2u\sum_{i\in L}\cos\alpha_i\cos\delta_i.
$$
按原边和左场次数 $l_e,l_i$ 展开，外系数为
$$
 w_l=\prod_e(2J_e)^{l_e}/l_e!\ \prod_{i\in L}(2u)^{l_i}/l_i!.
$$
固定次数，单角层积分写作
$$
 U_l(\varphi)=\int_{\alpha_H=\varphi/2}\prod_e(\cos\nabla_e\alpha)^{l_e}
       \prod_{i\in L}(\cos\alpha_i)^{l_i}\,d\alpha.
$$
左层的每个场副本用一个标号 $a$ 表示。将它的余弦改为正弦得到 $V_{l,a}(\varphi)$。给定 $\varphi$，按 $w_l U_l(\varphi)^2$ 归一化抽取 $l$，定义
$$
 \xi_a=V_{l,a}(\varphi)/U_l(\varphi),\qquad
 \xi_i=\sum_{a\in i}\xi_a,\qquad Q=\sum_i\xi_i .
$$
各 $\xi_a$ 是实数，可以变号。更换 $\varphi$ 代表元只给分子分母同样的符号。

有一点与[右端无场的配对](return.md#右端的颜色子集)不同，这里使用比值需要排除零分母。若有一个积分内点的总次数为奇，两种积分同时为零。所有积分点均为偶度时，$U_l(0)>0$，因为逐边选余弦坐标即有严格正贡献，其他单项式用圆周偶矩全部非负。因此非平凡的 $U_l$ 是非零的三角多项式，零集为 Haar 零集。给定有限 $R,r,u$，中层边缘有密度，且次数可数，所以余下的分母几乎处处合法。各次展开又都可用指数级数及其有限阶导数绝对控制。

## 两种平方量

沿用 $\mathbb E$ 表示对中层角和条件次数的联合平均。则
$$
 \boxed{\begin{aligned}
 \mathbb E\sum_a \xi_a^2
   &= u\sum_{i\in L}(m_i^+-m_i^{\mathrm{sym}}),\\
 \mathbb E Q^2 &=T_r(u)-T_{2r}(u,u),\\
 \mathbb E\big[\mathbb E(Q\mid\varphi)^2\big]&=T_{2r}(u,u),\\
 \mathbb E\operatorname{Var}(Q\mid\varphi)&=T_r(u)-2T_{2r}(u,u).
 \end{aligned}}                                                        \tag{1}
$$
具体地，逐个标号插入，如[转角公式](return.md#右端转角与同一振幅)，给
$$
 \begin{aligned}
 \mathbb E\Big(\sum_{a\in i}\xi_a^2\ \Big|\ \varphi\Big)
   &=u(m_i^+-m_i^\varphi),\\
 \mathbb E(\xi_i\mid\varphi)&=u\langle Y_i\rangle_\varphi,\\
 \mathbb E(\xi_i\xi_k\mid\varphi)
   &=\mathbf1_{i=k}u(m_i^+-m_i^\varphi)+u^2(K_{ik}^\varphi-K_{ik}^+).
 \end{aligned}                                                        \tag{2}
$$
第一式是两层同一标号的 $2u\sin\alpha_i\sin\delta_i$，第二式是单层标号的 $2u\sin\alpha_i\cos\delta_i$，第三式另计两层不同标号。取平均后第三式关于 $i,k$ 求和就是左端角曲率之差。给定中层，两边条件独立且经反射同律。设 $\bar k$ 是 $k$ 的镜像，故条件均值的乘积平均为
$$
 \mathbb E\big[\mathbb E(\xi_i\mid\varphi)
                 \mathbb E(\xi_k\mid\varphi)\big]
     =u^2 K^{\mathrm{sym}}_{i\bar k}.
$$
对 $i,k$ 求和即为 $T_{2r}(u,u)$，因为转动两端场相同角度无代价。这证明 (1)。特别地，(2) 的末式取平均后扣掉上式所得的矩阵半正定，但目前没有要求也没有证明它逐元非负。

## 尺度求和

记 $D_r$ 为有限截面的剩余对数配分，$d_r,\Pi_r,s_r$ 分别为[单温平板](../large-charge/slab.md)的每面积剩余压强、深度差和扭角曲率。对固定 $n\ge2$，取
$$
 \begin{aligned}
 P_n&=\lim_{R\to\infty}\frac1M\sum_{r=n}^{2n-1}
       \int_\beta^\infty \mathbb E\sum_a \xi_a^2\,\frac{du}u,\\
 Q_n&=\limsup_{R\to\infty}\frac1M\sum_{r=n}^{2n-1}
       \int_\beta^\infty \mathbb E\operatorname{Var}(Q\mid\varphi)\,
                              \frac{\beta\,du}{u^2}.
 \end{aligned}
$$
两个积分的权重不同。在一个给定的 $r$ 上，第一行的积分等于
$$
 D_r-D_{r+1}-\tfrac12(D_{2r}-D_{2r+2}).
$$
事实上 (1) 的第一行除 $u$ 是 $\log Z^{r,+}_u-\tfrac12\log Z^{2r,\mathrm{sym}}_u$ 对 $u$ 的导数。下端 $u=\beta$ 相当于多接一个固定端层，对称柱则两端分别接一层。上端 $u\to\infty$ 的场归一化常数完全抵消。层内边的固定因子、首值和首向量也在这一差中抵消，可直接代入 $D_r=\log[K^r(\mathbf0,\mathbf0)/(\lambda_0^r\psi_0(\mathbf0)^2)]$。于是写
$$
 B_n=d_n-d_{2n},\qquad A_n=\sum_{r=n}^{2n-1}s_r,
$$
有
$$
 \boxed{\quad P_n=B_n-\tfrac12 B_{2n},\qquad
       0\le Q_n\le A_n-A_{2n}+2s_{2n}.\quad}                         \tag{3}
$$
第二步用 $T_r(u)\le t_r$、$T_{2r}(u,u)\ge t_{2r+2}$，二者来自端场单调性。对 $r$ 求和后，$2\sum_{r=n}^{2n-1}s_{2r+2}$ 至少是 $A_{2n}-2s_{2n}$，由 $s_r$ 递减即得。这里第二项可以保留独立权 $\beta/u^2$，无需任何场强的一致可积性结论。因 $2s_{2r}\le s_r$，有
$$
 A_{2n}\le A_n,\qquad a_{2n}/2\le A_n\le a_n,\qquad a_n=n s_n.
$$
故当 $\rho=0$，每个二进 $n$ 都有 $\sum_{j\ge0}Q_{2^j n}\le A_n+C_\beta/n$。

## 只需双对数增益的判据

设 $\rho=0$，$x_n=n^2s_n$。固定 $0<\eta<1$，对全部充分大的二进 $n$ 考察条件
$$
 \boxed{\qquad
 P_n\le \frac{C Q_n}{n(\log\log n)^{2+\eta}}+
            \frac{C(1+x_n^{1-\eta})}{n^2} .\qquad}                   \tag{4}
$$
这与 $\sup_n x_n<\infty$ 等价。正向的意义在于只在 $P_n$ 明显大于第二项的块上，才要求**和的条件方差**相对于**逐标号平方和**有增益。反向由 $P_n\le d_n\le 2\log(2)s_n$ 立即成立。

为证正向，对 $n=2^j$ 写 $\epsilon_j=(\log j)^{-2-\eta}$。设 $x_n$ 无界。依 (3)
$$
 B_n=\sum_{k\ge0}2^{-k}P_{2^k n}.
$$
由于 $a_{2^k n}\le a_n$ 和 $x_{2^k n}\le 2^k x_n$，由 (4) 得
$$
 n B_n\le C\epsilon_j\sum_{k\ge0}4^{-k}
    \left[A_{2^k n}-A_{2^{k+1}n}+2s_{2^{k+1}n}\right]
     +C(1+x_n^{1-\eta})/n .                                        \tag{5}
$$
对严格纪录 $x_n$，将 (5) 用于 $m=n/16,n/8,n/4,n/2$。此时 $a_m\le16a_n$ 且 $x_m\le x_n$，故
$$
 e_n=\frac{d_{n/16}-d_n}{s_n}
 \le C\left[\epsilon_j+x_n^{-1}+x_n^{-\eta}\right].
$$
因假定纪录无界，这沿纪录趋于零。由[临界纪录判据](../large-charge/record.md#从一项小损失传到下一项)，从某项起每个二进长度都是纪录，$x_{2n}/x_n\to2$，$a_{2n}/a_n\to1$。尤其 $x_{2^j}\ge c(8/5)^j$，$A_{2^j}\asymp a_{2^j}$。

下面把 (5) 留下的望远镜差真正用掉。令
$$
 b_j=1-a_{2^{j+1}}/a_{2^j},\qquad q_j=1-A_{2^{j+1}}/A_{2^j}.
$$
二者都在 $[0,1]$ 中。仍在上面四个尺度求和，利用 $A_{2^l}\le C a_n$ 对 $l\ge j-4$ 成立以及 $s_{2^l}=a_{2^l}/2^l$，得到某个 $c_1>0$ 使
$$
 e_{2^j}\le C\epsilon_j\sum_{l\ge j-4}4^{-(l-j)_+}q_l+C e^{-c_1j}.    \tag{6}
$$
取 $\Phi(u)=u(1+\log_+(1/u))^2$，$\Phi(0)=0$。在 $u\ge j^{-3}$ 时有 $\Phi(u)\le C(\log j)^2u$，更小时用 $\Phi(u)\le Cj^{-2}$。故对任意充分大的 $J$ 和 $m\ge J$，
$$
 \sum_{j=J}^m\Phi(e_{2^j})
 \le C+C(\log J)^{-\eta}\sum_{l=J}^m q_l .                         \tag{7}
$$
右侧截断时，$l<J$ 只有四个指标，$l>m$ 由几何尾控制。另一方面
$$
 \sum_{l=J}^m q_l\le\log(A_{2^J}/A_{2^{m+1}})
 \le C+\log(a_{2^J}/a_{2^{m+2}})\le C+2\sum_{j=J}^m b_j
$$
因为 $b_j\to0$。由[纪录判据的解析收缩 (6)](../large-charge/record.md#解析比较只损失相对量的对数)，其非负读数 $U_n/x_n$ 支配 $b_j$ 并满足收缩率 $3/4$、误差 $C\Phi(e_n)$。几何求和即得
$$
 \sum_{j=J}^m b_j\le C+C\sum_{j=J}^m\Phi(e_{2^j}).
$$
与 (7) 合并，取 $J$ 充分大以吸收末项，得 $\sum_j b_j<\infty$，与 $a_n\to0$ 矛盾。这就证明了判据。

上面的证明也允许将 (4) 第一项的系数 $C(\log\log n)^{-2-\eta}$ 换成任意 $o((\log\log n)^{-2})$。这里缺的是在临界柱上对这些**同一重数的带符号标号**证明这样的比较。只由某一层角后的方差非负，或者把所有标号都当作同号，均不能推出 (4)。

## 条件图的 Fisher 信息和有限角

固定 $r,u$ 以及横截面。写 $F(\varphi)$ 为给定中层角 $\varphi$ 的半柱配分，暂不计 $H$ 内的横边。用不带共轭的乘积记
$$
 V(\varphi)_l=\sqrt{w_l}U_l(\varphi).
$$
任意实中层角 $\varphi,\psi$ 都有
$$
 \sum_l V(\varphi)_l V(\psi)_l
     =F((\varphi-\psi)/2) F((\varphi+\psi)/2).                       \tag{8}
$$
在两角积分中分别取 $\alpha_H=\varphi/2,\delta_H=\psi/2$，再换回原变量即得。各角须取实代表，左侧在改变单个代表元时也会有相应的符号。设 $\Psi(\varphi)=V(\varphi)/\sqrt{F(0)F(\varphi)}$，它在实角上是单位向量。以 $\partial$ 表示中层全部角同增的方向导数。因转动所有左腿等价于把所有右端角反向转同一角，$\partial U_l=-\tfrac12\sum_a V_{l,a}$。于是
$$
 4\|\partial \Psi(\varphi)\|^2=\operatorname{Var}(Q\mid\varphi).
                                                                        \tag{9}
$$
条件次数律 $p_l(\varphi)=\Psi(\varphi)_l^2$ 的对数导数为 $-Q+\mathbb E(Q\mid\varphi)$。故 (9) 正是转动给定中层时，次数律的 Fisher 信息。与 (1) 同样，忽略非平凡 $U_l$ 的零集即可。

还有相应的有限虚角恒等式。写 $F(\mathrm i a)$ 时表示一致虚角，各根变量都允许复延拓。设
$$
 Z_2(2\mathrm i a)=\int e^{U_H(\varphi)}
                      |F(\varphi+\mathrm i a)|^2\,d\varphi,
$$
其中 $U_H$ 是中层全部横边指数。这是对称柱的左、右两端场相对转动 $2\mathrm i a$ 的配分函数。先对实的相反端角用条件独立性，再对共同参数作解析延拓即可。令 $\varphi$ 仍按未转角的对称柱边缘抽取，定义单位复向量
$$
 z_l(\varphi,a)=\frac{V(\varphi+\mathrm i a)_l}
                        {\sqrt{F(\mathrm i a)F(\varphi)}} .
$$
单位性来自 (8) 中两组角互为复共轭。再取两组复角相同，得
$$
 \boxed{\quad
 1-\frac{Z_2(2\mathrm i a)}{Z_2(0)}
     \left(\frac{F(0)}{F(\mathrm i a)}\right)^2
 =\frac12\mathbb E_{\varphi}
      \sum_{l,k}|z_l\bar z_k-z_k\bar z_l|^2 .\quad}                   \tag{10}
$$
事实上实中层边缘正比于 $e^{U_H} F(\varphi)^2$，将 $|\sum_l z_l^2|^2$ 代回便可。所有复角展开在紧集上由有界度的指数级数支配，$F(\mathrm i a)$ 因整数流权非负而严格为正。左侧在 $a=0$ 的二次项系数正是 $T_r(u)-2T_{2r}(u,u)$，与 (9) 相符。若两端均取全固定极限，这就是[解析纪录比较](../large-charge/record.md)的同一个虚角损失在有限截面上的指数形式。尚未由有限角直接反控其二次项。

还可以同时取所有虚角。写
$$
 f(a)=F(\mathrm i a)/F(0),\qquad
 R(a)=\frac{Z_2(2\mathrm i a)}{Z_2(0) f(a)^2},\qquad
 s=(a+b)/2,\quad t=(a-b)/2 .
$$
则有限截面的实对称核
$$
 \boxed{\qquad
 W(a,b)=\frac{f(s)^2 f(t)^2}{f(a)f(b)}[R(t)-R(s)]
 \quad\text{在整个实轴上半正定。}\qquad}                               \tag{11}
$$
在 (10) 的右边将 $a$ 的向量与 $b$ 的向量作内积即可。具体地，把 $z(\varphi,a)$ 记为 $z_a$，内积等于
$$
 \mathbb E_{\varphi}\left(
 |\langle z_a,z_b\rangle|^2-|\langle z_a,\bar z_b\rangle|^2
 \right).
$$
第一项的分子由 (8) 给出 $F(\mathrm i s)^2|F(\varphi+\mathrm i t)|^2$，第二项交换 $s,t$，即得 (11)。例如取 $b\to0$ 并用 $W(b,b)/b^2\to T_r(u)-2T_{2r}(u,u)$，有
$$
 \frac{f(a/2)^8}{f(a)^2}R'(a/2)^2
 \le [1-R(a)]\,[T_r(u)-2T_{2r}(u,u)] .
$$
其中前面的比值可随截面面积增长而很小，不可直接在面积极限中取消。
