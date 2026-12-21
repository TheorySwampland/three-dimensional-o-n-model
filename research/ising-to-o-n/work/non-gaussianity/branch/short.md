# 非单质量时全程快桥的二次低尾

**研究稿，待复核。** 取[磁链闭合](identity.md)的三维临界自由 XY、磁高斯及二荷合格子列，$3/2<\rho<2$。以下保留整条桥在全空间的时间，不截到某个薄带或球。用 $T$ 表总定标实际时间，$\eta$ 为时空占据测度，$\zeta$ 为空间边缘，均按[去掉人工边界](time.md#去掉人工边界)取任意聚点。以 $\mathbb M_{fg}$ 对未归一桥测度积分。$f,g$ 非负非零光滑紧支，且支撑相距正数。先取自由盒、格距极限，最后才送 $t\downarrow0$ 或指数标记速率 $\lambda\to\infty$。

## 结论

用全空间 Fourier 约定 $\widehat G(p)=\phi(|p|^2)$，$\widehat{e^{-m|x|}/|x|}=4\pi/(m^2+|p|^2)$。令
$$
                \mathcal L=(\alpha G)^{-1},\qquad
                J(f,g)=-\langle f,\mathcal L g\rangle .
$$
这里 $G$ 也表示卷积算子，$\mathcal L$ 是 Fourier 乘子 $1/(\alpha\phi(|p|^2))$。本页 $J(f,g)$ 是分离窗的逆核读数，与二荷三点的 $J(r,s)$ 记号分开。若磁质量谱的支撑至少有两个点，则 $J(f,g)>0$，且
$$
 \boxed{\quad
       \mathbb M_{fg}\{T\le t\}
                        =\frac{J(f,g)}{2\alpha}\,t^2+o(t^2).
        \quad}                                                      \tag{1}
$$
在同一情形，全程独立速率 $\lambda$ 的首个标记若存在，记其位置为 $X_*$。取非零非负光滑紧支 $\psi$，其支撑与 $f$ 也有正距，则
$$
     \boxed{\quad
      \mathbb M_{fg}\big[\mathbf1_{\{\text{有标记}\}}\psi(X_*)\big]
                       =\frac{J(f,\psi\,Gg)}{\lambda}
                             +o(\lambda^{-1}).
       \quad}                                                       \tag{2}
$$
$Gg$ 表卷积。若磁谱只有一个质量，(1) 左边为 $O_N(t^N)$，(2) 左边为 $O_N(\lambda^{-N})$，对每个固定 $N$ 都成立。两式都包括了 $R\to\infty$ 的极限质量。特别地，(1) 中的时间律由 $G,\alpha,f,g$ 唯一确定，没有原子。

## 全空间的变换

对光滑有界 $w$，假设 $\inf w>0$，且在某个紧集外为一。置
$$
      Q_\lambda(w)=(\mathcal L+\lambda w)^{-1},\qquad
      Q_\lambda=Q_\lambda(1).
$$
有
$$
              \mathbb M_{fg}\exp[-\lambda\zeta(w)]
                    =\alpha^{-1}\langle f,Q_\lambda(w)g\rangle .      \tag{3}
$$
为证，先取大球 $E$ 包含两窗，记 $C=G_E$。按[时钟的实测矩 (7)](chain.md#实际时间的幂)和[原磁链 (2)](identity.md)，左侧只计球内时的极限为
$$
      \langle f, C(I+\alpha\lambda w C)^{-1}g\rangle .
$$
同前，先在零附近展开再用右半平面延拓即可。令 $V=\sqrt w$，则该式为
$$
 \frac{1}{\alpha\lambda}
      \left\langle V^{-1} f,\,
          \left[I-(I+\alpha\lambda V C V)^{-1}\right]V^{-1}g
      \right\rangle .
$$
球上 $I+\alpha\lambda V C V$ 的逆二次型用
$$
 \sup_{h\in C_c^\infty(E)}
       \left(2\Re\langle k,h\rangle-\|h\|_2^2
                                    -\alpha\lambda\langle Vh,G Vh\rangle\right)
$$
计算。球增大至全空间时，上确界给全空间同一个闭型的逆。确实 $C_c^\infty(\mathbb R^3)$ 是 $\|u\|_2^2+\langle u,Gu\rangle$ 的型核，先在频率侧按权 $1+\phi(|p|^2)$ 的二次空间逼近为 Schwartz 函数，再在实空间截断。权局部可积、在远处有界，由[磁质量谱](chain.md#规范)即知。乘 $V$ 及其逆均保持光滑紧支函数，故同样适用于相应闭型。全空间上 $G$ 是正、自伴、核空间平凡的 Fourier 乘子。由 $V$ 正且有界可逆，$(VGV)^{-1}=V^{-1}G^{-1}V^{-1}$ 按自然定义域成立。代回即得右侧为 $\alpha^{-1}\langle f,Q_\lambda(w)g\rangle$。左侧截断损失由[全程与大球的总变差估计](time.md#去掉人工边界)趋零，这就证明 (3)。

还需一个分别保留前后时间的式子，$\lambda,\mu>0$ 时
$$
 \mathbb M_{fg}\int\psi(x)e^{-\lambda t-\mu(T-t)}\,d\eta(t,x)
       =\frac1\alpha\int \psi(x)(Q_\lambda f)(x)(Q_\mu g)(x)\,dx .
                                                                    \tag{4}
$$
直接用[时钟取点 (2)](palm.md#按时间加权的条件独立性)并送大球到无穷。上面的逆型极限也给相应的 $L^2$ 强收敛，具体地，变分上确界的球内极大点是全空间极大点在该闭型范数下的正交投影，随球穷竭收敛。故两个因子的乘积在 $L^1$ 中收敛。左侧以常数乘 $T e^{-\min(\lambda,\mu)T}$ 控制，即使总时间的期望无穷也能使用总变差估计。

固定 $\lambda>0$，令 $\mu\downarrow0$。在紧集上 $Q_\mu g\to \alpha Gg$ 一致。直接在 Fourier 侧用 $\alpha\phi(|p|^2)|\widehat g(p)|$ 的可积性。于是
$$
     \mathbb M_{fg}\big[\mathbf1_{\{\text{有标记}\}}\psi(X_*)\big]
                  =\lambda\langle\psi\,Gg,Q_\lambda f\rangle .        \tag{5}
$$
这也可直接看作[首标记 (1)](first.md#结论)的全空间版。

## 非局域项的严格符号

由[倒数的正质量分解](../spectrum/rank.md#逆核的正质量)，这里允许 $\phi(0+)<\infty$，有
$$
          \frac1{\phi(x)}
          =a+b x+\int_{(0,\infty)}
                   \frac{x}{x+s}\,d\sigma(s),\quad
               a,b\ge0,\quad\int\frac{d\sigma(s)}{1+s}<\infty .
$$
该页的有理逼近证明在允许常数项 $a$ 时无需 $\phi(0+)=\infty$。若 $\sigma=0$，则因 $\phi(\infty)=0$，只能是单个正留数的自由极点，含质量零的可能。反向单质量也显然给 $\sigma=0$。因此非单质量时，对分离非负窗
$$
      J(f,g)=\frac1\alpha\int_{(0,\infty)} s\,d\sigma(s)
                  \iint f(x)\frac{e^{-\sqrt s|x-y|}}{4\pi |x-y|}
                                                       g(y)\,dxdy>0.   \tag{6}
$$
这一式在两端可积，因支撑正距和上述加权谱总量。

取 $P_t=e^{-t\mathcal L}$。由 (3) 取 $w=1$ 及 Laplace 唯一性，
$$
                  \mathbb M_{fg}\{T\in dt\}
                       =\alpha^{-1}\langle f,P_t g\rangle\,dt .
$$
可先给两侧乘 $e^{-t}$ 得有限测度。$\mathcal L$ 的乘子至多为 $C(1+|p|^2)$，所以紧支光滑测试在其每个幂的定义域中。展开到一阶，常数项因分离为零，即得 (1)。同理 (5) 展开 $\lambda Q_\lambda=I-\mathcal L/\lambda+O(\lambda^{-2})$ 在该测试上的作用，即得 (2)。单质量下 $\mathcal L$ 是常系数二阶微分算子，各阶作用不扩大支撑，故两处展开的全部有限阶系数都为零。

## 快桥只留下两端的时间

现在设 $J(f,g)>0$，按
$$
                 d\mathbb P_\lambda=
             \frac{e^{-\lambda T}}{\mathbb M_{fg}e^{-\lambda T}}
                                                        d\mathbb M_{fg}
$$
取概率。把时间坐标放大 $\lambda$，记得到的测度为 $\eta^\lambda$，质量为 $\lambda T$。具体地将 $\eta$ 推到 $(\lambda t,x)$ 后再乘 $\lambda$。令 $A,B$ 为两个端点。则 $(A,B,\eta^\lambda)$ 依分布收敛为
$$
      \left(A_0,B_0,\,
                \mathbf1_{[0,S]}(t)\,dt\,\delta_{A_0}
                  +\mathbf1_{[S,S+S']}(t)\,dt\,\delta_{B_0}\right).   \tag{7}
$$
其中 $S,S'$ 独立、均为均值一的指数变量，并且与 $(A_0,B_0)$ 独立。端点律为 (6) 中的正测度除以 $J(f,g)$，即把其中的积分核与 $f(x)g(y)$ 相乘再归一。这个极限描述按时间计权的两端驻留。中间格点如何穿越没有由此式确定。

先看空间边缘。在 (3) 取 $w=1+\varphi$，$\varphi$ 非负光滑紧支。因 $w^{-1}g$ 仍为光滑紧支，
$$
       Q_\lambda(w)g=\frac{w^{-1}g}{\lambda}
             -\frac{w^{-1}\mathcal L(w^{-1}g)}{\lambda^2}
                 +o(\lambda^{-2})
$$
于 $L^2$。可由 resolvent 恒等式和 $\lambda Q_\lambda(w)\to w^{-1}$ 强收敛直接得到。于是
$$
           \mathbb E_\lambda e^{-\lambda\zeta(\varphi)}
                    \longrightarrow \frac{J(f/w,g/w)}{J(f,g)} .
$$
还可在 $f,g$ 分别乘端点测试，分母保持不变。这就是 (7) 的空间边缘与端点的联合 Laplace 泛函。总质量 $\lambda T$ 依分布趋于 $S+S'$，且所有固定阶矩收敛。确实 $\mathbb E_\lambda e^{\lambda T/2}$ 有界，由 (3) 取常势时的二阶渐近。上述 Laplace 泛函先给局部弱收敛，与总质量合用得空间紧性，时间则由 $\lambda T$ 控制。任何时空聚点的时间边缘均为 $[0,S+S']$ 上的 Lebesgue 测度。

还须判定两段的次序。取 $0\le\phi\le1$ 光滑紧支，在 $f$ 的支撑上等于一，在 $g$ 的支撑上等于零。由 (4) 对首个速率微分，再使两速率同为 $\lambda$，
$$
        \mathbb E_\lambda\int t\phi(x)\,d\eta^\lambda(t,x)
          =\frac{\lambda^2\langle\phi Q_\lambda^2 f,Q_\lambda g\rangle}
                     {\langle f,Q_\lambda g\rangle}
                              \longrightarrow1 .
$$
的确分母为 $J(f,g)\lambda^{-2}+o(\lambda^{-2})$，上方内积中 $\phi g=0,\ \phi f=f$，故首项为 $J(f,g)\lambda^{-4}$。左边有 $\mathbb E_\lambda(\lambda T)^2$ 以上的统一矩控制，故任一时空极限也满足该期望为一。

在极限中，$\phi$ 读出的时间子测度有质量 $S$，且受 $[0,S+S']$ 的 Lebesgue 测度支配。因此它的时间一阶矩至少为 $S^2/2$，等号只在恰好占据最初的 $[0,S]$ 时成立。$\mathbb E S^2/2=1$，所以几乎处处为等号。另一个端点占据余下全部时间，得到 (7)。

## 第三个窗口有正时间的概率

取有界开集 $D$，边界零测，闭包与两窗的支撑相隔正距。仍考虑非单质量。设
$$
                    I_D=\int_D(\mathcal L f)(x)(\mathcal L g)(x)\,dx .
$$
若 $D$ 非空，则 $I_D>0$，由 (6) 可见两个因子都严格为负。对于 (7) 所用的快速倾斜，实际上
$$
 \boxed{\quad
     \lambda\,\mathbb P_\lambda\{\zeta(D)>0\}\to\frac{I_D}{J(f,g)},
      \qquad
     \mathcal L_{\mathbb P_\lambda}
          (\lambda\zeta(D)\mid\zeta(D)>0)
                        \Longrightarrow\mathrm{Exp}(1).
       \quad}                                                       \tag{8}
$$
这里 $\mathcal L_{\mathbb P_\lambda}$ 表示随机变量的律。尤其若 $D$ 位于两端之间，所说的稀少事件仍然只指正的定标实际时间。

为证，(3) 可取 $w=1+s\mathbf1_D$，$s\ge0$。光滑有界逼近后，左侧由 $\zeta$ 不赋质量给边界得到。此处可在固定大球的局部极限中先用一阶密度，再以离球概率趋零传到全程。右侧由 resolvent 恒等式及一致有界的乘子收敛得到。还有 $s=\infty$ 的版本。左边追加 $\mathbf1_{\{\zeta(D)=0\}}$，右边取 $\mathcal L$ 的闭型在 $D$ 上为零的函数中的限制，所得算子记为 $\mathcal L_D$，在 $L^2(D^c)$ 中使用。这个型域在 $L^2(D^c)$ 稠密，因为含有全部支在 $\overline D$ 外的光滑紧支函数且边界零测。具体地，逆二次型的极大化问题中多出惩罚 $\lambda s\|\mathbf1_D u\|_2^2$。极大点的型范数一致有界，在 $D$ 上二次范数趋零。取弱聚点，用型范数的弱下半连续性及任意在 $D$ 上为零的比较函数，便得所称的限制。

对有限 $s$，因 $wf=f,wg=g$，有
$$
 \langle f,Q_\lambda(w)g\rangle
   =\lambda^{-2} J(f,g)
       +\lambda^{-2}\langle\mathcal L f,Q_\lambda(w)\mathcal L g\rangle .
$$
直接在两边各用一次逆算子恒等式即得。末项乘 $\lambda^3$ 趋于 $\int w^{-1}(\mathcal L f)(\mathcal L g)$。在 $s=\infty$ 时同一展开仍成立，因为 $f,g$ 属于 $\mathcal L_D$ 的定义域，且 $\mathcal L_D f=\mathbf1_{D^c}\mathcal L f$，对 $g$ 同理。故第三阶系数恰为 $D^c$ 上的同一积分。将 $s=0$ 和 $s=\infty$ 两式相减即得 (8) 首项。将固定有限 $s$ 和 $s=\infty$ 两式相减，再除以刚才的差，得到条件 Laplace 极限 $(1+s)^{-1}$，即为 (8) 第二项。

## 以总时间为硬阈值

也可以直接在 $\{T\le t\}$ 条件下观察 (7)。令 $\lambda=1/t$，把该式中的时间和时间质量都乘 $1/t$。两端位置的极限律不变，$(S,S')$ 的极限律改成在
$$
                     s,s'\ge0,\qquad s+s'\le1
$$
上的均匀概率。这是因为从指数倾斜改到这个条件律，密度只须乘 $e^{\lambda T}\mathbf1_{\{\lambda T\le1\}}$ 再归一化。乘子有界，其不连续集在 (7) 的极限下无质量。它恰抵消两个指数密度，三角形面积给出归一化系数。

同一条件律还满足
$$
        \mathbb P\{\zeta(D)>0\mid T\le t\}
                      \sim\frac{I_D}{3 J(f,g)}\,t
                                  \qquad(t\downarrow0).              \tag{9}
$$
确实 (8) 的证明给
$\mathbb M_{fg}[e^{-\lambda T}\mathbf1_{\{\zeta(D)>0\}}]
       \sim I_D/(\alpha\lambda^3)$。
故在 $\mathbb P_\lambda$ 再条件于 $\zeta(D)>0$ 后，$\lambda T$ 的 Laplace 变换在任意 $s\ge0$ 趋于 $(1+s)^{-3}$，即极限密度为 $u^2 e^{-u}/2$。同样乘以上述有界乘子，所得期望趋于 $1/6$。因此
$\mathbb M_{fg}\{T\le t,\ \zeta(D)>0\}\sim I_D t^3/(6\alpha)$，
与 (1) 相除即得 (9)。

这些条件律可以先按格点全程时间的固定阈值取极限，因为总时间的极限律在阈值处无原子。对 $\zeta(D)>0$ 应在极限测度中使用，或先要求格点定标时间超过一个正阈值，取格距极限后再令此阈值趋零。不能把它直接替换成曾经有过一次访问。
