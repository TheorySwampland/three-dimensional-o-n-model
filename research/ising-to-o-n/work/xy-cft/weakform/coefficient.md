# 小半径磁高斯的首项系数

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$ 只取 [W](../normalization.md)。沿用[外楔交的质量坐标](../atlas/causal.md)，$d=\Delta-1/2$，$H=\mathsf M^2/4$，$Q=R^2$ 为外半径平方，$R_1$ 为磁一次半径，$J$ 为一次半径表示到真实质量空间的嵌入。记
$$
        g_t=e^{-tH}\gamma,\qquad g=g_1,\qquad
        M(u)=(1+u)^d\frac{\|e^{-uQ}g\|^2}{\|g\|^2}\quad(-1<u<\infty),
                \qquad
        \delta=\frac d2-\frac{Q[g]}{\|g\|^2}\ge0 .
$$
这里 $\gamma$ 为第一实磁分量的点标签。$M$ 已除去一次高斯的同一读数。由[一次谱序](../atlas/causal.md#三种半径)，负参数指数在上述区间内有定义，$M(u)\le1$ 于 $u\le0$，$M(u)\ge1$ 于 $u\ge0$。

## 相反权重

对每个 $u>0$ 有
$$
 \boxed{\quad
       M(u)\ge\frac1{M(-u/(1+2u))}
              \ge\left(1-\frac{2u(1+u)^d}{(1+2u)^{d+1}}
                                                   \delta\right)^{-1}.
       \quad}                                                       \tag{1}
$$
于是
$$
              \liminf_{u\to\infty}M(u)\ge(1-2^{-d}\delta)^{-1}.
                                                                    \tag{2}
$$
特别，一列 $u\to\infty$ 上只要小半径读数有一次高斯的**同一首项系数**，就有全阶磁共形。这里不要求[分数次热步损耗](../copy/lossrate.md)，也不要求有限角向相对界。仅知道同一幂、允许常数损失时不由本页推出。还没有从 XY 得到这样的首项上界。

证明对 $0<s<1/u$，用
$$
       \langle g,g_s\rangle=\langle e^{-uQ}g,e^{uQ}g_s\rangle.
$$
由伸缩 $\|g_s\|^2=s^{-d}\|g\|^2$，$Q$ 在 $g_s$ 上的归一谱律是 $g$ 上的谱律按 $s$ 倍放大。Cauchy 给
$$
        M(u) M(-us)
                 \ \ge\ \left(\frac{4s(1+u)(1-us)}{(1+s)^2}\right)^d.
                                                                    \tag{3}
$$
取 $s=1/(1+2u)$，右侧为一。对 $0<v<1$，将 $e^{2vQ}$ 展开正幂级数，逐项用一次半径谱序。只保留一次项的亏损就有 $M(-v)\le1-2v(1-v)^d\delta$。即得 (1)–(2)。若首项达一次值，则 $\delta=0$；按[一次高斯取等](../copy/oscillator.md#高斯向量和半径误差)得所称共形。这里系数只在同一枚真实 $g$ 上检验。

## 大半径端的归一极限

另有
$$
                    \lim_{v\uparrow1}M(-v)=\rho(1),                \tag{4}
$$
其中 $\rho$ 是[外整锥的贴边联合律](../atlas/spectrum.md#结论)，保留复退化造成的总质量损失。事实上设 $g=Jg^{(1)}$，在 $x=\log R_1$ 表示 $g^{(1)}(x)=c e^{dx}\exp(-e^{2x})$。令
$$
    a_n=\frac{\|R^n g\|^2}{\|R_1^n g^{(1)}\|^2},\qquad
     h_n=\frac{R_1^n g^{(1)}}{\|R_1^n g^{(1)}\|}.
$$
$a_0=1$。由[有方向的嵌入](../atlas/causal.md#有方向的嵌入)及其高度 $n$ 的加权式，对 $n\ge1$ 有
$$
       a_n=\int_{\mathbb R}\|u(t+in)\|^2|\widehat h_n(t)|^2dt ,
$$
此处 $u(z)$ 表该文的解析向量。零半径部分对正矩无贡献。也可先在紧支 $\log R_1$ 测试上按平移卷积移动 Fourier 路径，再按一次谱序在 $R_1^n$ 图范数延拓。因 $2e^{2x}$ 在 $|h_n(x)|^2dx$ 下为形状 $n+d$、率一的 Gamma 变量，
$$
           \int t^2|\widehat h_n(t)|^2dt
               =\|\partial_x h_n\|^2
               =\|(n+d-2e^{2x})h_n\|^2=n+d .
$$
$\|u\|\le1$ 的 Cauchy 导数界给
$|a_n-\|u(in)\|^2|\le C\sqrt{n+d}/n$。故 $a_n\to\rho(1)$。再用
$$
             M(-v)=(1-v)^d\sum_{n=0}^{\infty}
                            \frac{(d)_n}{n!}v^n a_n ,
$$
其中 $(d)_n=\Gamma(n+d)/\Gamma(d)$。各权非负、和为一，每个有限初段的权重趋零，即得 (4)。由[贴边取等](../modulus/phase.md#整个频档的等式)，极限一也足以给共形。

## 带负幂的同一检验

对 $0<\beta<d$，若负幂范数无穷，下式按正无穷读，包含零半径原子。则
$$
 \boxed{\quad
    \liminf_{\beta\uparrow d}
       \frac{\|R^{-\beta}g\|^2}{\|R_1^{-\beta}g^{(1)}\|^2}
                       \ge \frac1{\|u(id)\|^2}.
      \quad}                                                        \tag{5}
$$
若右端分母为零，则右侧为正无穷。证明先取 $h=R_1^{-2\beta}g^{(1)}$ 的紧支截断。由 Cauchy，
$$
        |\langle h,g^{(1)}\rangle|^2
               \le \|R^\beta J h\|^2\|R^{-\beta}g\|^2 .
$$
这里仅在后一范数有限时需要证明；此时 $g$ 在零半径上为零。上节的加权式也对正实高度 $\beta$ 成立，故撤截断后有
$$
 \frac{\|R_1^{-\beta}g^{(1)}\|^2}{\|R^{-\beta}g\|^2}
    \le \frac{\int\|u(t+i\beta)\|^2
               |\widehat{R_1^{-\beta}g^{(1)}}(t)|^2dt}
              {\|R_1^{-\beta}g^{(1)}\|^2}.
$$
归一频率律的二阶矩是 $d-\beta$，与前段同算。故右侧趋于 $\|u(id)\|^2$。若左侧沿一列趋一，则 $u$ 在内点达到单位范数，必为常单位向量，再由半径取等得共形。
