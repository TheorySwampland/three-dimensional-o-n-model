# 有序 XY 对任意弱收敛带号源的二次极限

**研究推导，待复核。** 使用[有序原格三向压强 (8)](xy.md#方向和二次系数)及[点源的二次缩放](goldstone.md)。本页允许任意共同紧支、总变差有界的实测度列，包括正负抵消、连续奇异部分及原子。只要在每个 $T$ 按自己的最优费用归一，就有同一个率。没有使用原格高密度代价的二次下界。

## 结论

记 $\sigma=\rho_\beta>0$，$T\ge1$，
$$
        A_T(v)=T^4 A(v/T^2),\quad
        G_T(h)=T^4 G(h/T^2),\quad
        U_\nu=\frac{x}{4\pi|x|^3}*\nu .
$$
固定一个紧集 $K$，实测度 $\nu_T$ 支在 $K$，$\|\nu_T\|_{\rm TV}\le M$，弱星趋于 $\nu$。给定
$$
     d_T(\nu_T)=\min_{\operatorname{div}v=\nu_T}
                       \int_{\mathbb R^3} A_T(v),\qquad
     E_T(v)=\int A_T(v)-d_T(\nu_T).
$$
限局部可积场，其余分布及散度不合时取无穷。总量不必中性。则在强缓增分布空间有等紧变分极限
$$
     \boxed{\qquad E_T(v)\ \xrightarrow{\ \Gamma\ }\
                   \frac1{2\sigma}\|v-U_\nu\|_2^2 ,
                 \qquad v-U_\nu\in L^2,\quad\operatorname{div}v=\nu .
          \qquad}                                                   \tag{1}
$$
两端可同时减去任一固定实 Schwartz 窗 $v(F)$。极限极小值为 $-U_\nu(F)-\sigma\|P_{\rm tr} F\|_2^2/2$，近极小场都趋于 $U_\nu+\sigma P_{\rm tr}F$。

## 势和全域的尺度界

每个固定 $T$，$d_T$ 有限且极小值可达。用[原格费用的紧性](flow.md#费用和闭集上界)，试场取 $U_{\nu_T}$。由[弱三半次卷积界](decompose.md#固定放大因子)，
$$
     |\{|U_{\nu_T}|>s\}|\le K_M s^{-3/2},\qquad
                  d_T(\nu_T)\le K_M T .                            \tag{2}
$$
第二式在模不超过 $T^2$ 的部分按 $A_T(z)\le |z|^2/(2\sigma)$ 估计，超过时用 $K T^2|z|\log(1+|z|/T^2)$。按层积分得到该界。下文常数可依赖 $\beta,M$。

取一份极小场 $m_T$，$h_T=\nabla A_T(m_T)=-\nabla\phi_T$。按[单点的势与分部积分 (4)](radial.md#极小点和势)得到 $\phi_T\in L^6$ 有界连续，梯度在全部 $2\le p<\infty$ 的 $L^p$ 中。该证明对一般测度逐字成立，紧支势光滑卷积在测度支撑上一致收敛即够。因此
$$
        d_T(\nu_T)=
             \int\phi_T\,d\nu_T-\int G_T(h_T).
$$
逐点有
$$
 \begin{aligned}
        A_T(m_T)+G_T(h_T)&=h_T\cdot m_T\le K A_T(m_T),\\
              |h_T|^2+T^{-4}|h_T|^4&\le K G_T(h_T).
 \end{aligned}                                                       \tag{3}
$$
第一行由凸差商和 $A_T(2v)\le4A_T(v)$，第二行由 $G$ 的强凸性及[大源的指数下界](xy.md#方向和二次系数)。分部积分和势的存在均先固定 $T$，下文估计则对 $T$ 一致。

记 $m_T^0=m_T\mathbf1_{|m_T|\le T^2}$，$m_T^1=m_T-m_T^0$。有
$$
       \boxed{\begin{gathered}
          |\{|\phi_T|>s\}|\le K s^{-3},\qquad
                    \|\phi_T\|_\infty\le K T,\\
          |\{|m_T^0|>s\}|\le K s^{-3/2},\qquad
                    \|m_T^1\|_1\le K/T .
       \end{gathered}}                                               \tag{4}
$$
确实，将 $\phi_T$ 截到 $[-k,k]$ 作测试。$A_T$ 在 $|v|\le T^2$ 有共同正二次下界，由 (3)，
$$
       \int_{|\phi_T|<k}\left[|h_T|^2+|m_T^0|^2\right]\le K k .
$$
势的弱三次界由截断函数的 Sobolev 不等式。再以 $k=\sqrt s$ 划分 $|m_T^0|>s$ 的水平集即得弱三半次界。大于 $T^2$ 时 $A_T(v)\ge c T^2 |v|$，由 (2) 得第二行余式。由 (2)–(3)，$\|\nabla\phi_T\|_4\le K T^{5/4}$。在每个半径 $1/T$ 球上，Morrey 不等式给振幅至多 $KT$，球上平均绝对值也因弱三次界至多 $KT$。这证明第一行余式，不要求 $\nu_T$ 同号。

由 (4) 及 $|h_T|\le |m_T|/\sigma$，在每个有界区中
$$
             h_T-m_T/\sigma\longrightarrow0\quad\text{于 }L^1 .
$$
在 $|m_T|\le B$ 上用小密度梯度极限，剩余一次积分至多 $K(B^{-1/2}+T^{-1})$。
因此
$$
         m_T\longrightarrow U_\nu,\qquad
         h_T\longrightarrow U_\nu/\sigma,\qquad
         \phi_T\longrightarrow
                   \Phi_\nu=\frac1{4\pi\sigma |x|}*\nu
                      \quad\text{于强缓增分布}.                     \tag{5}
$$
确实由 (4) 弱紧，任一极限场有散度 $\nu$、旋度零及弱三半次界。两解相差调和向量，取大球平均为零。势用弱三次界同样固定常数。这里 $|x|^{-1}$ 对有限测度的卷积满足弱三次界，因为其在任意有限体积集 $D$ 中的一次积分至多 $K|D|^{2/3}$。强缓增收敛按总变差的局部界及 Schwartz 窗族的预紧性。还得到对任意有界可测集 $D$，
$$
           \int_D (|m_T|+|h_T|)
                      \le K(|D|^{1/3}+1/T).
$$
特别局部配对可在 (5) 中换为固定有界可测紧支测试，用连续测试依测度有界逼近。

## 减去最小值

由分部积分和逐点对偶取等，对于可行 $v$，
$$
       E_T(v)=\int B_T(v,h_T),\qquad
       B_T(v,h)=A_T(v)+G_T(h)-v\cdot h\ge0.
$$
使用[增量式 (8)](goldstone.md#超额与紧性)，得逐点界
$$
           |v|\le a^{-1}B_T(v,h_T)+K(|m_T|+a),
                             \qquad 0<a\le T^2 .                    \tag{6}
$$
沿 $E_T(v_T)$ 有界的列，先固定大 $a$ 再送 $T\to\infty$，配合 (4)，局部一次积分一致绝对连续。取 $a=1$，在大球上总一次积分至多体积乘固定常数加常数，故强缓增分布预紧。
若已知有界的是 $E_T(v_T)-v_T(F)$，在 (6) 选 $a>2\|F\|_\infty$ 并乘 $|F|$ 积分，仍得到 $E_T(v_T)$ 有界。固定有界的 $T$ 段可用 (2) 及原积分费用界。于是有共同紧性。

给定实紧支光滑测试 $f$，
$$
       E_T(v_T)\ge v_T(f)-\int [G_T(h_T+f)-G_T(h_T)].
$$
方括号与 $\sigma h_T\cdot f+\sigma |f|^2/2$ 的积分差趋零。事实上在 $|m_T|\le B$ 上，由 $G_T$ 的局部一致极限即得。其余处，对增量直接用[同一线段上的次梯度界](goldstone.md#超额与紧性)，绝对值至多 $K_F(1+|m_T|)$，这里 $T$ 充分大。由 (4) 控制高值尾即可。沿 $v_T\to v$ 取下极限，(5) 给
$$
             \liminf E_T(v_T)
                   \ge(v-U_\nu)(f)-\tfrac\sigma2\|f\|_2^2 .
$$
取上确界及散度的分布极限，得 (1) 的下界。恢复时对紧支光滑无散 $w$ 用 $m_T+w$。由势的梯度正交及 $A_T$ 的梯度 Lipschitz 界，
$$
         E_T(m_T+w)\le(2\sigma)^{-1}\|w\|_2^2 .
$$
由无散二阶场中这类光滑场的稠密性，取对角列即得全部恢复。这证明 (1)，实窗情形由连续性和共同紧性得到。

## 支撑外的强收敛

下面给[不同团之间的交叉项](separate.md)所需的局部结论。若 $B_{2r}(x)$ 与 $K$ 不相交，则
$$
                 \int_{B_r(x)} [A_T(m_T)+G_T(h_T)]\le K_M/r .       \tag{7}
$$
同理，若 $K\subset B_{r/2}(0)$，则 $B_r(x)$ 可替换为 $|y|>r$。取 $\eta$ 在内球一、支在外球内、梯度至多 $K/r$，或取相应从零升到一的远端切口。以 $\eta^2\phi_T$ 作测试，左边以 $\eta^2$ 为权时等于
$$
                        2\int\eta\phi_T\,m_T\cdot\nabla\eta .
$$
对 $m_T^0$ 部分，用带 $\eta^2$ 的正二次项吸收一半，余下为 $K r^{-2}\int_{\operatorname{supp}\nabla\eta}|\phi_T|^2\le K'/r$，由弱三次界得到。对 $m_T^1$ 部分直接用 (4)，代价至多 $K r^{-1}T\|m_T^1\|_1\le K'/r$。故 (7) 在团间任意空球内成立，连非凸紧集之间的狭小区域也适用。

在任意与 $K$ 不交的紧域 $D$ 上，
$$
 \boxed{\begin{aligned}
    \phi_T&\to\Phi_\nu,\quad h_T\to U_\nu/\sigma,\quad m_T^0\to U_\nu
                                                   &&\text{于 } L^2(D),\\
    G_T(h_T)&\to |U_\nu|^2/(2\sigma)
                                                   &&\text{于 } L^1(D),\\
    \int_D A_T(m_T-U_\nu)&\to0,\qquad T^2\int_D |m_T^1|\to0 .
 \end{aligned}}                                                     \tag{8}
$$
确实，先由 (7) 和 (5) 给势的局部强二阶收敛、$h_T,m_T^0$ 的局部弱二阶收敛。对支在 $K$ 外的光滑非负紧支测试 $\chi$ 有
$$
     \int\chi[A_T(m_T)+G_T(h_T)]
       =\int\phi_T m_T\cdot\nabla\chi
               \longrightarrow\int\chi |U_\nu|^2/\sigma .
$$
右端在 $m_T^0$ 上用强弱配对，在 $m_T^1$ 上用 (4) 和 (7)，因 $\phi_T$ 至多 $KT$，而此处大场的一次积分至多 $K_\chi/T^2$。对左端 $G_T$ 用二次下界，对 $A_T$ 中 $|m_T|\le T$ 部分用一致的二次等价式。所保留的两份场仍有相同的弱二阶极限。故和[单点能量](radial.md#点外的极限和能量)一样，各下界恰好取等。特别 $T<|m_T|\le T^2$ 部分的二阶积分和 $|m_T|>T^2$ 部分的能量都局部趋零，后者控制 $T^2|m_T^1|$。由强二阶收敛、$A_T$ 的倍增和二次上界，得到 (8)。
