# 用一条支撑线选取横向宽度

**分析定理，研究推导待复核。** 在[一只柱内的平均读数](aperture.md#判据)的两端实验中，设 $h>0$，固定待检指数 $1<p<2$。本页处理最难以从观测排除的情形，即 $F(s)=A(s e_1)-hs$ 在零处不满足 $O(s^p)$。先证明存在一列比 $D^{1/p}$ 更宽的有效坐标，其中线性费用扣除后可取变分极限。选择宽度时要排除 $F$ 内近乎线性的部分。这里不要求 $F$ 可微。

## 选取密度和距离

在 $0<s\le1$ 置
$$
          J(s)=s F'_+(s)-F(s),\qquad
            \frac{F(s)}s=\int_0^s\frac{J(v)}{v^2}\,dv .
$$
$J$ 非负、非降、右连续且 $J(s)=o(s)$。第一式也是在斜率 $h+F'_+(s)$ 处测得的恒源压强增量。若 $F(s)/s^p$ 在零处无界，则 $J(s)/s^p$ 同样无界。固定 $2/3<q<1$。存在 $s_n\downarrow0$，写 $J_n=J(s_n)$，使
$$
 \boxed{\qquad
      J_n/s_n^p\to\infty,\qquad
      J(s_n x)/J_n\le
        \begin{cases}
             x^q,&0<x\le1,\\
             x^p,&1\le x\le1/s_n .
        \end{cases}
 \qquad}                                                           \tag{1}
$$
确实先在 $[\delta,1]$ 上取 $J(s)/s^p$ 最大点 $s_0$，再在 $[0,s_0]$ 上取 $J(s)/s^q$ 最大点，零处连续延拓为零。两次都由上半连续性取到。第二次取到的点对 $p$ 的比值不小于第一次，且在它至 $s_0$ 之间的估计用 $q<p$ 即得。送 $\delta\downarrow0$ 选子列得 (1)。

记 $\alpha_n=F(s_n)/s_n$、$\beta_n=J_n/s_n$，均趋零。取
$$
       G_n(x)=\frac{F(s_n x)-x F(s_n)}{J_n},\qquad x\ge0 .
$$
由 (1) 和 $F(s)/s$ 的积分式，
$$
 \begin{aligned}
      G_n(0)=G_n(1)&=0,\qquad
            G_n(x)\ge\max\{x-1,-\alpha_n x/\beta_n\},\\
      -x^q/(1-q)&\le G_n(x)\le0\quad(0\le x\le1),\\
          0&\le G_n(x)\le x^p/(p-1)\quad(1\le x\le1/s_n).
 \end{aligned}                                                     \tag{2}
$$
第一行的 $x-1$ 是在一处的支撑线。故可取子列使 $G_n\to G$ 于 $[0,\infty)$ 局部一致，$G$ 保留 (2) 中不涉及 $n$ 的约束。特别
$$
                  g_\infty=\lim_{x\to\infty}G(x)/x\ge1
$$
可能为正无穷。

固定任一 $c>0$，选距离、宽度和费用单位
$$
  D_n=\left\lfloor c/\sqrt{J_n}\right\rfloor,\quad
  R_n=s_n^{-1/2},\quad \epsilon_n=R_n/D_n,\quad
                     \lambda_n=D_n\beta_n .
$$
有 $D_n^{1/p}/R_n\to0$、$\epsilon_n^2/\beta_n\to c^{-2}$、$\lambda_n\to\infty$，最后一步因 $\sqrt{J_n}/s_n\to\infty$。以下略去 $D,R,\epsilon,\lambda$ 的下标。

## 变分极限

对[真实端团](pairing.md#固定费用的端部)或[真点](dynamic.md#变分极限)取相应第一重费用 $\mathcal I_D$，真点不含 $\Theta$。用 $x=(Dt,R y)$、$\rho_n=R^2v_1(x)$、$u_n=RD v_\perp(x)$。在强缓增分布空间，
$$
 \boxed{\quad
   \frac{\mathcal I_D(v)-(h+\alpha_n)D}{\lambda}
    \ \xrightarrow{\ \Gamma\ }\
       \mathscr A_c(\rho,u)=
           \frac{h}{2c^2}\int\left|\frac{du}{d\rho}\right|^2d\rho
         +\int G(\rho^{\rm ac})+g_\infty\|\rho^{\rm s}\|.
 \quad}                                                            \tag{3}
$$
如[一般聚点 (3)](aperture.md#任意费用聚点)，$\rho$ 为非负有限测度，$\rho^{\rm ac}$ 表其体积密度，$u\ll\rho$ 为有限向量测度。要求$\partial_t\rho+\operatorname{div}_y u=\delta_{(0,0)}-\delta_{(1,0)}$，且动能有限。其余取无穷。负部积分有限，次水平集共同相对紧，极小值收敛。关键是即使 $\alpha_n/\beta_n$ 无界，也能把 $\alpha_n D$ 完整扣掉。

## 有向长度与负部

取 $m_n=(\rho_n^2+\epsilon^2|u_n|^2)^{1/2}$，记
$$
        E_n=\frac1{\epsilon^2}\int(m_n-\rho_n),\qquad
          \Omega_n=\{(t,y):x\text{ 在两个原单位球外}\}.
$$
端团情形直接取 $\Omega_n$ 为全空间。左侧实际费用加 $O(1/\lambda)$ 不小于
$$
     (h+\alpha_n)\frac{\epsilon^2}{\beta_n}\,E_n
                    +\int_{\Omega_n}G_n(m_n) .                    \tag{4}
$$
由 $\int v_1=D+O(1)$，真点按[有向长度 (4)](edge.md#余项和有向长度)在两球内用超额控制 $(h+\alpha_n)\int |v|$，常数统一。原球外仅是恒等变形。把 $h+\alpha_n$ 作背景时余项已允许为负。

先不假设 $E_n$ 有界。$\int m_n=1+O(D^{-1})+\epsilon^2 E_n$，因而
$$
     \int |u_n|\le
                 C\sqrt{E_n(1+\epsilon^2 E_n)} .
$$
散度方程给 $\int_{t\notin(0,1)} m_n\le\epsilon^2 E_n+O(1/D)$。在中段，对每个 $b\ge1$，
$$
  \int_{0<t<1,\, |y|>b}m_n
          \le \epsilon^2 E_n+C/D+
                   C\frac{1+\int|u_n|}{b}.                        \tag{5}
$$
证明用 $\chi_b(y)=(1-|y|/b)_+$ 测从负无穷到 $t$ 的散度。真点时得到 $\int\chi_b\rho_n\ge1-b^{-1}\int|u_n|$，几乎处处 $0<t<1$。端团时在中间有 $O(1/(bR))$ 的误差，两个端段宽度共 $O(1/D)$，源的累计量仍有共同绝对界。对 $t$ 积分并用 $\int (m_n-\rho_n)=\epsilon^2 E_n$ 即得。

由 (2)，$G_n^-(x)\le\min\{\alpha_n x/\beta_n,x^q/(1-q)\}$，这里负部为非负数。

* 在 $t\notin(0,1)$ 及 $0<t<1,\ |y|>\epsilon^{-2}$，负部积分由线性界和 (5) 至多 $o(1)(1+E_n)$，因为 $1/D=o(\epsilon^2)$ 且 $\alpha_n\epsilon^2/\beta_n\to0$。
* 在剩余区域按 $b\le|y|\le2b$ 的二进圆环分片，$1\le b\le\epsilon^{-2}$。每片质量至多 $C(1+E_n)/b$，负部积分由 $q$ 次幂界和 Hölder 至多
    $$
                  C(1+E_n)^q b^{2-3q}.
    $$
    单位圆盘内由总量估计给 $C(1+E_n)^q$。

因 $2-3q<0$、$q<1$，(4) 的负部可吸收，所以对次水平集 $E_n$ 有界。且上述负部积分在横向大球外一致趋零。由 (5) 和动能 Cauchy，$\rho_n,u_n$ 作为测度紧，$m_n-\rho_n\to0$ 于 $L^1$。对真点，由球内超额界保留一半余场平方积分，可得两单位球内 $\int |v|\le C(1+\sqrt{\lambda})$，其在 $m_n$ 中的贡献趋零。

## 下界

对极限场，上述投影、尾部估计同样可用，或直接从连续性方程以 $\chi_b$ 测试。其时间投影为 $(0,1)$ 上的 Lebesgue 测度，$\rho\{|y|>b\}\le b^{-1}\int |du|$。故 $G(\rho^{\rm ac})$ 负部可积。

动能下界如[幂次放大](dynamic.md#紧性和下界)，系数变为 $h/c^2$。余项在有限盒内用[一般聚点 (3)](aperture.md#任意费用聚点)后的支撑线证明，斜率集合改用全部 $z<g_\infty$。对每个这样的 $z$，由局部一致和远端一条固定弦知 $G_n^*(z)\to G^*(z)$，共轭仍取非负轴。此处在零密度也复原值零，允许支撑斜率趋负无穷。若是真点，$\Omega_n$ 删去的两球体积及 $m_n$ 积分均趋零。故有限盒内下界是 (3) 对应的体积与奇异项之和。递增盒时用上述共同负尾控制即可，盒界先选极限测度零集。

## 恢复时的端锥

用[任意费用聚点的恢复](aperture.md#任意费用聚点)和[空间时间平滑](dynamic.md#从任意有限作用量回到真实点端)先在 (3) 右侧逼近。说明负部为何无碍。卷积仍由 Jensen 不增费用，奇异部分按衰退斜率加上即可。卷积后任一给定有界时间段的横向质量尾仍为 $O(1/b)$，对原测度的 $b/2$ 以外估计即可，静止延拓只在轴上加质量。因此新的负部同样可积，可在整段使用积分 Jensen。再作时间仿射缩放和幂次端线 $r(t)=t^{1/p}$、$r(t)=(1-t)^{1/p}$，端部只需 $G(x)\le C x^p$。得到中段有界可积、两端按该幂次伸缩固定紧支光滑概率密度 $\phi$ 的逼近。

固定一份这样的逼近。中段作坐标反变换，动能直接用平方速度控制。$G_n(m_n)$ 的正部由 $C(\rho^p+|u|^p)$ 控制，因 $m_n$ 共同有界，可用 (2)。局部一致及反 Fatou 得积分上界。这里 $\rho,u$ 为固定逼近，$\rho_n=\rho,u_n=u$。

左端改用
$$
           t_*=\epsilon^{p/(p-1)},\qquad
                Dt_*=(R^p/D)^{1/(p-1)}\to\infty,\qquad
                     Dt_*/\lambda\to0.
$$
首个极限因 (1)，后一个由 $p/(p-1)>2$ 且 $\lambda\asymp D\epsilon^2$。在 $t\ge t_*$ 的左端幂次段，$\epsilon |u|/\rho\le C_\phi$，故 $m_n\le C_\phi\rho$，$s_n m_n\le C_\phi/(Dt_*)^2=o(1)$。仍可用 (2) 和动能的平方速度作上界，均可积。在 $x_1=Dt_*$ 处，原尺度半径恰为 $R t_*^{1/p}=Dt_*$。于是 $t_0\le x_1\le Dt_*$ 改用半径 $x_1$ 伸缩同一份 $\phi$，固定 $t_0$ 如[两种封口](pairing.md#固定费用的端部)。横向速度有界，原密度有界且逐片积分为一，整锥的原费用和有向长度均为 $O(Dt_*)=o(\lambda)$。纵向密度在交接处完全相同。锥段在分布读数中的贡献也趋零，纵向至多 $C t_*$，横向至多 $C t_*/\epsilon$。最后从 $x_1=t_0$ 封口只付固定费用。右端做镜像。取对角序列完成 (3)。
