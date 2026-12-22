# 面积时间的实场压强确定所有固定荷的首能量

取[球面布朗运动定理](rotor.md)的设定，固定有序点，$3\le N<\infty$。沿任何使归一层均值过程收敛的截面列，记极限生成元为 $b\Delta_{S^{N-1}}$。以下为研究推导，待复核。

## 定理

记 $P$ 为首值归一的真空转移，使用平稳测度 $\pi$。$X$ 是第一实轴，$M$ 是层均值。定义
$$
     \Lambda_L(h)=A\log\left\|
          e^{h X\cdot M/(2A)} P e^{h X\cdot M/(2A)}\right\| .
$$
这里齐次磁场的**每点强度**为 $h/A^2$。令 $d\omega$ 为单位球面均匀概率，$n$ 为球面变量。则
$$
 \boxed{\begin{aligned}
      \Lambda_L(h)&\longrightarrow
          \lambda_{\max}(b\Delta_{S^{N-1}}+hm X\cdot n)
                                    &&(h\in\mathbb R),\\
                A E_q&\longrightarrow b\,q(q+N-2)
                                    &&(q\text{ 固定}).
 \end{aligned}}                                                       \tag{1}
$$
特别是沿完整偶宽序列
$$
                \lim_L\frac{E_q}{E_1}=\frac{q(q+N-2)}{N-1}.
$$
任一固定荷的真实层均值球谐在面积时间尺度上也只有相应的单一能量极限。这里未证明在有限宽时它对该扇区的单个首本征向量有趋于一的投影。

只由层均值过程，或只由局部定荷态收敛，可能漏掉在该过程上权重趋零的更低谱。下面的第二个方向用实场压强检测这种可能。尚未确定 $b$ 是否对不同柱宽子列相同，[现有区间](chord.md#结论)为 $[1/(2\rho),1/(2\beta m^2)]$。

## 一　从有限时间窗到整条柱

这一节适用于每个 $N\ge2$，不需球面过程是 Markov 过程。取整数 $k\ge A$，
$$
       F_{L,k}(h)=\frac A k\log\mathbb E_{\pi}
           \exp\left(\frac hA\sum_{j=1}^k X\cdot M_j\right).
$$
有
$$
       \boxed{\quad |\Lambda_L(h)-F_{L,k}(h)|
            \le C_\beta\sqrt{A/k}\,(|h|+\sqrt{|h|}) .\quad}           \tag{2}
$$
关键是这里不出现对数热迹或固定端面重叠。

只考虑 $h>0$。先取时间周期足够长的图，$I$ 表示这 $k$ 层的所有点，$a=h/A^2$。分别在全图及只在 $I$ 内加 $a X$。用 $K,K_I$ 表示两图垂直于 $X$ 的一个单位分量的二点函数。令 $M_i^{\mathrm{all}},M_i^I$ 为两图在点 $i$ 的纵向均值。由[两种实场比较 (4)](../../ising-ii/semicircle.md#两个不同背景的点态比较)及该文的[低维证明](../../ising-ii/semicircle.md#圆周和三分量的另一种微分证明)，对全部 $N\ge2$ 有
$$
      |M_i^{\mathrm{all}}-M_i^I|
          \le a\sum_{j\notin I}\sqrt{K(i,j)K_I(i,j)} .
$$
两核逐项非负，局部场只在 $I$ 时整体旋转给 $a\sum_{i\in I}K_I(i,j)\le1$，全场时 $a\sum_j K(i,j)\le1$。全场柱还满足
$$
                 a^2\sum_j |t_j-t_i|^2 K(i,j)\le 2\beta              \tag{3}
$$
于时间周期趋于无穷的极限。这里 $t_i$ 是时间层号。确实[正场二阶矩的证明](../../continuity/warm.md#正场的二阶矩上界)中将时间角梯度换到磁场上，只用时间平移、角曲率至多 $\beta I$ 及横向核的可和性。对固定 $L,h>0$ 时间周期的尾由[加权旋转 (2)](../../ising-ii/positive.md#加权旋转)一致控制，故可先在周期上作 Cauchy 再传递带二次权的和。

对 $i\in I,j\notin I$ 令 $w_j=1+\operatorname{dist}(t_j,I)/A$，距离用周期层距。上述均值差先对 $i$ 求平均再用 Cauchy，其上界为
$$
 \left(\frac{a}{|I|}\sum_{i\in I,j\notin I} w_j^2 K(i,j)\right)^{1/2}
 \left(\frac{a}{|I|}\sum_{i\in I,j\notin I} w_j^{-2} K_I(i,j)\right)^{1/2}.
$$
第一项由 (3) 在时间极限后至多为 $C_\beta(1+h^{-1/2})$。第二项由 $I$ 上的列和及 $\sum_{j\notin I} w_j^{-2}\le C A^2$ 至多为 $C\sqrt{A/k}$。极限中的两种均值平均恰是 $\Lambda_L'(h), F_{L,k}'(h)$，前者由正核单重首值，后者只涉及真空链的有限窗。由零积分至 $h$ 即得 (2)。

现在取 $k=\lfloor A T\rfloor$，$T>1$ 固定。沿题设的列，有限时间窗压强由过程收敛及有界性趋于
$$
             \frac1T\log\mathbb E
                     \exp\left(hm\int_0^T X\cdot n(t)\,dt\right).
$$
对球面布朗运动这是在常函数上读出的加势热半群的对数除以 $T$，可直接分时并用有界势展开得到。紧球面上热核严格正，加势算子的顶端有严格正特征函数，故令 $T\to\infty$ 得 (1) 首式。原压强关于 $h$ 一致 Lipschitz，因此在紧区间上一致收敛。

## 二　层均值在极限中看到的能量

固定 $q\ge1$，记 $c_q=q(q+N-2)$。取 $q$ 次实球谐 $Y$，在球面单位归一，按齐次多项式延拓至整个空间。$Y(M/m)$ 乘真空属于 $q$ 次球谐表示，故其转移谱能量至少为 $E_q$，见[协变测试](spectrum.md#二从一阶升到任意阶)。由过程收敛，
$$
    \langle Y(M/m),P^{\lfloor A t\rfloor}Y(M/m)\rangle_\pi
                \longrightarrow e^{-b c_q t},\qquad
                      \pi|Y(M/m)|^2\to1 .
$$
特别地，乘 $A$ 后的谱测度趋于点质量 $\delta_{b c_q}$，且沿所取序列 $\limsup A E_q\le b c_q$。

## 三　实场也检测隐藏的低首值

再取任一子列使 $A E_q\to e_q$，取[固定荷的实向量](direction.md#一层转移与方向的读数) $F$。对任一球面实多项式 $f$，设
$$
        \int f^2\,d\omega=1,\qquad
               J(f)=\int|\nabla_S f|^2\,d\omega .
$$
下面证明
$$
        \liminf\Lambda_L(h)\ge
           hm\int (X\cdot n) f(n)^2\,d\omega(n)
                   -e_q\max\{1,J(f)/c_q\}.                          \tag{4}
$$
取正交群 Haar 概率 $dg$，令 $v_f(n)$ 为函数 $g\mapsto f(gn)$，属于 $L^2(dg)$ 内的固定有限维空间。其长度为一，且
$$
       v_f(n)\cdot v_f(n')=\sum_j\theta_j p_j(n\cdot n'),
                      \qquad \theta_j=\|f^{(j)}\|_2^2 ,
$$
$f^{(j)}$ 是 $j$ 次谐波部分。这由各阶正交及球谐加法公式得到。于是 $\sum_j\theta_j c_j=J(f)$。按[球冠上的同时变换](concavity.md#球冠上的同时变换)将 $t v_q(n)$ 映到 $t v_f(n)$，第一变量 Lipschitz 常数取 $\sqrt{\max(1,J(f)/c_q)}+\epsilon$。该文的证明只用了两点内积与协变性，故给出实函数族 $U_g(s)$，满足
$$
 \begin{aligned}
    \int\pi |U_g|^2\,dg&\to1,\\
    \int\pi[(X\cdot g M) |U_g|^2]\,dg
           &\to m\int(X\cdot n)f(n)^2\,d\omega(n),\\
    \limsup A\int\mathcal D(U_g)\,dg
           &\le e_q\big(\sqrt{\max(1,J(f)/c_q)}+\epsilon\big)^2 .
 \end{aligned}
$$
第二式因在 $|F|^2\pi$ 下 $|M|\to m$、$F/|F|$ 趋近 $\pm v_q(M/|M|)$，在正确锥上取值精确，符号在平方后消失。

在场轴 $g^{-1}X$ 的加势范数中试用 $e^{-h X\cdot gM/(2A)} U_g$。范数不依赖 $g$，得到
$$
         e^{\Lambda_L(h)/A}\int\pi[e^{-h X\cdot gM/A}U_g^2]\,dg
             \ge\int\big(\pi|U_g|^2-\mathcal D(U_g)\big)\,dg .
$$
展开至一阶，使用 $|\Lambda_L(h)|\le|h|$，再送 $\epsilon\downarrow0$ 得 (4)。

取 $\mathcal H=b\Delta_S+hm X\cdot n$ 的单位正首函数 $f_h$。它可在一阶 Sobolev 范数下用球谐截断逼近，故 (4) 同样适用。且 $J(f_h)\to\infty$ 当 $h\to\infty$。事实上在 $X$ 处任意小球冠试验，得 $\lambda_{\max}(\mathcal H)/h\to m$，于是 $f_h^2\,d\omega$ 集中到该点。若能量有界，球谐展开的高阶尾一致趋零，会有强二阶收敛子列，与集中到单点矛盾。

因此只须固定一个使 $J(f_h)>c_q$ 的 $h$。将 (1) 首式和 (4) 比较，得到
$$
                      b J(f_h)\le e_q J(f_h)/c_q .
$$
结合第二节知 $e_q=b c_q$，从而 (1) 全部成立。这个证明不交换趋于无穷的 $h$ 和柱宽，也不需要先知道不同荷之间的首向量矩阵元。
