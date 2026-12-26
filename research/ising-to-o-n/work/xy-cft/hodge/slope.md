# 最低外微分奇值的精度导数

**有限维定理，研究推导待复核。** 取任意有界信号 $U\in\mathbb R^n$，$|U|\le B$，$n\ge4$。加独立标准高斯 $Z$，取
$$
  Y_s=e^{-s/2}U+Z,\qquad \mu_s=\mathcal L(Y_s),\qquad
  C_s(y)=\operatorname{Cov}(e^{-s/2}U\mid Y_s=y).
$$
记 $d_s^*$ 为欧氏外微分关于 $\mu_s$ 的伴随，$C_s^{[j]}$ 是在 $j$ 形式每一槽分别作用 $C_s$ 后求和。以 $\lambda(s)$ 记[三形式的谱隙 (2)](cycle.md#磁报告和结论)，即 $\lambda_4(\mu_s)$。它严格正，且 $\log\lambda$ 局部 Lipschitz。几乎每个 $s$ 都有
$$
 \boxed{\begin{aligned}
    (\log\lambda)'(s)
       &= \int \left(
         \langle v,C_s^{[4]}v\rangle-\langle u,C_s^{[3]}u\rangle
                                              \right)d\mu_s\\
       &= \|\nabla v\|_{2,\mu_s}^2-\|\nabla u\|_{2,\mu_s}^2+1 .
 \end{aligned}}                                                       \tag{1}
$$
这里 $u,v$ 可取该时刻的**任意**最低单位奇向量对，
$$
  d_s^*u=0,\qquad du=\sqrt{\lambda(s)}\,v,\qquad
     d_s^*v=\sqrt{\lambda(s)}\,u,\qquad dv=0 .                        \tag{2}
$$
没有跨时段随机矩阵乘积。与[双向热同伦](../exit/hodge.md)的二次型条件相比，只在最低一对上比较两个后验二次型，而且允许保留下阶的负号。

## 紧性与准确性

先固定 $s$，省略下标。密度也写作 $\mu$。直接微分高斯卷积得
$$
  \nabla\log\mu=m-y,\qquad \nabla m=C,\qquad
                 m(y)=E[e^{-s/2}U\mid Y_s=y].
$$
因此 $|m|\le e^{-s/2}B$，$0\le C\le e^{-s} B^2 I$。在 $j$ 形式上有
$$
   Q(w):=\|dw\|_2^2+\|d^*w\|_2^2
        =\|\nabla w\|_2^2+j\|w\|_2^2
                           -\int\langle w,C^{[j]}w\rangle d\mu .       \tag{3}
$$
这是将 $d=\sum_i dy_i\wedge\partial_i$ 和
$d^*=-\sum_i\iota_i(\partial_i+\partial_i\log\mu)$ 展开，使用外乘和内乘的反对易关系再分部积分。两算子均取分布定义域，先乘扩大的光滑截断再在紧集上卷积即可把紧支光滑形式上的 (3) 延至全域。截断新增项只含截断的一阶导数，在固定紧集内伴随的零阶系数光滑有界。

$Q(w)+\|w\|_2^2$ 的有界集在 $L^2(\mu)$ 中相对紧。确实 (3) 控制一阶导数，且
$$
 \int (|y|^2-y\cdot m)|w|^2\,d\mu
        =n\|w\|_2^2+2\int\langle w,y\cdot\nabla w\rangle\,d\mu
$$
给出一致二阶尾界。可先对紧支光滑形式作估计，再取下极限。在球内用通常一阶 Sobolev 紧嵌入，最后放大球即可。

在正次数上有
$$
              \ker d=\overline{d C^\infty_c}.                       \tag{4}
$$
证明如下。固定 $0<t<1$ 和 $|a|\le1$，令 $F_{t,a}(y)=t y+(1-t)a$。对任意 $|z|\le e^{-s/2}B$，
$$
 |F_{t,a}(y)-z|^2\le |y-z|^2+(1+e^{-s/2}B)^2 .
$$
故由高斯混合表示，$\mu(y)\le C_{s,B}\mu(F_{t,a}(y))$。对 $t\ge1/2$ 拉回算子范数一致有界，$t\uparrow1$ 时由稠密性强趋恒等。对闭形式 $w$，取 $a$ 在单位球中的固定光滑概率平均，所得 $w_t=E_a F_{t,a}^*w$ 光滑且闭。它在半径 $r$ 的球内的上界为
$$
     C_{t,s,B,n}\|w\|_2\exp((tr+1+e^{-s/2}B)^2/4)
$$
由局部卷积和密度下界即得。普通径向原函数 $\int_0^1 u^{j-1}\iota_y w_t(uy)\,du$ 仍在 $L^2(\mu)$，因为 $t<1$。给原函数乘扩大的光滑截断再取导数，即得 $w_t\in\overline{dC^\infty_c}$。送 $t\uparrow1$ 证得 (4)。

由 (4)，在 $(\ker d)^\perp$ 内必有 $d^*u=0$。将试验形式投到此空间不改变 $du$，且光滑紧支形式在 $d$ 的图范数中稠密。所以 (2) 所用的最低值就是在该正交补的单位球面上极小化 $\|du\|_2^2$。紧性给出极小元，其值不可能为零。极小方程 $\langle du,dw\rangle=\lambda\langle u,w\rangle$ 对闭形式也成立，故对所有图域内的 $w$ 成立。于是 $v=du/\sqrt\lambda$ 给 (2)。对 $v$ 应用 (3)，得到
$$
                  \lambda(s)\ge4(1-e^{-s}B^2).                      \tag{5}
$$
因而只须考虑有界的精度区间。

## 短时输运

把 $\mu_s$ 输送到 $\mu_{s+h}$ 的一个速度为 $-m_s/2$。对有界光滑测试直接求导 $Y_s$ 并给定它即可验证连续性方程。速度有界且空间导数 $-C_s/2$ 有界，故其常微分流 $F_h$ 给出所需输运。具体地，用反向流拉回终点测试，在各中间时刻的积分导数为零。两个方向的流一致双 Lipschitz，导数的范数至多 $e^{C|h|}$，$C$ 允许依赖固定局部时间段和信号。

对固定 $j$ 形式 $w$ 以 $(F_h^{-1})^*w$ 输送，所得平方范数为
$$
 \|w\|_2^2+h\int\langle w,C_s^{[j]}w\rangle\,d\mu_s + o_w(|h|).
                                                                    \tag{6}
$$
确实在起点计算的逆导数为 $I+h C_s(y)/2+o_y(|h|)$，差商有共同界。由双 Lipschitz 界，两个二次型在单位球上的差还是 $O(|h|)$。

输送与 $d$ 交换，故把各次闭子空间搬到相应的新闭子空间。距离与图范数都至多乘 $e^{C'|h|}$，两面比较给 $\log\lambda$ 局部 Lipschitz。对固定 $s$ 的极小元 $u$，输送后在新闭子空间的投影范数至多 $C''|h|$。这是因为用输送后的内积与任意原闭形式配对，在 $h=0$ 为零，而改用新内积只付 $O(|h|)$ 乘原范数。故平方距离与 (6) 的差至多 $O(h^2)$。在新点用输送后的 $u$ 作试验，所得商给
$$
 \log\lambda(s+h)-\log\lambda(s)
 \le h\int\big(\langle v,C_s^{[4]}v\rangle-
                   \langle u,C_s^{[3]}u\rangle\big)d\mu_s+o_u(|h|).
$$
在可微点用 $h$ 的两个符号即得等式，不必连续选择极小元。再用 (2)–(3) 就得 (1) 第二行。

## 在磁报告上只看小谱隙时段

取[一张磁报告表](cycle.md)中的信号，令 $s=-2\log a$。由点数及截断有 $B^2\le C M^9\log^2 M$。设 $T_M=12\log M$，则 (5) 给 $\lambda(T_M)\ge2$。任给 $d\ge0$ 和 $s_0\in[0,T_M]$，记 $\mathcal E_d=\{s:\lambda(s)<M^{-d}\}$。对对数取负部截断得
$$
 \boxed{\quad
   \left(\log\frac{M^{-d}}{\lambda(s_0)}\right)_+
       =\int_{[s_0,T_M]\cap\mathcal E_d}
            \int\big(\langle v,C_s^{[4]}v\rangle
                    -\langle u,C_s^{[3]}u\rangle\big)\,d\mu_s\,ds .
       \quad}                                                     \tag{7}
$$
积分取 (1) 中几乎处处由导数唯一确定的数。点表上的固定窗数可依赖检验阶数，但 $T_M$ 的系数和 $\mathcal E_d$ 的定义不变。

因而在 W、H、(P) 下，若不共形，对每个 $A>d$ 皆有[三扇区检验 (3)](cycle.md#磁报告和结论)所给的一批表，其在 $[2\rho\log M,T_M]\cap\mathcal E_d$ 上的有号积分至少为 $(A-d)\log M$。此处可把 $\rho$ 取得小于一。特别要有某个小谱隙时刻，使最低奇向量对满足
$$
            \|\nabla v\|_2^2-\|\nabla u\|_2^2+1
                       \ge (A-d)/12 .
$$
反向只要能在这些时段上给 (7) 右端一个固定倍的 $\log M$ 上界即可，常数须与所选精度无关。此项后验比较尚未证明。
