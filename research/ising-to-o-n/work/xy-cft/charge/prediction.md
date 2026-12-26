# 整面得分在不同时间的高斯预测

**条件推导，待复核。** 取[多缝极限](pair.md)的三维临界自由 XY，$R=2^n$。下文只涉及实际自旋。$X_t$ 是时间 $t$ 的整层自旋，$P$ 是其平稳律下的 Markov 算子，按[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)及反射它自伴。$\mathcal F_{\le t},\mathcal F_{\ge t}$ 分别记录整侧真实层。

用[平方根似然及得分](likelihood.md#真实角的统计试验)，记 $Z_t(f)=Z_R(f)(X_t)$，
$$
  Y_a(t;f)=(P^a Z_R(f))(X_t),\qquad
  V(f,g)=\int_{\mathbb R^2}\nabla f\cdot\nabla g,\qquad
  \rho_d=M_{\min(d,R)}/M_R.
$$
$a$ 是非负整数。故 $Y_0(t;f)=Z_t(f)$，$Y_a(t;f)$ 同时是 $Z_{t+a}(f)$ 给定 $\mathcal F_{\le t}$ 的预测及 $Z_{t-a}(f)$ 给定 $\mathcal F_{\ge t}$ 的预测。以下有限组时间、预测距离和它们的两两时间差绝对值均取[可用距离](clock.md#多个可同时使用的距离)，时间原点可任意平移。

## 结果

给定整个过去，预测误差渐近为独立高斯。对每个实光滑紧支 $f$ 及任意固定实 $u$，
$$
  \boxed{\quad
  \mathbb E[e^{\mathrm i u Z_{t+d}(f)}\mid\mathcal F_{\le t}]
    =\exp\left(\mathrm i uY_d(t;f)-\tfrac12 u^2\rho_d V(f,f)\right)
                               +o_{L^2}(1).
  \quad}                                                            \tag{1}
$$
时间反向亦成立。所有预测量和原得分的有限维联合分布渐近为中心高斯。准确地，
$$
 \boxed{\begin{aligned}
     \mathbb E\exp\left(\mathrm i\sum_i Y_{a_i}(t_i;f_i)\right)
           &=\exp\left(-\tfrac12\sum_{i,j}
                      (1-\rho_{D_{ij}})V(f_i,f_j)\right)+o(1),\\
     D_{ij}&=\max(a_i,a_j,|t_i-t_j|).
 \end{aligned}}                                                     \tag{2}
$$
协方差也取同一极限。若沿子列有 $\rho_{\lfloor R^\alpha\rfloor}\to r(\alpha)$，则在同一时间，针对单张测试的各级预测量是按 $1-r(\alpha)$ 计时的 Brown 运动有限维分布，乘 $\sqrt{V(f,f)}$。此处 $\alpha$ 限于所用的固定有限集，未假定 $r(\alpha)=\alpha$。

## 两张整面似然的积

对 $d\ge1$，将 $f,g$ 所对应的整面平方根似然简写为 $L_0(f),L_d(g)$，其中实际转角是 $f(x/R)/\sqrt{M_R},g(x/R)/\sqrt{M_R}$。则
$$
 \begin{split}
 \mathbb E L_0(f)L_d(g)
   &=e^{O_{f,g}(1/M_R)}
      \mathbb E_{\rm flow}\exp\!\left[
          \frac{\mathrm i}{2\sqrt{M_R}}
         \big(Q_{-1}(f)+Q_0(f)-Q_{d-1}(g)-Q_d(g)\big)\right]\\
   &=\exp\!\left[-\tfrac12\big(V(f,f)+V(g,g)-2(1-\rho_d)V(f,g)\big)\right]
        +o(1).
 \end{split}                                                        \tag{3}
$$
第一行可直接在无限格子上计算。在时间 $0$ 处将移动面角引起的面内势差的一半与**过去侧**时间键的完整势差相加，取指数，再给定 $X_0$ 作条件平均，即得 $L_0(f)$。这是[平面条件密度比](../../ising-ii/plane.md#结论和证明来源)的平方根公式。时间 $d$ 处取未来侧。由整层 Markov 性，两项乘积的期望等于去掉条件平均的期望。现在分别将面角变量平移负半角，面内势的耦合乘以半角差的余弦，代价共 $O_{f,g}(1/M_R)$。时间键在每张面两侧各承受同号半相位，前后两面符号相反。$d=1$ 时共同键的相位直接相加。于是由整数流展开得到第一行，局部相位配分比可从自由盒取极限。第二行由[相邻缝守恒](../../ward/trace.md#预测与相邻接缝)和[多缝极限](pair.md)给出。若 $d=0$，平移换元直接得 $\mathbb E L_0(f-g)$，也有同一第二行。

沿 $\rho_d\to r$ 的子列，取两张面有限组得分的任意联合极限。[单面似然展开](likelihood.md)及其[前缀版本](prefix.md#真实角层)给 $L_t(f)=\exp(Z_t(f)-V(f,f)+o_{\Pr}(1))$，各自平方一致可积。因此两者乘积一致可积，(3) 确定极限得分的全部联合矩母函数，得到两组高斯向量，交叉协方差为 $(1-r)V$。单面二阶矩收敛保证交叉矩也收敛。这一步没有把整数流与自旋置于同一概率空间。

## 条件分布的刚性

给定 $\mathcal F_{\le t}$ 的 $Z_{t+d}(f)$ 的条件律记为随机概率测度 $\mu_R$。由整层 Markov 性及反射，给定 $X_t$ 后，$Z_{t+d}(f),Z_{t-d}(f)$ 是 $\mu_R$ 的两份条件独立样本，$d=0$ 时退化。沿 $\rho_d\to r$ 的子列，$\rho_{2d}\to r$。取 $\mu_R$ 的任意弱分布极限 $\mu$，紧性由单样本的紧性及 Markov 不等式给出。两份样本差的分布由上节得
$$
                 \mathbb E[\mu*\check\mu]=N(0,2r V(f,f)),            \tag{4}
$$
$\check\mu$ 指反射测度。若右端退化，$\mu$ 几乎必为点质量。否则对任意事件 $A$，$\mathbb E[\mathbf1_A\mu*\check\mu]$ 的密度受右端高斯密度控制，且 Fourier 变换是 $\mathbb E[\mathbf1_A|\widehat\mu|^2]$，非负并受同一个高斯的 Fourier 变换控制。由[等号指数的 Hardy 论证](rigidity.md#正函数与正-fourier-变换)，这个子测度恰是右端的 $\Pr(A)$ 倍。对可数决定族使用 $A$ 的任意性，知 $\mu*\check\mu$ 几乎必为右端高斯。再用[高斯差分解](rigidity.md#单条轨道)可知
$$
                  \mu=N\!\left(\int x\,d\mu(x),\,rV(f,f)\right)
                              \quad\text{几乎必然}.
$$
分解论证只用概率测度，毋需预先有密度。均值的分布由单面高斯极限相除，等于 $N(0,(1-r)V(f,f))$。

单样本二阶矩一致可积，故上述弱收敛可带上条件均值变量，先连续截断再用 Jensen 即可。这就给 (1)，两侧之差有界且任意子列极限为零。条件二阶矩同样可带入，故条件方差与 $\rho_d V(f,f)$ 之差在 $L^1$ 趋零。

## 从条件预测到多时刻联合律

简记 $Y_a(t)=Y_a(t;f)$。由两时得分协方差、自伴性及半群律，
$$
   \mathbb E Y_a(t;f) Y_b(s;g)
       =\mathbb E Z_0(f)Z_{a+b+|t-s|}(g)
       =(1-\rho_{\max(a,b,|t-s|)})V(f,g)+o(1).
$$
最后一项只涉及一个可用距离的有界倍数。特别地，
$$
         Y_a(t+s)-Y_a(t)=o_{L^2}(1)\qquad(|s|\le C a).               \tag{5}
$$
若 $0\le a\le d$，先把 $Y_a(t)$ 换成 $Y_a(t-a)$，再对 $Z_t$ 分别在 $t-a$、$t-d$ 两层用 (1)，由条件期望塔得
$$
   \mathbb E[e^{\mathrm i Y_a(t)}\mid \mathcal F_{\le t-d}]
     =\exp\left(\mathrm iY_d(t-d)-\tfrac12(\rho_d-\rho_a)V(f,f)\right)
                                                 +o_{L^1}(1).          \tag{6}
$$
被除的高斯因子有固定正下界。若 $d<a$，则直接把 $Y_a(t)$ 换成 $Y_a(t-d)$ 即可。

证明 (2) 时，在最晚时刻 $t$ 先合并相同 $a$ 的测试。设该时刻最小预测距离为 $a$，下一预测距离为 $b$，到上一个时刻的间距为 $d$。若 $a\ge d$，把全部预测量移至上一个时刻，代价由 (5) 控制。若 $a<d$，取 $h=\min(b,d)$，缺失的 $b$ 或 $d$ 视为无穷。先将同刻其它预测量移到 $t-h$ 处，再在 $\mathcal F_{\le t-h}$ 用 (6)，将 $Y_a(t;f)$ 换成 $Y_h(t-h;f)$ 并乘确定因子 $\exp[-(\rho_h-\rho_a)V(f,f)/2]$。若 $h=b$，它与原有 $b$ 的测试合并，所有同刻量可依 (5) 移回 $t$。若 $h=d$，直接并入上一时刻。每步都只移近不超过各自预测距离的时间，故 (2) 右端的交叉项不变至 $o(1)$，自方差的变动正是所乘的因子。每步减少预测量个数或时刻数。仅余一项时，用 (4) 后得到的均值分布即可。
