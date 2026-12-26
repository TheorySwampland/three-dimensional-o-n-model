# 用复高斯的导数项放宽共同报告的凸性条件

**研究推导，待复核。** 取[实复混合微分](hessian.md)的有限维问题，$N\ge3$，$\alpha=N/2$，$m=\lfloor N/2\rfloor$，$a_i=\|w_i\|^2$，
$$
         A=WW^{\mathsf T},\qquad C=\operatorname{diag}(c_i),
              \qquad G=A+C/\alpha .
$$
$H,D$ 仍按[共同报告](../onset/score.md#单个矩阵)取。$c_i\ge0$，要求 $G_{ii}>0$。若 $a_i=0$ 则这一行列构成平凡直和，可预先拿掉。以下假定所有 $a_i>0$。

## 结论

设
$$
           d_i=c_i+a_i\max\left(m-1,\frac{m c_i}{c_i+a_i}\right).
$$
若
$$
               A\preceq\operatorname{diag}(d_i),
$$
则
$$
             \boxed{\qquad H^{-1}+A\succeq D^{-1}.\qquad}          \tag{1}
$$
行数、秩、Gram 阵各项的符号不限。特别地，当 $N\ge4$ 时允许私人常数为零，只须
$A\preceq C+(m-1)\operatorname{diag}(a_i)$。对 $N=3$ 且所有 $a_i=1,c_i=c$，共同 Gram 阵可有算子范数至多 $c+c/(c+1)$，放宽了[逐点凸性条件](hessian.md#结论)。若 $d_i=0$，上面的矩阵条件在 $a_i>0$ 时不成立。

以下证明更一般的形式。对每个 $i$ 任取 $b_i>0$，令 $\theta_i$ 至少可以取
$$
 \theta_i=
 \begin{cases}
   m b_i c_i/(a_i+b_i c_i), &b_i(m-1)<1,\\
   \max\{m b_i c_i/(a_i+b_i c_i),\ m-1/b_i\},
                                      &m\ge2,\ b_i\ge1/(m-1).
 \end{cases}
$$
置 $d_i=c_i+a_i\theta_i>0$，$P_i=w_i w_i^{\mathsf T}/a_i$ 是报告空间上的秩一投影。则下列两项条件合用足以给 (1)，
$$
      \boxed{\qquad
          \sum_i\frac{a_i}{d_i}P_i\preceq I,\qquad
              \sum_i\frac{a_i b_i}{d_i}P_i\otimes P_i\preceq I .
             \qquad}                                                \tag{2}
$$
若每个 $b_i=1$，第一项等价于开头给出的假设，第二项由 $P_i\otimes P_i\preceq P_i\otimes I$ 自动满足。

## 复高斯上的两个估计

取 $z\in\mathbb C^m$，密度 $\pi^{-m}e^{-|z|^2}$，写 $R=|z|^2$。对任意 $a>0,\ c\ge0,\ b>0$，置 $d=c+a\theta$，$\theta$ 按前节同样选取。有
$$
             \int (c+aR)\left(|f|^2+b|\bar\partial f|^2\right)
                                \ge d\int |f|^2                      \tag{3}
$$
对任意光滑紧支复函数成立。这里和以下本节积分均对标准圆复高斯。

先给出 $m b c/(a+b c)$。因 $z_j-\partial_{\bar z_j}$ 为 $\partial_{z_j}$ 的伴随，且交换子为一，
$$
       \|(z_j-\partial_{\bar z_j}) f\|_2^2
                              =\|f\|_2^2+\|\partial_{z_j} f\|_2^2 .
$$
因此
$$
    a\|z_j f\|_2^2+b c\|\partial_{\bar z_j}f\|_2^2
                      \ge \frac{a b c}{a+b c}\|f\|_2^2 .
$$
对 $j$ 求和，再加 $c\|f\|_2^2$ 即得。

当 $m\ge2$ 时还有
$$
     \int R\left(|f|^2+b|\bar\partial f|^2\right)
               \ge (m-1/b)\int |f|^2
                     \qquad\left(b\ge\frac1{m-1}\right).             \tag{4}
$$
令
$$
      E=\sum_i\bar z_i\partial_{\bar z_i},\qquad
      L_{ij}=z_i\partial_{\bar z_j}-z_j\partial_{\bar z_i}
                                  \quad (i<j).
$$
复共轭算子写作 $\bar E,\bar L_{ij}$。直接展开给出
$$
          R|\bar\partial f|^2=|Ef|^2+\sum_{i<j}|L_{ij}f|^2.
$$
$L_{ij}$ 只沿球面作用，$L_{ij}^*=-\bar L_{ij}$，且
$\sum_{i<j}[L_{ij},\bar L_{ij}]=(m-1)(E-\bar E)$。因此
$$
     \sum_{i<j}\left(\|L_{ij}f\|_2^2-\|\bar L_{ij}f\|_2^2\right)
                =(m-1)\langle f,(E-\bar E)f\rangle .
$$
另一方面按实径向分部，
$$
           \int R|f|^2
                  =m\|f\|_2^2+\Re\langle f,(E+\bar E)f\rangle.
$$
故 (4) 的左边减右边恰为
$$
     b\|Ef+f/b\|_2^2+
     \left(b-\frac1{m-1}\right)\sum_{i<j}\|L_{ij}f\|_2^2+
                    \frac1{m-1}\sum_{i<j}\|\bar L_{ij}f\|_2^2
                              \ge0 .
$$
这给 (3) 中的第二种选择。两种估计逐个分量相加也适用于任意有限维复向量函数。

## 抽出一行后的积分

先设 $c_i>0$。采取[混合导数 (5)](hessian.md#同一个梯度的两次出现)的实复坐标、归一化密度 $e^{-V}$、微分算子列 $D$。下文 $D$ 不再表示对角阵。取紧支光滑列 $p$，每个复色或末实色有一个报告空间分量列 $p^\nu$，$U_i p$ 将这些列逐个与 $w_i$ 相乘取内积。记
$$
              r_i=(c_i+x_i)^{-1},\qquad
              D_{i,\mu}=\frac1{\sqrt{a_i}}
                   \sum_l w_{i,l}\partial_{\bar Z^\mu_l}
                           \qquad(1\le\mu\le m).
$$
逐行有
$$
 \boxed{\quad
     d_i\,\mathbb E\big[r_i |U_i p|^2\big]\le
            \mathbb E |U_i p|^2+
                 b_i\sum_{\mu=1}^m\mathbb E|D_{i,\mu}(U_i p)|^2 .
       \quad}                                                        \tag{5}
$$
确实令第 $\mu$ 个复色中沿 $w_i/\sqrt{a_i}$ 的坐标为 $z_\mu$，固定其余所有坐标，包括可能的末实色。第 $i$ 行因子 $c_i+x_i\ge c_i+a_i|z|^2$。其它每行因子 $c_j+x_j$ 都是有限个关于 $z$ 的全纯仿射函数的模方和，因实变量固定。于是
$$
                    \prod_{j\ne i}(c_j+x_j)=\|\Phi(z)\|^2
$$
对某个全纯多项式列 $\Phi$ 成立，取各行的张量积即可。在 (3) 中取 $f=(U_i p)\otimes\Phi$，此时 $\bar\partial$ 只微分 $U_i p$。将左侧权增至 $c_i+x_i$，恢复所有变量的积分，即得 (5)。

## 合并各行

把 (5) 除以 $d_i$ 再合计。第一项由 (2) 第一式至多为 $\mathbb E|p|^2$。对导数项，每个 $\mu,\nu$ 直接将矩阵
$(\partial_{\bar Z_l^\mu}p^\nu_h)_{l,h}$ 看成二阶张量，沿 $P_i\otimes P_i$ 投影，乘 $a_i$ 后的平方范数正是
$|D_{i,\mu}(w_i^{\mathsf T}p^\nu)|^2$。故由 (2) 第二式，
$$
       \sum_i\mathbb E r_i|U_i p|^2
                      \le\mathbb E |p|^2+
                                \sum_{a,b}\mathbb E|D_a p_b|^2 .
$$
此处只用了复色上的导数，末实色的导数可以全数保留。由[混合分部积分 (4)–(5)](hessian.md#一个带权的混合微分估计)，有
$$
    \|D^*p\|_2^2+\|\mathscr C p\|_2^2
                  \ge\sum_i\mathbb E r_i^2|\langle D x_i,p\rangle|^2 .
$$
此下界沿同一图范数逼近保留。对 $f=\sum_i t_i r_i g_i^1$，$g_i^1=w_i^{\mathsf T}Z^1$，有
$$
           D f=-\sum_i t_i r_i^2 g_i^1 D x_i .
$$
对测试列先投到 $\ker\mathscr C$ 再用 Cauchy，得
$$
       \|f-\Pi f\|_2^2\le \sum_i t_i^2\mathbb E r_i^2 |g_i^1|^2 .
$$
所引证明只须积分以后的最后一项作下界，故此处即使 $V$ 的混合 Hessian 不再逐点非负也适用。再按[线性核](hessian.md#只留下线性核)得 (1)。若有 $c_i=0$，先增加正小量，(2) 左侧只减小，再按高斯矩公式及 $N\ge3$ 下 $H$ 的正定性送到极限。

(2) 仍是独立于秩的充分条件。若有许多行共用同一根方向，第二项中同一投影也会重复，故这里未取得所有 Gram 阵的结论。
