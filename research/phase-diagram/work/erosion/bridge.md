# 两个不同强度的实高斯记录和割上的条件方差

研究推导，待复核。采用[实高斯记录](gaussian.md)的双角表示，允许两层给记录的信号强度不同，给定记录后两层仍独立。只要保持强度的几何平均，消去记录后总是同一对物理角。这里按另一参数积分，能把**归一化**的余弦响应平方压到 $O(\log R)$。这一步不限于假设开温带，但没有控制两层具有相同强度的那个点。

## 参数和记录

取有限连通铁磁 XY 图，普通边强 $J_e>0$，记
$$
            Z=\int e^{\sum_e J_e C_e(\theta)}\,d\theta,
   \qquad G=\langle C_p\rangle,\qquad p=\delta_x-\delta_y,
$$
其中 $x\ne y$，$C_p(\theta)=\cos(p\cdot\theta)$，$C_e$ 是键角差的余弦。$G>0$。对任意 $t\in\mathbb R$，令 $J_{e,t}=e^{-2t}J_e$，$Y=(Y_e)$ 的参考测度 $\rho$ 为标准独立实高斯。定义
$$
  U_t(Y)=\int\exp\sum_e
          [\sqrt{2J_{e,t}}Y_e C_e(\alpha)-J_{e,t}C_e(\alpha)^2]d\alpha.
$$
将积分归一后记为 $[\cdot]_t$，设
$$
 \begin{aligned}
       a_t&=[C_p]_t,\qquad
       L_{t,e}=[C_p C_e]_t-[C_p]_t[C_e]_t,\\
       d\nu_t&=Z^{-2}U_t U_{-t}\,d\rho,\qquad
       M_t=\mathbb E_{\nu_t}a_t^2,\qquad
       d\pi_t=\frac{a_t^2}{M_t}d\nu_t .
 \end{aligned}
$$
有
$$
 \boxed{\begin{aligned}
         \mathbb E_{\nu_t} a_t a_{-t}&=G,\qquad
                  1\ge M_t\ge G^2 ,\quad M_0=G,\\
         -\frac{d}{dt}\log M_t
              &=\frac{2}{M_t}\sum_e\mathbb E_{\nu_t}|\partial_{Y_e}a_t|^2
                =\frac{4}{M_t}\sum_e J_{e,t}\mathbb E_{\nu_t}L_{t,e}^2 .
 \end{aligned}}                                                       \tag{1}
$$
特别地，上式第二行在 $[0,\infty)$ 及 $(-\infty,0]$ 每一段的积分分别至多 $\log(1/G)$。

给定 $Y$，各按 $[\cdot]_t,[\cdot]_{-t}$ 独立取一份角 $\alpha,\alpha'$。消掉高斯后指数为 $2\sum J_e C_e(\alpha)C_e(\alpha')$，所以 $\alpha\pm\alpha'$ 是两份物理图，$\nu_t$ 是概率。反过来给定两角后，$Y$ 是独立高斯加上均值
$$
         \sqrt{2J_{e,t}}C_e(\alpha)+\sqrt{2J_{e,-t}}C_e(\alpha').
$$
$C_p(\alpha)C_p(\alpha')$ 为两个物理余弦的半和，给出 (1) 第一项，然后用 $|a_t|\le1$ 和 Cauchy。

在 $Y$ 上取 $\mathcal L=\sum_e(\partial_e^2-Y_e\partial_e)$，有
$$
       \partial_t U_t=\mathcal L U_t,\qquad
       \partial_t(a_t U_t)=\mathcal L(a_t U_t).
$$
这是单个 $e^{bY-b^2/2}$ 在 $b$ 随 $e^{-t}$ 变化时的恒等式。对 $a_t^2U_t$ 用乘法公式，得
$$
      (\partial_t-\mathcal L)(a_t^2U_t)=-2U_t |\nabla a_t|^2 .
$$
与满足反向方程的 $U_{-t}$ 配对，$\mathcal L$ 在 $\rho$ 下自伴，故得到 (1)。在任何参数紧集上，$U_t$ 与其各阶导数至多指数增长，条件均值及其各阶记录导数有界，故上述运算由直接分部成立。

## 把代价放到每张割

给定顶点集 $S$，记 $D=\partial_E S$ 为穿边。只用 $x\in S,y\notin S$ 的割。对 $D$ 上各 $Y_e$ 同时反号，$\nu_t$ 不变，$a_t$ 反号，因为可在 $S$ 上把每个角加 $\pi$。令 $C_D(t,Y_{D^c})$ 为按 $\nu_t$ 给定 $Y_{D^c}$ 以后，在 $D$ 上的**奇函数** Poincaré 常数，即
$$
       \int F^2\le C_D\int |\nabla F|^2,\qquad F(-w)=-F(w) .
$$
先要求 $F$ 为光滑紧支撑，可用固定可数稠密族取上确界得到可测版本。对有界光滑函数且梯度有界时用偶截断逼近。对任意两两边不交的这类割 $D_1,\ldots,D_m$，有
$$
  \boxed{\qquad
       \int_0^\infty\sum_{j=1}^m
             \mathbb E_{\pi_t}\frac{1}{C_{D_j}(t,Y_{D_j^c})}\,dt
                         \le\frac12\log\frac1G .
         \qquad}                                                    \tag{2}
$$
约定 $1/\infty=0$。直接将条件不等式用于 $a_t$，相加后使用 (1) 即得，负半轴也成立。

例如在三维 $\beta_\chi\le\beta\le\beta_c$，取 $x=0,y=4Re_1$。在充分大自由盒中可使 $G\ge c_\beta R^{-2}$，见[谱下界](../../../ising-to-o-n/work/infrared/sharpness/extension.md)。取 $j=R,\ldots,2R$ 的立方壳穿边 $D_j$，$t$ 在任何固定非退化有界区间内均匀取，$j$ 独立均匀取。对每个 $u>0$，
$$
    \Pr_{t,j,\pi_t}\{C_{D_j}\le u\}\le C u(\log R)/R .
$$
所以绝大多数这样的条件方差常数至少有 $R^{1-o(1)}$ 的尺度。所用的外部记录按 $\pi_t$ 加权，其相对于普通记录 $\nu_t$ 的密度至多 $C_\beta R^4$。仅靠每个 $Y_e$ 有一致高斯尾不能排除该结论，条件律容许沿整层出现两组相反的均值。

## 记录移到一侧的极限

在 $t\to\infty$ 时使用上面的加均值抽样。对给定 $\alpha'$，条件量 $a_t$ 逐点趋向普通零场**实数有符号**边强 $2J_e C_e(\alpha')$ 的 $C_p$ 期望，记为 $A(\alpha')$。事实上记录的单层线性系数趋于该边强，二次系数趋于零。因而
$$
      M_\infty=\mathbb E A(\alpha')^2,\qquad
        \frac{2G^2}{1+G^2}\le M_\infty\le G .
$$
下界用 $\mathbb E A(\alpha')C_p(\alpha')=G$ 和
$\mathbb E C_p(\alpha')^2=(1+G^2)/2$，两式都先消去记录得到。上界用 (1)。这也可读作给出两份独立物理自旋的逐点角差以后，预测其中一份 $e^{\mathrm i p\cdot\theta}$ 的平均模方。确实给定 $2\alpha'$ 后，$\theta=\alpha+\alpha'$ 的条件预测为 $e^{\mathrm i p\cdot\alpha'} A(\alpha')$，各点改变 $\alpha'$ 的提升只在这两个因子中给出相同的符号。
