# 自由窗二阶矩与复零点计数

**原格定理，研究推导待复核。** 取[单枚脉冲](pulse.md#试验)的有限自由盒、同一流窗 $X_R$，$R=2^i$。记
$$
        Z_R(z)=\mathbb E e^{zX_R},\qquad V_R=\mathbb E X_R^2,\qquad
        A_R=64\log(2+R).
$$
用重数计复零点，只读一个矩形中的加权个数
$$
       N_R=\sum_{\substack{Z_R(w)=0,\ |\operatorname{Im}w|\le2\\
                              |\operatorname{Re}w|\le A_R}}
                       e^{-|\operatorname{Re}w|/4}.
$$
则[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)有如下等价判据，
$$
     \boxed{\qquad
          \sup_i T_i<\infty\quad\Longleftrightarrow\quad
                         \sup_i(V_{2^i}+N_{2^i})<\infty .
     \qquad}                                                          \tag{1}
$$
若已知[无限自由态单个频率](plane.md) $Y_R$ 有界，便只需检查 $N_R$。右侧的充分性也适用于任意固定宽度的水平带，只需按宽度修改权重和水平截距。允许带内有根，无须给出根距实轴的下界。这里未证明实际临界格点上零点计数或 $Y_R$ 的一致界。

## 增长和容易的方向

有限图的复相位积分使 $Z_R$ 是偶整函数，$Z_R(x)\ge1$ 于实轴，且
$$
   \log|Z_R(x+\mathrm i y)|\le f(x):=\log Z_R(x)
       \le C R^3[\cosh(C x/R)-1].                                     \tag{2}
$$
第一步是净流取模，第二步是对实 $x$ 用角积分取模，只有 $O(R^3)$ 条边的相位非零。记 $n(B)$ 是半径 $B$ 圆盘内、含边界的根数。由 $Z_R(0)=1$ 和 Jensen 公式，$n(B)\log 2\le f(2B)$。取 $R$ 充分大，(2) 给
$$
           \sum_{\substack{Z_R(w)=0,\ |\operatorname{Im}w|\le2\\
                              |\operatorname{Re}w|>A_R}}
                       e^{-|\operatorname{Re}w|/4}\le C .              \tag{3}
$$
确实在第 $l$ 个水平单位区间绝对值层中至多有 $C R^3 e^{C(l+4)/R}$ 个根，取 $C/R\le1/8$ 后直接求和。

若 $T_i$ 一致有界，由[正弦模与曲率](../insertion/period.md)、[体积窗指数矩 (1)](../insertion/torus.md#一个二阶输入)，$f(x)\le C(x^2+|x|^3)$ 于 $|x|\le cR$。于是 $V_R\le C$，$n(B)\le C(1+B)^3$ 于 $B\le A_R+4$，求和即得 (1) 正向。有限多个初始 $R$ 可单独处理。

## 水平带中除去根

设 $R$ 充分大，在 $1<a<2$ 中选取上下边线均无根的带。可为所有二进 $R$ 共用一个 $a$。写 $\kappa=\pi/(2a)$，$h(z)=\log|Z_R(z)|$，$h_a(x)=h(x+\mathrm i a)$。在实轴有
$$
 \begin{gathered}
        F(x):=(P*h_a)(x)=f(x)+G(x),\qquad
        P(x)=\frac{1}{2a}\operatorname{sech}(\kappa x),\\
        G(x)=\sum_{|\operatorname{Im}w|<a}G_w(x),\qquad
        G_w(x)=\frac12\log
              \frac{\cosh(\kappa(x-\operatorname{Re}w))+
                              \cos(\kappa\operatorname{Im}w)}
                   {\cosh(\kappa(x-\operatorname{Re}w))-
                              \cos(\kappa\operatorname{Im}w)} .
 \end{gathered}                                                       \tag{4}
$$
和式遍历 $Z_R$ 的根。$P$ 是从带中线到两边的合并 Poisson 核，两侧边值相同。$G_w$ 是带 Green 函数在实轴上的限制。

说明 (4) 的无穷端。取 $B(z)=C_1R^3\operatorname{Re}\cosh(C_2z/R)$，由 (2) 选固定充分大的 $C_1,C_2$，再取 $R$ 充分大，使 $B-h\ge0$ 于闭带且 $C_2/R<\kappa$。从这个正超调和函数中扣去所有根的 Green 势，余项是非负调和函数。具体可沿有界子域耗尽，对有限个根扣去相应子域 Green 势后用最小值原理，再单调取极限。显式 Green 核或映射 $z\mapsto\tanh(\pi z/(4a))$ 给出 (4) 中的公式。在有限边界弧附近，远根的 Green 势由 (3) 一致控制并在带边消失，有限根也有此性质。故余项连续取边值 $B-h$。映到圆盘后对非负调和函数作 Poisson 表示，除边值积分以外只能在对应 $\pm\infty$ 的两点存有原子。在实轴上相应项分别是正倍数的 $e^{\pm\kappa x}$。但余项不超过 $B(x)-f(x)\le B(x)$，两项皆不可能。$B$ 本身同理。相减即得 (4)，并有 $\int |h_a(x)|e^{-\kappa|x|}\,dx<\infty$。

## 一条正核恒等式

由 (2)、(4) 有 $F-h_a=f-h_a+G\ge0$。定义
$$
       \ell(x)=\frac{\pi}{2a}\operatorname{sech}^2(\pi x/a),\qquad
       K=\frac{2}{a^2}\ell*\ell .
$$
则
$$
              F''=K*(F-h_a),\qquad
              0\le F''(x)\le e^{2\pi|x|/a}F''(0).                     \tag{5}
$$
事实上取 Fourier 核 $e^{-\mathrm i x\xi}$ 有
$$
          \widehat P=\operatorname{sech}(a\xi),\qquad
          \widehat\ell=\frac{a\xi/2}{\sinh(a\xi/2)},\qquad
          \widehat K=\frac{\xi^2}{\cosh(a\xi)-1}.
$$
前两个积分也可用 $t=e^{2\kappa x}$ 和 $t=e^{2\pi x/a}$ 分别化成 Beta 积分。故 $P''=K*(P-\delta_0)$。只在可积核之间作此变换，再与 $h_a$ 卷积，避免假定 $h_a$ 温和。由 $K$ 的指数衰减比 $P$ 快，上节的带权可积性保证所有卷积绝对收敛。最后 $\ell(x-u)\le e^{2\pi|x|/a}\ell(-u)$，给出 (5) 第二式。

## 近根只按个数付费

写 $\mathcal N$ 为去掉水平截距后的整带加权根数，权仍为 $e^{-|\operatorname{Re}w|/4}$。于是 $\mathcal N\le N_R+C$。将 $F=P*h_a$ 在 $|\operatorname{Im}z|<a$ 作解析延拓，其实部为上述 Poisson 延拓。确实上下边值对称，解析延拓的实部在实轴上具有同样函数值和零法向导数。特别
$$
              \operatorname{Re}F(\mathrm i t)\ge h(\mathrm i t)
                      \ge -t^2 V_R/2 .                                \tag{6}
$$
第一式由带内 Green 势非负。第二式用[任意实相位的对数二阶下界](gram.md#给定整壳的流窗)，在无场自由盒取该枚窗作偏移，从零积分两次。实角配分严格正。

置 $S=F''(0)\ge0$。在 (5) 的核中只把一个 $\ell$ 延拓。对 $|t|\le a/8$，
$$
               \operatorname{Re}\ell(x+\mathrm i t)\ge c\ell(x).
$$
因为 $\cosh(\pi(x+\mathrm i t)/a)$ 的模至多为 $\cosh(\pi x/a)$，辐角模至多 $\pi/8$。所以 $\operatorname{Re}F''(\mathrm i t)\ge c S$，由偶性、(6) 和 $F(0)=G(0)$，在 $t=a/8$ 得
$$
                        S\le C_0(V_R+G(0)).                             \tag{7}
$$

不能用单个根在零处的 Green 势直接按根数估计，因根可以很近。改用实轴上 $f$ 的凸性 $2f(x)\le f(2x)$ 及 $G(2x)\ge0$ 得
$$
      G(0)\le F(2x)-2F(x)+F(0)+2G(x)
                          \le C_1 x^2 S+2G(x),\qquad 0<x\le1/2 .
$$
最后一步用 (5)。而
$$
                           \int_0^{1/2}G(x)\,dx\le C\mathcal N .
$$
对 $|\operatorname{Re}w|\ge2$，单项至多 $C e^{-\kappa|\operatorname{Re}w|}$。其余根直接用 $C+\log_+(1/|x-\operatorname{Re}w|)$ 控制。取 $0<\delta\le1/2$ 使 $C_0 C_1\delta^2\le1/2$，在 $(0,\delta)$ 平均后代回 (7)，得 $S+G(0)\le C(V_R+\mathcal N)$。再由 (5) 和 $f\le F$，
$$
       \boxed{\qquad
           \log Z_R(v)\le C e^{2\pi |v|}\,(V_R+N_R+1)
                   \qquad(v\in\mathbb R).
       \qquad}                                                         \tag{8}
$$
这也说明不用给近根另加任何距离权。由[单脉冲等价式 (2)](pulse.md#试验)即得 (1) 反向。该推导逐个尺度成立。若 $Y_R+N_R$ 在任意一组二进尺度有界，全部固定参数的对数矩在这些尺度上各有一致上界，可直接接[占比结论](pulse.md#占比与一枚方差)。若 $V_R+N_R$ 的前缀平均有界，用[单窗递推 (1)](pulse.md#试验)中固定充分大的 $u$ 吸收早期的 $T$ 项，还得到 $T$ 的前缀平均有界。

## 缩窄检验带

以上论证还可以对 $Z_R(\eta z)$ 使用，其中 $0<\eta\le1$。记
$$
      N_R(\eta)=
        \sum_{\substack{Z_R(w)=0,\ |\operatorname{Im}w|\le2\eta\\
                          |\operatorname{Re}w|\le\eta A_R}}
                         e^{-|\operatorname{Re}w|/(4\eta)} .
$$
(2)、(3) 的常数可对 $\eta$ 一致，故
$$
          \log Z_R(v)\le C e^{2\pi |v|/\eta}
                     (\eta^2 V_R+N_R(\eta)+1).                          \tag{9}
$$
固定 $\eta$ 时该判据仍与 (1) 等价。若 $T_j$ 无界，取 $T_j\to\infty$ 的纪录步，在[单窗递推 (1)](pulse.md#试验)取固定充分大的 $u$，有 $R=2^{j-b}$ 和固定 $v_*>0$ 使 $\log Z_R(v_*)\ge c T_j$。若这些 $R$ 上的 $Y_R$ 一致有界，则取 $\eta=4\pi v_*/\log T_j$，(9) 迫使
$$
                    N_R(\eta)\ge c'\sqrt{T_j}
$$
于充分大的这些纪录步。因而相应矩形内确有至少这个数量的复根，虚部模为 $O(1/\log T_j)$，实部模为 $O(\log R/\log T_j)$。这是一项有界自由流与无界全钉柱若同时成立的必要后果，未把无源流母函数当成两端钉扎的角多项式。
