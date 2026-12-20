# Q1　只看相邻层平面均值的一切次面积荷

沿用[整层整数荷](flux.md)的无限长零场圆柱，横截面为偶宽 $L$，$A=L^2$，$Z_j$ 是第 $j$ 层自旋平均的前两分量，视为复数。只允许读一个复数的函数，以
$$
   e^{-\widehat d_q}=\sup_{\|f\|_2=1}
          \mathbb E[f(Z_0)\overline{f(Z_1)}],
   \qquad f(e^{\mathrm i u}z)=e^{\mathrm iqu}f(z)
$$
定义压缩的对数谱隙。这里 $N\ge3$，$\beta>0$，$q=q_L\ge1$ 为整数。

**判据。** 任取 $q=o(A)$，记 $m=m_*(\beta)$。若 $m>0$，
$$
     \frac{c_{\beta,N}}{m^2}\ \le\
        \liminf_L\frac{A\widehat d_q}{q^2}\ \le\
        \limsup_L\frac{A\widehat d_q}{q^2}\ \le\
                   \frac{C_N}{\beta m^2}.                              \tag{1}
$$
左端常数在正逆温紧区间可统一选取。若 $m=0$，
$$
                 \frac{A\widehat d_q}{q^2}\longrightarrow\infty .      \tag{2}
$$
允许磁化率无穷，也允许 $q/L\to\infty$。上界为[移项估计](flux.md)式 (7)。以下证明下界。关键是分开控制大均值集合的转移范数以及小均值集合内的角向振荡。

## 一　排除大均值上的试探函数

用[层转移记号](mode.md)，$P$ 是平稳 Markov 转移，酉等价于 $T/\rho_0$，$0\le P\le I$。记 $p_L(h)$ 为沿平面内固定单位方向 $e$ 加场 $h$ 的圆柱每点对数配分极限，由转移得到
$$
  \left\|e^{Ah e\cdot Z/2} P e^{Ah e\cdot Z/2}\right\|
                   =\exp\{A[p_L(h)-p_L(0)]\}.
$$
令 $E=\{e\cdot Z\ge t'\}$。乘子移到两边给出
$$
   \|\mathbf1_E P\mathbf1_E\|
     \le\exp\{A[p_L(h)-p_L(0)-ht']\},\qquad
   \|P\mathbf1_E\|^2\le\|\mathbf1_E P\mathbf1_E\|.
$$
若 $t'>m$，可固定充分小的 $h>0$ 使右边对充分大 $L$ 为 $e^{-c A}$ 以下。这里 $p_L(h)\to p(h)$ 由横向切边的面积误差得到，只用 $p'(0+)\le m$，见[压强方向导数](recolor.md)式 (3) 的凸性论证。在 $m=0$ 时同样成立，正场趋零的平移不变态的任意聚点都有零磁化。取 $t>m$，用有限多个方向和 $m<t'<t$ 覆盖 $\{|Z|>t\}$，将重叠部分分配给其中一个方向，得到
$$
              \|P\mathbf1_{\{|Z|>t\}}\|\le C_t e^{-c_t A}.            \tag{3}
$$
因而任何单位试探函数在第零层都可截断至 $|Z_0|\le t$，相关的绝对误差至多为 (3)。这里不需要试探函数有一致上界。

## 二　小均值上的旋转

设 $0<t\le1$，$f$ 为单位球内的荷 $q$ 函数，支撑在 $|Z|\le t$。$g$ 是第一层任意单位球内函数。要证当 $At^2$ 充分大时
$$
 \left|\mathbb E f(Z_0)\bar g(s^{(1)})\right|
 \le \exp\{-c\min(q^2/(At^2),q)\}+C e^{-c At^2}.                     \tag{4}
$$
本节至第四节常数仅依赖 $N$ 和逆温上界。取第零层的棋盘黑点集 $S$，给定它以外的全部自旋。各黑点独立，密度正比于 $e^{H_i\cdot s_i}$，$|H_i|\le6\beta$。写
$$
  s_i=(z_i,y_i)\in\mathbb R^2\oplus\mathbb R^{N-2},\qquad
  w_i=y_i\cdot y_i,\quad w=A^{-1}\sum_{i\in S}w_i,\quad Z=Z_0 .
$$
对平面基向量 $e_a$，引入球面切向场
$$
  V_{ia}=(w_i e_a,-z_i^a y_i),\qquad
  T_a=\sum_{i\in S}(\operatorname{div} V_{ia}+H_i\cdot V_{ia}).
$$
$T_a$ 的各项条件中心化，因其为加权散度。散度为 $-(N-2)z_i^a$，可将 $V_{ia}$ 写成各 $y_i^j$ 乘相应平面旋转生成元再相加得到。故各项及一阶导数一致有界。$N\ge3$ 保证 $\mathbb E[w\mid S^c]\ge c_0>0$。由独立有界变量的指数界，取固定充分小的 $\kappa>0$，
$$
  \mathbb P\{w<3\kappa\ \text{或}\ |T|>At\mid S^c\}
                     \le C e^{-c At^2}.                              \tag{5}
$$
此处 $T=(T_1,T_2)$ 只在局部计算中表示上述两个和。

令 $J$ 是平面逆时针直角旋转。使用实流的生成元
$$
       D=\sum_{i\in S,a} \frac{(JZ)_a}{w} V_{ia}.
$$
在 $w>0$ 处，$DZ=JZ$，故流 $\Phi_u$ 对实参数精确地把 $Z$ 变为 $e^{\mathrm i u}Z$，同时不动第一层。以 $B$ 表示 $D$ 对条件律的散度，则
$$
   B=\frac{JZ\cdot T}{w}
        -\frac{1}{w^2}\sum_a (JZ)_a
                              \sum_{i\in S}V_{ia} w .                 \tag{6}
$$
对 $JZ$ 求导的交叉项由 $\operatorname{tr}J=0$ 消去，且 $\sum_i V_{ia}w=-2A^{-1}\sum_{i\in S}z_i^a w_i$。

## 三　流的复延拓只作用在密度上

从好集
$$
          G=\{ |Z|\le t,\ w\ge 2\kappa,\ |T|\le 2At\}
$$
出发。存在与 $L,t$ 无关的 $r>0$，使流在 $|u|\le 2r$ 有全纯延拓，满足
$$
 |w(\Phi_u)|\ge\kappa,\quad
 |Z(\Phi_u)|\le 2t,\quad
 \max_{i\in S}|s_i(\Phi_u)-s_i|\le C |u|t,\quad
 |T(\Phi_u)|\le C At .                                                \tag{7}
$$
复化采用双线性点积，$Z$ 的两个实坐标分别复化。事实上在各点取最大范数，在实初态一个固定小邻域内，分母离零，向量场及一阶导数的算子范数一致有界，因为涉及全层的系数只用平均。复常微分方程的逐次逼近在统一小圆盘收敛。再由 $Z(\Phi_u)=\exp(uJ) Z$ 得到各点位移估计，对 $T$ 的各个局部项求差得到最后一式。

以
$$
       W(u)=\exp\left\{\int_0^u B(\Phi_v)\,dv\right\}
$$
表示实流下条件密度与体积元的合并比值及其全纯延拓。由 (6)–(7)，$|B(\Phi_u)|\le C(At^2+t)\le C'At^2$。在小一半圆盘内用 Cauchy 估计，且 $B(\Phi_x)$ 在实轴实值，得到
$$
    |W(u)|\le e^{C At^2}\quad (|u|\le r),\qquad
    |W(\mathrm i v)|\le e^{C At^2 v^2}\quad (0\le v\le r).            \tag{8}
$$
第二式用到积分的一次项为纯虚。若直接用 $|T|\le CA$，将损失一个 $t$。

## 四　实轴上的小误差

写 $I=\mathbb E[f(Z_0)\bar g(s^{(1)})]$ 及
$$
       F(u)=\mathbb E[\mathbf1_G f(Z_0)\bar g(s^{(1)}) W(u)] .
$$
由 (8) 及 Cauchy–Schwarz，$F$ 全纯且满足同样的两个上界。实 $|x|\le r$ 时换元得
$$
       e^{\mathrm iqx}F(x)
             =\mathbb E[\mathbf1_{\Phi_x G} f(Z_0)\bar g(s^{(1)})] .
$$
像集在每个条件纤维上定义。由反向流和 (7) 的位移界，缩小固定的 $r$ 后，像集包含
$\{|Z|\le t,\ w\ge3\kappa,\ |T|\le At\}$。确实 $|Z|$ 在实流下保持，$w$ 变化至多 $Crt$，$T$ 变化至多 $CrAt$。由 (5) 及 $g$ 给定黑点外可测，
$$
       |e^{\mathrm iqx}F(x)-I|\le C e^{-c At^2} .
$$
这里对 $f$ 用整个二阶矩，对 $g$ 用坏事件上的二阶矩，因此结论对任意平方可积试探成立。荷函数可用径向可测函数乘相位的代表元。

对全纯函数 $e^{\mathrm iqu}F(u)-I$ 在上半圆盘用两常数原理。圆弧上的上界为 $2e^{C At^2}$，因 $q>0$。从 $\mathrm i v$ 看去，圆弧的调和测度在 $v\downarrow0$ 时趋零，故存在统一的 $0<v_0<r$ 使
$$
        |e^{-qv}F(\mathrm i v)-I|\le C e^{-c' At^2}
                    \qquad (0<v\le v_0).
$$
亦可用 $\log|\cdot|$ 的次调和性和圆弧边值为一、直径边值为零的调和函数直接比较。代入 (8)，取 $v=\min(v_0,q/(2C At^2))$ 即得 (4)。全程没有把 $f$ 或 $g$ 放到复自旋上求值。

## 五　结论与变温积分

对固定 $m<t\le1$，结合 (3) 和 (4)，
$$
 e^{-\widehat d_q}
    \le \exp\{-c\min(q^2/(At^2),q)\}+C_t e^{-c_t A}.                 \tag{9}
$$
任意 $q=o(A)$ 时第一项的负对数最终为 $c q^2/(At^2)=o(A)$，且至少为 $c/A$，故余项不影响 $\liminf A\widehat d_q/q^2\ge c/t^2$。送 $t\downarrow m$ 得 (1)–(2)。有限逆温时 $m<1$ 也可直接由单点有限能量看出。

用[压缩谱隙](mode.md)的 $P,\psi,\pi,U,E_0$，取单位顶部函数 $f=f(Z)$，写 $f_j=f(Z_j)$，$\lambda=e^{-\widehat d_q}$，$r_f=Pf-\lambda f$，$b=\partial_\beta\log\psi$。几乎处处有
$$
   H_{L,q}:=\partial_\beta\log\widehat d_q
      =\frac{\lambda E_0-\Re\mathbb E[\bar f_0 f_1 U]
                      -2\Re\langle f,b r_f\rangle_\pi}
                   {\lambda\,\widehat d_q}.                          \tag{10}
$$
沿用该文式 (1) 的商求导证明并取实部。压缩顶部严格正可用 $Z^q$ 试探，故在每个固定宽度和荷上对数局部 Lipschitz。

若 $m_*(a)>0=m_*(b')$，$0<a<b'$，则对**每一列** $1\le q=o(A)$，
$$
  \int_a^{b'} H_{L,q}\,d\beta
     =\log\left(\frac{A\widehat d_q(b')}{q^2}\right)+O_{a,N}(1)
                 \longrightarrow+\infty.                            \tag{11}
$$
若目标磁化率有限，由[整层整数荷](flux.md)式 (3)，该积分为 $\log(A/q)+O(1)$。若目标仍有序但 $m_*(b')$ 很小，由 (1) 可给出积分下极限 $2\log(m_*(a)/m_*(b'))-C$，常数在固定正逆温紧区间统一。

只须在一列次面积荷上给 (11) 一致上界即可排除该对温度的重入。全层通量的导数不含 $r_f$，但 (4) 利用的旋转只对平面均值精确，不能直接作用于全层荷函数。仍缺 (10) 两项之和的变温控制。
