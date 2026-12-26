# 全部绕数被分量数整除的概率及能量

研究推导，待复核。取[有序长柱](cycle.md)的三维最近邻零场模型，$2\le N<\infty$。令 $B=L^2$ 为偶宽正方截面面积，时间周期 $l$，$u=l/B$，所有时间边取通常的同温作用。以 $\mathcal A$ 表示无色配对圈中**每一圈**的时间绕数均被 $N$ 整除。$g$ 为内部坐标的一次 $N$ 循环置换。记 $Z,Z_g$ 为普通配分及时间接缝取 $g$ 的配分，$\lambda$ 为单步转移首值，$P$ 为真空转移。置
$$
      \Theta_g=Z_g/\lambda^l,\qquad
      d=(N-1)/2,\qquad f=1/(2\rho),\qquad
      c_N=\frac{2^{(N-3)/2}\Gamma(N/2)}{\sqrt\pi}.
$$

## 结论

在任意温度，
$$
                        \mathbb P(\mathcal A)=Z_g/Z .                \tag{1}
$$
在任意有序紧区间 $J$，当 $L\log L\ll l\ll B$ 时，任给固定阶 $k\ge0$，存在 $b>0$，
$$
 \boxed{\begin{aligned}
    \partial_\beta^k\!\left[
       \log\Theta_g-\log(2/N)
                   -\tfrac13(N-1)(N-2)f u\right]
                           &=O(u^{3/2}+u L^{-b}),\\
    \partial_\beta^k\!\left[
        \log\mathbb P(\mathcal A)
                  -\log(2c_N/N)-d\log(u/\rho)\right]
                           &=O(\sqrt u+L^{-b}).
 \end{aligned}}                                                       \tag{2}
$$
第一行特别给出真实的逐层能量差。若 $K$ 为全图边副本数，则
$$
   \boxed{\quad
        \frac{B}{l}\left[\mathbb E(K\mid\mathcal A)
                       -l\beta\,\partial_\beta\log\lambda\right]
           =\frac{(N-1)(N-2)}3\ \beta f'
                                +O(\sqrt u+L^{-b}).
    \quad}                                                          \tag{3}
$$
当 $N=2$，第一行的余项实际上比任意固定负幂小。第二行的首阶导数给
$$
          \mathbb E(K\mid\mathcal A)-\mathbb E K
              =-d\,\beta\,\rho'/\rho+O(\sqrt u+L^{-b}).
                                                                    \tag{4}
$$

还有一个单侧版本。对充分大的常数 $C=C(J,N)$，全部 $l\ge C L\log L$，
$$
                  Z_g(l)^2 < Z(2l).                                 \tag{5}
$$
若 $N\ge3$，在此范围甚至有
$$
                 \Theta_g\le1-c\min(u,1)e^{-l E_2}.                  \tag{6}
$$
这里 (5)–(6) 不取上限 $l\ll B$。在任意温度和固定截面，[无序时的同一试验](frame.md)涉及转移在不变量上的谱隙。

## 置换迹

式 (1) 是[实际扭转作用于每一圈 (5)](cycle.md#无色表和扭转迹)的直接结果，因为 $\operatorname{tr}(g^j)=N\mathbf1_{N\mid j}$。也可把 $Z_g$ 写成长度 $Nl$ 的实标量柱。把 $N$ 个坐标首尾接合，层内及竖向作用均为普通标量点积作用，同一横点每隔 $l$ 层取到的 $N$ 个实坐标联合用单位球面先验。这个表示在不同时间片之间保留了全部模长约束。

在球谐上由对称张量消去迹项，
$$
           F(z)=\sum_{q\ge0}\chi_{\mathcal H_q}(g)z^q
                      =\frac{1-z^2}{\det(1-zg)}
                      =\frac{1-z^2}{1-z^N}.
$$
这是因为 $q$ 次齐次多项式分为调和多项式和模长平方乘 $q-2$ 次齐次多项式。令 $v_q=e^{-lE_q}$，$v_0=1$，则全部首副本给
$$
            A_g=\sum_{j\ge0}(v_{Nj}-v_{Nj+2}),\qquad
                      0\le A_g\le1,                                 \tag{7}
$$
由荷能量递增即得。若 $N\ge3$，
$$
             1-A_g\ge v_2-v_N
                         \ge c\min(u,1)e^{-l E_2},
$$
后式用[前几个首能量的统一渐近](window.md#结论)。当 $N=2$ 有 $A_g=1$。由[首副本以外的谱隙](cap.md#只需补空间的谱隙下界)，
$$
              |\Theta_g-A_g|\le C_0 L^d e^{-a l/L}
$$
可取任意固定 $0<a<2\pi$。在 $l\ge C L\log L$ 上增大 $C$，即得 (6)。对全部 $N$，$Z(2l)/\lambda^{2l}\ge1+N e^{-2l E_1}$，同一余量足以得 (5)。

## 保留首副本并求导

以下取 $L\log L\ll l\ll B$。由[实际首能量的解析插值 (1)](window.md#结论)，设 $c(x)=x(x+N-2)$，有
$$
                  l E_q = u L\,\Xi_L(\beta,c(q)/L)
                     \quad(0\le q\le 2\epsilon\sqrt L).
$$
给定 $k$ 后，$\epsilon>0$ 可按 $k$ 选得足够小。对 $0\le i\le k$，在一个固定复圆盘上有
$$
      \partial_\beta^i\Xi_L(\beta,z)
               =z\left(\partial_\beta^i f(\beta)+O(L^{-b})\right).
$$
在非负半轴取光滑截断 $\psi(x/(\epsilon\sqrt L))$，在 $[0,1]$ 取一，在 $[2,\infty)$ 为零。记
$$
        V(x)=\psi(x/(\epsilon\sqrt L))
                  \exp[-uL\,\Xi_L(\beta,c(x)/L)] .
$$
式 (7) 中可将 $v_q$ 换为 $V(q)$ 来计算 $\Theta_g$，至 $k$ 阶导数的误差均比任意固定负幂小。说明此处的截断与微分。先以稍大有序紧区间上的补空间迹界和[全荷下界](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)去尾，零阶误差为 $O(L^{C_1}e^{-c_1l/L})$。真实迹的各固定温度导数都有宽度的多项式粗界。对 $Z_g$，可直接由 (1) 对非负系数配分放宽事件来估计，热导数的每个插入付 $O(lB)$，再用[真空导数的粗界](window.md#由幂次长宽比先确定真空导数)。截断和的各固定高阶导数用[插值的复温度界](symbol.md#结论)，也只付多项式。即使 $\epsilon$ 只按 $k$ 阶取，高阶粗界仍适用。故一维实插值给出所说误差。普通迹同理。

对 $0\le i\le k$ 和 $0\le j\le4$，取 $y=\sqrt u\,x$，有
$$
        |\partial_x^j\partial_\beta^i V(x)|
                      \le C u^{j/2}(1+y)^C e^{-c y^2} .              \tag{8}
$$
确实 $uL\ge1$，故 $c(x)/L=(y^2+(N-2)\sqrt u\,y)/(uL)$，缩小圆盘用 Cauchy 即可。截断的 $y$ 导数一致有界，主指数在实区间上至少给 $c y^2$。零点处特别有
$$
       V(0)=1,\quad V'(0)=-(N-2)u f+O(u L^{-b}),\quad
       V''(0)=-2u f+O(u^2+uL^{-b}),
$$
这些余量也可对 $\beta$ 微分至 $k$ 阶。

## 一次置换的前三个系数

因 $F(z)$ 在 $z=1$ 可去，写
$$
       F(z)=F(1)+F'(1)(z-1)+F''(1)(z-1)^2/2
                                      +(z-1)^3 H(z).
$$
$H$ 的极点均为不同于一的单位根，且均单重，故其幂级数系数的前缀和一致有界。以 $V(q)$ 乘系数求和，余项是 $H$ 的系数与三阶前差分之和，按分部及 (8) 至多为 $C\int_0^\infty|V^{(4)}|=O(u^{3/2})$，固定阶热导数同样成立。因此
$$
       \Theta_g= F(1)V(0)
             + [(z\partial_z)F]\big|_{z=1}V'(0)
             +\tfrac12[(z\partial_z)^2 F]\big|_{z=1}V''(0)+O(u^{3/2}).
$$
这里各差分在原点展开到二阶，三阶误差用 (8)。三个系数不计最后的 $1/2$ 依次为
$$
                  \frac2N,\qquad -\frac{N-2}N,\qquad
                   \frac{(N-2)(N-4)}{3N}.
$$
代入前式得到 (2) 首行。$N=2$ 时直接用 $F=1$。

普通迹取 $h_q=\dim\mathcal H_q$ 为系数，按 (8) 作 Riemann 和，得
$$
       u^d\operatorname{Tr}P^l
                   =\rho^d/c_N+O(\sqrt u+L^{-b})
$$
并可逐阶微分。具体地用 $h_q=2q^{N-2}/(N-2)!+O_N((1+q)^{N-3})$；$N=2$ 时正阶维数恒为二。积分中以 $e^{-f y^2}$ 替换 $V$，(8) 和 $\Xi_L$ 的误差给积分差 $O(\sqrt u+L^{-b})$。截断处有 $uL\gg\log L$。由 (1) 相减即得 (2) 次行。(3) 和 (4) 再用配对权的 $\beta$ 次数即可。

## 端点

若有序分支有有限右端 $\beta_b$，则在其内固定 $\alpha$，沿上述共同的时间尺度，
$$
   \lim_{\gamma\uparrow\beta_b}\lim_{L\to\infty}
        \int_\alpha^\gamma
              [\mathbb E(K\mid\mathcal A)-\mathbb E K]\,
                            \frac{d\beta}{\beta}=+\infty .
$$
因为内极限为 $d\log(\rho_\alpha/\rho_\gamma)$，右端刚度趋零。整除事件不直接给定任一圈的方向或条数。控制其下总边副本均值的正超额即可排除这种端点，(5) 并未给出热导数的相应符号。
