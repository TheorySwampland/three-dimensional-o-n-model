# 驻定四点积分的绝对收敛展开与逐自旋正负号

**研究推导，待复核。** 取[对称两对](paired.md)中的实维三标记 $A$，仍要求 $\mathcal C(A,A,W)=0$ 对所有维三全对称标量。令 $b_{\lambda,l}$ 为该文 (2) 的第二排非负谱权。取
$$
   f_\lambda(h)=e^{-\lambda\operatorname{arcosh}h},\qquad
   g_\lambda(u)=\operatorname{fp}_{H\to\infty}
       \int_{2+u}^H (h^2-u^2) f_\lambda(h)\,dh,\qquad 0\le u\le1 ,
$$
其中无穷端用 $H=\cosh t$、$e^{-t}\downarrow0$ 的常数项。记
$$
       L_{\lambda,l}=\int_0^1 P_l(u)g_\lambda(u)\,du .
$$
则有绝对收敛的等式
$$
           \boxed{\quad
     \frac{2}{3\pi}\mathcal I(A)=\sum_{\lambda,\;l\in2\mathbb Z_{\ge0}}
                                      b_{\lambda,l}L_{\lambda,l} .
               \quad}                                              \tag{1}
$$
右边只在 $b_{\lambda,l}$ 可能非零的层使用。号如下，
$$
 \begin{aligned}
       L_{0,0}&=-9/2,\\
       L_{\lambda,0}&<0 &&(1<\lambda<3),\\
       L_{\lambda,0}&>0 &&(\lambda>3),\\
       (-1)^j L_{\lambda,2j}&>0 &&(j\ge1,\ \lambda\ge 2j+1).
 \end{aligned}                                                      \tag{2}
$$
其中 $\lambda$ 为整层能量，含后裔。高于三的自旋 $0,4,8,\ldots$ 与自旋 $2,6,10,\ldots$ 在 (1) 中严格异号，低标量、真空及唯一应力全在负侧。没有高能有限部。

**驻定条件。** 令 $\mathcal P,\mathcal N$ 分别为 (1) 在 $\lambda>3$ 中自旋为 $0,2\bmod 4$ 的各项绝对值之和。由[驻定弧四点零式](../relative/fourth.md#结论)与[应力系数及低标量](paired.md#零点单位点与无穷远)，每条实形式驻定首方向必须满足
$$
 \boxed{\quad
   \mathcal P(A)=
      \left(\frac92+\frac{54|L_{3,2}|}{\pi^2 C_T}\right)\|A\|^4
         +\sum_{1<\lambda<3} 4^\lambda |L_{\lambda,0}|c_{\lambda,0}
         +\mathcal N(A).
       \quad}                                                       \tag{3}
$$
特别是右边还可单独保留[首中性标量](simple.md)的 $4^d |L_{d,0}|\mathcal C(A,A,\varepsilon)^2$。方法不要求有两个独立方向。

## 三个交比区域

取 $K(z)=\langle A(\infty) A(e) A(z) A(0)\rangle$，$e$ 为固定单位向量。三个互补区域分别以 $|z|,\ |1-z|,\ 1$ 为最小值，此处仍把 $z$ 的轴向分量及横向半径写成复上半平面点。它们通过 $z\mapsto 1-z$ 及反演互换，必要处加共轭。这些变换保持 $K(z)\,d^3z$，每个区域只含一个奇点。用[三孔同一有限部](../relative/heat.md#三个球形小孔)，只须在 $|z|\le1,\ |z|\le|1-z|$ 积分再乘三。

采用[中心对称变量](paired.md#中心对称变量)，
$$
      \rho=e^{-t+\mathrm i\theta},\quad
      z=\frac{4\rho}{(1+\rho)^2},\quad h=\cosh t,\quad u=\cos\theta .
$$
两不等式正好是 $h\ge2+|u|$，从而 $|\rho|\le r_*:=2-\sqrt3<1$。又 $d^3z\,|z|^{-6}=(\pi/4)(h^2-u^2)\,dh\,du$，且 $|z|^6 K(z)$ 为 $b$ 的径向级数。只有 $h\to\infty$ 端需取有限部，和该文 (10) 一样。谱权中只有偶自旋，合并 $u$ 的两个符号即得 (1)。

对 $\lambda>3$，由 $|P_l|\le1$ 有
$$
   |L_{\lambda,l}|
       \le \int_2^\infty(h^2-1/3) f_\lambda(h)\,dh
       = U_\lambda(\operatorname{arcosh}2)
       \le\frac{r_*^{\lambda-3}}{8(\lambda-3)} .
$$
$U$ 为[对称两对](paired.md)的显式权。取 $r_*<r_1<1$，$\mathcal G(r_1)=(4r_1)^6\langle A(-e)A(e)A(r_1 e)A(-r_1 e)\rangle$。对 $L>3$，
$$
       \sum_{\lambda>L,l} b_{\lambda,l}|L_{\lambda,l}|
             \le \frac{\mathcal G(r_1)}{8r_*^3(L-3)}
                                         (r_*/r_1)^L .             \tag{4}
$$
这也给出上述逐项积分的尾控制。

也可用同一份有限谱权控制 $\mathcal G(r_1)$。设 $x=4r_1/(1+r_1)^2$，$r_2=(1-\sqrt x)/(1+\sqrt x)$，$B=(x/(1-x))^6$。此时 $x>2/3$，$r_2<r_1$，由 $K(x)=K(1-x)$ 得 $\mathcal G(r_1)=B\mathcal G(r_2)$。对任意 $L_0$ 使 $B(r_2/r_1)^{L_0}<1$，有
$$
                 \mathcal G(r_1)
            \le \frac{B}{1-B(r_2/r_1)^{L_0}}
                  \sum_{\lambda\le L_0,l} b_{\lambda,l} r_2^\lambda .
                                                                    \tag{5}
$$
确实用 $\mathcal G(r_2)$ 中的非负谱权把高层都提一个 $(r_2/r_1)^{L_0}$ 即得。例如 $r_1=1/2$ 时 $B=8^6,\ r_2=(3-2\sqrt2)^2$，取 $L_0=5$ 即可。

## 逐个角模定号

标量的权是
$$
        L_{\lambda,0}
           =U_\lambda(\operatorname{arcosh}2)
               -\int_0^1\!\int_2^{2+u}
                         (h^2-u^2) f_\lambda(h)\,dh\,du .
$$
$\lambda=0$ 时两项依次为 $-2,5/2$。$1<\lambda<3$ 时 $U_\lambda$ 的显式公式两组均为负。$\lambda>3$ 直接由原积分为正。

正偶自旋时 $\lambda\ge3$。设 $\phi(v)=g_\lambda(\sqrt v)$。对 $u=\sqrt v>0$ 微分下端点和被积式，得
$$
           -\phi'(v)
        = 2(1+u^{-1}) f_\lambda(2+u)+
                               \int_{2+u}^\infty f_\lambda(h)\,dh . \tag{6}
$$
即使 $\lambda=3$，发散项与 $u$ 无关，微分仍合法。右侧对 $u$ 的各阶导数严格交错变号。确实 $-(\log f_\lambda)'(h)=\lambda (h-1)^{-1/2}(h+1)^{-1/2}$ 各阶导数交错，反复对 $-f'_\lambda=f_\lambda(-\log f_\lambda)'$ 用乘积律即给 $f_\lambda$ 的结论。右边求积项亦然。再用 $-\partial_v=(2u)^{-1}(-\partial_u)$ 归纳可得
$$
                 (-1)^j\phi^{(j)}(v)>0
                                  \qquad(j\ge1,\ v>0).
$$
而对 $j\ge1$，偶阶 Legendre 多项式的 Rodrigues 公式为
$$
         P_{2j}(\sqrt v)=\frac{(-1)^j}{j!}v^{1/2}
                    \partial_v^j\{v^{j-1/2}(1-v)^j\}.
$$
右边是次数 $j$ 的多项式，在 $v=1$ 处归一，按权 $v^{-1/2}$ 与所有低次多项式正交，即可检验这一式。因 $\phi(v)$ 在 $\sqrt v$ 上光滑，$k\ge1$ 时 $\phi^{(k)}(v)=O(v^{1/2-k})$，故分部 $j$ 次无边界项，得到
$$
            L_{\lambda,2j}
              =\frac1{2j!}\int_0^1 v^{j-1/2}(1-v)^j
                                         \phi^{(j)}(v)\,dv .
$$
这就给出 (2)。只有真空、低标量和真应力落在 $\lambda\le3$，由[它们的系数](paired.md#零点单位点与无穷远)遂得 (3)。

(3) 是在基场可由有限谱权和有控误差检验的必要条件。逐自旋的符号不保证整个等式有严格余量。尚未证明三维 XY 上对一切非零 $A$ 排除取等。
