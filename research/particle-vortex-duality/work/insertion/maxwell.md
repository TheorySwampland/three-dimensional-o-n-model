# 有隙真空的固定小剂量 Maxwell 增压

**条件定理，研究推导待复核。** 假设[单圈二次矩](reach.md)的标准柱上界和 $R m_{\rm ax}(b)\ge m_0>0$。任取 $R\ge2,\ L\ge1$，在任意有限自由子图（边强度至多为 $b$）或全格自由态，取无源净流 $I$。设普通实键表 $A$ 的全格延拓支在半径 $C_0L$ 的物理盒中，且
$$
                 R(LR)^k\|\Delta^k A\|_\infty\le C_0
                                        \quad(k=0,1,2).
$$
所有方向、各阶混合差分均计入。存在 $s_0>0$ 和 $C<\infty$ 只依赖 $C_0,m_0$ 及柱界，使
$$
    \boxed{\qquad
        0\le \log\mathbb E e^{s(I,A)}
                  -\tfrac12 s^2 \operatorname{Var}(I,A)
                         \le C s^4/L,\qquad |s|\le s_0 .
            \qquad}                                                   \tag{1}
$$
实剂量区间不随 $L$ 缩小。测量用净流本身，保留同键接触项。

对全格自由真空流极限 $X$，假设 $\beta_\chi/2\le b_R\le\beta_\chi$，$0<\mu=\lim R m_{\rm ax}(b_R)<\infty$。则有 $0<a_2<\infty$，使任一固定 $F\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ 有
$$
     \boxed{\quad
        \log\mathbb E e^{s X(F(\cdot/L))}
         =\frac{s^2 a_2 L}{2}\int|\operatorname{curl}F|^2
                            +O_F\big((s^2+s^4)/L\big)
                   \quad (|s|\le s_F).
             \quad}                                                  \tag{2}
$$
$F$ 为梯度时左边恒零。该式没有要求同列的磁场极限可见，没有把 $s_F$ 延到整个磁隙。

## 只须估单圈的非二次项

下界由[双定向和差核 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)直接得到。上界先在有限自由图。记 $\nu_0$ 为[闭圈计数测度](reach.md)，$w=w_\gamma(A)$，由[单圈增压 (1)](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)，
$$
    \log\mathbb E e^{s(I,A)}-\tfrac12s^2\operatorname{Var}(I,A)
       \le\int(\cosh(sw)-1-\tfrac12 s^2w^2)\,d\nu_0
       \le C s^4\int w^4 e^{|s w|}\,d\nu_0 .
$$
该上界的关键是抽一条圈后，余图对实指数测试的配分比不超过未抽圈时的配分比。以下将最后一项的积分估为 $O(L^{-1})$。直接以总指数矩估计会带来一个随 $L$ 指数增长的因子。

## 以直径局部减常数

照[方差证明 (4)–(5)](reach.md#一张慢变表的方差)取二进直径档 $d$、$D=\min(d,L)$，及该档至多 $C(L/D)^3$ 张减常数的局部表 $A'$。在每张所负责的整圈上 $w=w_\gamma(A')=:w'$。第一档包含一切小圈。每张表都满足
$$
    R(DR)^k\|\Delta^k A'\|_\infty\le C D/L\quad(0\le k\le2),\qquad
    \int_{\text{本档}} (w')^2\,d\nu_0\le C D^6 (D/L)^2 e^{-c d}.        \tag{3}
$$
二阶差分界在局部切口内由原表二阶界及减常数后的上确界得到，$d\ge L$ 时没有切口。

令 $a=D/L$，取
$$
            \eta_D=\frac{c_1}{a\sqrt D},\qquad
                       \tau=2|s|+\eta_D .
$$
常数 $c_1,s_0$ 依次充分小。由[无对数损失的线性上界 (1)](linear.md)，局部表支在物理尺度 $O(D)$，归一后的剂量为 $C\tau a$，故
$$
            \log\mathbb E e^{\tau (I,A')}\le C \tau^2 a^2 D
                                      \le C' c_1^2+(c/2)d .          \tag{4}
$$
最后的 $c$ 取 (3) 的指数。这里使用的是对固定小剂量有效的线性上界，仅靠[小剂量方差](reach.md#小实剂量)不能在 $D=L$ 时得到此式。

对实 $x$，
$$
                x^6 e^{2|s x|}\le
                 C\eta_D^{-6}\big(\cosh(\tau x)-1\big).
$$
在 $\tau |x|\le1$ 展开到二次，其余范围用指数余量 $\eta_D$。故[单圈和总矩的另一方向](reach.md)及 (4) 给
$$
          \int (w')^6 e^{2|s w'|}\,d\nu_0
                     \le C a^6 D^3 e^{c d/2}.
$$
与 (3) 作 Cauchy 得本档这一盒的四次余项积分至多
$$
                    C a^4 D^{9/2} e^{-c d/4}.
$$
全部盒求和至多
$$
           C\sum_{d=1,2,4,\ldots} (L/D)^3 (D/L)^4
                         D^{9/2}e^{-c d/4}
                 \le \frac C L \sum_d D^{11/2}e^{-c d/4}\le C'/L .
$$
证明 (1)。向全格送自由耗尽时只需固定支撑测试的矩和增压，均可在原自旋上按有限个边权求极限。

## 连续真空的正系数

对 $F(\cdot/L)$ 用精确线积分得到满足本页条件的边表，$C_0$ 可由支撑及二阶光滑界给出。对每个固定 $L$ 送格距，由[体积窗指数一致可积性](torus.md#一个二阶输入)传递 (1)。取任意 $m_0<\mu$。

按[升温二点及其谱隙 (2)–(4)](../bound/heating.md#结论)，$X$ 的 Fourier 协方差为
$$
             \Pi(p)\left(a|p|^2+
                      \int_{[2\mu,\infty)}
                      \frac{|p|^2}{|p|^2+M^2}\,d\rho(M)\right),
                   \qquad \Pi(p)=1-pp^{\mathsf T}/|p|^2 .
$$
所需的单频界由[周期判据及全频结果](period.md)给出，且全频线性上界排除 $a>0$。由[单窗阈值 (3)](vortex.md#单窗阈值与曲线恢复)，$\mu<\infty$ 时 $X$ 不是零分布，故 $\rho$ 非零。因此
$$
                  a_2=\int M^{-2}d\rho(M)\in(0,\infty).
$$
余项在任意动量上以 $|p|^4\int M^{-4}d\rho(M)$ 为界。取 $\widehat{F(\cdot/L)}(p)=L^3\widehat F(Lp)$，用 Parseval 得
$$
         \operatorname{Var} X(F(\cdot/L))
                =a_2 L\int|\operatorname{curl}F|^2+O_F(L^{-1}).
$$
代入 (1) 得 (2)。

## 小偏置下的涨落

令 $\sigma^2=a_2\int|\operatorname{curl}F|^2>0$，$Y_L=X(F(\cdot/L))$。以 $e^{s Y_L}/\mathbb E e^{sY_L}$ 改变概率。对 $s$ 落在 $(-s_F,s_F)$ 的任一紧区间，改权后的
$$
                            \frac{Y_L-s\sigma^2 L}{\sqrt L}
$$
趋于中心方差 $\sigma^2$ 的高斯。确实取任意固定 $u$，用 (2) 在 $s+u/\sqrt L$ 及 $s$ 两点作差，再扣 $s\sigma^2 u\sqrt L$，所得对数矩趋于 $\sigma^2u^2/2$，误差 $O_{F,u}(L^{-1})$。因此即便 $s$ 在该紧区间内随 $L$ 变化，分布和每阶矩仍收敛。原概率下任意 $0<v<s_F\sigma^2$ 还有
$$
                   \lim_{L\to\infty}
                       -L^{-1}\log\Pr(Y_L>v L)=\frac{v^2}{2\sigma^2}.
$$
取 $s=v/\sigma^2$，上界直接指数估计；下界在改权后只取 $(vL,vL+\sqrt L)$，其概率有正下界，换回原律的附加对数费为 $O(\sqrt L)$。
