# 一枚磁窗在移动楔中的推进能量

**条件推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 取[全格距磁极限 W](../normalization.md)，$d=\Delta-1/2\in(0,1/4)$。本页在真实磁空间上取一枚输入，只读一侧的楔模能量增量。用[物理热步](../weakform/probe.md)，不要求一次项本质自伴。以下移动楔中的支撑条件和弱化后的标量条件均未证明。

## 一列实参数

沿用所引文的 $u=t+x,\ v=t-x$，右楔 $W_0=\{u>0,\ v<0\}$，正向 $u$ 平移为 $e^{iaH}$，$H=P_u\ge0$。$Q=P_{y^2}$ 为[外楔交的二阶矩](../action/moment.md)，也是[磁外网的截锥生成元](quadratic.md#结论)。记
$$
 \begin{aligned}
       K&=-\log\Delta_{W_0}/(2\pi),\qquad V_r=e^{irK},\\
       U_b(s)&=e^{iQ/(be^s)}e^{ib(e^s-1)H}e^{-iQ/b},
                        \qquad s\ge0,\quad b>0 .
 \end{aligned}
$$
取 $f\in C_c^\infty(W_0)$ 实、非负、非零，$\xi=\phi^1(f)\Omega$，$z_b(s)=U_b(s)\xi$。记 $K[\eta]$ 为 $\operatorname{Dom}\sqrt{|K|}$ 上的有符号形式。则对每个 $T>0$，
$$
 \boxed{\qquad
  \frac{K[z_b(T)]-K[\xi]}{b}
       =\int_0^T e^s H[z_b(s)]\,ds=:I_b(T)\ge0,\qquad
      D_T^0[\xi]\le\liminf_{b\downarrow0} I_b(T).
 \qquad}                                                           \tag{1}
$$
$D_T^0$ 为[物理热损失 (4)](../weakform/probe.md#横向自由因子)。所以只要
$$
               \sum_{n\ge1} e^{-(1-2d)n}
                    \liminf_{b\downarrow0}
                         \frac{K[z_b(n)]-K[\xi]}{b}<\infty           \tag{2}
$$
即得整场共形。每个 $n$ 可以另选一列 $b$。这只用 $U_b$ 一个方向。

## 几何上的充分条件

设 $a(s)>0$ 可测，且
$$
                      \int_0^\infty\frac{e^{2ds}}{a(s)}\,ds<\infty .
$$
例如 $a(s)=c e^{\lambda s}$，$\lambda>2d$。以下任一输入已足够。

* 对每个有限 $T$，有一列 $b_j\downarrow0$ 使对每个 $j$，几乎处处 $0<s<T$ 有
  $$
                z_{b_j}(s)\in e^{ia(s)H} E(W_0) ,                   \tag{3}
  $$
  其中 $E(W_0)$ 为楔的真空自伴实空间。
* 更一般地，有一列 $b_j\downarrow0$ 使
  $$
  \sup_j\int_0^\infty \frac{e^{2ds}}{a(s)}
         \big(a(s)H[z_{b_j}(s)]-K[z_{b_j}(s)]\big)_+\,ds<\infty .   \tag{4}
  $$
  允许第 $j$ 个积分只取到 $T_j\uparrow\infty$。也可每个 $T$ 取一列 $b_j$，只要求该积分至 $T$ 的上界与 $T$ 无关。

在 (3) 中，标准实向量 $\eta\in E(W_0)$ 满足 $\|\Delta_{W_0}^{1/2}\eta\|=\|\eta\|$，故积分存在时 $K[\eta]\ge0$，由 Jensen 即得。推进将 $H$ 乘 $e^r$，移楔后即有 $K[z_b(s)]\ge a(s)H[z_b(s)]$。所以 (3) 使 (4) 中的正部为零。

为从 (4) 取得 (2)，令 $r_b(s)$ 为 (4) 中的正部。用 (1) 写
$$
        I'_b(s)\le \frac{e^s}{a(s)}
                  \big(K[\xi]+b I_b(s)+r_b(s)\big).
$$
在每段 $[0,T]$，Grönwall 给出
$$
  I_b(T)\le
      \exp\left(b\int_0^T e^s/a(s)\,ds\right)
                \int_0^T\frac{e^s}{a(s)}
                         \big(K[\xi]+r_b(s)\big)\,ds .
$$
先固定整数 $N$，选同一列用于 $T=1,\ldots,N$。乘 (2) 的各权相加，$\sum_{n\ge s}e^{-(1-2d)n}\le C_d e^{-(1-2d)s}$。送 $b$ 趋零后，有限和的各项下极限之和一致有界。再送 $N\to\infty$ 即得 (2)，按[实际磁窗检验 (1)](../weakform/probe.md#物理测试)得证。

## 推进能量恒等式

写 $\mathcal V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\sqrt Q$。磁输入 $\xi$ 在 $\mathcal V\cap\operatorname{Dom}K$ 中，$Q$ 的上盖由[一次截锥的谱序 (2)](../action/contact.md#向光面缩窗)及光滑磁窗得到。由[精确二次项](../action/speed.md#抛物线)有
$$
       H[e^{-itQ}w]=H[w]+t L[w]+t^2 Q[w],\qquad
                     |L[w]|\le2\sqrt{H[w]Q[w]}.                    \tag{5}
$$
$L=i[Q,H]$ 按[基本形式](../copy/harmonic.md#半径截断的基本式)读取。沿 $H$ 平移同样有
$$
                 \frac d{dt} Q[e^{itH}w]=L[e^{itH}w].
$$
这里仅用[根号位置的一阶界](../weakform/curvature.md#把下界用在整条平移轨道上)的证明，不用该文另设的二阶下界。具体地，先在有界 $\sqrt Q$ 支撑上用余弦传播作 $H$ 光滑，空间支撑只增加有限量；微分后 (5) 给 $\sqrt{Q[e^{itH}w]}\le\sqrt{Q[w]}+|t|\sqrt{H[w]}$。对光滑核输入，平移再乘原光滑核仍为 $\sqrt H$ 的偶 Schwartz 函数，图域微分由余弦交换子积分得到。对共同核心的差用同一上界，得到整个 $\mathcal V$ 上紧时间段的图收敛，故可传递一阶积分式。两群在 $\mathcal V$ 上均强连续，$Q$ 群还可由 (5) 的范数连续及图弱收敛得到。

若 $A=H,Q$，则 $V_r A V_{-r}=e^{\sigma r}A$，分别取 $\sigma=1,-1$。对 $w\in\operatorname{Dom}\sqrt{|K|}\cap\operatorname{Dom}\sqrt A$，
$$
                    K[e^{itA}w]=K[w]+\sigma t A[w].
$$
确实 $K$ 的绝对一阶矩有限等价于
$\int_{-1}^1\|(V_r-1)w\|^2\,dr/r^2<\infty$，由谱积分即得。将 $V_r$ 移过 $e^{itA}$，增加的一项对应参数 $t(e^{\sigma r}-1)$，同一积分由 $A$ 的一阶矩控制。再对真空矩阵元在零点微分，两份增量范数均为 $o(\sqrt{|r|})$，交叉项不贡献。

令 $c=be^s,\ w=e^{-iQ/b}\xi,\ y=e^{i(c-b)H}w$。三次使用上式有
$$
       K[z_b(s)]=K[\xi]+Q[\xi]/b+(c-b)H[w]-Q[y]/c .
$$
关于 $s$ 微分，得 $c H[w]-L[y]+Q[y]/c=cH[z_b(s)]$，最后一步用 (5)。这证明 (1) 首式。

## 以同一条实时间轨道比较热损失

置 $x>0,\ y_x(s)=F_x^0(s)\xi$ 为[正热步](../weakform/probe.md#横向自由因子)。有
$$
 \begin{aligned}
    \|\xi\|^2-\|y_x(T)\|^2
           &=2x\int_0^T e^s H[y_x(s)]\,ds=:2x D_{x,T},\\
    \|\xi\|^2-\langle z_b(T),y_x(T)\rangle
           &=(x+i b)\int_0^T e^s H(z_b(s),y_x(s))\,ds .
 \end{aligned}                                                      \tag{6}
$$
内积第二槽线性。说明[流动截断的配对 (7)](../weakform/outward.md#流动截断的配对)在此的使用。证明可直接在物理空间取 $\sqrt Q$ 的光滑截断，(5) 给相位公式，$\sqrt Q$ 上光滑有界径向乘子的形式界由[根号位置有限传播](../modular/oscillator.md#根号的有限传播)给出。对光滑截断 $g(\sqrt Q)$，零附近常值，二次项为 $(g')^2/4$，这是所引[半径截断的基本式](../copy/harmonic.md#半径截断的基本式)按 $\sqrt Q$ 使用，正半轴从 $Q$ 的精确项局部取平方根，零端用邻域的零斜率。于是热步有局部弱方程 $y_x'=iL y_x-xe^sH y_x$ 和 $L^2([0,T];\operatorname{Dom}\sqrt H)$ 界。实时间槽已在 $C([0,T];\mathcal V)$，弱微分得 $z_b'=iL z_b+i b e^sH z_b$，可先在有界 $\sqrt Q$ 支撑测试上微分乘积，$Q/c$ 项按 (5) 抵消。故与热步比较时参数正是 $-ib$，不需先从热半平面把能量积分送到边值。用 $g(e^{-s}\sqrt Q/n)$ 的两槽配对，乘子导数与一次项的交换子相消。再送 $n\to\infty$，得到 (6)。

由 $\|z_b(T)\|=\|\xi\|$，(6) 第二行左端的实部至少为 $x D_{x,T}$。由 Cauchy，
$$
                 D_{x,T}\le (1+b^2/x^2) I_b(T).
$$
先固定 $x$ 送 $b\downarrow0$，再送 $x\downarrow0$ 得 (1) 次式。

另有局部紧性推论。若给定 $T$，$I_{b_j}(T)$ 一致有界，则 $z_{b_j}$ 在 $[0,T]$ 一致强收敛。确实对两份实参数用 (6) 的同一配对，将 $x$ 换成 $-ib_k$，得到
$$
    \sup_{0\le s\le T}\|z_{b_j}(s)-z_{b_k}(s)\|^2
                    \le 2|b_j-b_k|\sqrt{I_{b_j}(T)I_{b_k}(T)} .
$$
这里没有从单独的光带支撑断言预紧。固定纵深的光带已生成整楔，(3) 限制的是另一侧的正平移余量。
