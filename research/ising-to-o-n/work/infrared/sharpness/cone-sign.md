# 条带上可同时要求单轴符号的条件 FKG

沿用[二次谐波条带](cone-strip.md)的记号。在每对相邻列加入同一个真铁磁作用，将核改成
$$
      U_\rho(S,T)=W_\rho(S,T)e^{\lambda\rho S\cdot T},
      \qquad
      W_\rho=1+A+B+(1-\rho)^2 AB+2\rho S\cdot T .                     \tag{1}
$$
每列的先验仍为两枚单位球按 $\exp(|S|^2)$ 重权并归一化的 $\mu$。固定 $N\ge2$。

**结论。** 可取与条带长度无关的 $\lambda>0,\ \rho_0>0$，使任意 $0<\rho<\rho_0$ 同时具有下列性质。

* 乘积 Lorentz 锥管稳定逼近和非负点积幂级数都成立。两列之间每对点有同样严格正的真铁磁键。
* 任取一条内轴，给定各点在其正交补上的全部投影后，剩余符号满足 FKG 格条件。附加任何实向量单点外场仍成立。
* 宽度二条带的跨端两键协方差随距离交替符号，绝对值与跨端二点平方之比按指数增长。二次谐波的正号检验和带负号检验分别在偶数与奇数距离失败。

这些例子中符号的条件律仍有多体作用。最后给出条件下第二 Griffiths 不等式失败的一个直接检验。因而单轴符号的条件 FKG 格条件尚不能替代真正两体模型中可用的条件 Ising 结构。

## 条件符号的格条件

固定各个横向投影，沿选定内轴的剩余坐标 $x_i$ 只能取 $\pm r_i$ 两值，$0\le r_i\le1$。将对数权重用同一公式延拓到闭区间 $[-r_i,r_i]$ 的乘积。只需证明任意两个不同坐标的混合二阶导数非负，就能在四个角点上积分得到离散格条件。$r_i=0$ 的位置直接略去。

置 $a(S)=1+A$。在 $\rho=0$ 时，$\log W_0=\log a(S)+\log a(T)$。每个 $\log a(S)$ 在同列两点上的混合二阶导数为
$$
      \frac{2(d-u)}{(d+u)^2}\ge-\frac1{4d},\qquad
         d=1+N+|S_\perp|^2,\qquad u=(x_1+x_2)^2 ,
$$
右侧是对 $u\ge0$ 取极小值。同列还有 $|S|^2$ 的混合导数二，每列至多出现在两个核中，故有与长度无关的严格正余量。

在 $0\le\rho\le1/2$ 上 $W_\rho\ge1$。每个 $\log W_\rho-\log W_0$ 在上述紧集上的任一二阶导数都以 $C_N\rho$ 为界，这是直接对 $\rho$ 微分一次的结果。对相邻两列间的点对，增加的 $\lambda\rho S\cdot T$ 提供混合导数 $\lambda\rho$。故取 $\lambda>C_N$ 并把 $\rho_0$ 取足够小即可，非相邻两列间的导数恒为零。单点外场对上述导数没有贡献。锥管稳定逼近和非负幂展开由[乘积构造](cone-strip.md#相邻两列)保持。

## 两端读数的传递

仍用 $U_\rho$ 表示 (1) 给出的自伴积分算子，在 $L^2(\mu)$ 上考虑。核一致展开为
$$
 \begin{aligned}
 U_\rho(S,T)=a(S)a(T)
    +\rho\left[-2 AB+
           \big(2+\lambda a(S)a(T)\big)S\cdot T\right]+O(\rho^2).
 \end{aligned}                                                       \tag{2}
$$
下文常数允许依赖已固定的 $\lambda,N$。按单列的共同转动分成三部分。第一部分为所有不变函数，即 $C$ 的函数。第二部分为共同反号下的奇函数。第三部分为共同反号下的偶函数中正交于全部不变函数的部分。这三部分都在 $U_\rho$ 下不变。第二部分上算子范数 $O(\rho)$，第三部分上 $O(\rho^2)$，因为 (2) 的全部显示项在第三部分上为零。

第一部分上有两个单特征值
$$
 \lambda_0=\|a\|^2+O(\rho),\qquad
 \lambda_1=-2\rho\|w\|^2+O(\rho^2),\qquad
           w=A-a\,\frac{\langle a,A\rangle}{\|a\|^2}\ne0,              \tag{3}
$$
其余谱模长均为 $O(\rho^2)$。确实在这一部分，误差为算子范数 $O(\rho^2)$ 的秩二近似是
$a\otimes a-2\rho A\otimes A$。在 $a/\|a\|,w/\|w\|$ 两基向量上直接对角化得到 (3) 的主项。极小极大原理给出误差和其余谱的界。相应单位特征向量 $e_0,e_1$ 选合适符号后分别是上述基向量加 $O(\rho)$，因为各自的分离距离至少为常数和正数乘 $\rho$，而扰动至多 $O(\rho^2)$。亦可将特征向量方程投到秩二近似的其余谱空间，再除以相应分离距离。

令 $\mathcal Z_\ell=\langle1,U_\rho^\ell1\rangle$。对所有 $\ell\ge1$ 一致有 $\mathcal Z_\ell\asymp\lambda_0^\ell$，这是因为 $\langle1,e_0\rangle$ 有统一正下界，其余谱是 $O(\rho)$。对单列实不变函数 $f$ 令
$$
       d_f(\rho)=\langle1,e_0\rangle\langle f,e_1\rangle
                    -\langle1,e_1\rangle\langle f,e_0\rangle .
$$
直接代入 $a=1+A$ 和 $w$ 得
$$
             d_f(0)=\frac{\operatorname{Cov}_\mu(f,A)}
                               {\|a\|\|w\|}.
$$
用[两读数的行列式](cone-strip.md#精确传递)，得到
$$
 \mathcal Z_\ell^2\,\operatorname{Cov}_\ell(f_0,f_\ell)
      = d_f(\rho)^2(\lambda_0\lambda_1)^\ell
             +O_f\big(\lambda_0^\ell(C_1\rho^2)^\ell\big).              \tag{4}
$$
确实先在 $U_\rho^\ell$ 中只留两个单特征空间，二阶行列式给显示项，其余空间的贡献由范数界给出。

取 $f=C$ 或 $f=H(C)=(NC^2-1)/(N-1)$，都有 $d_f(0)>0$，后者由[严格正的单列协方差](cone-strip.md#二次谐波的两个符号)得到。于是充分小的固定 $\rho>0$ 使 (4) 的首项对所有 $\ell\ge1$ 占优。这两组协方差都具有 $(-1)^\ell$ 的符号，绝对值分别与 $(|\lambda_1|/\lambda_0)^\ell$ 同阶。跨端单点的点积均值 $g_\ell$ 严格正，因为有真铁磁路径且点积展开系数非负。奇空间的范数界给出
$$
                    g_\ell\le C_2(C_3\rho/\lambda_0)^\ell .
$$
由 (3) 的一次主项，$|\lambda_1|\lambda_0/(C_3\rho)^2>1$，故所述比值严格指数增长。

继续使用[二次谐波的记号](cone-strip.md#二次谐波的两个符号)。首列两点为 $a,b$，末列两点为 $c,d$，这里点名 $a$ 与单列函数 $a(S)$ 分开。任一只在一列取一次的二次球谐和 $Z_a\bar Z_b-H(C_0)$ 都在第三部分。故用 $\epsilon=\pm1$ 有
$$
 \begin{aligned}
  &\Re\langle Z_a Z_c(\bar Z_b+\epsilon\bar Z_d)^2\rangle_\ell
       -2(G_{ab}+\epsilon G_{ad})(G_{cb}+\epsilon G_{cd})\\
  &\qquad =2\epsilon\operatorname{Cov}_\ell(H(C_0),H(C_\ell))
                  +O\big((C_4\rho^2/\lambda_0)^\ell\big).
 \end{aligned}                                                        \tag{5}
$$
具体地，$G_{ad},G_{cb}$ 与两个含 $\bar Z_b^2$ 或 $\bar Z_d^2$ 的期望都至少有一端完全在第三部分。两端各一次共轭的项先分别投影到不变部分，正好给出 $H(C_0)H(C_\ell)$ 的期望，余项也只用第三部分的传递。再缩小一次 $\rho_0$，由 (3)–(4)，(5) 在 $\epsilon=(-1)^\ell$ 时对全部 $\ell\ge1$ 严格正。

## 条件第二 Griffiths 不等式的区别

取 $\ell=1$ 并把各点横向投影全取零，在连续延拓的条件律中每个自旋是内轴上的一枚符号。记单列的两个符号为 $\varepsilon_1,\varepsilon_2$，则
$C=\varepsilon_1\varepsilon_2$ 且 $A=N+2+2 C$。在 $\rho=0$ 时两列独立，每列相对均匀符号的权为 $e^{|S|^2}a(S)$，记归一化律为 $\mu_*$。

在零处求一次导数，按 (2)，两列间对数权的一次项为
$$
       -2\frac{A}{1+A}\frac{B}{1+B}
               +\left(\lambda+\frac{2}{(1+A)(1+B)}\right) S\cdot T .
$$
第二项关于任一列共同反号为奇。故条件律下
$$
    \left.\partial_\rho\operatorname{Cov}(C_0,C_1)\right|_{\rho=0}
        =-2\operatorname{Cov}_{\mu_*}\!
                              \left(C,\frac{A}{1+A}\right)^2<0 .
$$
严格性来自 $C$ 两值都有正概率。于是对充分小正 $\rho$，这项两符号乘积之间的条件协方差严格为负。固定这样的 $\rho$ 后，由条件符号权的连续性，在零投影的一个正测度邻域仍为负。真正的两体球面铁磁模型在同样的条件化后是铁磁 Ising 模型，具有符号乘积的第二 Griffiths 不等式。这里保留了递增事件的正关联，却失去了后一条可用于区分模型的性质。
