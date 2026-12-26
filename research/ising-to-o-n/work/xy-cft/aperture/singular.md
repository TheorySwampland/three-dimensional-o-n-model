# 固定外角时中间纵场的弱连续性

**原格条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[全格距非零磁极限 W](../normalization.md)、[标准柱曲率 H](../../os/vector/twist.md)。沿用[单环的三个读数](../operator/pivot.md)的自由环、混合曲率 $T_r(w)$ 和横号连接率 $\delta_r(w)$。允许中间纵场 $w$ 集中在薄面上。下面比较不同形状的场对两端角配分的影响。

## 结论

$w,w'$ 是 $A_r=Q_{6r}\setminus Q_{2r}$ 上的非负格点场。固定 $2\Delta<\alpha<3$，令
$$
  \nu(w)=a_r\sum_i w_i\delta_{i/r},\quad
  \mathcal E_\alpha(w)=a_r^2\sum_{i,j} w_iw_j
                  \left(\frac{r}{1+|i-j|_\infty}\right)^\alpha ,
  \qquad E=1+\mathcal E_\alpha(w)+\mathcal E_\alpha(w').
$$
写 $\epsilon$ 为 $\nu(w),\nu(w')$ 的有界 Lipschitz 距离，测试函数的上确界范数与 Lipschitz 常数均至多一。令 $Z_{\theta,\varphi}(w)$ 为内外两端分别钉在 $\theta,\varphi$ 时的配分，$B_{\theta,\varphi}(w)= Z_{\theta,\varphi}(w)/Z_{0,0}(0)$。对任意固定非负整数 $m$ 及 $0<\kappa<(\alpha-2\Delta)/(2+2\alpha)$，
$$
 \boxed{\begin{aligned}
  &\|B(w)-B(w')\|_{C^m(\mathbb T^2)}
       +|\delta_r(w)-\delta_r(w')|+|T_r(w)-T_r(w')|\\
  &\hspace{38mm}\le C_{\alpha,\kappa,m} e^{C_{\alpha,\kappa,m} E}
                                                        \epsilon^\kappa .
 \end{aligned}}                                                     \tag{1}
$$
常数与格距和场的逐点上界无关。特别，当 $E$ 有界，且两份有限测度在共同紧盒上弱收敛到同一极限时，所有差都趋零。该式本身不保证某个给定场序列有唯一的角配分极限。

例如若 $\nu(w)(Q_t(x))\le C_0 t^d$ 于 $1/r\le t\le1$，$2\Delta<d\le3$，则取 $2\Delta<\alpha<d$ 即有 $\mathcal E_\alpha(w)\le C$，由逐个中心按二进距离求和可见。这允许固定一块面的归一化面积测度的格点逼近。对同一份 $w$，把每个 $w_i$ 均摊到 $Q_l(i)\cap A_r$，$1\le l\le r/10$，得到 $w'$。这时分散条件仍成立。对于 $t\ge l/r$ 把测试盒扩大 $l/r$ 即可，对于 $t<l/r$ 只计两倍邻盒的原质量乘 $C(rt/l)^3$。因此可在 (1) 右侧用 $C(l/r)^\kappa$。这里允许平滑宽度与 $r$ 同时变动。

## 以全格零场作各角表的共同上盖

填回内洞，把 $Q_r$ 及 $\partial Q_{8r}$ 分别固定在两给定角。再把外侧接到充分大的自由格盒。因给定两壳后环内外独立，外侧无场且其边界角齐向，增加的因子与场 $w$ 及两角无关。写 $X_w=\sum_i w_i\cos\theta_i$。有
$$
       |B_{\theta,\varphi}(w)-B_{\theta,\varphi}(w')|
          \le C E_\infty |e^{X_w}-e^{X_{w'}}| .                   \tag{2}
$$
事实上在未钉的零场自由有限图，记 $S=Q_r\cup\partial Q_{8r}$，$p$ 表相对于 Haar 概率的密度。给定任意 $\theta_{A_r}$，有
$$
        \frac{p(\theta_S\mid\theta_{A_r})}{p(S+)}
              \le \frac{p(S+\mid A_r+)}{p(S+)}\le C .
$$
$+$ 表示所有点取同一零角。首步可先在 $S$ 加任意大的同强场，分别对准所需角表。由[任意角与全正比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)对 Fourier 展开逐项取模，再取硬极限。末步按[两组场的混合压强 (1)](../../lee/phase/angle.md#定理)以两组相对角曲率计费。$S$ 与 $A_r$ 间有固定比例的间隙，将 $S$ 按[曲率分片 (2)](../../lee/series.md#串联与分片)划为有限个小片并用 H 即得一致上界。乘场的指数差并送自由穷竭，即为 (2)。同理 $B_{0,0}(w)\le C E_\infty e^{X_w}$。

## 有号场差的二阶量

选 $2\Delta<q<\alpha$。记 $G$ 为全格点积二点，$\rho_{ij}=(1+|i-j|_\infty)/r$。两份测度的总质量均至多为 $C_\alpha\sqrt E$。对任意 $0<t\le 20$ 有
$$
        a_r^2\sum_{\rho_{ij}\le t} (w_i+w_i')(w_j+w_j')
                                                    \le C_\alpha E t^\alpha .
$$
当 $t<1/r$ 左边为零。其余情形用边长 $\lceil rt\rceil$ 的格块划分。一块只有有界个邻块可出现，乘积按平方和上盖。各份在块内的质量平方和各自受能量控制。由正规变化 $G(i,j)\lesssim_q g_r\rho_{ij}^{-q}$，故
$$
  a_r^2\sum_{\rho_{ij}\le 2t}
          (w_i+w_i')(w_j+w_j')\,G(i,j)/g_r
                       \lesssim_{\alpha,q} E t^{\alpha-q} .         \tag{3}
$$
取 $t=10$ 即得 $G(w,w),G(w',w')\lesssim E$。

其余距离用线性截断 $\chi(\rho_{ij}/t)$，在一以内为零，二以外为一。$0<t\le1$ 时，
$$
         i/r\longmapsto \chi(\rho_{ij}/t) G(i,j)/g_r
$$
的上确界与 Lipschitz 常数均至多 $C_q t^{-q-1}$。确实按[只移动一枚标签的格差 (3)](../winding/slot.md#只移动一枚标签)的普通二点情形，每一步在 $1+|i-j|_\infty\asymp d$ 处的格差为 $O(g_d/d)$。截断本身的格差至多 $1/(rt)$。近于一格的过渡可用有界性，最后只在 $A_r$ 所在固定倍盒内沿格步相加。将这份测试从有限点集等常数延拓并截断，便可在第一变量用 $\epsilon$，第二变量取绝对总质量。合并 (3)，
$$
       G(w-w',w-w')\lesssim E t^{\alpha-q}
                            +\sqrt E\,\epsilon\, t^{-q-1} .
$$
当 $0<\epsilon\le1$ 取 $t=\epsilon^{1/(1+\alpha)}$。$\epsilon=0$ 两份场相同，$\epsilon>1$ 可直接用各自的二阶上界。由 (2)、$|e^x-e^y|\le |x-y|(e^x+e^y)$ 及 Cauchy，
$$
       \|B(w)-B(w')\|_\infty
               \le C_{\alpha,q} e^{C_{\alpha,q} E}
                                    \epsilon^{(\alpha-q)/(2+2\alpha)} .
                                                                    \tag{4}
$$
两份指数的二阶矩各由[同色 Wick](../../os/cluster.md#分量不等式)上盖为 $e^{CE}$，有号差只取二阶矩。

## 角导数与两个读数

对任意固定阶 $k$ 有 $\|B(w)\|_{C^k}\le C_k e^{CE}$。确实按[三组场配对 (7)](../operator/pivot.md#三组场端间没有直配的概率)，除以 $B_{0,0}(w)$ 后的函数为三类直接配偶数 $N,P,Q$ 对应的余弦乘积的平均。导数所需的 $k$ 次矩由三组各自相对于另两组并集的[配偶数指数矩](../../lee/phase/angle.md#路径解释)上盖。每个两组间的曲率在 H 下由固定正比例的间隙统一控制。这一步没有把 $w$ 贴到任何一个硬端。$B_{0,0}(w)$ 用 (2) 后的上界。取 $q$ 足够靠近 $2\Delta$，再取充分大的固定 $k$，将 (4) 与第 $k$ 阶界作差分插值便得 (1) 的第一项。具体对任一单位方向用步长 $b$ 的前 $k$ 个节点作 Taylor 消矩，$m$ 阶导数受 $C_k[b^{-m}\|\cdot\|_\infty+b^{k-m}\|\cdot\|_{C^k}]$ 控制，再作极化。可取 $b=\epsilon^{(\alpha-q)/(k(2+2\alpha))}$ 于 $\epsilon\le1$。

横号连接率的分母是 $B_{\pi/2,\pi/2}(w)+B_{\pi/2,-\pi/2}(w)\ge1$，因横轴同向条件下有 $X_w\mapsto-X_w$ 的对称性。曲率是零角配分的混合二阶导数除以 $B_{0,0}(w)\ge1$，一次导数为零。这两个读数均一致有界，故用已证的 $C^2$ 比较即得 (1) 全式。
