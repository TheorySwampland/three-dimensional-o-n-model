# 球面外的反射与严格的高斯支配

设 $d\ge1$，整数 $N\ge1$。在偶周期最近邻格上取单位球面自旋，权重为
$$
      \exp\left(\beta\sum_{\{x,y\}}s_x\cdot s_y+\sum_x U(s_x)\right)
$$
乘积均匀先验，$\beta>0$，$U$ 为实连续单点势。各周期为至少四的偶数。以下亦适用于这一规格在 $\mathbb Z^d$ 上的任意平移不变 Gibbs 态。以下为研究推导，待独立复核。

## 结论

每条无向边任取方向，给出有限支撑的向量权 $h_e\in\mathbb R^N$。存在只依赖 $d,N,\beta,\operatorname{osc}U$ 的 $\delta>0$，使
$$
 \boxed{\quad
    \log\mathbb E \exp\left(\sum_{e=xy}h_e\cdot(s_x-s_y)\right)
       \le \left(\frac1{2\beta}-\delta\right)\sum_e |h_e|^2 .
 \quad}                                                               \tag{1}
$$
这里方向取反时同时令 $h_e$ 取负。常数对所有实源及所有体积一致。结论加强通常高斯支配的二次常数。它给出的显式改进较小。对无单点势的自旋点积二点，[球谐反射代价](port-rp.md)另给出较精细的系数。

在 $d\ge3$ 的无限格上，令 $L$ 为每条最近邻边权一的正 Laplace 算子，$m$ 为平移不变信息下 $s_0$ 的条件均值。对任意有限支撑的向量源 $f$，不要求和为零，
$$
  \log\mathbb E\exp\left(\sum_x f_x\cdot(s_x-m)\right)
         \le \left(\frac1{2\beta}-\delta\right)
                   \langle f,L^{-1} f\rangle .                          \tag{2}
$$

## 可插入的正交核

在实 Hilbert 空间 $\mathcal H=\bigoplus_{k\ge0}\operatorname{Sym}^k\mathbb R^N$ 中置
$$
 \Phi(x)=\left(\frac{\beta^{k/2}}{\sqrt{k!}}x^{\otimes k}\right)_{k\ge0},
       \qquad \psi(x)=e^{-\beta |x|^2/2}\Phi(x).
$$
则
$$
   \langle\Phi(x),\Phi(y)\rangle=e^{\beta x\cdot y},\qquad
   \langle\psi(x),\psi(y)\rangle=e^{-\beta|x-y|^2/2}.
$$
$\psi(x)$ 在全部实 $x$ 上线性张成稠密子空间，因为一个向量与其内积若恒为零，则按每阶齐次幂读取所有坐标均为零。因此对任意 $v\in\mathbb R^N$，平移 $\psi(x)\mapsto\psi(x+v)$ 延拓为实正交算子。

记 $T(s,t)=e^{\beta s\cdot t}$。给每条边选一个实正交算子 $O_e$，在反向边上取其伴随。置
$$
         T_e(s,t)=\langle\Phi(s),O_e\Phi(t)\rangle .
$$
在周期图上，
$$
                 \mathbb E\prod_{e=xy}\frac{T_e(s_x,s_y)}{T(s_x,s_y)}
                    \le1.                                              \tag{3}
$$
事实上，用双镜面沿任一坐标方向将周期图分成镜像两半。每条切边的核是两个向量的内积，且同一侧向量的 Gram 核都是 $T$。切边上的向量取 Hilbert 张量积，两半各自积分。在所得内积上用 Cauchy–Schwarz，两张镜像图的所有切边核恢复成 $T$，各自内部边按原算子或其伴随反射。单点势完全保留。在原有算子、其伴随及恒等算子的有限集合中，选配分最大且非恒等边最少的图。最大值至少为原配分，故为正。如仍有非恒等边，取一对切过它的镜面。两次反射都必须仍有最大配分，而非恒等边数的平均严格减少，矛盾。由此得 (3)。

若各个替换核连续且严格正，则 (3) 也成立于任意平移不变 Gibbs 态。记有限个比值的乘积为 $D$，将它在大偶周期盒中按固定正密度、互不接触的方式平移 $k_L$ 份。任意子集的乘积仍由 (3) 控制，故对 $u>0$，
$$
        \mathbb E^{\rm per}\prod_a(1+uD_a)\le(1+u)^{k_L}.
$$
无限态在盒中的边缘与周期律比较，密度比至多为 $e^{O(L^{d-1})}$，因为给定外部只改变表面边。由 Jensen 和平移不变性，先送 $L\to\infty$，得到
$\mathbb E\log(1+uD)\le\log(1+u)$，再送 $u\downarrow0$。这也见[周期配分的转移](../../continuity/plane.md#从周期配分传回任意态)。

## 两个平移球面

对单边非零 $h$，令 $b=h/|h|$，$q=|h|/(2\beta)$，取
$$
        x=s-qb,\qquad y=t+qb,\qquad
        a(z)=(|z|^2+q^2-1)(b\cdot z).
$$
由两个球面的方程，
$$
       a(x)=-2q(b\cdot s-q)^2,\qquad
       a(y)= 2q(b\cdot t+q)^2 .                                      \tag{4}
$$
取 $v\in\mathcal H$ 使 $\langle v,\Phi(z)\rangle=a(z)$。其一次坐标是 $(q^2-1)b/\sqrt\beta$，三次坐标是
$\sqrt{6/\beta^3}$ 乘 $\sum_{j=1}^N e_j\otimes e_j\otimes b$ 的正交对称化，其他坐标为零。令 $R$ 为在 $v$ 的正交补上固定、在 $v$ 上反号的正交反射。定义
$$
       T_h(s,t)=e^\beta\langle\psi(x), R\psi(y)\rangle .
$$
由平移的正交性和 $|s|=|t|=1$，这是 (3) 允许的核。用 (4) 得到精确等式
$$
 \begin{aligned}
  \frac{T_h(s,t)}{T(s,t)}
    &=\exp\left(h\cdot(s-t)-\frac{|h|^2}{2\beta}\right)(1+\Gamma_h(s,t)),\\
    \Gamma_h(s,t)&=
       \frac{8q^2 e^{-\beta x\cdot y}}{\|v\|^2}
                         (b\cdot s-q)^2(b\cdot t+q)^2\ge0 .
 \end{aligned}                                                         \tag{5}
$$
确实若取恒等代替 $R$，只得到第一行的指数因子。在两半平移之间插入此反射，额外贡献为 $-2a(x)a(y)e^{-\beta x\cdot y}/\|v\|^2$。取 $h=0$ 时用原核，置 $\Gamma_0=0$。所用各核均严格正。故对任意边函数有
$$
 \mathbb E\exp\left(\sum_{e=xy}h_e\cdot(s_x-s_y)
               -\frac1{2\beta}\sum_e |h_e|^2\right)
       \prod_{e=xy}(1+\Gamma_{h_e}(s_x,s_y))\le1,                     \tag{6}
$$
其中乘积也在期望内。

## 系数不依赖源的大小

先设 $|h_e|\le8\beta$。对单条非零边，此时 $q\le4$，$|x|,|y|\le5$，且
$$
       \|v\|^2\le D_*:=225/\beta+6N/\beta^3.
$$
令
$$
  a_* =\frac{2e^{-25\beta}}{\beta^2 D_*},\qquad
  c_* =\frac{a_*}{1+40000\beta^2 a_*}.
$$
由 (5) 及 $\log(1+u)\ge u/(1+u)$，得到
$$
        \log(1+\Gamma_h(s,t))\ge
             c_* |h|^2(b\cdot s-q)^2(b\cdot t+q)^2 .
$$
这里用 $|h|^2(b\cdot s-q)^2(b\cdot t+q)^2\le40000\beta^2$。

将原律按整个线性源 $\sum h_e\cdot(s_x-s_y)$ 指数倾斜并归一。此律下给定任一相邻两点外的自旋，两点条件密度相对于乘积均匀概率至少为
$$
                 c_0=\exp(-136 d\beta-2\operatorname{osc} U).
$$
确实涉及这两个点的边至多 $4d$ 条，各边原作用振幅至多 $2\beta$，线性源的振幅至多 $4|h_e|\le32\beta$。两点上 $(b\cdot s-q)^2(b\cdot t+q)^2$ 的乘积先验均值为 $(1/N+q^2)^2\ge 1/N^2$。因此 (6) 在倾斜律下对附加因子取对数并用 Jensen，给出 (1) 对这些边至少有改进 $c_0c_*/N^2$。

一般情形，仅对 $|h_e|\le8\beta$ 的边保留线性源并应用上一步。每条其余边逐点满足
$h_e\cdot(s_x-s_y)\le2|h_e|\le |h_e|^2/(4\beta)$。故可取
$$
                  \delta=\min\left(\frac{c_0c_*}{N^2},
                                       \frac1{4\beta}\right)>0 .
$$
这证明 (1)。

## 任意局部源

对有限支撑 $g$ 取 $h_{xy}=g_x-g_y$，(1) 给出 (2) 在 $f=Lg$ 上的结论。对 $d\ge3$ 的一般有限支撑 $f$，按[任意平移态的格林核逼近](../../continuity/ergodic.md#一任何平移不变态的高斯支配)，取 $P=I-L/(4d)$ 和 $f_n=(1-P^n)f$。$f_n$ 是有限支撑向量的 $L$ 像，按联合平移谱定理，左侧指数中的线性统计量在 $L^2$ 下趋向 $\sum_x f_x\cdot(s_x-m)$。$\sum_x|f_{n,x}|\le2\sum_x|f_x|$ 给出指数的一致有界性，而右侧按 Fourier 积分支配收敛。这就得到 (2)。

## 三维有序态的严格振幅界

取 $d=3$，零单点势，整数 $N\ge2$，任意 $0<\beta<\infty$ 和磁化 $m e$ 满足 $m>0$ 的任意平移遍历 Gibbs 态 $\nu$。取单位 $b\perp e$，以 $B$ 表示该平面内 $Be=b,\ Bb=-e$、其余方向为零的生成元。记
$$
   d_B=\nu[(Bs_0)\cdot(Bs_{\mathbf e_1})],\qquad
   c_N=e^{-12\beta}/N .
$$
由[平移遍历态的分类](../../continuity/sphere.md)及晶格对称性，$d_B$ 与所取坐标键无关。按[有序场归一化](../../longitudinal-zero/proof.md#定理)，实尺度 $R\to\infty$ 下，$\Psi_R(g)=R^{-5/2}\sum_x g(x/R)(s_x-me)$ 的极限二点核为
$a_T(I-ee^{\mathsf T})/(4\pi |x-y|)$。则
$$
 \boxed{\qquad
     m^2<\frac{m^2}{d_B}
           <\frac{m^2}{d_B-2\beta c_N^2}
           \ \le\ \beta a_T\ \le\ 1-2\beta\delta<1 .
 \qquad}                                                            \tag{7}
$$
上界的 $\delta$ 就是 (1) 的常数，取 $U=0$。下界没有用到 (1)。

取非零实 $f\in C_c^\infty(\mathbb R^3)$，$f_x=f(x/R)$，$g=-\Delta f$。在 (1) 中取 $h_{xy}=uR^{-1/2}(f_x-f_y)b$ 并在 $u=0$ 求二阶导，得到
$$
 \operatorname{Var}_\nu\left(R^{-1/2}\sum_x (Lf_\cdot)_x\, b\cdot s_x\right)
       \le (\beta^{-1}-2\delta)R^{-1}\sum_{xy}(f_x-f_y)^2 .
$$
求和中每条无向键计一次。格点读数与 $b\cdot\Psi_R(g)$ 的差为 $O(R^{-3/2})$，由二阶中心差分的四阶余项和 $|s_x|=1$ 可得。左侧趋于 $a_T\int|\nabla f|^2$，右侧的格点能量趋于 $\int|\nabla f|^2$，即得上界。

下界从[格点 Ward 恒等式](../../continuity/ergodic.md#五格点-ward-下界)再扣除一项条件方差。写 $\mathcal O$ 为奇子格的全部自旋，负对数权在旋转 $R^{-1/2} f_x B$ 下的变分为
$$
    D_R=\frac{\beta}{\sqrt R}\sum_{x\ {\rm 偶}}
                 s_x\cdot B\sum_{y\sim x}(f_x-f_y)s_y .
$$
给定任一子格，另一个子格的自旋独立，每点协方差矩阵至少为 $c_N I$。确实单点密度相对球面均匀律至少为 $e^{-12\beta}$，对减去任意实常数后的平方积分即可。先固定奇子格并在偶点取条件方差，再对每个邻点和使用给定偶子格后的独立性，得到
$$
 \begin{aligned}
 \mathbb E_\nu\operatorname{Var}(D_R\mid\mathcal O)
 &\ge \frac{\beta^2 c_N}{R}\sum_{x\ {\rm 偶}}
       \mathbb E_\nu\left|B\sum_{y\sim x}(f_x-f_y)s_y\right|^2\\
 &\ge\frac{2\beta^2c_N^2}{R}\sum_{xy}(f_x-f_y)^2,
 \end{aligned}
$$
其中 $\operatorname{Tr}(B^{\mathsf T}B)=2$。另一方面，$\mathbb E_\nu\operatorname{Var}(b\cdot\Psi_R(g)\mid\mathcal O)=O(R^{-2})$，且 $\nu[D_R^2]=\beta d_B R^{-1}\sum_{xy}(f_x-f_y)^2$。因此将 $D_R$ 换成 $\mathbb E_\nu[D_R\mid\mathcal O]$ 后，它和 $b\cdot\Psi_R(g)$ 的内积仍趋于 $m\int|\nabla f|^2$。条件投影后的 Cauchy–Schwarz 给
$m^2\le(\beta d_B-2\beta^2c_N^2)a_T$，特别保证分母严格正。由有限能量有 $d_B<1$，这完成 (7)。
