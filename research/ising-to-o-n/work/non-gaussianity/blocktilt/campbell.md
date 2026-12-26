# 饱和时按两枚、三枚标记删一圈

**研究推导，待复核。** 采用[重根导数](saturate.md)的假设，包括 W、可积二荷纪录和 $K=4\alpha^2G^2$。下取 $N\ge5$，使被动块至少有两轴。用[连续无色表](../coloring/limit.md#无色表与独立染色)和它的独立均匀颜色。对角矩阵 $V$ 取三根指定主动轴上为零，其余轴上取任意和为零的实数。定义删去第 $\gamma$ 枚圈后的读数
$$
           D_V^{-\gamma}(v)=\sum_{\lambda\ne\gamma}
                              V_{\xi_\lambda\xi_\lambda} L_\lambda(v).
$$
允许合读任意批这种被动块对角矩阵以及任意空间窗。

## 删一圈的公式

设 $\Psi$ 为这些读数任意非负可测函数。以下均为位置测度等式，
$$
  \boxed{\begin{aligned}
    \mathbb E\sum_\gamma L_\gamma(dx)L_\gamma(dy)\Psi(D^{-\gamma})
       &= N\alpha^2G_{xy}^2\,dx\,dy\,\mathbb E\Psi(D),\\
    \mathbb E\sum_\gamma L_\gamma(dx)L_\gamma(dy)L_\gamma(dz)
                                             \Psi(D^{-\gamma})
       &= 2N\alpha^3G_{xy}G_{yz}G_{zx}\,dx\,dy\,dz\,\mathbb E\Psi(D).
  \end{aligned}}                                                      \tag{1}
$$
特别是两圈各标两点、一圈两点另一圈三点的异圈位置测度各为相应单圈测度的积。这里说的是指定的不同编号的**和**，不含对预定圈编号独立的结论。

用[条件二点与三点 (1)](saturate.md#结论)的 $D$ 版本，先取有界 $\Psi$。按颜色求和，出现 $D_U$ 或 $D_S$ 的每枚圈都必须是主动颜色，该圈在 $\Psi$ 中不再出现。如果某一枚圈只用一次，主动颜色之和为零。故无论是两枚标记还是三枚标记，都必须用同一枚圈。系数分别是 $\operatorname{tr}(U^2)/N$ 和 $\operatorname{tr}(U^2 S)/N$，均为 $2/N$。可先对主动颜色的和截到有限编号，在二、三阶及以上范数中由条件独立、中心化和占用平方和的高矩放开。最后对 $\Psi$ 取非负截断即得 (1)。在 (1) 内另取 $V$ 为两根被动轴之差和 $\Psi=D_V(f)D_V(g)$，按可积性分解符号，得到异圈的声明。若 $N\ge6$，还可令第二圈也用三枚标记，在被动块内部取相应的 $U,U,S$ 即可。

## 一至六阶的连通式

对实光滑紧支窗 $v$，记
$$
        \ell_\gamma=L_\gamma(v),\qquad
        m_k=\mathbb E\sum_\gamma\ell_\gamma^k,\qquad k\ge2 .
$$
取 $V$ 为两根被动轴之差。记 $M(t)=\mathbb E e^{t D_V(v)}$，$\phi_t(l)=1+(2/N)(\cosh(tl)-1)$。按条件独立，
$$
 \boxed{\begin{aligned}
       M(t)&=\mathbb E\prod_\gamma\phi_t(\ell_\gamma),\\
       \mathbb E\sum_\gamma\ell_\gamma^j
                        \prod_{\lambda\ne\gamma}\phi_t(\ell_\lambda)
                    &=m_j M(t),\qquad j=2,3 .
 \end{aligned}}                                                       \tag{2}
$$
实数 $t$ 在原点邻域时用局部指数矩和 (1) 即得。对 $\ell_\gamma$ 可能带号的三次项，可先用 $L_\gamma(|v|)$ 支配再取差。虚轴上直接用有界测试也成立。条件乘积收敛由平方和有限，实轴上每份条件指数矩可先对截断的独立中心和用两倍参数，再按条件二阶收敛取极限。

对数的低阶系数满足
$$
             \kappa_j(D_V(v))=\frac2N m_j,\qquad j=2,4,6 .
                                                                    \tag{3}
$$
奇阶为零。$j=6$ 要求 $N\ge7$。确实在 (2) 的 $j=2$ 中取 $t^2,t^4$ 系数，得到
$$
 \begin{aligned}
  \mathbb E\sum_{\gamma\ne\lambda}\ell_\gamma^2\ell_\lambda^2&=m_2^2,\\
  \mathbb E\sum_{\gamma\ne\lambda}\ell_\gamma^2\ell_\lambda^4
       +\frac6N\mathbb E\sum_{\gamma,\lambda,\mu\ {\rm 互异}}
                           \ell_\gamma^2\ell_\lambda^2\ell_\mu^2
                          &= m_2 m_4+\frac6N m_2^3.
 \end{aligned}
$$

当 $N\ge7$，可用两对互异被动轴的差相加作 $V$。仍有 (2)，只须将 $\phi_t$ 中的 $2/N$ 改成 $4/N$。所以上式第二行也可以把 $6/N$ 改成 $12/N$，从而两项分别相等。现在写 $c=2/N$，按独立颜色算全矩，有
$$
  \mathbb E D_V(v)^4=c m_4+3c^2 m_2^2,\qquad
  \mathbb E D_V(v)^6=c m_6+15c^2 m_4 m_2+15c^3 m_2^3 .
$$
第二式用了 $N\ge7$。减去低阶项即得 (3)。以上换阶也可直接使用平方和的全部固定高矩。

## 被标圈的均值

取 $v\ge0$ 非零，$A=\sqrt vG\sqrt v$。由 (1) 知
$$
     m_2=N\alpha^2\operatorname{tr}A^2,\qquad
     m_3=2N\alpha^3\operatorname{tr}A^3.
$$
令 $0\le t<1/(\alpha\|A\|)$。由[磁极点](zero.md#行列式外的因子)，$M(t)$ 有限。对 $l>0$ 放概率测度
$$
       d\nu_t(l)=\frac1{m_2M(t)}\,
              \mathbb E\sum_\gamma\ell_\gamma^2\delta_{\ell_\gamma}(dl)
                       \prod_{\lambda\ne\gamma}\phi_t(\ell_\lambda).
$$
由 (2)，均值恒为 $m_3/m_2$。对乘积正项逐次微分并取 Jensen，得
$$
       (\log M)'(t)=\frac{2m_2}N\int\frac{\sinh(tl)}l\,d\nu_t(l)
          \ \ge\ \frac{2m_2}N\,
                    \frac{\sinh(t m_3/m_2)}{m_3/m_2}.
$$
凸性也可从幂级数直接看出。由 $m_4m_2\ge m_3^2$ 和 (3)，余项四阶有
$$
     \kappa_4(E_V(v))
        \ge \alpha^4\left[
               8(\operatorname{tr}A^3)^2/\operatorname{tr}A^2
                               -6\operatorname{tr}A^4\right].
$$
其中最后一项是扣掉一份磁平方的累积量。以上公式只对 $D$ 使用实际圈表和删圈。不能在 (2) 中先除掉一份磁行列式再将新的矩母函数也看作同样的独立染色乘积。尤其最后的对数导数下界没有把 $t$ 送到无穷。
