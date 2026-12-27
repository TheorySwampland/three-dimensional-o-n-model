# 用两份无色圈表比较匹配高斯

**研究推导，待复核。** 用[中心化交叠](color.md#结论)的三维最近邻 $N=4$ 及 $1<\rho<9/8$ 二荷纪录，先在 $\beta_*$ 取偶周期热力学极限。以圈表给出一份[高谱检验](threshold.md#三个门槛)的替代条件。只需小剂量时的总变差。下文消去每枚圈的自项和两份圈之间的二次、三次迹，余下的是一个中心化交叠的指数和图上不同边组成的偶子图和。尚未控制它们相乘后的大值尾。

## 先用总变差

取实心测量盒，$Q$ 按[圈的规范](color.md#结论)，$Y_t=\sqrt t\,Q+Z$，$Z$ 是独立标准高斯，$P_t$ 为 $Y_t$ 的律，$\Gamma_t=\mathcal N(0,I+t A)$，$A=\mathbb E QQ^\top$。令 $\|\cdot\|_1$ 表有号测度的全变差质量。若沿某列 $t\downarrow0$ 有
$$
          \limsup_R\|P_{2t}-\Gamma_{2t}\|_1=o(\sqrt t),
                                                                    \tag{1}
$$
则磁四阶亏损有严格正下界。

为说明 (1) 为什么足够，取 $w_i=1/\sqrt n$，$H_0=w^\top Q$。若亏损趋零，则[两块投影 (1)](../symmetric/projection.md#单次报告)和同页[初值](innovation.md#试验和结论)给
$$
                \liminf_R \|\mathbb E[H_0\mid Y_t]\|_2\ge c>0
                           \qquad\text{每个固定 }t>0 .
$$
确实与报告下的磁平方差作内积即可。$H_0$ 的四阶矩一致有界，故一次范数有同样的正底。另一方面若 $p_t,g_t$ 为 $P_t,\Gamma_t$ 的密度，直接对噪声求导，
$$
        \sqrt t\,p_t(y)\,\mathbb E[H_0\mid Y_t=y]
                  = w^\top y\,p_t(y)+\partial_w p_t(y) .
$$
$g_t$ 的相同表达式一次范数为 $O(t)$，用 $\|A\|_{\rm op}\le C$。从 $2t$ 降级到 $t$，平移高斯核的一次导数绝对积分有统一上界，故 $\|\partial_w(p_t-g_t)\|_1\le C\|P_{2t}-\Gamma_{2t}\|_1$。在 $|w^\top y|\le M$ 的部分，乘 $w^\top y$ 的密度差只付 $M\|P_{2t}-\Gamma_{2t}\|_1$。在补集上直接用 $H_0$ 的二次矩和 $w^\top Y_t$ 的二次矩。因此
$$
   \boxed{\qquad
       \|\mathbb E[H_0\mid Y_t]\|_1
          \le C\big[\sqrt t+ M^{-1}
                 +(1+M)t^{-1/2}\|P_{2t}-\Gamma_{2t}\|_1\big].
          \qquad}                                                  \tag{2}
$$
先固定 $M$ 大，再用 (1) 即得矛盾。

## 匹配核的精确配方

以下剂量直接写 $t$。取两份独立圈表 $U,U'$ 及其公平符号，$K=UU^\top$，$K'=U'(U')^\top$，
$$
 \begin{gathered}
       H=A(I+2tA)^{-1},\quad B=I-tH,\quad
       \mathcal M=U^\top B U',\quad
       W=\operatorname{tr}[(K-A)B(K'-A)B],\\
       \mathcal E_t(\mathcal M)=
          \sum_{\mathcal D\ {\rm 偶}}\prod_{(\gamma,\eta)\in\mathcal D}
                                         \tanh(t|\mathcal M_{\gamma\eta}|).
 \end{gathered}
$$
这里 $H$ 表矩阵。图的两部为两张表的圈编号，$\mathcal D$ 遍历由不同边组成的有限子图，要求每个顶点度数为偶数，空图计一。给定格距后，$\sum_{\gamma\eta}|\mathcal M_{\gamma\eta}|<\infty$，因每点各份时间之和为一。无穷圈表的以下操作可按绝对收敛或单调收敛作。对小 $t$ 有
$$
   \boxed{\qquad
       \mathbb E W=0,\qquad \mathbb E W^2\le C,\qquad
       \mathbb E\sum_{|\mathcal D|=4}
            \prod_{(\gamma,\eta)\in\mathcal D}
                   \tanh(t|\mathcal M_{\gamma\eta}|)\le Ct^4 .
         \qquad}                                                   \tag{3}
$$
四边之和仍只取偶图。前两项由[协方差全表界](color.md#结论)和 $\|B\|_{\rm op}\le1$。最后一项把 $|B|$ 的逐元上界取作
$B_+=I+t A(I-2tA)^{-1}$，用两份[异圈比较](color.md#两份二访的涨落)，代价至多 $t^4\operatorname{tr}(A B_+)^4\lesssim t^4$，因 $B_+$ 与 $A$ 交换。这里 $B_+$ 只是一个非负矩阵上界。

对确定信号 $x,x'$ 取高斯报告密度，以 $\phi$ 表标准正态密度。高斯配方给
$$
  \int\frac{\phi(y-\sqrt t x)\phi(y-\sqrt t x')}{g_t(y)}\,dy
        =\exp\{d(t)+t x^\top B x'
                   -\tfrac12t^2(x^\top H x+(x')^\top H x')\},
 \quad
       d(t)=\log\det(I+tA)-\tfrac12\log\det(I+2tA).
                                                                    \tag{4}
$$
注意 $t^3\operatorname{tr} A^3$ 未必可直接略去。

## 单份样本的截断

取 $\lambda\in(1/2,1)$，$\nu\in(1,2)$。令 $\Omega_t$ 为一份圈表及符号的事件
$$
         |x^\top H x-\operatorname{tr} K H|\le t^{-\lambda},
       \qquad \operatorname{tr} K A^3\le t^{-\nu},\qquad x=U\sigma .
$$
有 $\Pr(\Omega_t^c)\le C(t^{2\lambda}+t^\nu)$。事实上第一项偏差是独立符号的非对角二次型，二次矩至多
$$
          2\,\mathbb E\sum_{\gamma\ne\eta}|(U^\top H U)_{\gamma\eta}|^2
            \le 2\operatorname{tr}\big[A^2(I-2tA)^{-1}\big]^2\le C .
$$
这里以 $A(I-2tA)^{-1}$ 逐元上控 $|H|$ 再用异圈比较。另一项只用均值 $\operatorname{tr} A^4$。

还允许每份圈表单独限在任一事件 $G_t$ 上，不得使用另一份圈表。令 $p_t^\circ$ 为保留 $\Omega_t\cap G_t$ 的报告次概率密度，$m_t$ 为其总质量。则
$$
 \boxed{\qquad
     \int\frac{(p_t^\circ)^2}{g_t}
       \le e^{C(t^{2-\lambda}+t^{4-\nu})}
               \mathbb E\big[\mathbf1_{G_t}\mathbf1_{G_t'}
                         e^{t^2 W/2}\mathcal E_t(\mathcal M)\big].
       \qquad}                                                     \tag{5}
$$
确实在 (4) 中先将两处二次型用截断换成各自的条件均值，再在交叉项上放开两份符号的限制。对每条边用
$e^{u\sigma\tau}=\cosh(u)(1+\sigma\tau\tanh u)$，符号平均恰留下偶图。取绝对值并用 $\log\cosh(u)\le u^2/2$，给出 $\mathcal E_t$ 及指数
$$
          d(t)+\tfrac12 t^2[
             \operatorname{tr}(K B K' B)-\operatorname{tr}((K+K')H)] .
$$
将括号内两份 $K$ 分别写成 $A$ 加中心项，双中心项为 $W$。单中心项与 $B A B-H=t^2 A^3(I+2tA)^{-2}$ 作内积，按 $\Omega_t$ 中第二项估计。常数项则满足
$$
 \begin{aligned}
  d(t)+\tfrac12t^2 \operatorname{tr}(A B A B-2 A H)
       &=O(t^4\operatorname{tr} A^4).
 \end{aligned}
$$
这是逐本征值计算，$d(t)$ 的二、三次项为 $t^2\operatorname{tr} A^2/2-t^3\operatorname{tr} A^3$，对应项完全消去。这就证明了 (5)。

## 最后的充分条件

若在某列 $t\downarrow0$ 可以选 $G_t$，使
$$
 \boxed{\begin{aligned}
    \limsup_R\Pr(G_t^c)&\le o(t),\\
    \limsup_R\mathbb E\big[\mathbf1_{G_t}\mathbf1_{G_t'}
                         e^{t^2 W/2}\mathcal E_t(\mathcal M)\big]
                                      &\le 1+o(t),
 \end{aligned}}                                                     \tag{6}
$$
就有 (1) 的结论。确实在
$$
       \int \frac{(p_t^\circ-g_t)^2}{g_t}
                  =\int\frac{(p_t^\circ)^2}{g_t}-2m_t+1
$$
中右边整体为 $o(t)$。取一次范数后再补回被删部分即可。剂量 $t$ 与 (1) 的 $2t$ 只差固定倍数。用热力学极限上极限时只需对有限图上的 (6) 取相同上极限，输出格点数固定时高斯卷积由信号的弱收敛连续传递。因而 (6) 蕴含严格的四阶亏损。

(3) 给出 (6) 中中心交叠的二阶界和首个非空偶图的均值界。它没有控制中心交叠的正指数，也没有控制全部偶图的和。上述截断只删去单份样本中的坏事件，不允许将两份样本之间的罕见大交叠直接丢掉。
