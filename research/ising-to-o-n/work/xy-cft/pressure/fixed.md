# 普通桥在指定的中间点出现后，邻域占据有二荷单位的幂次下尾

**研究推导，待复核。** 取[普通桥分数阶](mass.md)的三维最近邻临界自由 XY、非零全格距磁场极限与记号。$a,b$ 为两端，$x$ 为另一枚确定格点。假设
$$
           R\le |a-x|_\infty,|b-x|_\infty\le C_0 R .
$$
两端之间的距离无需下界，两端也允许重合。取 $P_s(x)$ 为 $Q_s(x)$ 本身或其中通过 $x$ 的一张坐标面，$k=3$ 或 $2$。定义
$$
         D_s=\sum_{i\in P_s(x)}T_i,\qquad
           N_s=\sum_{i\in P_s(x)}I_i,\qquad \Lambda_s=s^k b_s .
$$
这里 $T_i$ 是实际时间，$I_i$ 是访问指示。对 $1\le s\le R/100$ 有统一 $C,c>0$，使
$$
 \boxed{\begin{aligned}
   \int T_x \mathbf1_{\{D_s\le t\Lambda_s\}}\,d\mu_{ab}
           &\le C g_R b_R\, t^c,\\
   \mu_{ab}\{I_x=1,\ N_s\le t\Lambda_s\}
           &\le C g_R b_R\, t^c
                      \qquad(0<t\le1).
 \end{aligned}}                                                     \tag{1}
$$
因而当 $|a-b|_\infty\ge c_0R$ 时，两式都是相对下尾。事实上[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)给 $H_{ab}(x)\gtrsim g_R b_R$，两份标记质量分别为 $H_{ab}(x)/2,H_{ab}(x)$。只计不同点时，对到达条件归一不再用额外时间权。

核心是将固定 $x$ 换成一个小窗的平均。为使移动之后的另一侧仍有相同幂次，在四腿换位中把辅助点选在二荷 $x$ 的近旁，用三枚同号腿的额外增益。所需的余图二点下界只对实际删除过程取平均。

## 在削弱图中换远端

在零场任意平方振幅 $0\le q\le1$ 的图中，$C^q$ 表带振幅的复荷矩，$G^q(i,j)=C^q(i-j)$，$H^q_{ab}(x)=C^q(2x-a-b)$。同点异号也先保留各枚振幅。有
$$
 \begin{aligned}
   &|H^q_{ab}(x)G^q(a',w)-H^q_{a'b}(x)G^q(a,w)|\\
   &\hspace{12mm}\le C^q(2x+w-a-a'-b)+H^q_{aa'}(x)G^q(w,b).
 \end{aligned}                                                       \tag{2}
$$
按[双定向换位](spectator.md#有限图的行列式)，两份物理荷分别取 $2x-a-b,w-a'$ 与 $2x-a'-b,w-a$。差方向净荷为 $2x+a'-a-b-w$ 或 $2x+a-a'-b-w$。若 $a,a'$ 直接互配，反向相消。其余项中正端 $a'$ 或 $a$ 只能接到 $w$ 或 $b$，按配偶反向这段，再去掉输出的配偶限制即得 (2)。这里没有开放场端，故无其它项。

设 $1\le r\ll R$、$|a-a'|_\infty\le r$。取
$$
              \ell=\lfloor\sqrt{rR}\rfloor,\qquad w=x+\ell e_1 .
$$
由 Ginibre 恢复全格后，(2) 右侧至多为
$$
         C g_R^2 b_R
                 \left[\frac{d_R}{d_\ell}+\frac{d_R}{d_r}\right].
                                                                    \tag{3}
$$

确实第一项按[共同负源的三荷估计](mass.md#在原测度保留一条配对)取 $Z_\omega=(z_a+z_{a'}+z_b)/g_R$，负腿距离都与 $R$ 可比。$c(x)\gtrsim1$、$c(x,x)\lesssim d_R$、$c(x,w)\lesssim d_R/d_\ell$，故 $c(x,x,w)\lesssim d_R^2/d_\ell$。第二项由[两侧裂腿 (3)](../pole/history.md#结论)，$H_{aa'}(x)\lesssim b_R^2/d_r$，且 $G(w,b)\lesssim g_R$。这些上界都允许负标签重合。两端原距离范围仅要求固定倍数，所以也可分别移动 $a,b$ 一次。

## 在标记盒内给任何非负剂量

令 $v_i\ge0$ 仅支于 $Q_r(x)$。按[实际时间删路](../../non-gaussianity/traceaxis/active.md#时间衰减)在有限自由盒中取随机末表 $q$。有
$$
 \begin{split}
         \mathbb E H^q_{ab}(x)&=2\int T_x e^{-v\cdot T}\,d\mu_{ab},\\
   G(a',w)-\mathbb E G^q(a',w)&\le
                 \mu_{a'w}\{\text{触及 }Q_r(x)\}.
 \end{split}
$$
这里 $G,\mu$ 暂为该盒的未削弱读数。由[任意两侧距离的小盒命中 (3)](../drift/relay.md#不同距离两端的乘积)，在自由穷竭的上极限，
$$
    \mu_{a'w}\{\text{触及 }Q_r(x)\}
       \ \lesssim\ r\sqrt{\frac{g_\ell g_R}{\ell R}}
       \ \le C g_R(r/R)^{\tau}
$$
对某一 $\tau>0$。末式取 $2\Delta<p<3$，用 $g_\ell/g_R\lesssim(R/\ell)^p$，可取 $\tau<(3-p)/4$。$\ell\ge32(r+1)$ 等条件均可先由 $r/R$ 足够小保证。

由于 $H^q_{ab}(x)\lesssim g_R b_R$，以初始 $G(a',w)$ 代替 (2) 左边第一项的 $G^q(a',w)$，平均增加的量至多为 $C g_R^2 b_R(r/R)^\tau$。另一项的 $G^q$ 直接由全格二点上界。取
$$
                J(a,b;v)=\int T_x e^{-v\cdot T}\,d\mu_{ab}
$$
为穷竭后的读数。$G(a',w)\gtrsim g_R$，故由 (2)–(3)，若
$0<\delta<\min\{\tau,(D_2-2\Delta)/2\}$，则
$$
    J(a,b;v)\le C J(a',b;v)+C g_R b_R (r/R)^\delta .
                                                                    \tag{4}
$$
在有限盒中先作上述估计，再按[普通桥紧性](../drift/image.md#不损失的方向)送全格。$v$ 在固定有限位置任意大，路径权总受一控制。在 $r/R$ 大于固定小数时，(4) 直接由总量上界成立。整个比较不要求 $G^q(a',w)$ 在每张余图都大。

## 移动后按盒求和

先取 $t\Lambda_s\ge1$。固定 $\rho>k-D_2$ 与
$0<\lambda<\min(1/k,1/(2\rho))$，令
$$
         r=\lfloor s t^\lambda\rfloor,\qquad
                  v=\mathbf1_{P_r(x)}/(t\Lambda_s).
$$
因为 $t\ge s^{-k}$，$s$ 充分大时可要求 $r$ 超过任意预设常数。左边所求第一式至多为 $e J(a,b;v)$。对任意平行于 $P_s$ 的格向量 $h$，$|h|_\infty\le r/8$，由 (4) 两次可用 $J(a+h,b+h;v)$ 代替右边的 $J$，只多常数及 $C g_R b_R(r/R)^\delta$。

将整个桥平移 $-h$，标记移到 $x-h$，剂量区域变成 $P_r(x-h)$。它总包含 $P'=P_{\lfloor r/4\rfloor}(x)$。记 $D'$ 为 $P'$ 上的总时间。对 $h$ 平均，
$$
     \operatorname{Av}_h J(a+h,b+h;v)
          \le C r^{-k}\int D' e^{-D'/(t\Lambda_s)}\,d\mu_{ab}.
$$
取 $k/(k+\alpha)<p<1$，$0<\alpha<D_2-2\Delta$。按[小窗分数阶 (1)](mass.md#窗与端距)，以 $r$ 作该文窗尺度有
$$
 \begin{aligned}
      r^{-k}\int D' e^{-D'/(t\Lambda_s)}\,d\mu_{ab}
        &\le C r^{-k}(t\Lambda_s)^{1-p}
                  \frac{g_R b_R}{b_r}(r^k b_r)^p\\
        &\le C g_R b_R [t(s/r)^\rho]^{1-p}.
 \end{aligned}
$$
这一步允许任意慢地放大端距比 $R/r$。由 $r/R\le t^\lambda$，两误差各给一个固定正幂。故在 $t\Lambda_s\ge1$ 时第一式成立。给定步列时在已访问位置 $x$ 的条件时间均值有绝对正下界，而 $D_s\le N_s$，于是第二式也成立，$t\Lambda_s<1$ 时该事件为空。

最后对 $t\Lambda_s<1$，由[一点上的均匀时间](localtime.md#一枚普通点上的排列)，第一式左侧至多为 $C g_R b_R(t\Lambda_s)^2$。若 $\Lambda_s\ge1$，还可在 $t=1/\Lambda_s$ 用前一步，得 $C g_R b_R\Lambda_s^{-c}$，取两个上界的小者并缩小 $c$ 即得 (1)。若 $\Lambda_s<1$，第一项已足够。顺便，在第一式去掉 $T_x$ 改用 $I_x$，按 $T_x\le t^{c/2}$ 与否分开，仍有指数 $c/2$ 的结论。
