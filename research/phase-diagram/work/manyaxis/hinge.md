# 一次四轴交换达到平方根对数的费用

**研究推导，待复核。** 加强[多步四轴耦合](bridge.md)，使用[有限总量角势](field.md)及[有界的独立化](reflect.md#有界的独立化)。仍为三维最近邻零磁化点，$N\ge4$，$S,n,L,\delta,R,t$ 按上述两页，原零场大偶周期律为 $\mu$。最重要的变化是把事件概率的要求和 $\log(1/\delta)$ 的要求分开。

## 结论

有 $a,c,C>0$ 只读 $N,\beta$，若
$$
          t^2\ge C L(1+\log(1/\delta)),\qquad
                         \nu\le e^D\mu,\quad D\le R^a ,
$$
则 $\nu,\nu K_W$ 存在保持全部保留坐标相同的耦合使
$$
                 \boxed{\quad
                 \Pr\{c_\delta(s,s')>R\}\le e^{-R^a}.
                        \quad}                                     \tag{1}
$$
反向亦然，允许另取耦合。若 $D(\nu\Vert\mu)\le D$，右边可改为 $C(D+1)R^{-a}$。对任一确定序列的 $m$ 次重采，只须把第一个条件改为
$$
                   t^2\ge C L(1+\log(m/\delta)).
$$
放大 $C$ 并缩小 $a$ 后两端仍满足同一 (1)。特别 $m$ 有界、$\delta$ 固定时可取 $R=\exp(C'\sqrt{\log(en)})$，而 $D$ 也可以是 $\exp(C''\sqrt{\log(en)})$，$C'$ 给足即可。

## 条件表和一份测试

设 $W=P\oplus Q$，两者二维。按[多步耦合](bridge.md#给定保留表的集中)给定保留表，条件律记为 $\lambda$，$x_i=|\Pi_Ps_i|^2/t_i$ 为激活块内的平面平方长度，$t_i=|\Pi_Ws_i|^2$。取[稀少热点 (1)](field.md#结论)在 $S$ 及其全部邻点上、$b=1$ 的好表事件 $\mathcal H$。加厚点集只将 $L$ 改为 $L+O(1)$。该事件可按该页的残余荷判据取，只读 $r_i=\sqrt{t_i x_i}$ 全表。用 $a_0,c_0$ 记该页常数，$v=\exp(-c_0t^2/L)$。除去原律概率至多 $e^{-R^{a_0}/2}$ 的保留表，可固定
$$
                           \lambda(\mathcal H^c)
                                             \le e^{-R^{a_0}/2}.
$$

取 $0\le f\le1$，只读 $S$ 的对数半径 $\ell_i=\log r_i$，逐点同向单调且 Lipschitz，满足
$$
                    \max_i|f_i|\le1/R,\qquad
                         \sum_i|f_i|\le1/\delta .
$$
沿用[有界辅助边变量](reflect.md#有界的独立化)在条件四轴图上扩张，边变量记为 $z$。写 $F(z)=E[f\mid z]$。条件于 $z$ 是单点独立模型，由该页的一维 Poincaré 对 $e^{sf/2}$ 逐次平分，得到
$$
              \Pr\{|f-F|>1/8\}\le C e^{-c\sqrt{R\delta}}.            \tag{2}
$$
确实 $\sum_i f_i^2\le1/(R\delta)$，在 $|s|\le c\sqrt{R\delta}$ 时
$\operatorname{Var}(e^{sf/2}\mid z)
          \le C s^2 E[e^{sf}\mid z]/(R\delta)$。
按[指数平分](bridge.md#给定保留表的集中)积分即可。

## 共同角速度的指数矩

令 $D_*$ 是激活块内同时转动两对轴的导数。由[对角项平滑](reflect.md#只平滑对角项)，
$$
 D_*F(z)=E\left[\sum_i f_i \bar b_i\ \middle|\ z\right],\qquad
 \bar b_i=E[b_i\mid z,x],\qquad
 b_i=\sqrt{(1-x_i)/x_i}\cos(\theta_i-\phi_i)
$$
其中 $\theta_i,\phi_i$ 分别为两张平面的角，$|\bar b_i|\le C$ 一致成立。这里用 $x$ 表整张表。下面给 $q=R^\epsilon$，$\epsilon>0$ 足够小。由 Jensen，估计 $\lambda e^{\pm qD_*F}$ 只需估计 $\sum_i f_i\bar b_i$ 的指数矩，坏表贡献至多
$\exp(Cq/\delta-R^{a_0}/2)$。

给定一份在 $\mathcal H$ 内的 $x$，各 $f_i$ 都已确定。将 $S$ 分成固定数目的独立集，用 Hölder 逐个估计，$q$ 只多固定因子。固定其中一个 $I$，令 $y_i$ 表带符号的 $q f_i$，允许上述固定因子。由于 $|y_i|\le Cq/R$，
$$
 \begin{aligned}
 E\!\left[e^{\sum_{i\in I} y_i\bar b_i}\mid x\right]
 &\le \exp\left(C\sum_{i\in I}y_i^2\right)
               E\!\left[\prod_{i\in I}(1+y_i\bar b_i)\mid x\right]\\
 &=\exp\left(C\sum_{i\in I}y_i^2\right)
               E\!\left[\prod_{i\in I}(1+y_i b_i)\mid x\right].
 \end{aligned}                                                       \tag{3}
$$
首式用 $e^h\le(1+h)e^{C h^2}$ 于 $|h|\le1/2$。末式由给定 $z,x$ 的各点独立性，因每点只出现一次。这就是不在 $1/\sqrt{x_i}$ 上直接取高矩的原因。

回到给定 $x$ 的真实两圆周律，先固定全部 $\phi$。写 $J'_{ij}=\beta\sqrt{t_it_j}$ 于普通邻边，
$H_i=\sum_{j\sim i}J'_{ij}\sqrt{x_j}\,e^{\mathrm i\theta_j}$。对 $i\in I$ 的 $\theta_i$ 积分，密度的局部因子变为
$$
 \begin{aligned}
 B_i&=\sum_{k\ge0}\frac{(x_i |H_i|^2/4)^k}{(k!)^2},\\
 \int (1+y_i b_i)e^{\sqrt{x_i}\operatorname{Re}(e^{-\mathrm i\theta_i}H_i)}
                                \frac{d\theta_i}{2\pi}
   &= B_i+\frac{y_i\sqrt{1-x_i}}2
              \operatorname{Re}(e^{-\mathrm i\phi_i}H_i)
                \sum_{k\ge0}\frac{(x_i|H_i|^2/4)^k}{k!(k+1)!}.
 \end{aligned}
$$
第一行是没有 $y_i$ 时的因子。按其余 $\theta$ 的 Fourier 系数取绝对值，第二行逐项受
$$
      B_i\left(1+\frac{|y_i|}2
                      \sum_{j\sim i}J'_{ij}\sqrt{x_j}\cos\theta_j\right)
$$
上盖，因为 $|H_i|^2$ 的 Fourier 系数全非负。$I$ 内无普通边，故可同时作这些积分。余下普通作用也有非负 Fourier 系数。相乘再取常数项后，括号因 $Cq/R$ 小而处处为正，可直接用指数上估。把 $\theta_i$ 补回后得到
$$
           E\!\left[\prod_{i\in I}(1+y_i b_i)\mid x\right]
                \le\left\langle e^{\sum_j w_j\cos\theta_j}
                                                    \right\rangle_0,
       \qquad
          \sum_j w_j\le Cq/\delta,\quad
          \max_j w_j\le Cq/R,\quad w_j\ge0 .
$$
这里右边是**给定原始半径** $r$ 的完整第一圆周。所用 $w_j$ 可随 $x$、保留表及 $f$ 改变。只须 $\epsilon$ 小、结论里的 $C$ 充分大，便有 $Cq/\delta\le R^{a_0}$。由[加权角平均 (4)](field.md#加权角平均)，经 (3) 和 Hölder 后，
$$
           E e^{\pm q D_*F}
              \le \exp\left[Cq\left(
                 \frac{q}{R\delta}+\frac v\delta+R^{-2/3}\right)\right]
                                +\exp(Cq/\delta-R^{a_0}/2).
$$
放大结论中的 $C$ 可将右边压至 $e^{q/100}$。

## 反向事件同时发生

令 $U$ 为前述共同转动至 $\pi/2$。在整条转角上用 Jensen 及旋转不变性，再用指数 Markov，
$$
                  \Pr\{|F(Uz)-F(z)|>1/4\}\le C e^{-c q}.
$$
合并两端的 (2)，得到
$$
                   \Pr\{|f(Us)-f(s)|>1/2\}\le e^{-R^{a_1}}           \tag{4}
$$
其中 $a_1>0$。这一估计统一适用在好保留表内选取的任一合格测试。

设两组对数半径事件 $A,B$ 之间的 $c_\delta$ 逐对大于 $R$。使用以下有向距离，避免导数上界多付 $\log n$，
$$
      d(y,y')=\inf\left\{\rho\ge0:
          \sum_{i\in S}(y_i-y'_i-\rho\delta)_+\le\rho R\right\}.
$$
由正部次可加得到三角式。只动一处的变化至多为改变量除以 $R$，所有坐标同时移动的变化至多为最大改变量除以 $\delta$。取
$f(\ell)=\min(1,\inf_{a\in A}d(\ell(a),\ell))$，则 $f$ 递减且满足所需两个导数界。在 $A$ 上 $f=0$，在 $B$ 上 $f=1$。

给定保留表后 $x$ 有格条件。事件 $\{f(s)=0\}$ 与 $\{f(Us)=1\}$ 都随 $x$ 增加，因为后者读 $1-x$。故由 FKG 和 (4)，
$$
                   \lambda(A)\lambda(B)
                       \le\Pr\{f(s)=0,\ f(Us)=1\}
                       \le e^{-R^{a_1}} .
$$
像[集中到耦合](bridge.md#从集中到耦合)那样按保留表应用闭关系耦合，密度上界取 $e^D$，$D\le R^{a_1}/8$ 即可。若只有熵界，就在对数密度大于 $R^{a_1}/16$ 处先截断。最后[连续多步](bridge.md#连续多步)把 $R,\delta$ 同时除以 $m$，在给定条件下 $\log(R/m)\ge t/2$，合并例外后缩小 $a$ 即证 (1)。

以上不要求每步独立使用原热浴的条件随机数。所构造的是保持各时刻边缘的有向耦合，尚未使多个序列最终的保留表自动相同。
