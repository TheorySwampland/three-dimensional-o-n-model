# 一张平面净流精确读取各向同性真热导数

研究推导，待复核。固定有限整数 $N\ge2$。每条真实物理边的热评分都可只读同一个内平面上的**整数净流**，不必读相反方向抵消的箭头，也不必读其它分量的边重数。这里的热评分用于对共同 $O(N)$ 旋转不变的读数求导。热评分是圆周上对称正跳的代价，关于非零净流大小有一致的线性双边界。没有证明带荷净流的总代价一定大于无荷净流的总代价。

## 结论

取任意有限铁磁图，指数为 $\sum_e t_e s_i\cdot s_j$，每条无向边一次，$t_e>0$。若有同向非负场，接一个共同的额外自旋，所有读数也改写成旋转不变量。选同一个内平面，把该平面上的自旋写成 $r_i e^{\mathrm i\phi_i}$，每边选定向。展开
$$
   e^{t_e r_i r_j\cos(\phi_i-\phi_j)}
      =\sum_{n_e\in\mathbb Z} I_{|n_e|}(t_e r_i r_j)
                     e^{\mathrm i n_e(\phi_i-\phi_j)}.
$$
记无源净流律为 $\mathbb P_0$。对任意同旋不变读数 $F$，在积分中另乘 $F$，以新总量归一后记为 $\mathbb P_F$，只在展开系数非负、总量严格正时使用。特别可取 $F=s_x\cdot s_y$，也可用多个点积的乘积。事实上每项或给出平面角荷，或给出正交分量的坐标乘积，后者的积分由逐分量反射和非负幂展开非负。

令
$$
 \nu=\frac{N-2}{2},\qquad
 \Phi_N(t)=\int_{S^{N-1}} e^{t s_1}d\sigma(s),\qquad
 L_N(t)=(\log\Phi_N)'(t).
$$
存在一族 $a_t(n)$，偶于 $n$，$a_t(0)=0$，有
$$
 \boxed{\quad
 \begin{aligned}
 t_e\big(\langle s_i\cdot s_j\rangle-L_N(t_e)\big)
         &=\mathbb E_0 a_{t_e}(n_e),\\
 t_e\partial_{t_e}\log\langle F\rangle
         &=\mathbb E_F a_{t_e}(n_e)-\mathbb E_0 a_{t_e}(n_e).
 \end{aligned}
 \quad}                                                             \tag{1}
$$
对实际三维最近邻模型只须取每个物理 $t_e=\beta$，对第二式求和。正场下取 $F$ 为原点与额外点的内积就给 $\beta\partial_\beta\log M$，求和不包含外场边。零场可取 $F=|\sum s_i|^2$，直接给周期磁化率的对数热导数。

对非零整数 $n$ 有
$$
 \boxed{\quad
 \frac{(N-1)|n|-\nu}{I_0(t)^2}
        \ \le\ a_t(n)\ \le\ (N-1)|n|-\nu ,
 \qquad a_t(1)=\frac{Nt L_N'(t)}{2L_N(t)}.
 \quad}                                                             \tag{2}
$$
更精确地，存在随 $t$ 增大的有限正测度 $B_t$，总质量 $tL_N(t)$，使
$$
 \begin{aligned}
 a_t(n)&=\int (1-\cos n\varphi)\,dJ_t(\varphi),\\
 dJ_t&=\left(\frac{N-1}{2\sin^2(\varphi/2)}-\nu\right)
                       \frac{d\varphi}{2\pi}-dB_t,\qquad
          I_0(t)^{-2}J_0\le J_t\le J_0 .                            \tag{3}
 \end{aligned}
$$
圆周去掉零点，$B_0=0$。特别 $a_t(n)$ 随 $t$ 非增，$a_t(n)=(N-1)|n|-\nu-tL_N(t)+o(1)$ 当 $|n|\to\infty$。式 (1) 是真热导数，不要求 $\mathbb P_F$ 下的净流边缘具有独立性。

## 单边球谐

记 $K_t(s,s')=e^{t s\cdot s'}/\Phi_N(t)$。对 $\ell$ 阶球谐，未归一化的核本征值记 $f_\ell(t)$，$f_0=\Phi_N$。由球面矩或对复零向量的幂作积分，
$$
  f_\ell(t)=\frac{t^\ell\Phi_{N+2\ell}(t)}
                  {\prod_{j=0}^{\ell-1}(N+2j)},\qquad
  d_\ell=t\partial_t\log(f_\ell/f_0).
$$
对平面 $P$ 的转角记 $R_{P,\varphi}$。给定偶跳测度 $J$，对 $s'$ 作用
$$
  \mathcal D_{P,J}g(s')
    =\int\left(g(s')-
            \tfrac12[g(R_{P,\varphi}s')+g(R_{P,-\varphi}s')]\right)
                                                           dJ(\varphi).
$$
只需 $\int (1-\cos\varphi)dJ<\infty$。其在角频率 $n$ 上的本征值即 $a(n)=\int(1-\cos n\varphi)dJ$。若平面再按均匀律平均，则 $\ell$ 阶本征值是该阶上的归一化迹。用 $m_{\ell n}$ 表示权 $n$ 的重数，$D_\ell$ 表示总维数。要证明的是
$$
              \frac1{D_\ell}\sum_n m_{\ell n}a_t(n)=d_\ell.        \tag{4}
$$
事实上这就给出
$$
             t\partial_t K_t=\mathbb E_P\mathcal D_{P,J_t} K_t.
$$
两端光滑，球谐逐项比较足够。插进全图积分，固定的任一平面已给出同样的值，因为共同旋转不改变其它因子。作用在平面 Fourier 展开上就读出 $a_t(n_e)$。归一化核的常数项给第一式中的 $L_N$，分子分母热导相减即得 (1)。

## 热本征值的正积分

令 $s_\eta=\nu^2+\eta^2$，$\lambda_\ell=\ell(\ell+2\nu)$。下面导出
$$
  d_\ell=\int_0^\infty\frac{\lambda_\ell}{s_\eta+\lambda_\ell}
                         \frac{2\eta^2\,d\eta}{\pi s_\eta H_t(\eta)},
 \qquad
 H_t(\eta)=\sum_{j\ge0}\binom{2j}{j}
                 \frac{(t^2/4)^j}{\prod_{r=1}^j(r^2+\eta^2)}.        \tag{5}
$$
特别 $1\le H_t(\eta)\le I_0(t)^2$，且随 $t$ 非降。这里的积分是球内方程 $\Delta u=u$ 对球谐的径向法向导数之差。

为给出推导，记 $(w)_j=w(w+1)\cdots(w+j-1)$，
$$
  V_t(\xi)=\sum_{j\ge0}\frac{(t^2/4)^j}{j!(1+\xi)_j},
  \qquad m(\xi)=\xi+t\partial_t\log V_t(\xi).
$$
由球面幂级数，$d_\ell=m(\nu+\ell)-m(\nu)$。当 $\Re\xi\ge0$ 时，令 $v(x)=e^{-\xi x}V_{t e^{-x}}(\xi)$，$x\ge0$。逐项求导得
$$
          -v''+t^2 e^{-2x}v=-\xi^2 v,\qquad
                     m(\xi)=-v'(0)/v(0).
$$
在 $\Re\xi>0$ 内，$v(0)$ 不为零，否则分部积分将使 $-\xi^2$ 为非负实数。$\xi=\mathrm i\eta$ 时，由无穷远处的渐近 $v(x)=e^{-\mathrm i\eta x}(1+O(e^{-2x}))$ 及导数对应式，$v,\bar v$ 的 Wronskian 给
$$
       \Im m(\mathrm i\eta)=\eta/|V_t(\mathrm i\eta)|^2 .
$$
$\eta>0$ 时同一 Wronskian 保证分母非零，$\eta=0$ 则从正级数看出。乘开两级数有 $|V_t(\mathrm i\eta)|^2=H_t(\eta)$。具体地，对 $a=1+\mathrm i\eta,b=1-\mathrm i\eta$，第 $j$ 项乘以 $j!(a)_j(b)_j$ 的系数为
$$
 \sum_{l=0}^j\binom jl(a+l)_{j-l}(b+j-l)_l
       =(-1)^j(2-a-b-2j)_j=\frac{(2j)!}{j!},
$$
使用普通二项卷积。

在负实半轴 $(-\infty,-\nu^2]$ 之外，对
$$
       \frac{m(\sqrt{\nu^2+z})-m(\nu)}{z}
$$
用 Cauchy 公式，平方根取实部正。无穷远此函数为 $O(|z|^{-1/2})$，由级数 $V_t(\xi)=1+O_t((1+|\xi|)^{-1})$ 及其 $t$ 导数同阶界即可。零点在 $\nu>0$ 时可去，$\nu=0$ 时分支端点至多 $O(|z|^{-1/2})$。两岸虚部相反，上岸 $z=-s_\eta$ 处为 $-\eta/(s_\eta H_t(\eta))$。将轮廓缩到两岸并用 $ds_\eta=2\eta\,d\eta$，代入 $z=\lambda_\ell$ 即证 (5)。$\ell=0$ 直接取零。

## 从球谐迹反推单一平面

对 $\eta>0$ 取圆周概率律 $W_\eta$，其密度正比于
$$
       \sin^{2\nu}(\varphi/2)\cosh(\eta(\varphi-\pi)),
                   \qquad 0<\varphi<2\pi .
$$
四则运算给出
$$
   \int \cos(n\varphi)dW_\eta
       =\Re c_n,\qquad
   c_n=\frac{(-\nu-\mathrm i\eta)_n}{(1+\nu-\mathrm i\eta)_n},
                     \qquad n\ge0.                                 \tag{6}
$$
具体地将双曲余弦换成 $e^{\eta(\varphi-\pi)}$ 后取复 Fourier 系数，乘 $1-e^{\mathrm i\varphi}$ 分部积分，即得相邻项之比 $(n-\nu-\mathrm i\eta)/(n+1+\nu-\mathrm i\eta)$，再取实部。

下面证明对每个 $\ell$，
$$
     \frac1{D_\ell}\sum_n m_{\ell n}\Re c_{|n|}
                     =\frac{s_\eta}{s_\eta+\lambda_\ell}.          \tag{7}
$$
$N=2$ 时 $\ell>0$ 的权只有 $\pm\ell$，$\Re c_\ell=\eta^2/(\ell^2+\eta^2)$，结论成立。以下置 $k=2\nu\ge1$。在齐次多项式的生成函数中去掉迹，得
$$
        \sum_{\ell\ge0} m_{\ell n} z^\ell
             =\frac{z^{|n|}}{(1-z)^k},\qquad
        D_\ell=\frac{2(\ell+\nu)}{k!}
                       \prod_{j=1}^{k-1}(\ell+j).
$$
确实两个平面复坐标的次数差固定，公共次数给 $1/(1-z^2)$，正好被去迹抵消。于是 (7) 等价于对 $n\ge1$，
$$
        \nabla^k\left(D_n\frac{s_\eta}{(n+\nu)^2+\eta^2}\right)
                   =2\Re c_n,\qquad \nabla f(n)=f(n)-f(n-1).
$$
下标负时取零，实际遇到的负数 $-1,\ldots,-k+1$ 也都是 $D_n$ 多项式的根。对左侧括号作部分分式分解，多项式部分次数小于 $k$。极点 $n=-\nu+\mathrm i\eta$ 的留数为 $s_\eta\prod_{j=1}^{k-1}(j-\nu+\mathrm i\eta)/k!$，另一个为共轭。用 $\nabla^k(1/x)=(-1)^kk!/\prod_{j=0}^k(x-j)$，第一个极点给
$$
  \frac{\prod_{j=0}^k(j-\nu-\mathrm i\eta)}
       {\prod_{j=0}^k(n+j-\nu-\mathrm i\eta)}=c_n .
$$
这就证明 (7)。

因此取
$$
             J_t=\int_0^\infty W_\eta
                          \frac{2\eta^2\,d\eta}{\pi s_\eta H_t(\eta)}
                                                                         \tag{8}
$$
即由 (5)、(7) 得到 (4)。所有跳代价非负。由 $\ell=1$ 的权 $\pm1$ 各一份，其余 $N-2$ 份为零，$d_1$ 有限给 $\int(1-\cos\varphi)dJ_t<\infty$ 及 (2) 的单步公式。

## 与绝对净流的精确差距

$t=0$ 取右极限，此时 $H_0=1$，$d_\ell=\ell$。由 (4) 的三角形反演，$a_0(n)=(N-1)n-\nu$ 对 $n\ge1$ 成立。具体地，$\sum D_\ell z^\ell=(1+z)/(1-z)^{N-1}$，对该式作 $z\partial_z$ 并乘 $(1-z)^k$，正次数 $n$ 的系数正是 $2(N-1)n-2\nu$。$N=2$ 时直接取 $a_0(n)=n$。因
$$
        \int_0^{2\pi}\frac{1-\cos(n\varphi)}
                    {2\sin^2(\varphi/2)}\frac{d\varphi}{2\pi}=|n|,
$$
$J_0$ 就是 (3) 所写测度。唯一性可用二次差分取出有限测度 $(1-\cos\varphi)J_0$ 的全部 Fourier 系数。

由 (8) 和 $H_t$ 的单调性，$B_t=J_0-J_t$ 是递增正测度。因为 $1-1/H_t(\eta)=O_t((1+\eta^2)^{-1})$，它的总质量有限。令 $\ell\to\infty$，由 (5) 的差及单调收敛，
$$
  B_t((0,2\pi))=\lim_{\ell\to\infty}(\ell-d_\ell)
          =\lim_{\ell\to\infty}t(L_N(t)-L_{N+2\ell}(t))=tL_N(t).
$$
最后 $B_t$ 绝对连续，用 Riemann–Lebesgue 即得大净流渐近。由 (8) 的密度比得其余双边界。

对纯 XY，[相位跳的双流证明](../erosion/phase.md#有限图上的相位)给每一跳的带荷增量非负。对 $N\ge3$，条件于正交坐标时仍可对此条件圆周应用同一结论，但带荷及无荷的正交坐标边缘不同。式 (1) 消掉了热读数中的正交坐标，尚未消掉这个概率律差异。
