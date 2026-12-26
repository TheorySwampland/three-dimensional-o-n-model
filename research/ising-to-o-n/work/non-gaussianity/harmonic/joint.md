# 同时固定每块的整数条数和其余轴的实磁参数

**研究推导，待复核。** 取[分色频率](color.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录及共同子列。任取 $1\le k<N$，$n=N-k$。将前 $k$ 根实轴分为 $A_i,\ 1\le i\le b$，维数 $k_i$，其余 $n$ 轴记为 $B$。令
$$
      H_i=\langle Y^{A_i},(Y')^{A_i}\rangle,\qquad
      H_B=\langle Y^B,(Y')^B\rangle,\qquad
      W=H_B+\sum_i H_i,\qquad x=\eta\overline M .
$$
$2\tau m_i\to s_i>0$，$m=\sum_i m_i,\ s=\sum_i s_i$。用[总次数](full.md#系数与表)的 $B_j(l),D_*,\mathcal L$。对任意 $a>0$，有
$$
   \boxed{\begin{aligned}
       &\frac1{\prod_i B_{k_i}(m_i)}
          \mathbb E\left[
             \prod_i\frac{H_i^{2m_i}}{(2m_i)!}
                      e^{H_B-a|\overline M^B-y/\eta|^2}\right]\\
       &\hspace{24mm}\longrightarrow
           (2a)^{-n/2}D_*^N\,\mathcal L((\sqrt s,y))^2 .
   \end{aligned}}                                                  \tag{1}
$$
收敛对 $y\in\mathbb R^n$ 一致，且允许任意固定阶 $y$ 导数。组内可以用任意维数，$n=1$ 时也无需避开 $y=0$。

## 联合定位

对每组取 $\chi_i\in C_c^\infty(\mathbb R^{k_i}\setminus\{0\})$，在 $|x^{A_i}|^2$ 靠近 $s_i$ 处为一。置
$$
        T_R(t,\xi)=\eta^N\mathbb E
           e^{W+\mathrm i\sum_i t_i\tau H_i+\mathrm i\xi\cdot x^B}
                               \prod_i\chi_i(x^{A_i}) .
$$
存在 $c>0$，每个固定 $l$ 都有
$$
      |T_R(t,\xi)|\lesssim_l(1+|t|+|\xi|)^{-l}
                               \qquad(|t|+|\xi|\le c/\tau).
                                                                    \tag{2}
$$
为此，以 $z$ 表前 $k$ 轴的向量，令
$f_t(z)=\prod_i[e^{\mathrm i t_i|z^{A_i}|^2}\chi_i(z^{A_i})]$。在傅里叶反演的积分变量 $\theta\in\mathbb R^k$ 中，被积式为
$$
      (2\pi)^{-k}\widehat f_t(\theta)
                       A(-\mathrm i\tau\widetilde t,(-\theta,\xi)).
$$
这里 $\widetilde t$ 在 $A_i$ 上恒为 $t_i$，在 $B$ 上为零，$A$ 用[分色变换](color.md#结论)的全轴版本。取 $0<c_1<c_2$ 分别充分小和充分大。在
$$
                    c_1 |t|\le|\theta|\le c_2 |t|
$$
以外，相位关于 $z$ 的梯度在所取支撑上有 $c'(|t|+|\theta|)$ 下界。故在这区域，$\widehat f_t(\theta)$ 有 $1+|t|+|\theta|$ 的任意负幂上界。若 $|\xi|\le|t|$，直接用它控制区间外的积分。若 $|\xi|\ge|t|$，则在 $|\theta|>c_2|\xi|$ 时直接用它。两种情形余下区域都有
$$
         c''(|t|+|\xi|)\le|(-\theta,\xi)|\le C(|t|+|\xi|).
$$
在其内用[分色频率 (1)](color.md#结论)并取足够高次幂，$|\widehat f_t|\le C$，总体积损失只是多项式。这样得到 (2)。

将 (1) 分子乘
$$
                      \frac{\eta^N}{(2\tau)^b}
                             \left(\frac a{\pi\tau}\right)^{n/2}.
$$
对第二层逐块反号，结果即为按 $\eta^N e^W$ 积分
$$
                 \prod_i\rho_{m_i}(\tau H_i)
                 \left(\frac a{\pi\tau}\right)^{n/2}
                                e^{-a|x^B-y|^2/\tau}
$$
其中 $\rho_h$ 是[总次数中的 Gamma 密度](total.md#一个总次数)。再乘各 $\chi_i$ 的误差趋零，$y$ 导数也一样。确实 Gamma 密度和高斯密度的任意固定阶导数都只有多项式代价，而 $\tau H_i-|x^{A_i}|^2$ 有[任意阶同幂矩](integer.md#二次型的一根大特征值)，离开所取区间的 Gamma 密度上界则指数小。

由傅里叶反演，乘入 $\chi_i$ 后上述积分为
$$
    \frac{1}{(2\pi)^{b+n}}\int
       e^{-\mathrm i\xi\cdot y-\tau|\xi|^2/(4a)}
          \prod_i (1+\mathrm i\tau t_i)^{-2m_i-1}
                               T_R(t,\xi)\,dt\,d\xi .
$$
范围 $|t|+|\xi|\le c/\tau$ 用 (2) 支配，其外至少一项有指数小尾，同[单个总次数](total.md#一个总次数)。乘固定多项式后仍可积。逐点极限用 $x$ 在 $\eta^N e^W$ 下的弱极限及 $\tau H_i-|x^{A_i}|^2\to0$。故对每个 $|x^{A_i}|^2$ 作极坐标，再反演得到极限
$$
       (2\pi)^{-N/2}D_*^N
          \prod_i\frac{\pi^{k_i/2}s_i^{k_i/2-1}}{\Gamma(k_i/2)}
                            \mathcal L((\sqrt s,y))^2 .
$$
由 $B_j(l)\sim l^{j/2-1}/\Gamma(j/2)$ 得 (1)。

## 给定实际端点的报告

以下设各 $k_i$ 为一或二。用[分组旧表](multi.md)的 $I,\sigma,L_{\mathbf m}$，记[独立普通桥](independent.md)的表密度为 $G_{\mathbf m}$。[条件律](catalog.md#端点和条件概率) $\nu_I$ 在 $B$ 上是正概率，$L_0(w)$ 为 $n$ 轴高斯余报告的密度，$R_s(y)=\mathcal L((\sqrt s,y))/\mathcal L(\sqrt s)$。令 $X^B=(I-vv^{\mathsf T})Y^B$。对任意 Schwartz 函数 $\phi$ 定义
$$
      U_\phi(y,w)=L_{\mathbf m}\nu_I\left[
           e^{|M^B|^2/2+\langle w,X^B\rangle-\|X^B\|^2/2}
                              \phi(M^B-y/\eta)\right].
$$
则
$$
 \boxed{\quad
      \sup_{y\in\mathbb R^n}
       \left\|U_\phi(y,w)-(2\pi)^{-n/2}
          \left(\int\phi\right)G_{\mathbf m}R_s(y)L_0(w)\right\|_
                                   {L^2(d\sigma\,d\gamma)}
                                                  \longrightarrow0 .
       \quad}                                                       \tag{3}
$$
特别取 $\phi(z)=e^{-(1+\beta)|z|^2/2}$，便得到原[分组报告 (3)](multi.md#带一个环形测试的平方逼近)在每个确定 $y$ 的结论，$\beta\ge0$。这里上确界在期望外。

先取 $g(z)=e^{-|z|^2}$，即 $\beta=1$。如[实磁窗鞍点 (2)](saddle.md#平方积分)，$\|U_g(y,w)\|^2$ 恰为 (1) 的左侧取 $a=2$ 再除以 $p_m^2$。所以平方范数与
$$
                         2^{-n}D_*^N R_s(y)^2
$$
之差在全空间一致趋零。目标项也有同一平方范数极限，用[独立桥 (2)–(4)](independent.md#打乱一份独立平面表)和 $\|L_0\|_2^2=D_*^n$。

沿任意有界且收敛的 $y$ 序列，目标项的有限前缀内积仍由[共同移动磁窗](multi.md#同时移动多根磁窗)给出。该处的单层鞍点计算对 $y$ 的紧集一致，包括零。用独立桥的截断经验前缀和余报告的有界连续前缀逼近，由实际项的二次界给出完整内积极限，正好是上式。沿 $|y|\to\infty$ 时两项都在范数下消失。故 (3) 已对 $g$ 成立。

由 $\nu_I$ 为正，按单位立方体覆盖，并用 $g(z-j)$ 在以 $j$ 为中心的单位立方体上有固定下界，得
$$
      \sup_y\|U_\phi(y,w)\|_2
           \lesssim\sum_{j\in\mathbb Z^n}
                           \sup_{|z-j|_\infty\le1/2}|\phi(z)| .
$$
这里对每个平移用 $\sup_y\|U_g\|_2\lesssim1$。故只须证明 (3) 对傅里叶变换光滑紧支的 $\phi$ 成立，在 Schwartz 空间逼近即可。因 $\widehat g$ 处处非零，这样的 $\phi$ 有 $\phi=g*f$，其中 $f$ 仍是 Schwartz 函数。于是
$$
                 U_\phi(y,w)=\int f(t) U_g(y+\eta t,w)\,dt .
$$
由 $R_s$ 在全空间一致连续，(3) 对 $g$ 的结论可逐个固定 $t$ 使用，再以 $|f|$ 积分，得到 (3)。
