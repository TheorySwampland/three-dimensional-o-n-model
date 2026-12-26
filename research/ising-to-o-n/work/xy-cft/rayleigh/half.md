# 半耦合图上的条件重采与真实报告的平方范数

**有限图定理，研究推导待复核。** 在[两列次数](gram.md)的有限铁磁 XY 图上，把原图每条键的耦合减半，保留一份内部整数荷表 $P$。给定 $P$ 和高斯配对 $D$ 后，两列可独立重采，每一列的未知部分仍有单端覆盖耦合。由此得到实际磁报告平方范数的非负分解。以下的 $P,D$ 都是辅助变量，未假定它们能由一份实际报告读出。

## 将两列拆成条件独立的同律样本

记
$$
 H(\theta)=\sum_{xy}J_{xy}\cos(\theta_x-\theta_y),\qquad
 Z_0=\int e^H\,d\theta,\qquad
 c_{ax}=r_a b_{ix}/\sqrt2
$$
且 $d\theta$ 是乘积 Haar 概率。对 $p\in\mathbb Z^V$ 取 Fourier 系数
$$
     W_p(t)=[z^p]\exp\left(\tfrac12 H(\theta)+
                     \sum_{a,x} c_{ax} t_a z_x^{\sigma_a}\right)
            =\sum_\alpha w_p(\alpha)t^\alpha,
              \qquad q_p=W_p(\mathbf1) .
$$
各 $w_p(\alpha)\ge0$。这里的 Fourier 表 $p$ 按顶点区分，没有只读总荷。令 $Z_{\rm mag}=Z_0^{-1}\sum_p q_p^2$，取
$$
      \Pr(P=p)=\frac{q_p^2}{Z_0 Z_{\rm mag}},\qquad
      \Pr(A^0=\alpha\mid P=p)=\frac{w_p(\alpha)}{q_p}.               \tag{1}
$$
只在 $q_p>0$ 时取条件。给 $P$ 后另独立取同律的 $B^0$。取独立的 $D_a\sim\mathrm{Poisson}(r_a^2)$，每列都加 $D$。则
$$
                       A=D+A^0,\qquad B=D+B^0
$$
正是[真实 Gram 律](gram.md#两列次数的生成函数)。确实
$$
 \frac1{Z_0}\sum_p W_p(t)W_p(u)
      = E\exp\left(\sum_a r_a(t_a S_a+u_a S_{\bar a})\right).
$$
这是将两份半权按相反的角度相乘后取常数项。所有系数非负，固定有界源下可按绝对收敛的级数计算。由此 $Z=e^{\sum_a r_a^2}Z_{\rm mag}$。

对有限支撑表 $f$ 记
$$
       (\mathcal U f)(D,p)=
                   \sum_\alpha f(D+\alpha)\frac{w_p(\alpha)}{q_p}.
$$
有精确的保范及交换式
$$
 \boxed{\begin{aligned}
    E|\Psi_f(Y)|^2 &= E_{D,P}|(\mathcal U f)(D,P)|^2 ,\\
    \mathcal U(R_a f)(D,p)&=r_a (\mathcal U f)(D+\mathbf e_a,p),\\
    E|\partial^\nu\Psi_f(Y)|^2&=
       E_{D,P}\left[\prod_a D_a^{\underline{\nu_a}}\,
                                   |(\mathcal U f)(D,P)|^2\right] .
 \end{aligned}}                                                    \tag{2}
$$
第一行是两列的条件独立，第二行因为所取的磁源分布不随 $D$ 改变，第三行用 Poisson 移位。标量的各行都可以逐外积坐标相加。第一行尤其没有给带号系数 $f$ 作逐项绝对值上盖。

## 固定内部荷后的覆盖

给 $P=p$，上述 $A^0$ 是半图上给定整数散度的场端表。与[割面上的外槽](../charge/packet.md#一步位移在任意荷集上的代价)相同，取有向普通边和源的一次项乘积逼近。展开时一份 $z_x/z_y$ 的因子为 $1+\lambda z_x/z_y$，$\lambda\ge0$。对正号源记取补以前的标记为 $t_a$，负号也同样。下面为便于看稳定性，改用**正号取补、负号读原次数**的全反向约定，即正号令 $t_a=1/v_a$，负号令 $t_a=v_a$。将全部分母按因子清掉，就只剩下
$$
                z_y+\lambda z_x,\qquad
                v_a+\lambda z_x,\qquad
                z_x+\lambda v_a
$$
的乘积。每个因子是非负齐次实稳定线性式。取 $[z^p]$ 时按清分母的单项式平移所取次数，仍是齐次实稳定多项式或零，因为等于求导再取零。给出的 $p$ 有正质量时，充分大的逼近均可用。再反转全部占位也保持齐次实稳定性，故仍可按[原先负号取补](gram.md#单端耦合和正算子)读取。

因此任给部分场端次数后，在一类中加一枚可在另一类作一次补偿。还有一项对 $P$ 本身的耦合。若 $q_p,q_{p+\delta_x}>0$，可将这两份荷表下的 $A^0$ 耦合，使后者恰增一枚正端或减一枚负端。确实先保留 $z_x$ 不取系数，给其它全部 $z$ 取定系数，极化后对 $z_x$ 相邻次数应用单端耦合。清分母后的 $z_x$ 次数增加一，使其余 $v$ 总次数恰少一。传极限只需固定荷截面的计数尾紧。此式不要求增量所落的位置就是 $x$。

若 $g_a\ge0$ 是 $f$ 的单枚改动界，则由此对每个 $D$ 有
$$
     |(\mathcal U f)(D,p+\delta_x)-(\mathcal U f)(D,p)|
                           \le \max_a g_a .
$$
同样 $D$ 的第 $a$ 坐标增加一给上界 $g_a$。这些是**次数函数**的改动界。它们本身没有用 $\|\Psi_f\|_2$ 上盖 $g_a$。

## 普通高斯同伦的适用范围

以 $e_a=dy_a$ 为外积正交基，取
$$
   d_G=\sum_a e_a\wedge r_a E_a,\qquad
   d_G^*=\sum_a\iota_a\,D_a r_a^{-1} E_a^{-1},
       \qquad E_a F(D,p)=F(D+\mathbf e_a,p).
$$
$\iota_a$ 为外乘 $e_a$ 的伴随，负次数处取零。伴随公式用 $D$ 的 Poisson 质量直接得到。由 (2)，$\mathcal U\mathfrak d=d_G\mathcal U$。给定 $p$ 后，前移与相应后移的交换子对同一指标为一，不同指标为零。因此在 $j$ 次表上
$$
        d_G^*d_G+d_Gd_G^*=D_*+j,\qquad D_*=\sum_a D_a.              \tag{3}
$$
这里 $d_G$ 和 $d_G^*$ 分别升、降一次外积次数，并保持 $D_*+j$。在 $j\ge1$ 时
$$
    \Pi_j=(D_*+j)^{-1}d_G d_G^*
$$
是到环境空间闭形式的正交投影，可按每个 $D_*+j$ 分别计算。对 $D_*\le d$ 的三形式，不改变这个次数限制。

令 $\mathcal V$ 为支在 $|\alpha|\le d$ 的三次表经 $\mathcal U$ 的像，$\mathcal C=\mathcal V\cap\ker d_G$。设
$$
    \eta_d=
      1-\sup_{\substack{F\in\mathcal V\ominus\mathcal C\\ \|F\|_2=1}}
         \sum_{D,p}\Pr(D,P=p)
                       \frac{|d_G^* F(D,p)|^2}{D_*+2}.
$$
这里 $\Pr(D,P=p)$ 表所列两项在该对指标上的联合质量。分母是**二次**表的总次数。若 $\mathcal V\ne\mathcal C$，则[有限前移检验 (4)](gram.md#外微分与普通导数的正分解)的值 $\lambda$ 满足
$$
             \boxed{\qquad 4\eta_d\le\lambda\le(d+3)\eta_d .\qquad} \tag{4}
$$
事实上上式的和就是 $\|\Pi_3 F\|_2^2$。在 $(1-\Pi_3)F$ 上，(3) 给出
$$
 \|d_GF\|_2^2=E_{D,P}[(D_*+3)|(1-\Pi_3)F|^2].
$$
总次数三处 $D_*=0$，此处所有三形式都闭，故右侧只有总次数至少四的部分。按 (2) 取商即得 (4)。

由[固定正窗口径](finite.md)，不共形时，对任意固定大 $A$ 及充分大的 $L$，取 $d=L^{27}$，在先固定 $L$、再取充分细原格及充分大有限自由图时必有 $\eta_d\le L^{-A}$。这里只用 (4) 及有限磁阶的矩收敛，不需要先给辅助荷 $P$ 作无限体积极限。相反若在这样一列图上有固定负幂的下界且可保到原格与连续极限，就足以推出共形。

最后，$\Pi_3$ 的值域在较大的空间中。一般 $d_G^*\mathcal U f$ 未必等于 $\mathcal U$ 下的某一张二次表。可直接看出多出的一项，令 $(C_a f)(\alpha)=\alpha_a f(\alpha-\mathbf e_a)/r_a$，则
$$
 \mathcal U C_a f(D,p)
     =\frac{D_a}{r_a}\mathcal U f(D-\mathbf e_a,p)
       +\sum_x\frac{c_{ax}}{r_a}\frac{q_{p-\sigma_a\delta_x}}{q_p}
                           \mathcal U f(D,p-\sigma_a\delta_x).
                                                                    \tag{5}
$$
约定零质量的乘积为零，这由对 $W_p(t)$ 求一次 $t_a$ 导数得到。第二项在乘 $q_p$ 后是荷格上的正系数平移。去掉此项会将环境空间的谱隙误当成真实报告的谱隙。(4) 留下的是这两个空间中闭形式的夹角，尚缺下界。
