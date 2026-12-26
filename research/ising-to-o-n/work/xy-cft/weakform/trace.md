# 只用迹不为零的一枚实际磁输入

**条件定理，研究推导待复核。** 取[一条有限积分的磁轨道](../modulus/one.md)的三维临界自由 XY、W、$d=\Delta-1/2$、$H=\mathsf M^2/4$、$Q=R^2$、$V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}R$、$E=\operatorname{Dom}\sqrt H$ 和真实第一实磁点 $\gamma$。$\Pi=II^*$ 为[相应一次投影](../atlas/causal.md)。用[正向热步的边界能量](outward.md)记 $D_s$。以下给[单个输入的判据](../copy/single.md)去掉单侧角向界。

## 结论

令
$$
     \mathcal B=\left\{ v\in E:
               \sum_{n=1}^\infty e^{-(1-2d)n}D_n[v]<\infty\right\}.
$$
只要有任一枚 $v=Ih\in\mathcal B$ 且
$$
                       \gamma(v)=\int_0^\infty h(m)m^{2d-1}dm\ne0 ,
                                                                    \tag{1}
$$
就有全阶磁共形。更一般地，只需
$$
                  \inf_{\substack{v\in\mathcal B\\\gamma(v)=1}}
                               \|(1-\Pi)v\|_E=0 .                   \tag{2}
$$
$D_n$ 可按[实时间积分 (2)](outward.md#端点与实时间积分)或热损失读。不要求其上盖系数，也不要求 $\mathcal B$ 在任何图范数稠密。如何只验实际楔中的一枚磁场，见[物理单磁测试](probe.md)。

## 以任意初值重建

对 $v\in\mathcal B\cap V$，按[从热终点取出一条轨道](../modulus/one.md#从热终点取出一条轨道)只取这一个向量，$F_b(s)v$ 给出原空间连续、局部 $L^2(V)$ 的等距极限轨道 $U_s v$，满足
$$
       \partial_s\langle\xi,U_s v\rangle=i L(\xi,U_s v)
                       \qquad(\xi\in V),\qquad
          \int_0^\infty e^{2ds}H[U_s v]ds<\infty .
$$
这里 $L=i[Q,H]$ 按形式使用。

在 (2) 中还可将 $\mathcal B$ 限制到 $\mathcal B\cap V$。确实对 $v\in\mathcal B$ 仍有[正向热步的局部弱极限](outward.md#等距半群与平均能量取等)，得到局部 $L^2(E)$ 轨道 $z(s)$ 和相同的全程加权能量积分，导数先只对有界半径支撑测试成立。取零附近恒一的光滑紧支 $\chi$，令 $z_j(s)=\chi(e^{-s}R/j)z(s)$。由[流动截断](outward.md#流动截断的配对)，$z_j$ 满足同一弱导数，且局部 $L^2(V)$。其平方根能量至多为 $C_\chi(\sqrt{H[z(s)]}+j^{-1}e^{-s}\|v\|)$，故仍有有限加权积分。按[轨道与热步的比较](../modulus/one.md#两个初值都能在共同域读取)的末式，有 $\chi(R/j)v\in\mathcal B\cap V$。它们按 $E$ 图范数趋于 $v$，必要时重新归一磁迹，便给限制后的 (2)。

随即取[所有这类轨道的初值闭包](../modulus/one.md#允许初值只在一个子空间内) $\mathcal K_0$，在其上以
$$
              A[v]=2(1-d)\int_0^\infty e^{2ds} H[U_s v]\,ds
$$
取该处构造的参照闭形式。写 $E_A=\operatorname{Dom}\sqrt A,\ V_A=E_A\cap\operatorname{Dom}R$。

[磁点沿时间平均](../modulus/one.md#磁点沿时间平均)及[两种伸缩相同](../modulus/one.md#精确高斯在两种伸缩中相同)直到该文 (11) 都可用。那里用原来的 $g$ 证明平均读数非零，现以 $\mathcal B\cap V$ 内任意 $\gamma(v)\ne0$ 的输入替代，因 $v\in V\cap V_A$ 即可。因此有非零标签 $\ell_*$ 连续于 $E_A$，且
$$
       \ell_*(v)=\gamma(v)\quad(v\in V\cap V_A).
$$
置 $w_s=e^{-sA}\ell_*$，用同一记号表第一槽广义向量。上述证明已经给出
$$
 \begin{gathered}
     w_s\in V\cap V_A,\qquad H[w_s]=A[w_s]=C s^{-d-1},\\
     w_s=(t/s)^d e^{-(1/s-1/t)Q}w_t\qquad(0<s<t),\\
     U_r w_s=S_r w_s=e^{dr} w_{e^{2r}s}\qquad(r\ge0).
 \end{gathered}                                                      \tag{3}
$$
尚无 $g\in E_A$，所以不直接在 $g$ 上比较两份热内积。

## 在实际全空间读取一次项

关键是[参照域上的实际弱导数 (5)](../modulus/one.md#在此子空间上闭合能量)允许第一槽在整个 $V$。$U_r w_s=S_r w_s$ 在 $V$ 强连续，最后一式在原空间的右导数为 $(d-2sA)w_s$。故
$$
                i L(\xi,w_s)=\langle \xi,(d-2sA)w_s\rangle
                                                   \qquad(\xi\in V).
                                                                    \tag{4}
$$
没有取角生成元的算子域。由 (3) 对 $s$ 的导数另有
$$
                    A w_s=(d/s-Q/s^2)w_s .                         \tag{5}
$$
$Qw_s$ 在 $E$ 中也有定义，由 (3) 对更大参数的高斯作光滑衰减乘子即可。

固定有界半径支撑的 $\xi\in E$。记 $u=1/s-1/t$。按[相位的解析延拓](../copy/harmonic.md#得到指数权)，
$$
 \begin{aligned}
     H(\xi,w_s)
       &=(t/s)^d H(e^{-uQ}\xi,w_t)
                      -iu L(\xi,w_s)+u^2\langle \xi,Q w_s\rangle .
 \end{aligned}                                                       \tag{6}
$$
直接核对时，将 $H(e^{-uQ}\xi,e^{uQ}w_s)$ 写为 $H(\xi,w_s)+iuL(\xi,w_s)-u^2\langle\xi,Qw_s\rangle$。在第一槽支撑邻域作第二槽共同光滑截断，使用局域性，撤去截断仍有同式。首项按 (3) 和 $e^{-uQ}$ 的 $E$ 一致图界为 $O_{s,\xi}(t^{(d-1)/2})$。令 $t\to\infty$，由 (4)–(5) 得
$$
              H(\xi,w_s)=\langle \xi,(-d/s+2A+Q/s^2)w_s\rangle
                            =\langle \xi,A w_s\rangle .
$$
第一槽按 $E$ 图稠密性延拓。因此 $H w_s=A w_s$ 于真实全空间，尤其 $e^{-rH}w_s=w_{s+r}$ 对 $r\ge0$ 成立。

## 初值的识别

$w_s-w_t$ 在 $E^*$ 和 $E_A^*$ 的范数相同。两者平方都是 $\int_0^\infty e^{-r}\|w_{s+r/2}-w_{t+r/2}\|^2dr$。故 $w_s$ 在 $E^*$ 有极限 $\gamma_0$，且 $w_s=e^{-sH}\gamma_0$。它在 $V\cap V_A$ 上与 $\gamma$ 相同。由 (3) 有 $S_r\gamma_0=e^{dr}\gamma_0$，于是 $\Pi\gamma_0=c\gamma$，因为在一次质量谱表示齐性使其对数质量函数平移不变。由 (1) 或 (2)，$c=1$，见[只在一次空间比较初值](../copy/single.md#只在一次空间比较初值)。最后
$$
     \langle\gamma_0,e^{-sH}\gamma_0\rangle
       =\langle\gamma,e^{-sH}\gamma_0\rangle
       =\langle\gamma,e^{-sH}\gamma\rangle ,
$$
第一步用 $w_s\in V\cap V_A$，第二步用一次投影。故 $\gamma_0=\gamma$，(3) 便给真实磁高斯的半径取等与[全阶共形](../copy/oscillator.md#高斯向量和半径误差)。
