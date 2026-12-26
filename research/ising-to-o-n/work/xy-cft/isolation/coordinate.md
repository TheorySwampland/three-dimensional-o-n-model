# 第一阶响应在两张共形图间的变换

**研究推导，待复核。** 接[有噪声密度](density.md)。用 $\lambda_A$ 表维三标量 $A$ 与两枚磁腿的三点数，
$$
                   \dot\Delta_A=-4\pi\lambda_A .
$$
场的方差单位沿变分保持。若真窗 $\varphi_i$ 原来位于一张平坦图，将其放入第二张图时要把磁维数对窗权的导数一起计入，才能使有噪声密度仅依赖于局部实验。

## 共形因子的对数

设 $g$ 是实 Möbius 变换，窗支撑和变换的极点有正距，记 $\lambda_g(x)=|\det Dg(x)|^{1/3}$。把
$$
  X_i^g=\int\varphi_i(x)\cdot\lambda_g(x)^\Delta\Phi(gx)\,dx,
   \qquad
  T_i^g=\int\varphi_i(x)\cdot\lambda_g(x)^\Delta
                              \log\lambda_g(x)\,\Phi(gx)\,dx.
$$
$X_i$ 表 $g$ 为恒等时的读数。对有噪声测试 $G(v)=\mathbb E f(v+Z)$，
$$
 \boxed{\quad
       \mathcal V(A)(G(X^g))+
            \dot\Delta_A\sum_i\mathbb E[T_i^g\partial_iG(X^g)]
                    =\mathcal V(A)(G(X)).
       \quad}                                                        \tag{1}
$$
在第一项中窗权按当前 $\Delta$ 固定。内部群和方差单位的校正项均服从相同规则。

先说明对复指数测试的公式。按[孔的定义](insertion.md#指数窗和孔的极限)，令切去的半径为 $u$，把插入中心写成 $gz$，维三的权与体积抵消。原来的磁窗被删去 $|g x-g z|\le u$ 的部分，和未变换时 $|x-z|\le u$ 相比，只有紧集内宽度 $O_g(u)$ 的环带差。在该紧集上
$$
            |g x-g z|=\lambda_g(z)|x-z|\big(1+O_g(|x-z|)\big).
$$
比较两种删孔：用[单壳展开](../exit/broad.md#点腿与近端积分)，对内外半径与 $u$ 可比的任意部分环带，余项为 $O_g(u^\eta)$，主项取
$$
                 \lambda_A\, n_F(z)\int |x-z|^{-3}\,dx
$$
的有向环带积分。这里点态与一枚磁点相乘的奇谱余量界逐点成立，故限制到环带的任意部分也可用，二阶 Taylor 余量只用各窗支撑及上界。把变换后的孔改为半径 $u/\lambda_g(z)$ 的圆孔，只另付 $O_g(u)$。两种配对之差遂为 $4\pi\lambda_A \log\lambda_g(z)\,n_F(z)$ 加趋零余项。对 $z$ 积分，并用两次单位扣除相同，得到 (1)。两图的无穷点都远离窗，插入可在小球中反演，尾积分绝对收敛。

对一般有界 $f$，三角多项式已区分有限报告空间的有限有号测度。由[密度 (1)、(2)](density.md#结论)两端都是这种测度，故 (1) 仍成立。特别是 $Y^g=X^g+Z$ 的下述两项之和，
$$
               v_{A;X^g}(Y^g)
                +\dot\Delta_A\,
                    \mathbb E\big[\sum_i Z_i T_i^g\mid Y^g\big],
                                                                    \tag{2}
$$
恰为 $v_{A;X}(Y^g)$。这里 $Y^g$ 与 $Y$ 同律。若各窗原在不同的图中，先按各自的 $\log\lambda$ 补一项，之后作共同换图即由 (1) 与共形因子的乘法公式保持不变。

## 一阶再生

在[双图表](../exit/globe.md)上取此规则给出的密度 $v_A^{\rm sph}$。在第一图中心平坦部分，按[共同噪声的记法](../exit/joint.md)以 $J$ 解码粗表，细格物理宽度 $d=\lambda\epsilon$。$\lambda$ 是一个固定正数，与 $\lambda_A$ 无关。设 $D=\epsilon^K$，$m\le\epsilon^{-1/20}$。对任意固定 $T>0$，取再生阶 $k$ 充分大，则
$$
 \left|\mathbb E[v_A^{\rm sph} J]
             -\mathcal V(A)(F)-\dot\Delta_A\log d\,N(F)\right|
                    \le C_T\|A\| \epsilon^T .                      \tag{3}
$$
这里 $F=G(S)$ 为真正的粗读数，$N(F)=\mathbb E[S\cdot\nabla G(S)]$。允许 $|f|\le1$，或固定紧支及 $C^k$ 范数上界的去噪复指数。只要求解码所用的小窗全在平坦格中。

先限制至参与解码的第一图坐标。由 (1)、(2) 及子表条件期望，在物理坐标中密度是标准的窗响应加 $\dot\Delta_A\log d$ 乘一次振幅变分。解码给估计量 $\widehat S$，新增独立噪声与原噪声的像合起来仍为标准高斯，线性组合系数保持固定。由三角多项式测试和上面的高斯分部积分，左边第一项恰为
$$
              \mathcal V(A)(G(\widehat S))+
                       \dot\Delta_A\log d\,N(G(\widehat S)).
$$
固定复指数从有界测试用各固定矩逼近即可。

由[光滑再生](../exit/decode.md#细格中解码粗表)，$\widehat S-S$ 各个固定阶矩的欧氏范数至多 $C m^{3/2}\epsilon^k$。再生磁窗仍有一致的一阶界、重叠数及支撑半径，因一阶再生误差只多付 $C\epsilon^{-1}$。因此可在 $S,\widehat S$ 同时取[小球近似 (3)](density.md#一枚小球)，先选二进数 $r\asymp\epsilon^J$，$J$ 使 $C m^B r^{\eta/2}\le\epsilon^{T+1}$。积分域取相同的球。在局部和 $U_r$ 的第一项中，测试改变至多付二阶范数 $C m^{3/2}\epsilon^k$，因 $\nabla G$ 的方向界只用有界测试和标准高斯，复指数时用高矩。该项系数普通二阶范数至多 $C m^B r^{-6}\|A\|$。$N$ 一项直接由光滑性及信号矩得 $C m^B\epsilon^k$ 的误差，允许再乘对数。最后令 $k$ 胜过 $T+6J+B+10$ 即得 (3)。这里局部和近似的 $B,\eta$ 不依赖再生阶，所用 $J$ 也不依赖它。

在[插值余项](../exit/far.md#增加严格收缩的坐标) $R_F$ 中，$\mathcal V(A)$ 和 $N$ 都消失。于是若 $J_{R_F}$ 指作同一线性组合的解码读数，由[插值系数](../exit/broad.md#插值与结论)可将 $T$ 预取稍大后得到
$$
                            |\mathbb E[v_A^{\rm sph}J_{R_F}]|
                               \le C_T \|A\| \epsilon^T .
$$
这允许在比较公式的第一份真实场中预先减去任意选定的维三响应。要同时在局部化中减去它，另需[两端加法](additive.md)的条件。
