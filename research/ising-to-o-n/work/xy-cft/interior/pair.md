# 按互相有隙的报告对分解整字中心

**固定共形聚点上的推导，待复核。** 使用[零次谱隙 P59](../pruning/refill.md)、[多道空环 M72](../modulus/harmonic.md)和[有限角表 I53](guard.md)。将一个整字 $U$ 拆成若干站 $U_j$，每站可紧贴一只其它字 $Y_j$。要保持全部 $Y_j$ 的中心。其它站与这一对之间的空隙用于换律。最后的零边缘误差只在总变差计费。

## 量词

取 $K\ge 2+\log N$。有固定数目 $d$ 对完整报告 $(U_j,Y_j)$，$U=(U_1,\ldots,U_d)$，$Y=(Y_1,\ldots,Y_d)$。所有报告给定真磁场后用独立私有数。$U_j,Y_j$ 可有相同物理支撑，也可不同。每个 $Y_j$ 用[正底光滑表](switch.md)或 I53 末节的 $G_N^\sharp$，位置、细坐标数与半径的上界皆为 $N$ 的固定幂。$G_N^\sharp$ 的细坐标分箱后按该文最后的选择混入独立的小概率均匀字，保留附加 $T$ 的精确边缘。各 $U_j$ 可为任意其它本地报告。

假设各对的支撑按欧氏半径排成 $l+1$ 段，每一段仅属一对，一对允许出现在很多段。相邻段间有完整的对数空环，宽度至少 $K^{-C_0}$，$l\le K^{C_0}$。可取 $C_0\ge1$。本页不要求同一对内的两个字有正距。各对合起来的真实律为 $q$，保持对内相依的积律记为
$$
                 \mu=\bigotimes_{j=1}^d q_{U_j,Y_j}.
$$
对有号质量用 $\pi_X$ 表**忘掉**字 $X$，$\|\cdot\|_1$ 表绝对质量的积分，$\|F\|_{t,q}$ 表相对 $q$ 的密度的 $t$ 阶范数。

设 $\|F\|_{t,q}=B<\infty$，$1<t<\infty$，并且
$$
                    \pi_U F=0,\qquad
                 \pi_{Y_i}F=0\quad(1\le i\le d).
$$
给定 $1<p<t$ 和 $A>0$，存在常数 $C$ 和同一表上的有号质量 $F_1,\ldots,F_d$，使
$$
 \boxed{\begin{aligned}
          \left\|F-\sum_j F_j\right\|_{p,q}&\le B e^{-K^A},\\
           \sum_j\left(\|\pi_{U_j}F_j\|_1+
                         \sum_i\|\pi_{Y_i}F_j\|_1\right)
                              &\le B e^{-K^A},\\
                    \sum_j\|F_j\|_{t,q}&\le B e^{K^C}.
 \end{aligned}}                                                     \tag{1}
$$
尤其每一项均可指定一站整体消去，且其它 $Y_i$ 的零边缘也保留到小误差。各站可含许多远离的薄壳。本页不把一站继续拆到单格，也未给第二行比一阶更高的矩。以下令 $B=1$，零输入取零。

## 每一对上的右逆

暂取一对 $U_j,Y_j$，省略下标。令
$$
             D f=E_q[E_q[f(Y)\mid U]\mid Y] .
$$
它保常数，二阶正半定自伴，且
$$
      \langle f,(1-D)f\rangle
           =E\operatorname{Var}(f(Y)\mid U)
              \ge E\operatorname{Var}(f(Y)\mid\Phi).
$$
不等式用 $U,Y$ 在给定真磁场后条件独立。因此 P59 即给多项式谱隙，不需要 $Y$ 与 $U$ 有隙或属于同一张表。

说明 $G_N^\sharp$ 的多项式版本。整字概率 $p_\Phi(y)$ 对每个可能的 $y$ 至少为 $e^{-N^{C_1}}$。确实附带的每一枚 $T$ 有固定正底，且可以把原高斯表的所有细箱号各自混入负幂概率的均匀值。强度格、噪声格和过渡窗的参数均为多项式。沿共同平移方向 $P$，由分箱与私有后处理的条件 Jensen，
$$
       \sum_y p_\Phi(y) |P\log p_\Phi(y)|^2\le W(\Phi),
       \qquad E\exp(N^{-C_2}W)\le e^{N^{C_2}} .
$$
这里 $W$ 可取固定倍的全部高斯均值导数平方和，对有界高度参数先取上界。均值导数为光滑磁窗，窗的支撑与上确界为多项式，由 Wick 上盖每个都有逆多项式系数的小正平方指数矩。多项式个坐标合用 Hölder 即得。按 P59 的[两份整字估计](../pruning/refill.md#把长波变化交给私有噪声)，给定两份同域 $Y$ 的值以后 $E[W\mid Y,Y']\le N^C$，此处 $Y'$ 与 $Y$ 给定真场后独立。故若 $\bar f=\sum_y p_\Phi(y) f(y)$，
$$
                E|P\bar f|^2
                     \le N^C E\operatorname{Var}(f(Y)\mid\Phi).
$$
平移 $N^{C'}$ 后的去相关只需全部真窗在多项式半径内，P59 的证明给出所需谱隙 $\ge N^{-C}$。这一段也可直接结合[三表的平移矩](../pruning/conditional.md#三组报告)，但这里保留分箱正底以便得到整字的同阶结论。

令 $1<r\le2$。给 $Y$ 上的零总质量 $\lambda=f q_Y$，在 $L^r(q_Y)$ 内取
$$
 g=\sum_{m\ge0}D^m f,\qquad
       s\lambda=(g(Y)-E[g(Y)\mid U])q_{U,Y}.
$$
于是
$$
  \pi_U s\lambda=\lambda,\qquad
  \pi_Y s\lambda=0,\qquad
       \|s\lambda\|_{r,q_{U,Y}}
             \le C N^C(r-1)^{-1}\|\lambda\|_{r,q_Y}.             \tag{2}
$$
确实 $D^m-\mathbf1 E$ 在一阶至多二，二阶至多 $e^{-m/N^C}$，在 $r$ 阶按比例 $2(1-1/r)$ 插值并求和。构造只在这一对上使用，故也可在其它对的每一份固定值上逐纤维使用。

## 只在略高于一的矩做分解

令 $\nu$ 为各个径向段的边缘积，$k_0=dq/d\nu$，$a_j$ 为第 $j$ 对的真实边缘相对该对内部各段积的密度，
$$
                    a=\prod_j a_j,\qquad k=dq/d\mu=k_0/a .
$$
$k$ 在 $\mu$ 下定义即可。$q\ll\mu$ 是因为 $q\ll\nu$ 且 $q(a_j=0)=0$。无空环时若只有一对有读数可直接用 $k=1$，下文取 $l\ge1$。由[M72 (6)](../modulus/harmonic.md#多道空环及已有叶)，
$$
 E_\nu k_0^{1+1/l}\le e^{K^{C_3}},\qquad
                    E_\nu a^{1+1/l}\le e^{K^{C_3}} .
$$
第二项对每个边缘用 Jensen，再对各对乘积。对 $0<\rho\le 1/(2l)$ 且 $2d\rho\le1$，
$$
      E_\mu k^{1+\rho}
          = E_q k^\rho
          \le (E_q k_0^{2\rho})^{1/2}
                   \prod_j (E_q a_j^{-2d\rho})^{1/(2d)}
          \le e^{K^{C_3}} .                                       \tag{3}
$$
末步用 $E_q a_j^{-1}\le1$，因为这一个倒数恰在自己的真实边缘下积分。不能把 $\nu$ 下的平方根对数尾误用为任意负次矩。

反向只需在 $\mu$ 下计费。将 $a>e^{u/2}$ 用正矩去掉，对 $k_0<e^{-u/2}$ 用 M72 同式和 Hölder，得到
$$
       \mu(k<e^{-u})\le
                 \exp(K^{C_4}-K^{-C_4}\sqrt u)
                      \qquad(u\ge K^{C_4}).                        \tag{4}
$$
常数依赖 $d,C_0$。取 $\rho=(4d(l+1))^{-1}$，再取
$r=1+c_t\rho$，使 $1<r<t,\ (r-1)t/(t-r)\le\rho$。由 (3) 和 Hölder，
$$
       \|F\|_{r,\mu}^r
            = E_q\!\left[\left|\frac{dF}{dq}\right|^r k^{r-1}\right]
            \le e^{K^{C_3}} .
$$
故 (2) 需要的 $(r-1)^{-1}$ 只有 $K$ 的固定幂。没有要求两组交替多道空环时仍有固定高阶的密度矩。

在每个 $\pi_{Y_i}=0$ 的共同子空间上，记 $H_j=s_j\pi_{U_j}$，右逆都取自 (2)。对 $s_j$ 的输入，逐其它对取值后总质量为零，由 $\pi_{Y_j}=0$ 即知。$H_j$ 保留全部 $\pi_{Y_i}=0$，并且 $\pi_{U_j}H_j=\pi_{U_j}$。不同对的算子交换，在 $\mu$ 下直接用 Fubini 即可。由于 $\pi_U F=0$，有
$$
 \begin{gathered}
       \prod_j H_j F=(\prod_j s_j)\pi_U F=0,\\
       G_j=(1-H_j)\prod_{i<j}H_i F,\qquad
              \sum_j G_j=F,\qquad
              \pi_{U_j}G_j=\pi_{Y_i}G_j=0\quad(\forall i),\\
                   \sum_j\|G_j\|_{r,\mu}\le e^{K^{C_5}} .
 \end{gathered}                                                     \tag{5}
$$
若需要显式定义在全部质量上的乘积，可在 (2) 前对 $\lambda$ 减去总质量乘 $q_Y$，不影响上面各式。$K\ge\log N$ 吸收所有多项式倍数。

## 共用同一个截断

写 $g_j=dG_j/d\mu$。取 $u=K^{C_6}$，令
$$
          E=\{ k\ge e^{-u},\ \max_j |g_j|\le e^u\},\qquad
                                F_j=\mathbf1_E G_j .
$$
给定任意固定 $A'>0$，取 $C_6$ 充分大，由 (4)、(5) 和 $r-1\ge c K^{-C_0}$ 得
$$
  \mu(E^c)\le e^{-K^{A'}},\qquad
       \sum_j\|G_j-F_j\|_1\le e^{K^{C_5}}\mu(E^c)^{1-1/r},\qquad
       q(E^c)\le e^{K^{C_3}}\mu(E^c)^{\rho/(1+\rho)} .
$$
第一项可使后两项同时小于任一预定的 $e^{-K^B}$。取 $A'$ 大到足以支付 (1) 的全部余量。每个 $F_j$ 相对 $q$ 的密度至多 $e^{2u}$，所有指定零边缘的误差由第二项控制。由于各项用**同一个** $E$，(5) 给
$$
                F-\sum_j F_j=\mathbf1_{E^c}F ,
$$
略低的 $p$ 阶由 $q(E^c)^{1/p-1/t}$ 支付。由此得 (1)。若对各项分开截断，最后这个恒等式一般不成立。

应用时若 $U_j$ 与 $Y_j$ 之外仍有额外读数，必须另验把它们补回时各指定零边缘是否保持。本页的代数只在列出的对上进行。

## 每一整字都可标出一站

还可取至多 $K^{C_0}$ 对，要求两方都有上面 $Y_j$ 的平移与正底条件。把这些对中的全部单字任意分成固定数目 $h$ 个非空组 $V_1,\ldots,V_h$。每个大字 $V_i$ 是其组中各单字的合取。两组可以在每一对中各占一字，也允许一组同时包含同一对的两字。现在只要求 $\pi_{V_i} F=0$ 对每个 $i$ 成立。则可将 $F$ 分成质量 $F_{\boldsymbol j}$，$\boldsymbol j$ 在每个 $V_i$ 中各选一枚单字 $j_i$，使
$$
 \boxed{\begin{aligned}
    \left\|F-\sum_{\boldsymbol j} F_{\boldsymbol j}\right\|_{p,q}
                 +\sum_{\boldsymbol j}\sum_i\|\pi_{j_i} F_{\boldsymbol j}\|_1
                                         &\le B e^{-K^A},\\
            \sum_{\boldsymbol j}\|F_{\boldsymbol j}\|_{t,q}
                                         &\le B e^{K^C}.
 \end{aligned}}                                                       \tag{6}
$$
因此可在每一大字中分别保留一个单齿标记，若其余齿同样有规定空隙。各标记的中心是忘掉这**一枚**单字的质量很小。两位标记可在同一对上。

以 $X,Z$ 记一对，$q_{XZ}$ 为其边缘。对任意 $Z$ 上质量 $\lambda$，用 (2) 定义
$$
 T_X\lambda=s_X(\lambda-\lambda(1)q_Z)+\lambda(1)q_{XZ},
                      \qquad H_X=T_X\pi_X .
$$
$s_X$ 是对忘 $X$ 的右逆。$T_Z,H_Z$ 对称定义。于是
$$
   \pi_XT_X\lambda=\lambda,\qquad
   \pi_ZT_X\lambda=\lambda(1)q_X,\qquad
        H_X H_Z F=H_Z H_X F=F(1)q_{XZ} .                            \tag{7}
$$
最后一式在有其它对时逐其余取值解释。特别所有 $H_X$ 彼此交换。对任一组 $V_i$，$\prod_{X\in V_i}H_X$ 仅由 $\pi_{V_i}F$ 决定，因为一对内同时忘两字时恰按 (7) 乘回这对的真实边缘。故在原输入上
$$
           F=\prod_i\left(1-\prod_{X\in V_i}H_X\right)F .
$$
各括号任取次序望远镜为 $\sum_{j_i\in V_i}(1-H_{j_i})\prod_{X<j_i}H_X$，乘开得到 $G_{\boldsymbol j}$，每项对每个所选 $j_i$ 严格中心。

上述矩估计仍成立。具体地，在 (3) 中取 $\rho=(4d(l+1))^{-1}$，现在 $(r-1)^{-1}$ 仍是 $K$ 的固定幂。正次矩、逆尾各自的指数常数也至多多付 $K$ 的固定幂。每项所乘的 (7) 算子数至多 $2d$，各自范数至多 $C N^C/(r-1)$，故所有 $\|G_{\boldsymbol j}\|_{r,\mu}$ 的和仍至多 $e^{K^{C'}}$。按上一节用一次共同截断，即得 (6)。

若有单独一站未与任何其它站配对，可将另一字取成常值，用该站真实概率乘回输入总质量即可。这里仅允许不同站之间确有径向空隙。两种中心的交换没有将几何上彼此紧邻的多张完整表变成互相有隙。

## 把所有指定的单字边缘严格置零

在 (6) 的同一假设下，也可改为
$$
 \boxed{\begin{aligned}
     \pi_{j_i}\widehat F_{\boldsymbol j}&=0
                              \qquad(1\le i\le h),\\
     \left\|F-\sum_{\boldsymbol j}\widehat F_{\boldsymbol j}\right\|_1
                                        &\le B e^{-K^A},\\
      \sum_{\boldsymbol j}\|\widehat F_{\boldsymbol j}\|_{\infty,q}
                                        &\le B e^{K^C}.
 \end{aligned}}                                                       \tag{8}
$$
这里两方均用上文的有限表，包括分箱正底，未要求 $B$ 本身是无穷阶范数。与 (6) 的交换是将总重构误差只放在一阶。优势是每项的**有号**局部边缘能在漏掉任一指定单字时直接取零，适于[有号局部判据 R54](../relative/signed.md#输入)。下面将 (5) 的精确分解拆成短的闭合原子，整份原子一次取舍，做法与[短闭链截断](../rayleigh/atomic.md#在何种输入上可舍去整个失败样本)相同。这里给出所用原子及其边缘的构造。

固定一份未截断的 $G_{\boldsymbol j}=g\mu$，暂取 $B=1$。先按 $\mu$ 抽全表 $x$。每一对各自用下列规则从所给的点质量产生一份随机有号质量，附加随机数在给出输入后各对独立。

* 无标记的一对保留点质量。
* 只有一枚标记时，保留输入的点质量，减去仅将该枚标记按本对另一字的真实条件律重抽后的点质量。忘掉标记后逐样本为零。由 $\pi_{j_i}G_{\boldsymbol j}=0$，对 $g\mu$ 加权的期望不改，因减去的项在平均后只读本对另一字。
* 一对中两枚均标记时，设两字为 $X,Z$，联合律为 $\lambda$，以下用交替条件抽样的两条桥。

将本对每个值 $(x,z)$ 看成从 $x$ 指向 $z$ 的有向边。对反向经过的边按负号计。用 $\lambda(dz\mid x)$、$\lambda(dx\mid z)$ 作为两种方向的转移。两步转移在两侧各自就是上节的 $D$，均有逆多项式谱隙。两侧每个可能值的边缘概率至少 $e^{-N^C}$。可选 $m\le N^{C'}$，使从任一 $x$ 出发经 $2m$ 步、从任一 $z$ 出发经 $2m+1$ 步，到达任一 $X$ 侧点 $b$ 的概率都至少为 $\lambda_X(b)/2$。确实对 $X$ 侧两步链有
$$
 \left|\frac{D^m(x,b)}{\lambda_X(b)}-1\right|
      \le \frac{e^{-m N^{-C}}}
                   {\sqrt{\lambda_X(x)\lambda_X(b)}} ,
$$
这是在两点指示函数上使用二阶指数收缩。奇数步从 $Z$ 先走一步即可。

取独立的 $b\sim\lambda_X$，再分别抽从 $x$ 到 $b$、从 $z$ 到 $b$ 的上述长度的条件桥。把各自沿途的带号边和记为 $P_{xb}$ 和 $P_{zb}$。本对所用的有号质量为
$$
             \delta_{(x,z)}+P_{zb}-P_{xb}.                          \tag{9}
$$
在二部图上这是闭链，故同时忘 $X$ 或忘 $Z$ 都逐样本为零。两条附加路径各自的期望只读输入的一端，所以按 $g\mu$ 加权以后均消失。对每一个确定的步号，路径走过的那条边作为无符号的随机边，其边缘至多为 $2\lambda$。事实上给定起点，先抽 $b$ 再抽桥，相对于直接走同样步数的路径密度为该终点的平稳边缘除以从起点的转移概率，至多二。未条件化时起点按相应平稳边缘抽取，每一步所见的无符号边恰有律 $\lambda$。

把各对所产有号质量取张量积并展开为 $C=\sum_{v=1}^n\epsilon_v\delta_{x^{(v)}}$，$\epsilon_v\in\{-1,1\}$。不合并重复点。只有至多 $h$ 对有标记，故 $n\le N^{C'}$，且
$$
     \pi_{j_i}C=0,\qquad
     E[g(x) C]=G_{\boldsymbol j},\qquad
                \mathcal L(x^{(v)})\le 2^h\mu .                    \tag{10}
$$
中式也可把各对随机操作先展开，只要某一对用了附加项，它的条件均值就略去了一枚指定标记，原来的中心给零。最后一式不含 $g$ 的重权，是 $\mu$ 的对间独立性及上面的单步边缘估计。

取 $u=K^{C_7}$，只在下列事件保留整份 $C$，
$$
              E_*=\{|g(x)|\le e^u\}
                      \cap\bigcap_{v=1}^n\{k(x^{(v)})\ge e^{-u}\},
       \qquad
       \widehat F_{\boldsymbol j}=E[g(x) C\mathbf1_{E_*}] .
$$
由 (4)、(5)、(10) 和一次求并，$C_7$ 取得充分大时 $P(E_*^c)\le e^{-K^{A'}}$，$A'$ 可预先任意取。故
$$
 \begin{aligned}
     \|G_{\boldsymbol j}-\widehat F_{\boldsymbol j}\|_1
          &\le n\|g\|_{r,\mu}P(E_*^c)^{1-1/r},\\
      |\widehat F_{\boldsymbol j}|&\le n 2^h e^{2u} q .
 \end{aligned}
$$
第二式先按 $e^u$ 给每个点的系数去权，再在各自落点用 $k\ge e^{-u}$。由于 $r-1$ 至少为 $K$ 的逆多项式，第一式求和后可小于 $e^{-K^A}$。逐样本中心由 (10) 保留，即得 (8)。此处正是原子总长度为多项式、每一个落点在积参考下有共同密度上盖的用处。
