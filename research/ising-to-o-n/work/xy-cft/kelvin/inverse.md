# 原格逆二点的跳率与三阶矩余项

**研究推导，待复核。** 沿用[整层差与 Yukawa 叠加](yukawa.md)的三维自由 XY、$\beta_\chi$、点积二点 $G$ 及其 Fourier 约定。$L$ 为正的格点负 Laplace 算子，乘子 $\ell(p)=2\sum_{i=1}^3(1-\cos p_i)$。$F$ 在整条格轴上精确取为 $\widehat G(q,0,0)=F(2-2\cos q)$，在 $s>4$ 上仍用同一层差积分表示。与[正容量的乘子比较](../../large-charge/boxcapacity.md#以可截断的二次型比较逆能量)相比，下面的误差保留了低频前三阶及每条格轴的全部频率。

## 结论

写 $\Psi(s)=1/F(s)$，$\Psi(0)=0$。在 $\ell^2(\mathbb Z^3)$ 上以 Fourier 乘子定义原格逆核 $J=G^{-1}$。存在 $\delta>0$ 使
$$
 \boxed{\quad
       J=\Psi(L)+D,\qquad
       |\Delta^j D(x)|\le C_j(1+|x|)^{-6-\delta-j}.
       \quad}                                                       \tag{1}
$$
这里取任意固定格向的 $j$ 阶差分。$\Psi$ 为完全 Bernstein 函数，$\Psi(L)$ 是跳跃过程的负生成元，非对角元均非正。两核绝对可和、行和为零，并有
$$
         \sum_{x_i=n} D(x)=0\quad(i=1,2,3,\ n\in\mathbb Z),\qquad
         \sum_x x^\alpha D(x)=0\quad (|\alpha|\le3).                \tag{2}
$$
尤其原格 $J$ 的非对角元正部有绝对三阶矩，且对每个 $n\ne0$ 有 $\sum_{x_i=n}J(x)\le0$。不要求 $J$ 本身在所有非对角位置非正。

## 直接核的低频误差

在 $0<|p|\le1$，对每个固定多重指标 $\alpha$ 和任意 $\epsilon>0$，有
$$
         \left|\partial^\alpha
                   \big[\widehat G(p)-F(\ell(p))\big]\right|
                    \le C_{\epsilon,\alpha}|p|^{-\epsilon-|\alpha|}.
                                                                    \tag{3}
$$
两项在离开零点后都光滑。为此先取
$$
           Y(p)=4\pi\int\frac{d\mu(a)}{|p|^2+a^2},
$$
其中 $\mu$ 见[空间表示 (3)](yukawa.md#空间表示)。这正是该文 Yukawa 核的欧氏 Fourier 变换，沿径向积分即可。取 $\chi$ 为支于周期胞内部且在零点邻域等于一的光滑函数。$\chi Y$ 看成周期乘子，它的格点 Fourier 系数在 $x\ne0$ 与 Yukawa 核之差随 $|x|$ 快速下降。确实欧氏全空间的 $(1-\chi)Y$ 的 $l$ 阶导数在无穷远为 $O_l(|p|^{-2-l})$，对任意 $l\ge2$ 均绝对可积，按分布作 Fourier 变换即得。零点 $x=0$ 单列。

因此 $\widehat G-\chi Y$ 的格点系数 $e(x)$ 在任意 $j$ 阶格差分下都是 $O_{\epsilon,j}((1+|x|)^{-3+\epsilon-j})$，用[空间表示](yukawa.md#空间表示)的差分版本。将系数按 $|x|\asymp R$ 作光滑二进分片，$R\ge1$。每片的 Fourier 和取 $\partial^\alpha$ 后，格上分部求和给
$$
            C_{\epsilon,\alpha,N}R^{\epsilon+|\alpha|}
                                   (1+R|p|)^{-N}.
$$
对充分大 $N$ 求和得到 (3) 中的量级。这也证明所得函数确为原分布，因取 $0<\epsilon<1$ 后未微分的各片在频域绝对一范数可和。

最后比较 $Y$ 与 $F(\ell)$。在 $\lambda=e^{-a},0<a\le1$ 的部分，按 $d\sigma$ 积分的两个核分别为
$$
     \frac{2a/(1-e^{-a})}{|p|^2+a^2},
              \qquad
     \frac{1+e^a}{\ell(p)+4\sinh^2(a/2)} .
$$
分子相差 $O(a^2)$，分母相差 $O(a^4+|p|^4)$，两分母都与 $a^2+|p|^2$ 可比。因此差的 $\alpha$ 阶导数一致至多 $C_\alpha |p|^{-|\alpha|}$，由乘积法则及格 Laplace 符号的 Taylor 式可见。其余 $\lambda<e^{-1}$ 部分各阶导数一致有界，故得 (3)。

## 取倒数

由[逐点严格下界](../axis/strict.md)和 (3) 所用的实空间表示，有某个 $\gamma>0$ 使
$$
        \int e^{-a r}d\mu(a)\gtrsim r^{-1/2+\gamma}
                                           \qquad(r\gg1).
$$
由 $(1+t^2)^{-1}\gtrsim e^{-t}$ 得
$Y(p)\gtrsim |p|^{-3/2-\gamma}$。故 $F(\ell(p))$ 和 $\widehat G(p)$ 在零点附近彼此可比，且都具有这一量级的下界。另外 $\widehat G$ 在离开零点后有正下界，可用[频率比较](../../infrared/scale.md)，也可将格点分奇偶两类，对保留平方系数和较大的一类在给定另一类后取条件方差。各点条件独立，单点密度有一致正下界。

直接微分正积分得 $|\partial^\alpha F(\ell(p))|\lesssim_\alpha |p|^{-|\alpha|} F(\ell(p))$。由 (3) 同一估计适用于 $\widehat G$，取倒数后也成立。于是
$$
 \left|\partial^\alpha\left[
       \frac1{\widehat G(p)}-\frac1{F(\ell(p))}\right]\right|
       \lesssim_{\alpha,\epsilon}|p|^{3+2\gamma-\epsilon-|\alpha|}.
                                                                    \tag{4}
$$
取 $0<\delta<2\gamma$ 并缩小 $\epsilon$。按 $|p|\asymp 2^{-k}$ 光滑分片，乘一个 $j$ 阶格差分的符号后，该片逆变换受
$$
       C_N 2^{-k(6+\delta+j)}(1+2^{-k}|x|)^{-N}
$$
控制，沿最大坐标分部积分即可。求和得 (1)。每条格轴上差为零，故对整个横层求和后所有的一维 Fourier 系数均为零。由绝对三阶矩及 (4)，零点至三阶的导数全为零。这证明 (2)。

## 跳率的符号

$F$ 是非负常数与 $(s+t)^{-1}$ 的正混合。先按有限原子逼近，取 $\lambda<1$，由有界连续性在每个 $s>0$ 上收敛。对有限和，负实极点之间 $F$ 严格递减且变号，所有零点均实而简单，倒数在各极点的留数为负。具体地，非实点上虚部符号与变量虚部相反，若只有常数项可直接计算。因此有
$$
         1/F(s)=a_0+b_0 s+\int_{0<t<\infty}
                                 \frac{s}{s+t}\,d\rho(t)
$$
的有限原子版本，$a_0,b_0\ge0$ 由零点值及无穷远斜率得到。按 $s=1$ 的值，将两端项视作 $t=0,\infty$ 的原子，对 $(1+t)^{-1}d\rho(t)$ 在紧化半轴上取弱极限。因 $s(1+t)/(s+t)$ 有连续延拓，极限给相同表示。由 $F(s)\to\infty$ 可知 $a_0=0$。这是所需的完全 Bernstein 表示。

现在 $L(L+t)^{-1}=I-t(L+t)^{-1}$，后一个 $t(L+t)^{-1}$ 是把普通连续时间格点随机游走按速率 $t$ 的独立指数时刻取样所得的概率核。离开原点的概率至多为 $6/(6+t)$，可按 $\rho$ 积分。故 $\Psi(L)$ 绝对可和，非对角元非正且行和为零。结合 (1)–(2) 即得结论。
