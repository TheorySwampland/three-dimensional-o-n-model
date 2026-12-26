# 反对称平移与相位边缘的分数打包

**有限图推导，待复核。** 对照[条件 Ising 的断开费用](../pruning/packing.md)，这里在每条边上用整数高斯流，比较的是相位密度平方根的导数。所得分数打包是无条件的。要把它用于 XY 的真实子图曲率，还缺一个有限维格上的下界。若有该下界，在三维自由 XY 的磁化率端点 $\beta_\chi$、W 和 H 下即可排除[稀疏诱导环](../pruning/dilute.md#稀疏支撑)，得到固定剂量正场环检验 U。

## 整流格和相位

取有限无自环多重图 $E$，定向任选，指定两个端点。每条边取 $b_e>0$，以
$$
            \langle n,m\rangle=\sum_{e\in E} b_e n_e m_e
$$
为内积。令 $\Lambda$ 为各非端点散度为零的整数边流格，$V$ 为其实张成，$N(n)$ 为第一端点的净出量。置
$$
  Z=\sum_{n\in\Lambda}e^{-\|n\|^2/2},\qquad
  \psi(n)=Z^{-1/2} e^{-\|n\|^2/4},\qquad
  T_E=\|N\psi\|_2^2 .
$$
$\ell^2(\Lambda)$ 用计数测度。以 $x$ 表对偶环面上的角，$\chi_n(x)=e^{\mathrm i x(n)}$，Haar 测度取概率单位。实线性泛函 $N$ 也给出环面上的定常微分 $D\chi_n=\mathrm i N(n)\chi_n$。记
$$
              \Psi(x)=\sum_{n\in\Lambda}\psi(n)\chi_n(x)>0 .
$$
正性由高斯 Poisson 求和，实性由格的反号对称，$\int\Psi^2=1$。把端点相对角取 $t$，每边用核
$$
                   \sum_{n\in\mathbb Z}e^{-b_e n^2/2}e^{\mathrm i n\theta}.
$$
内部角积分后留下 $\sum_{n\in\Lambda}e^{-\|n\|^2/2} e^{\mathrm i t N(n)}$，所以 $T_E$ 正是两端同向时的相对角曲率。本页没有假定这些边核就是 XY。

给子图 $B\subset E$，记 $\Lambda_B=\{n\in\Lambda:n|_{B^c}=0\}$，对偶环面是将 $x$ 限制到 $\Lambda_B$ 所得的商。令 $p_B$ 是概率密度 $\Psi^2$ 在这个商上的边缘，采用商环面的 Haar 概率测度。$D$ 在商上按 $N|_{\Lambda_B}$ 取。置
$$
             I_E(B)=\int (D\sqrt{p_B})^2.
$$
它是沿 $D$ 的 Fisher 信息的四分之一。$T_B$ 则指只用 $\Lambda_B$ 和子图原边权重新计算的曲率，二者的定义不同。

## 正交分数打包

对任意 $w_B\ge0$，有
$$
 \boxed{\quad
        \sum_{B\ni e} w_B\le1\quad(e\in E)
        \quad\Longrightarrow\quad
        \sum_B w_B I_E(B)\le T_E .
        \quad}                                                     \tag{1}
$$
空边集或 $\Lambda_B=\{0\}$ 的项为零。证明仅用格结构，允许用另一整数线性泛函代替 $N$。

令 $S_a f(n)=f(n-a)$，$a\in\Lambda$。在实 Hilbert 空间中取
$$
      u_a=(S_a-S_{-a})\psi,\qquad
      \mathcal H_B=\overline{\operatorname{span}}\{u_a:a\in\Lambda_B\}.
$$
Fourier 变换使 $u_a$ 成为 $2\mathrm i\sin(x(a))\Psi(x)$，$N\psi$ 成为 $-\mathrm i D\Psi$。因 $\Psi^2$ 严格正且偶，投影到 $\mathcal H_B$ 即把对数导数 $D\log\Psi$ 条件平均到商环面，再乘 $-\mathrm i\Psi$。确实奇三角多项式在相应奇函数空间稠密，有限维环面上可直接按正密度与 Haar 范数比较。条件平均恰为 $D\log p_B/2$，由沿纤维积分时平移得出。因此
$$
                    \|\operatorname{Proj}_{\mathcal H_B}(N\psi)\|^2
                                      = I_E(B).                    \tag{2}
$$

关键是所有子空间可以同时按边集上盖。令
$$
     \Theta(v)=\sum_{n\in\Lambda}e^{-\|n+v\|^2/2}.
$$
$\Theta$ 在 $V/\Lambda$ 上正定，因为其 Fourier 系数是正高斯。配平方并用 $(a+b)/2\equiv(a-b)/2\bmod\Lambda$，
$$
   \langle u_a,u_b\rangle
        =4 e^{-(\|a\|^2+\|b\|^2)/8}
                 \frac{\Theta((a-b)/2)}{\Theta(0)}
                        \sinh\!\left(\frac{\langle a,b\rangle}{4}\right).
                                                                    \tag{3}
$$
取 $\zeta_a$ 为中间正定核的单位 Gram 向量。把 $a$ 写成坐标 $\sqrt{b_e}a_e$ 的普通欧氏向量 $v_a$。故可将 $u_a$ 等距送到
$$
          2 e^{-\|a\|^2/8}\zeta_a\otimes
                     \bigoplus_{\substack{q\ge1\\q\ {\rm 奇}}}
                            \frac{v_a^{\otimes q}}{2^q\sqrt{q!}} .
$$
每个直和项都至少有一个边坐标，若 $a$ 只在 $B$ 上非零，则其中全部坐标都来自 $B$。将 $N\psi$ 送入同一空间，或先投到 $\mathcal H_E$，记像为 $v$。对 $\mathcal H_B$ 的投影范数平方至多是 $v$ 在所有边指标均落在 $B$ 的坐标上的平方和。按 $w_B$ 加权，每份坐标用第一枚边计费即可，得到 (1)。这一步无需子空间投影彼此交换。

## 边缘是同一个格的平移混合

记 $L=\Lambda_B$，$W=\operatorname{span}_{\mathbb R}L$。对 $u\in W$，在 $L$ 的对偶环面上用
$$
       F_u(x)=\sum_{n\in L} e^{-\|n+u\|^2/4}e^{\mathrm i x(n)},\qquad
       p_u(x)=\frac{|F_u(x)|^2}{\int |F_u|^2},\qquad F=F_0 .
$$
乘上模一因子 $e^{\mathrm i x(u)}$ 只改拟周期代表，不改 $p_u$。把 $\Lambda$ 分成 $a+L$。写 $a=u_a^\parallel+u_a^\perp$ 为关于 $W$ 的正交分解。取相位边缘时，两个 Fourier 位置之差必须在 $L$ 内。因此
$$
            p_B(x)=\frac1Z\sum_{a+L\in\Lambda/L}
                   e^{-\|u_a^\perp\|^2/2}|F_{u_a^\parallel}(x)|^2 .
                                                                    \tag{4}
$$
这是一份 $p_u$ 的概率混合。特别
$$
                           T_B=\int (D\sqrt{p_0})^2 .
$$
在 (4) 中先对各份计算 Fisher 信息再平均只给所需方向的反向不等式。

## 缺的格不等式

以下任一逐步加强的条件都足够。第一个只需对上述图格的真实混合 (4) 成立。设有一个不依赖图、端点和边参数的 $c>0$，
$$
                        I_E(B)\ge c T_B .                           \tag{5}
$$
更弱地，对每个 $c_0>0$，只要求 $T_B\ge c_0$ 时 $I_E(B)\ge c_1(c_0)>0$，全图曲率有界也可作为条件。

一条通向 (5) 的路是检验以下切平面。对所有需要的 $L,u,D$，设
$$
       V_D(x)=-\frac{D^2 F(x)}{F(x)},\qquad
       \boxed{\qquad
                   \int V_D p_u \ \ge\ \int V_D p_0=T_B .
               \qquad}                                             \tag{6}
$$
则 (5) 可取 $c=1$。事实上对任意严格正的光滑密度 $p$，
$$
              \int(D\sqrt p)^2-\int V_D p
                   =\int F^2 \left|D\left(\frac{\sqrt p}{F}\right)\right|^2
                   \ge0.
$$
在 (4) 中对 $V_D$ 的积分取混合即可。要求 (6) 对任意位移成立，比只对 (4) 中的平均成立更强。

另一个更强的条件为所有 $v$ 成立
$$
        \boxed{\quad
           \frac{\int F(x) F(x+v)\,|F_u(x)/F(x)|^2\,dx}
                {\int F(x) F(x+v)\,dx}
             \le \frac{\int |F_u|^2}{\int F^2}.
            \quad}                                                 \tag{7}
$$
左边是以终端偏移 $v$ 的热核桥在中点作平均。沿 $D$ 在 $v=0$ 处两次微分即给 (6)。式 (5)–(7) 在一般图上均未证。

## 从有界曲率的 XY 到图格

若有 (5) 的弱版本，则 W、H 推出 U。对任意固定有限 XY 图，将每个 $J_e>0$ 的边换成 $m$ 条平行的上节整流边，取
$$
                    e^{-b_e/2}=J_e/(2m).
$$
$m$ 充分大。每束平行边的角核是
$$
        \left[1+\frac{J_e}{m}\cos\theta+O_{C^2}(m^{-4})\right]^m
                           \longrightarrow e^{J_e\cos\theta}.
$$
有限图所有两端相对角的曲率因此收敛，有限多个子图可以同时取极限。零边删去，每个子图留整束，原来的逐边分配约束不变。

若 U 不成立，由[稀疏诱导环 (1)](../pruning/dilute.md#稀疏支撑)得到一列两端子图，子图曲率逐实现至少为 $c_0>0$，各边被选概率至多 $\rho\to0$，全环的曲率由 H 和固定倍率分片有统一上界。两端各自锁成一个点，删去自环，每条保留的原格边至少有一端在中间带。逐环先取 $m$ 足够大。应用 (1)，权为各子图的概率除以 $\rho$，得 $\mathbb E_B I_E(B)\le C\rho$，与 (5) 弱版矛盾。此处并没有用到子图的振幅边缘等于全图投影。

## 秩一子格

当 $\dim W=1$ 时 (5)、(6) 成立，(5) 可取一。将生成元长度记为 $\sqrt a$，$u$ 写在这个生成元的单位下。由配平方，
$$
    \widehat p_u(n)
         =e^{-a n^2/8}
             \frac{\sum_{m\in\mathbb Z} e^{-a(m+u+n/2)^2/2}}
                  {\sum_{m\in\mathbb Z} e^{-a(m+u)^2/2}} .
$$
偶数 $n$ 时比为一。奇数 $n$ 时分子是同一周期高斯在 $u+1/2$ 的值。该周期高斯在整数处最大，在半整数处最小。后者也可由圆周热方程得到，先用以零为中心的光滑偶函数逼近点质量，取其在 $(0,1/2)$ 递减，导数在两端为零，最大值原理维持该符号，再取极限。因此奇数项比值不小于 $u=0$ 的比值。于是 $p_0$ 是 $p_u$ 与平移半圈的 $p_u$ 的凸组合。任何混合 (4) 也有相同性质。Fisher 信息对平移不变、对密度凸，得到 (5)。

为得 (6)，将所有密度以奇部的倍数 $b$ 参数化，偶部不动。Fisher 信息是 $b$ 的偶凸函数，故在 $p_0$ 的正参数处向参数增加方向的一阶导数非负。该导数沿 $p_u-p_0$ 正是 $\int V_D(p_u-p_0)$，由上面的平方恒等式即得。更高维时不同奇偶类各自有一个倍数，尚无相同的凸组合比较。
