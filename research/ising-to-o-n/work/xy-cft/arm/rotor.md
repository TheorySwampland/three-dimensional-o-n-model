# 一枚共同转子的逐路比较与稀疏线场

**研究推导，待复核。** 在两枚硬端的开路上，以一枚共同自由转子代替[逐点的共同高斯场](project.md)。一枚非负探针只按它与现有纵场之间的角曲率付费。无需探针的自方差有界。结合[线磁场的相对响应](../channel/filament.md)，得到对任意预定确定线的二次磁化费用。

## 有限图定理

有限铁磁单位圆图，非负场 $h=u+v$。用 $m=m(h)$，$K_h$ 为横向核，$T=K_h(u,v)>0$。以 $\mu_{uv,h}$ 表示质量 $T$ 的[实色横向开路](vacuum.md#记号与抽路)，$\mathbb E_*$ 为其归一平均，$p$ 是余振幅。对任意非负权 $g$，置
$$
       \tau=h^{\mathsf T}K_{h+g} g\le m_g,\qquad
       D_p=P(g)-P_p(g),
$$
其中 $P(g)$ 是**零背景场**增加 $g$ 的对数配分比，$P_p$ 为余图同量，均把振幅乘入实际读数。则 $\tau\le1/4$ 时有绝对常数 $C$ 使
$$
       \boxed{\quad
        \mathbb E_*[1-\exp(-(D_p-8\tau^2)_+)]
                                  \le C\tau^2/T .
       \quad}                                                       \tag{1}
$$
$D_p\ge0$ 由 Ginibre。该式允许 $G(g,g)$ 随图发散，$G$ 为原图零场单分量二点。

取两份独立物理层，各施加原纵场 $h$。新增一枚共同自由转子 $n=(\cos\phi,\sin\phi)$，加边作用为 $n\cdot(s_g+s'_g)$。记
$$
       F_p(c)=Z_p(h e_1+g n)/Z_p(h),\qquad c=\cos\phi,\qquad F=F_1 .
$$
给定 $n$ 后两层条件独立，$n$ 的实际密度相对均匀角度 $\nu$ 正比 $F(c)^2$。记此平均为 $\mathbb E_{\rm rot}$，单层所受场为 $H$。设
$$
           T^-=\mathbb E_{\rm rot}\operatorname{Cov}_{H}(Y_u,Y_v).
$$
这就是两层横向同层核减去异层核后作用于 $u,v$。把两份 $u$ 归为一组、两份 $v$ 归为另一组，按[相位单调性](../../lee/phase/rayleigh.md#任意偏移的比较)，同层核加异层核的相应量至少为 $T$。故
$$
              T-T^-\le 2\mathbb E_{\rm rot}
                           \langle Y_u\rangle_H\langle Y_v\rangle_H .
$$
两横向均值同号，因为给定全部绝对值后，横向符号是只有同号场的 Ising。总和的绝对值为
$$
           |\langle Y_h\rangle_H|
                  =|\sin\phi|\frac{F'(c)}{F(c)}
                  \le \frac{\tau}{1-2\tau}\le2\tau .
$$
等式是转动 $h$ 的微分。上界用[角配分乘积](../../lee/phase/angle.md#相对转角的零点)，每个截断因子的对数导数为 $p_j/(1-p_j+p_j c)$，$\sum p_j\to\tau$，分母至少为 $1-2\sum p_j$。于是 $T-T^-\le 2\tau^2$。

对另一侧，给定 $n$ 使用[任意实场的配对路上界](../../continuity/real-wick.md#被标记的一条路)，像[共同高斯场的投影](project.md#平方密度下的路)一样消去一份分母，得到
$$
 T^-\le
      \int\frac{\int F_p(c)F(c)\,d\nu}{\int F(c)^2\,d\nu}
                                           \,d\mu_{uv,h}(p).         \tag{2}
$$
分式逐 $p$ 至多为一。事实上分子是初始两份振幅为 $p,1$ 的图接入共同转子从零到给定边强的配分比。沿加边积分，导数的点积用 Ginibre 恢复原振幅即可。

再由[角压强的切线](orthogonal.md#角配分的切线)，有
$$
 F_p(c)\le F_p(0)e^{Q_p c},\qquad
 0\le Q_p\le2\tau_p\le2\tau,\qquad F_p(0)\le e^{P_p(g)} .
$$
$\tau_p$ 是余图上两组场的曲率，最后一个 $\tau$ 比较同样由相位单调性。对 $F$ 也有此式。另一方面按[角平均的下界](../../lee/phase/angle.md#反向控制与等价判据)，$\int F\,d\nu\ge e^{P(g)}$。因此 (2) 的分式至多为
$$
      e^{-D_p} I_0(4\tau)\le e^{-D_p+4\tau^2}.
$$
与不超过一合用，其实 (1) 中的 $8$ 可取 $4$。将两侧比较合并即得结论。

## 确定线和体窗的混合损失

取三维 $\beta_\chi$ 的有限自由子图，假设全格有[非零全格距极限](../normalization.md)。令 $a_s^2=G_\infty(0,se_1)$。取任意两枚非负概率 $f,\ell$，它们各自满足
$$
           \lambda(Q_l(x))\le C_0(l/s)^d
                           \quad(1\le l\le s),\qquad d>\Delta .
$$
$Q_l$ 是最大范数球。设 $K_0(f,\ell)\le C_1 a_s^2$，并记
$$
           Z_p=\frac{(G-G_p)(f,\ell)}{a_s^2},\qquad
           e=\frac{m_f+m_\ell}{a_s}.
$$
例如 $f$ 是边长 $s$ 的体窗均匀概率，$\ell$ 在连续 $s$ 层每层取一点、各权 $1/s$，上述条件由全格二点行和上界满足。没有要求 $G(\ell,\ell)\lesssim a_s^2$。

对每个固定 $0<b\le1$，$e$ 足够小时，
$$
              \boxed{\qquad
        \Pr_*(Z_p\ge b)\le \frac{C e^2}{T b}.
              \qquad}                                              \tag{3}
$$
这里 $C$ 可依赖 $C_0,C_1,d$，小量条件可取 $e^2\le c b$，$c>0$ 足够小。证明时取 $g=t(\ell+f)/a_s$，$0<t\le1$。先舍去只加 $t\ell/a_s$ 时的非负增压差，再沿 $f$ 增场积分。对 $\lambda=\ell+v f$，$0\le v\le1$，用[逐点线场响应 (1)、(3)](../channel/filament.md#一枚外腿的相对误差)，对原图和余图分别有
$$
    m_f(t\lambda/a_s)\ge
            \frac{t}{a_s(1+C t^2)}G(f,\lambda),\qquad
    m_{p,f}(t\lambda/a_s)\le \frac{t}{a_s}G_p(f,\lambda).
$$
上述两磁化均撤去了旧的 $h$。因此
$$
 \begin{split}
   D_p
    &\ge \frac{t^2}{a_s^2}\int_0^1
           [G(f,\lambda)/(1+C t^2)-G_p(f,\lambda)]\,dv\\
    &\ge t^2\big[ Z_p-C t^2 \big]
 \end{split}                                                       \tag{4}
$$
若 $G(f,f)\le C_1 a_s^2$。后一条件体窗自动满足。对一般 $f,\ell$ 也可用第一行，或在 (3) 另要求 $G(f,f)\le C_1 a_s^2$。取 $t^2=c' b$，$c'>0$ 充分小，使右侧至少是 $t^2 b/2$ 于所测事件。此时 $\tau\le t e$，从而 (1) 给 (3)。固定 $f,\ell$ 和阈值的代价不含体窗以外的格点数，若要在看到路径后再选测试线，还需要控制可选的族。
