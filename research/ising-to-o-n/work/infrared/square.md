# 四个探针迫使横向电流在长波上有涨落

## 结果

固定三维最近邻铁磁 XY 模型的零场无限体积自由态。记 $G(x)=\langle z_0\bar z_x\rangle$，$z_x=e^{\mathrm i\theta_x}$，$X_R=\sum_{x\in Q_R}G(x)$，$B_R=\sum_{x\in Q_R}G(x)^2$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$D_R=X_R^2/R^3$。取 $K$ 为[相位曲率](decay.md)，即无源 Fourier 整数流的协方差。下文只需格点自旋的有限支撑读数，未假设连续极限有 Ward 流。

**命题。** 若沿某列整数 $R\to\infty$ 有

$$
 B_R\le C_{\rm bub} D_R,                                                            \tag{1}
$$

则有有限组光滑紧支向量场，按 $R^{-1}$ 振幅拉回格点边后，沿该列每个充分大 $R$，其中至少一个的 $K$ 方差有严格正的统一下界。这里允许离散拉回的连续波形随 $R$ 变化，但共同支撑有界且每阶光滑范数一致有界。特别地

$$
 \|\widehat K(k)\|=o(|k|)\quad (k\to0)                                       \tag{2}
$$

不可能成立。这个结论是**下界**。它不提供临界电流上界，也没有证明 (1) 在所有临界模型成立。

## 相位的三种读数

先在有限自由图上取实边相位 $A$。选有向流的散度约定，使源为整数荷 $h$ 时，梯度 $\nabla\phi$ 与流的配对等于 $h\cdot\phi$。令 $F_A(h)$ 是源为 $h$ 的整数流总权乘 $e^{\mathrm i A\cdot I}$ 后的和，分母恒为无源无偏移配分函数。写 $C(h)=F_0(h)$。这是 $\langle e^{-\mathrm i h\cdot\theta}\rangle$，有 $C(a-b)=G_{ab}$。显然

$$
 |F_A(h)|\le C(h),\qquad F_A(-h)=\overline{F_A(h)},\qquad
 F_{A+\nabla\phi}(h)=e^{\mathrm i h\cdot\phi} F_A(h).
$$

把 $\cos\nabla_e\theta$ 换成 $\cos(\nabla_e\theta+A_e)$，记相应无归一化密度比为 $U_A=\exp(H_A-H_0)$，则 $F_A(h)=\langle U_A e^{-\mathrm i h\cdot\theta}\rangle$。所有相位与荷支撑有限时，这些量都可取自由极限。

下面用三种比较。第一种只在真空中读方差 $V(A)=A^{\mathsf T}K A$。有
$0\le1-\langle U_A\rangle\le V(A)/2$。若 $A$ 与磁观测 $P$ 分居某个坐标反射面两侧，二者的支撑到镜面均有正距离，则

$$
 \left|\langle (U_A-1)P\rangle\right|
 \le \sqrt{V(A)}\,\|P\|_2.                                                   \tag{3}
$$

确实 $U_A U_{\vartheta A}=U_{A+\vartheta A}$，反射平方范数为
$F_{A+\vartheta A}(0)-2F_A(0)+1\le V(A)$。反射翻转的边同时翻转相位。用反射正性和普通 Cauchy–Schwarz 即得 (3)。

第二种比较在两份独立真空合图上进行。沿用[双定向计数](sharpness/flow.md#平方恒等式)，给定无向重图 $m$ 记 $N_h$ 为散度 $h$ 的定向数，令

$$
 p_h(m)=N_{2h}(m)/N_0(m),\qquad S=I+I'
$$

其中 $I,I'$ 为原来两份物理流。合图下 $N_0>0$，给定 $m$ 后 $S$ 来自和定向，差定向独立同律。则

$$
 \boxed{\quad
 \mathbb E p_h=C(h)^2,\qquad
 \mathbb E p_h p_g=C(h+g)C(h-g),\qquad
 \mathbb E p_h e^{\mathrm i A\cdot S}=|F_A(h)|^2 .
 \quad}                                                                       \tag{4}
$$

第一式与第三式把差定向改成源 $2h$，两物理源变成 $h,-h$；第二式把两套定向都改源。无遗漏的零权扇区，因为能定向为任一偶散度的重图也能定向成零散度。若 $\mathcal H$ 是任意有限带重数的整数荷族，由 Cauchy–Schwarz 及 $(1-\cos t)^2\le t^2$ 的常数倍界，

$$
 \sum_{h\in\mathcal H}\left(C(h)^2-|F_A(h)|^2\right)
 \ \le\ 2\sqrt{V(A)}
 \left(\sum_{h,g\in\mathcal H} C(h+g)C(h-g)\right)^{1/2}.                      \tag{5}
$$

第三种比较取四个标签 $a,b,c,d$，$h=a+c-b-d$。取下面三对物理源，仍以真空配分函数的平方作共同分母，读为总流 $S$ 上的非负测度：

$$
 P=(a-b,c-d),\qquad Q=(a-d,c-b),\qquad T=(h,0).
$$

作为测度，有

$$
 T\le P+Q,\qquad P\le T+Q,\qquad Q\le T+P.                                    \tag{6}
$$

给定重图及和定向，三者的和源都是 $h$，$S$ 只看和定向。差定向的三种计数依次对应散度
$a+d-b-c,\ a+b-c-d,\ a+c-b-d$。由[四端的普通三角](../os/direction.md)得 (6)。只对 $1\pm\cos(A\cdot S)$ 积分时，(6) 完全由前述局部读数表示，故与 (3)、(5) 一样可取无限体积极限。

## 探针几何

在缩放后的 $(t,x,y)$ 坐标中取四个小立方体，各以

$$
 A_0=(-3,-3,0),\quad B_0=(-3,3,0),\quad
 C_0=(3,3,0),\quad D_0=(3,-3,0)
$$

为中心，半径 $\delta<1/8$ 后定。放大 $R$ 倍取格点集合，分别记为 $A_*,B_*,C_*,D_*$。另记 $g_R=G(6R e_0)$，$N=R^3$。由 (1) 及[厚壳和轴向对数凸比较](scale.md)，$g_R\asymp X_R/N$。具体地，$X_{aR}/X_R\le C\sqrt{C_{\rm bub}}\,a^{3/2}$ 由 Cauchy–Schwarz 给出，先取小 $a$ 得厚壳质量，再把轴值向任何固定倍距离外推。由 $g(|x|_1)\le G(x)\le g(|x|_\infty)$ 和轴向对数凸性，对任意固定 $\epsilon>0$ 可取 $\delta$ 小到使四条侧边探针的任意端点对均有

$$
 (1-\epsilon)g_R\le G_{ab},G_{bc},G_{cd},G_{da}\le(1+\epsilon)g_R .           \tag{7}
$$

这里 $g(r)=G(r e_0)$。例如 $\log g(3R)-\log g(7R)$ 一致有界，所以在 $[5R,7R]$ 的每步对数变化为 $O(1/R)$。所有不同探针间的其他二点也有 $O(g_R)$ 上界。

取平滑标量 $\lambda(t)$，在 $t\le-1$ 时为零，在 $t\ge1$ 时为 $\pi$。取 $\chi(x,y)$ 支在 $|x+3|,|y|<1$，在 $|x+3|,|y|<1/2$ 时为一。取实边相位 $A$ 仅在时间边上非零，其值是 $\lambda(t/R)$ 的逐边差分乘 $\chi(x/R,y/R)$。它与 $AB,CD,CB$ 每对探针都可由某一坐标面分开。写 $AD$ 这对探针附近的规函数为 $\phi=\lambda(t/R)$，外部用固定缩放后的光滑截断，令它在 $|t|\le4R,\ |x+3R|,|y|\le R/2$ 上仍为该函数，并在半径 $10R$ 外为零。则 $A-\nabla\phi$ 在该长方体的内部为零，支撑可用固定光滑单位分解切为六个相位 $A_i$，每个与 $AD$ 两个探针同处的一侧由某一坐标面隔开。取分解时可将长方体稍缩小，以容纳边差分的一个格步误差和镜面取整。所有七个相位具有命题中的光滑性和共同支撑。

## 四点质量和相位冲突

若结论失败，可沿子列假设 $V(A),V(A_i)\to0$。对前三对探针，把 (3) 中 $P$ 取为两组自旋和的共轭乘积。由[四点上界](../switch/identity.md)和固定倍数比较，
$\|P\|_2\le C N X_R\le C' N^2 g_R$。由于各项实部亏损非负，得到

$$
 \sum_{a,b} (G_{ab}-\Re F_A(a-b))=o(N^2g_R)
$$

以及 $CD,CB$ 的同一结论。对 $AD$ 和每个 $A_i$ 先得同样结论。由 $1-\cos(\sum_{i=1}^6 s_i)\le6\sum_i(1-\cos s_i)$，在同一源流中合并六项，再把规相位加回，得到
$\sum_{a,d}(G_{ad}+\Re F_A(a-d))=o(N^2g_R)$。所以按均匀独立点对的比例，四条边上的 $F_A/C$ 分别趋于 $1,1,1,-1$（以 $AD$ 为负），用到 $|F_A|\le C$ 和 (7)。

把 $\mathcal H$ 取为所有四点组的 $h=a+c-b-d$。有

$$
 \sum_{h,g\in\mathcal H} C(h+g)C(h-g)\le C (N B_{20R})^4
                    \le C'(N g_R)^8.                                       \tag{8}
$$

第一步先用 $2uv\le u^2+v^2$，每个中性八腿读数按[逐分量 Wick 界](../os/cluster.md)放大成有限个四对乘积的和。平方后每一对的两端分别求和至多给 $C N B_{20R}$，即使两个变量取同一格点也按标签分别求和。第二步用 $B_{20R}\lesssim B_R$（立方块交叠与 $G^2$ 的半正定性）和 (1)。由 (5)，四点组的均匀平均满足

$$
 \mathbb E_{a,b,c,d}\big[C(h)^2-|F_A(h)|^2\big]=o(g_R^4).
$$

另一方面，由[四荷反向比较](charged.md)取 $p=a-b,\ q=c-d$，有 $C(h) C(p-q)\ge G_{ab}^2G_{cd}^2$。四点上界给 $C(p-q)\le C g_R^2$，故 $C(h)\ge c_*g_R^2$，其中 $c_*>0$ 可对所有 $\delta\le1/8$ 一致取定。由此对比例趋一的四点组有 $|F_A(h)|/C(h)\to1$。

最后选每个尺度上一组同时满足上述趋近的四点。对 (6) 用 $1-\cos(A\cdot S)$，其中 $P$ 的积分为 $o(g_R^2)$，$Q$ 的积分为 $2G_{ad}G_{cb}+o(g_R^2)$。所以 $T$ 的积分恰为 $2G_{ad}G_{cb}+o(g_R^2)$。同理对 $1+\cos(A\cdot S)$ 得 $T$ 的积分为 $2G_{ab}G_{cd}+o(g_R^2)$。因此

$$
 C(h)=G_{ab}G_{cd}+G_{ad}G_{cb}+o(g_R^2),\qquad
 \Re[F_A(h)F_A(0)]=G_{ab}G_{cd}-G_{ad}G_{cb}+o(g_R^2).
$$

对虚部须保留三角式的测度形式。由 $T\le P+Q$，以及
$|\sin t|\le\sqrt{2(1\mp\cos t)}$，Cauchy–Schwarz 分别在 $P,Q$ 上使用，得 $|\Im[F_A(h)F_A(0)]|=o(g_R^2)$。这一步亦可先在有限盒作再取极限。因 $F_A(0)\to1$，两式与 $|F_A(h)|/C(h)\to1$ 冲突。实际上只需四条边二点双向可比，故 (7) 无需取趋零的 $\epsilon$。命题成立。

若 (2) 成立，所有上述光滑相位的方差均趋零。事实上其格点 Fourier 变换以 $C_l R^2(1+R|k|)^{-l}$ 控制，直接用离散逐次分部求和可得。代入谱二次型，变量换成 $Rk$ 后用 (2) 及支配收敛便得矛盾。

## 同尺度的定量下界

上述证明还给出同尺度的横向频谱下界。只要求厚壳条件 $X_{\lfloor aR\rfloor}\le(1-c)X_R$，其中 $a,c\in(0,1)$ 固定。则对充分大的这些尺度，

$$
 \boxed{\displaystyle
 \widehat K_{00}(0,R^{-1},R^{-1})
 \ \ge\ \frac{c'}{R}\left(\frac{D_R}{B_R}\right)^4 .}                         \tag{9}
$$

证明中 (7) 仍有固定的双向可比，$g_R\asymp X_R/R^3$。将 (8) 右侧再乘 $(B_R/D_R)^4$ 即仍成立。记七个相位方差的最大值为 $V_R$。若 $V_R(B_R/D_R)^4$ 能沿某子列趋零，则 $V_R\to0$（$D_R\le C B_R$），且 (5) 仍给全部前述的趋零估计。故有 $V_R\gtrsim (D_R/B_R)^4$。

令 $f(p)=\widehat K_{00}(0,p,p)$。由[横向坐标的 Poisson 核表示](decay.md#一条直线足够)，$\widehat K_{00}$ 对每个横向变量 $s=2-2\cos p_i$ 是非负、递增、凹函数。确实实自旋电流的横向谱每项为 $a/(b+c s)$，而相位曲率为常数减去这些项。沿其余坐标以几乎处处的切片先证，再用[离零点连续性](stiffness.md#两端紧性)传递到所需切片。故每个横向变量放大 $L\ge1$ 倍时，值至多增大 $L^2$ 倍，用到 $s(Lp)\le L^2 s(p)$（$0<p\le Lp\le\pi$）。连用两次，再把每个分量自身方向的频率降为零，得到

$$
 \|\widehat K(k)\|\le 3(1+R|k|)^4 f(1/R)\qquad\text{几乎处处}.
$$

因此由上节的光滑相位 Fourier 界，$V_R\lesssim R f(1/R)$，得 (9)。

特别地，在 $\beta_\chi\le\beta\le\beta_m$，[折叠所给纪录尺度](anisotropy.md#纪录半径)满足厚壳条件且 $B_R\lesssim D_R\log R$。所以在这个区间每一点上都无条件有

$$
 \limsup_{p\downarrow0}p^{-1}(\log(1/p))^4
                   \widehat K_{00}(0,p,p)>0.                                 \tag{10}
$$

如果 $\limsup_{R\to\infty}\log X_R/\log R>3/2$，取严格介于二者间的 $\gamma$，再取 $X_R/R^\gamma$ 的二进历史纪录，则这些尺度上 $B_R\lesssim D_R$，(10) 可以去掉对数。若 $B_R\lesssim D_R$ 在全部尺度成立，则 $f(p)\gtrsim p$ 在全部小频率成立。反向，若假定有某个 $\epsilon>0$ 满足全部电流对 $K_{ij}(x)=O((1+|x|)^{-4-\epsilon})$，则由[谱与衰减](decay.md)取 $1<\alpha<\min(2,1+\epsilon)$ 即与 (10) 冲突。该排除也适用于仅对单线 $L(t)$ 给出这种加强幂次的情形。
