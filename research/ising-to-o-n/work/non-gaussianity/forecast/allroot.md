# 首根复盘内允许多个方向和任意颜色

**研究推导，待复核。** 取[一窗首根控制另一窗](first.md#结论)的有限图和单位。原图零场，$N\ge2$，$X$ 为第一实轴，$f\ge0$，$d=\sqrt{\lambda_f/2}$ 是首根模倒数。这里控制读数已减去均值后的全部固定阶，并允许带号多色。这是在[两窗混合累积量](../largefield/gauss.md#读取各阶)中直接保留最近根的加强。

## 结论

写 $W(h)=\sum_i h_i\cdot s_i$，$h_i$ 可以是复色向量，用 Hermite 范数取模。记
$$
             \|h\|_*=\sqrt{G(|h|,|h|)}.
$$
固定 $0<r<1$。按 $e^{tX_f}$ 归一的双线性累积量用 $\kappa_t$ 记，$|t|d\le r$。对任意 $k\ge2$，
$$
 \boxed{\qquad
    |(\kappa_t-\kappa_0)(W(h_1),\ldots,W(h_k))|
       \le k!\,C_r^k\prod_{\ell=1}^k\|h_\ell\|_*
          \begin{cases}
            |t|^2 d^2,& k\text{ 偶},\\
            |t|d,& k\text{ 奇}.
          \end{cases}
     \qquad}                                                       \tag{1}
$$
对 $j\ge1,k\ge2$ 还有
$$
 \boxed{\quad
   |\kappa_0(X_f^{[j]},W(h_1),\ldots,W(h_k))|
       \le j!\,k!\, C_r^k(d/r)^j\prod_{\ell=1}^k\|h_\ell\|_* .
        \quad}                                                      \tag{2}
$$
若 $k=1$ 则奇数 $j$ 时上界为 $j!d^{j-1} G(f,|h_1|)$，偶数 $j$ 为零。固定体积先过热力学极限也成立。

特别若一列主窗的首根在[可见根单位](spectrum.md#结论)中消失，即 $\lambda_f=o(\sqrt{D_f})$，则 $|t|\le C D_f^{-1/4}$ 时，任意固定批有界 $\|\cdot\|_*$ 读数的中心累积量都恢复原值，允许单点和格距相关支撑。更一般只须 $|t|d\to0$。在各固定读数张成的复邻域上，扣去均值后的母函数也有同样的比较。这里没有把 $\|\cdot\|_*$ 换成有号窗自身的磁方差。

## 保留一份真实纵向方差

只须考虑 $d>0$。先取
$$
       W=X_g+\mathrm i\sum_{\ell=2}^N Y^\ell_{u_\ell},
                  \qquad g\ge0,\quad |u|\le g/4 ,
$$
$u$ 实，$Y^\ell$ 为第 $\ell$ 个实色坐标。按[首根盘的二阶界 (2)](first.md#结论)，存在数值 $0<\alpha<1/2$ 使在 $s=\alpha/d$，
$$
   \kappa_s(W,W)
          =C_s(g,g)-\sum_{\ell=2}^N T_s(u_\ell,u_\ell)\ge0.
$$
事实上 $C_s(g,g)\ge G(g,g)/2$，而 $\sum T_s(u_\ell,u_\ell)\le T_s(g,g)/16$。后一个不等式用 $T_s$ 逐项非负，在实场给定其它颜色和该坐标的绝对值后就是铁磁 Ising 的零场比较。

沿 $-\mathrm i X_f,-\mathrm i W$ 仍可用[两个正方向的行列式](../largefield/gauss.md#两个正方向之间的矩阵)，两者都是实锥中的方向。记矩阵为[纵向方差 (4)](first.md#只在纵向用真实方差)中的 $D,E,J$。$E$ 的 Hilbert–Schmidt 范数平方趋于 $\kappa_0(W,W)\le G(g,g)$。由刚证的场 $s$ 下方差非负，所引证明原样给出
$$
        \limsup\|J\|_{\mathfrak S_4}^2
                           \lesssim_\alpha d\sqrt{G(g,g)} .
$$
代入 $E_t=E-\mathrm i t J(I+\mathrm i t D)^{-1}J^\top$，得到
$$
             \limsup\|E_t\|_{\rm HS}\lesssim_r\sqrt{G(g,g)}
                     \qquad(|t|d\le r).
$$
对 $-\mathrm i W$ 的附加参数取对数展开，第 $k$ 次系数至多为 $\|E_t\|_{\rm HS}^k/k$，$k\ge2$。一阶项则须另行处理。

## 实极化

先取一根实 Lorentz 坐标的读数 $W=X_b+\mathrm i\sum_{\ell\ge2}Y^\ell_{v_\ell}$，$b,v$ 为实列。令 $a_i=(|b_i|^2+|v_i|^2)^{1/2}$。对 $|u|\le1$ 用 $5X_a+u W$ 作上节的方向，因 $g=5a+ub\ge4a$。关于 $u$ 的第 $k$ 次系数由固定区间插值上控，费用至多为常数的 $k$ 次幂。于是上节的估计适用于该 $W$ 本身。对 $k$ 根分别归一的读数，用它们带号平均的同阶式作实极化，代价 $k^k/k!\le e^k$，因 $G$ 逐项非负且半正定，平均的模范数仍至多一。任意复向量是两根这种读数的复线性组合，每根的模范数不增。由此得到在原点为心的整个 $r$ 比例复盘上
$$
       |\kappa_t(W(h_1),\ldots,W(h_k))|
                    \le k!\,C_r^k\prod_\ell\|h_\ell\|_* .
$$
在略大复盘取 Cauchy 系数，结合零场反号对称，即得 (1)、(2)。中心母函数的说法直接将 $k\ge2$ 的级数求和再取指数。

最后 $k=1$ 时只有 $h_1$ 的第一轴参与。拆成实虚正负，或逐点用[单腿根测度 (3)](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)，每个格点的 $\langle X_i\rangle_t/t$ 是 $(1+t^2 u)^{-1}$ 的正测度积分，总质量 $G(i,f)$，支撑在 $[0,d^2]$。取一次系数以后各阶直接得所述界。
