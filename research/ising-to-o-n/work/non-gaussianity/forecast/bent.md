# 宽纪录下有号报告的四阶修正

**研究推导，待复核。** 三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点先取该温度的周期热力学极限、W 和 $3/2<\rho<2$ 的宽二荷纪录。用[保留同号切片的初值](curvature.md#结论)，不要求普通二点的平方谱和有界。得到混色磁亏损在整个有号报告段的传递式。与[可积纪录下的结论](return.md#结论)相比，这里同样允许全部颜色。报告及标记有空间正则性条件。先保留四阶的迹修正，最后以局部定向给出它的一致幂次上界。

## 设定

以 $D,\Omega,U,A,F,\eta,n$ 为[宽纪录初值](curvature.md#结论)的记号，$\Omega$ 为大盒 $D$ 内的固定闭盒。标记 $|F_i|\le L/\sqrt n$，允许逐点改变颜色，在 $\Omega$ 某固定邻域满足[差分条件 (1)](many.md#结论)。有号报告 $BU$ 在 $\Omega$ 内各点取固定有限行
$$
     \sqrt{p_i}\big(-\sinh q_i,\cosh q_i\,j_i^\top\big),\qquad
        p_i\ge0,\qquad |j_i|=1,\quad j_i\perp e ,
$$
$p_i,|q_i|$ 一致有界，$e$ 为时间色轴。取
$$
 \begin{gathered}
  \Gamma_t=I+t B A B^\top,\qquad
           0\le t\le1,\qquad \Gamma_1\succeq c I\quad(c>0),\\
  y\sim\gamma_t=\mathcal N(0,\Gamma_t),\quad
   w_{t,y}=\exp\{\sqrt t\,y^\top B U-t (B U)^\top B U/2\},\quad
        \pi_{t,y} J=\pi[J w_{t,y}]/\pi w_{t,y}.
 \end{gathered}
$$
零分母先任定。$B$ 在 $\Omega$ 外延零。令 $Q=B^\top B$。假定 $Q$ 支在 $\Omega$ 内部固定紧区，且逐点块满足
$$
      \|\Delta^p Q_i\|\le C(C+p)^{Cp} R^{-p}
                      \qquad(1\le p\le c_0\log R)                 \tag{1}
$$
沿每个空间格轴成立，$c_0>0$。实际上只在下文的[严格锥方向](#用一个严格锥方向作极化)用此条件，那里给出可以替代它的假设。

记
$$
 \begin{aligned}
 m_t&=\sqrt t\,A B^\top\Gamma_t^{-1}y,\qquad
      C_t=A-t A B^\top\Gamma_t^{-1}B A,\\
 X&=F^\top U,\qquad g_t=(I+t Q A)F,\qquad H_F=g_t^\top(U-m_t),\\
 D_F&=\eta^{-2}\kappa(U_\Omega,U_\Omega,X,X),\qquad
 L_t=t\,\Gamma_t^{-1/2} B D_F B^\top\Gamma_t^{-1/2},\quad
                       \xi=\Gamma_t^{-1/2}y .
 \end{aligned}
$$
$D_F$ 作为全盒矩阵时在 $\Omega$ 外补零。$C_t g_t=A F$。各式一律用双线性乘法，范数仍取 Hermitian 范数。

## 结论

以 $\kappa_k^t$ 表给定记录的有号累积量。令 $J=\log(1/\eta)$。对固定 $k$ 和任意固定 $M>0$ 有
$$
 \boxed{\begin{aligned}
   \kappa_2^t(H_F)
      &=g_t^\top C_tg_t+
         \tfrac12\eta^2(\xi^\top L_t\xi-\operatorname{tr}L_t)
                    +O_{\Pr}(\eta^2 J^{-M}),\\
   \kappa_4^t(H_F)
      &=\kappa_4(X)-\tfrac32\eta^4\operatorname{tr}(L_t^2)
                    +O_{\Pr}(\eta^4 J^{-M}),\\
   \kappa_k^t(H_F)
      &=\kappa_k(X)+O_{\Pr}(\eta^k J^{-M})
                                \quad(k\ge1,\ k\ne2,4).
 \end{aligned}}                                                     \tag{2}
$$
任意有限组确定标记可以同时取用或作极化，常数允许依赖标记及报告的给定界。概率只用匹配的实高斯记录。$F$ 可复，若 $F$ 实则 $L_t$ 实对称。特别当 $g_t$ 为实闭锥方向，实稳定性给出必要条件
$$
       \eta^{-4}\kappa_4(X)
                    \le \tfrac32\operatorname{tr}(L_t^2)
                                          +O_M(J^{-M}).            \tag{3}
$$
因左侧及迹都是确定量，在高概率事件内选记录即可。对全部固定 $N\ge3$，由[整盒四阶切片 (2)](erase.md#结论)，$\|D_F\|_{\rm HS}\lesssim\eta^\sigma$，$\sigma>0$，故 (2) 的两项修正都可并入误差。任意 $N$ 的六阶及以上都没有修正。更确切地，对实闭锥 $g_t$，$\eta^{-2l}\kappa_{2l}(X)\le O_{l,M}(J^{-M})$，$l\ge2$，由实根的负偶次幂和即得。

## 一族参考高斯报告

定义
$$
 \begin{aligned}
   \ell(u)&=\pi\exp\{u X/\eta-u^2 F^\top A F/(2\eta^2)\},\\
   A(u)&=A+u^2D_F/2,\qquad \Gamma_t(u)=I+t B A(u) B^\top .
 \end{aligned}
$$
以 $A(u)$ 替换 $A$ 计算参考回归，记作 $m_t(u),C_t(u)$。在 $z$ 支于 $\Omega$ 时置
$$
 \begin{aligned}
  W&=u g_t/\eta+z,\\
  \mathcal T_t(u,z)&=\pi_{t,y}
          \exp\{W^\top(U-m_t)-W^\top C_t W/2\},\\
  \mathcal R_t(u,z)&=\ell(u)\,
       \frac{\varphi_{\Gamma_t(u)}(y)}{\varphi_{\Gamma_t}(y)}
       \exp\{ z^\top(m_t(u)-m_t)
                        +z^\top(C_t(u)-C_t)z/2\}.
 \end{aligned}                                                       \tag{4}
$$
$\varphi$ 为相应中心高斯密度，复参数在零附近解析延拓。对固定 $k$ 只需读 $u$ 零处的 $k$ 阶导数。记
$$
         T_{k,j}^t=\left.\partial_u^k\partial_z^{\otimes j}
                           \mathcal T_t(u,z)\right|_{0,0},
$$
类似定义 $R_{k,j}^t$。因为 $m_t(u)-m_t,C_t(u)-C_t$ 从 $u^2$ 开始，$R_{k,j}^t=0$ 若 $j>k$。

由[四阶切片的范数 (1)](curvature.md#结论)，$\|L_t\|_{\rm HS}\lesssim1$ 且 $\|L_t\|_{\rm op}\lesssim\eta^\sigma$。对每个 $k,j$，$\|R_{k,j}^t\|_{\rm HS}=O_{\Pr}(1)$。事实上均值差的每个系数都是以有界 Hilbert–Schmidt 矩阵乘 $\xi$，协方差差的对应矩阵至少含一枚 $D_F$。密度比的对数为
$$
   -\tfrac12\log\det(I+u^2L_t/2)
      +\tfrac12 \xi^\top\big[I-(I+u^2L_t/2)^{-1}\big]\xi .
                                                                    \tag{5}
$$
一次矩阵幂项因中心化有界，其余用两份平方和即可。

以下证明有固定 $r>0$，使所有固定 $k,M$ 满足
$$
  \boxed{\quad
      \left(\sum_{j\ge0}\frac{r^j}{j!}
          \|T_{k,j}^t-R_{k,j}^t\|_{\rm HS}^2\right)^{1/2}
                            =O_{\Pr}(J^{-M}) .
        \quad}                                                      \tag{6}
$$
这比 (2) 还保留全部自由磁腿。确实取 $j=0$，在 (4) 用固定阶形式对数。$\log\ell$ 只保留原图三阶以上的项。式 (5) 的四阶导数为
$$
      \tfrac32\big(\operatorname{tr}L_t^2-2\xi^\top L_t^2\xi\big)
                      =-\tfrac32\operatorname{tr}L_t^2
                           +O_{\Pr}(\eta^\sigma),
$$
误差由 $\|L_t^2\|_{\rm HS}\lesssim\eta^\sigma$。更高阶导数都为 $O_{\Pr}(\eta^\sigma)$。这就给出 (2)。

## 一步的两个表

在 $t=0$，(6) 即[初值 (2)](curvature.md#结论)。在 $t$ 后加小步 $s>0$，$t+s\le1$，按[一次再报告](complex.md#一次再报告)以新标准噪声 $x$ 合成新记录。写
$$
    \Gamma'=I+s B C_t B^\top,\quad
    D'=\sqrt s(\Gamma')^{-1/2}B,\quad
    H=I-C_t(D')^\top D'.
$$
步长可统一取得充分小，使 $\Gamma'\succeq 3I/4$。有 $H^\top g_{t+s}=g_t$，且 $H^\top$ 保持支在 $\Omega$ 的列。以 $\Lambda$ 表本步有号配分除以匹配高斯条件密度比。条件于旧记录，[一步 Hermite 恒等式 (1)](signal.md#恒等式)给
$$
    \mathbb E_x[\Lambda T_{k,j}^{t+s}\otimes\mathsf H_l(x)]
          = (H^{\otimes j}\otimes (D')^{\otimes l})T_{k,j+l}^{t}.
                                                                    \tag{7}
$$
这里 $\mathsf H_l$ 是标准高斯 Hermite 张量。右侧只需 $\Omega$ 上的输入。

参考表满足
$$
    \mathbb E_x[R_{k,j}^{t+s}\otimes\mathsf H_l(x)]
          = (H^{\otimes j}\otimes (D')^{\otimes l})R_{k,j+l}^{t}.    \tag{8}
$$
注意左侧没有 $\Lambda$。为核对，先把 $u$ 视为外参数，不在高斯读数里加标记。输入改用协方差 $A(u)$ 的高斯，匹配始终用 $A$。旧记录下 $\mathcal R_t$ 正是这份输入的条件 Wick 母函数乘旧高斯密度比和 $\ell(u)$。给出下一份记录以后，旧密度比乘新条件密度比就是 (4) 在合并记录处的总密度比。因为两份协方差下，丢弃的另一正交记录都为独立标准高斯。以 $z$ 单独使用同一 Hermite 恒等式再取 $u$ 的导数，得到 (8)。此处若先取正定 $A$ 及实对称扰动，固定格距、有限阶的高斯积分可以直接计算。取出固定 $u$ 次数后，(8) 是关于 $A,D_F$ 的高斯矩恒等式，参数通过原报告的正定协方差、其逆和平方根进入。沿 $I+tBA B^\top\succ0$ 及 $I+(t+s)BA B^\top\succ0$ 的凸域解析延拓即可用于实际的不定 $A$，再对扰动作复线性延拓。$\ell$ 的系数可以作为额外标量原样保留。

若在 $t$ 有半径 $r$ 的 (6)，取 $r'=r/4$。由 $C_t$ 的算子范数全程一致有界，步长可按 $r$ 统一选到 $r'\|H\|^2+\|D'\|^2\le r$。将 (7) 与 (8) 相减，用[短步的 Parseval 求和 (4)](return.md#短步只消耗一部分半径)，便有
$$
 \mathbb E_x\sum_j\frac{(r')^j}{j!}
        \|\Lambda T_{k,j}^{t+s}-R_{k,j}^{t+s}\|_{\rm HS}^2
       \le \sum_m\frac{r^m}{m!}\|T_{k,m}^{t}-R_{k,m}^{t}\|_{\rm HS}^2 .
$$
条件 Markov 不等式给同一对数精度，先取 $k=j=0$ 得 $\Lambda=1+O_{\Pr}(J^{-M})$。除回它只需参考表的紧性，所以得 $t+s$ 处 $r'$ 的 (6)。

## 用一个严格锥方向作极化

对每一位置取实闭锥 $u_0\ge |u'|$。恢复大半径时实际只要求，对每个步骤的末剂量 $t$ 都能取确定标记 $F_*$，有[初值中的正则性](curvature.md#结论)，使
$$
           g_*=(I+t Q A)F_* \text{ 为实列},\qquad
   (g_*)_i^0-|(g_*)'_i|\ge c_*/\sqrt n,\qquad
        |(g_*)_i|\le C_*/\sqrt n                                  \tag{9}
$$
在整个大盒一致成立。特别 (9) 可替代 (1)，即便报告逐格粗糙。因为任意给定 $F$ 的 $g_t$ 也逐点是 $O(1/\sqrt n)$，可围绕 $F_*$ 沿 $\Re F,\Im F$ 的方向作小实扰动。对这些方向的 $g_t$ 仍有严格锥余量。在每一固定次数取有限个这样的标记作极化，便恢复任意题设的复 $F$。此处只要 $g_*$ 位于锥内，完全不限制 $F_*$ 的符号。

给出 (1) 蕴含 (9) 的细节。取 $g_*=e/\sqrt n$，在实坐标中 $e$ 表时间单位向量。令
$$
       F_*=(I+t Q A)^{-1}g_*,\qquad
       (I+t Q A)^{-1}=I-t B^\top\Gamma_t^{-1}B A .
$$
逆在二范数有界，在最大模范数也一致有界。确实写 $T=t Q A$，以 $I-T+T^2(I+T)^{-1}$ 表示逆。前两项用行和，末项的 $T^2$ 每行二范数至多 $C/\sqrt n$，由[两份差核卷积](spaced.md#结论)，再将输入最大模范数换成二范数只付 $C\sqrt n$。

写 $p=F_*-g_*$，则 $(I+t Q A)p=-t Q A g_*$，$p$ 支在 $\Omega$ 的内部。先看右侧。对 $A g_*$ 沿任一格轴求 $l\ge1$ 阶差分，首阶把常数窗换成大盒两张面，故在 $\Omega$ 的固定小邻域中，
$$
             \sqrt n\,|\Delta^l(A g_*)|
                      \lesssim C^l l! R^{-l}
                      \qquad(l\le c_0'\log R).
$$
确实两面每点距此处的法向距离至少 $c'R$。磁核的 $l-1$ 次差分至多 $C^l l! n^{-1}R^{1-l}$，由[空带的正转移](../harmonic/chart.md#空带上的一维延拓)或其谱乘子估计。乘 $Q$ 后用 (1) 得右侧全域的同型差分界，允许把 $C^l l!$ 改成 $C(C+l)^{Cl}$。

将 $p$ 在盒外延零，所需差分仍支在大盒内，$A$ 的卷积和差分交换。对上式求 $l$ 阶差分，把 $Q$ 上没有差分的项保留在左边，使用同一个逆。设 $a_l=\sqrt n R^l\|\Delta^l p\|_\infty$。乘积公式给
$$
         a_l\le C(C+l)^{Cl}
              +\sum_{j=1}^l\binom lj C(C+j)^{Cj}a_{l-j}.
$$
因 $a_0$ 有界，取 $C_1,C_2$ 充分大，逐阶有 $a_l\le C_1^{l+1}(l!)^{C_2}$。例如先使 $C(C+j)^{Cj}\le C_3^{j+1}(j!)^{C_2}$，再用 $C_3/C_1$ 的几何和吸收。故 $F_*$ 在 $\Omega$ 有所需正则性。

## 在大半径只付对数

在一步末端仍写 $t$。假设已得半径 $r'$ 的 (6)，对所有固定标记次数及任意对数精度成立。下面给出与 $r'$ 无关的 $r_0>0$ 使
$$
     \left(\sum_{j\ge0}\frac{r_0^j}{j!}
                      \|T_{k,j}^{t}\|_{\rm HS}^2\right)^{1/2}
                   =O_{\Pr}(J^{2k}) .                              \tag{10}
$$
按 (9) 及极化，先只取 $g=g_t$ 为具有该余量的实闭锥方向。用 $\nu=\pi_{t,y}$，$Z=U_\Omega$（在估计中换用固定闭锥基），$V=g^\top U$。所有以下的 $\nu$ 累积量都在给定记录后取。

(6) 中取固定 $k,j$，对数母函数在原点作有限次展开。由参考表的紧性，得到
$$
 \begin{gathered}
  \nu V-g^\top m_t=O_{\Pr}(\eta),\qquad
  \kappa^\nu_2(V)-g^\top C_tg=O_{\Pr}(\eta^2),\qquad
  \kappa_l^\nu(V)=O_{\Pr}(\eta^l)\quad(l=3,4),\\
  \|\kappa^\nu(Z,V)-(AF)_\Omega\|_2=O_{\Pr}(\eta),\qquad
  \|\kappa^\nu(Z,V,V,V)\|_2=O_{\Pr}(\eta^3),\\
  \|\kappa^\nu(Z,Z,V)\|_{\rm HS}=O_{\Pr}(\eta),\qquad
  \|\kappa^\nu(Z,Z,V,V)\|_{\rm HS}=O_{\Pr}(\eta^2).
 \end{gathered}
$$
$k=0$ 还给 $\|\nu Z-(m_t)_\Omega\|_2$ 及 $\|\kappa^\nu(Z,Z)-(C_t)_{\Omega\Omega}\|_{\rm HS}$ 依概率趋零。参考协方差满足[全程估计 (2)](complex.md#留下每阶的匹配-wick-误差)。特别它与原核的差是有界 Hilbert–Schmidt 误差，未要求 $\|A\|_{\rm HS}$ 有界。

由[报告实锥](../blocktilt/boost.md#实锥)，$\nu$ 对 $V$ 和任意锥基标号仍有指数实稳定逼近。先在总概率任意接近一的事件上，把以上紧的随机倍数用常数 $M_0$ 界住。用[两份实平方 (2)–(3)](factor.md#求平方和)，其中 $l$ 的主项 $-(AF)_\Omega$ 逐元至多 $C/\sqrt n$，$g$ 的锥余量给 $\sum_i v_i q_i\lesssim-\kappa^\nu_4(V)$，故其 $J$ 至多 $C(M_0)\eta^4$。在实区间 $|u|\le c_2(M_0)$ 以 $\exp(uV/\eta)$ 重新归一，实际均值与 $(m_t+uAF/\eta)_\Omega$ 的距离、实际协方差与 $(C_t)_{\Omega\Omega}$ 的平方和开根都能限在固定常数以内。确实在所引 (2) 的各项中代入 $s=u/\eta$，非零次都能以缩小 $c_2$ 控制。标量 $\mathcal T_t(u,0)$ 在同盘有界，由实根倒数的四次和及前三阶估计。

仅在实区间重新归一时仍有实稳定性，故由[几何核加平方可和扰动的 Wick 界](weight.md#结论)，
$$
        \|\partial_z^{\otimes j}\mathcal T_t(u,0)\|_{\rm HS}
                          \le C^{j+1}\sqrt{j!}\qquad(j\ge0)
$$
其中 $C$ 独立于 $M_0$。在两倍复盘上则用[原二点可发散的大圆 (1)](dense.md#结论)，另付 $\eta^{-j}$。可先按 $M_0$ 缩短两盘半径。用[实区间取系数 (3)](interlace.md#从实区间取固定系数)并换回 $u=\eta s$ 即得 (10)。几何基数仍可独立于 $M_0$，因为小圆常数只在取固定 $k$ 次导数时另付，实区间已由缩短半径控制到固定二点球内。

最后以 $r\le r_0/4$ 且不超过初值所给半径。$R_{k,j}^t$ 在 $j>k$ 为零，故 (10) 对差也成立。在 $r'=r/4$ 和 $r_0$ 两端的平方和之间用 Cauchy，取前者的对数精度为 $2M+2k$，便得到 $r$ 处 $M$ 的精度。每步恢复同一半径，只需固定有限步。由初值和 (7)–(10) 证明 (6)，从而得到 (2)–(3)。
