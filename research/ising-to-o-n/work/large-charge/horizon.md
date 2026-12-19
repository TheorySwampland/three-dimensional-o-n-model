# 在指数长度之前截断零场输入

继续用[长度比较](length.md)的三维临界自由态记号。$m=m_T(h)$ 为正场横向质量，$\xi$ 为二阶矩长度，$J=\lceil 1/m\rceil$，$w=1/(m\xi)$，$A=1+\chi m$，$Q=hM\xi^3$。令
$$
 D_\alpha(l)=1+\max_{1\le k\le 2l} k^{2-\alpha}G(ke_1)
 \qquad(1/2\le\alpha<1)
$$
只涉及零场全格自由态。以下先固定 $h>0$，以此时的 $J$ 选择 $l$，无须控制 $2l$ 以后的最大值。

## 尺度可选的估计

对充分小的 $h>0$ 以及任意 $1\le l\le J$，记 $D=D_\alpha(l)$，则
$$
 \boxed{\qquad
 w\le C_\alpha\left[D^2 l^{2\alpha-1} L_\alpha(J)
        +\left(D^2J l^{2\alpha-2}\log(2J)\right)^{1/3}\right],
 \quad
 L_\alpha(J)=
 \begin{cases}
  \log(2J),&\alpha=1/2,\\
  1,&1/2<\alpha<1 .
 \end{cases}
 \qquad}                                                            \tag{1}
$$
常数不依赖 $l,J,D$，可依赖 $\alpha$。在纪录上取 $m=c_*/R$，右侧乘 $C Q(h)$ 就是 $\mathcal T_R$ 的上界。这里有意允许任意慢发散的 $D$ 和 $Q$。

例如固定 $1/2<\alpha<1$，取 $l=\lfloor(J\log(2J))^{1/(4\alpha-1)}\rfloor$，对充分大的 $J$ 有 $l=o(J)$，由 (1) 得
$$
 w\le C_\alpha D_\alpha(l)^2
                  (J\log(2J))^{(2\alpha-1)/(4\alpha-1)}.                \tag{2}
$$
另一个选择是 $\alpha=1/2$，取 $l=\lfloor J/\log^2(2J)\rfloor$，得到 $w\le C D_{1/2}(l)^2\log(2J)$。所以[长度比较 (4)](length.md)的对数估计，对于给定的 $J$，只需距原点 $O(J/\log^2 J)$ 以内的点积满足相应上界，并在相应场值测量 $Q$。

## 按访问量分界

先处理 $l\le \xi$。由[滑动红外界](../infrared/scale.md)和坐标反射，
$$
 G(x)\le C D l^{\alpha-1}/|x| \quad(|x|\ge l),\qquad
 \chi\le C D l^{\alpha-1}\xi^2,\quad
 A\le C D l^{\alpha-1} J/w^2 .                                        \tag{3}
$$
第二式在半径 $5\xi$ 的立方体保留至少一半横向行和，用 $2K_h\le G$。内区和至多 $C D l^{1+\alpha}$，外区用首式。第三式用了 $\chi m\ge c$。

在[整层删减](length.md)的证明中，改在距离 $l$ 拆开历史，最远仍用 $J^2$ 贴片及 $U_0\ge J^6$。在球外、首达层之前 $J$ 层的势条件均值至多
$C A D l^{\alpha-1}\log(2J)$，由 (3) 和每层条件均值上界 $C A$ 即得。从深度 $J$ 到 $U_0$ 的二进带均值和也至多此数，因为
$$
 D l^{\alpha-1}\sum_{U=J,2J,\ldots<U_0}
       U^{-1}\chi[mU+\log(2+A)]\le C A D l^{\alpha-1}\log(2J).
$$

距离 $l$ 内的条件均值在 $\alpha=1/2$ 时直接用[有序访问的指数矩 (3)](selfrepel.md)，得到 $C D^2\log(2J)$，用到 $A\le C J$。若 $1/2<\alpha<1$，选定整数 $p$ 使 $2\alpha-1-\alpha/p>0$。记 $i$ 为首达点，$z_n$ 为首达前的位置，$\ell_n$ 为当前磁化除以 $M$。在半径 $t\le l$ 的球中，[加权访问 (2)](../lee/moment.md)给
$$
 \mathbb E\left[\sum_{n<\tau,\ |z_n-i|\le t}\ell_n\mid E\right]
 \le C_p X_{2t}^{1-1/p}(A t)^{1/p}
 \le C_{\alpha,p} (D t^{1+\alpha})^{1-1/p}(A t)^{1/p}.
$$
这里 $X_s=\sum_{|x|\le s}G(x)$。取 $t=l,\lfloor l/2\rfloor,\ldots,1$，在 $t/2<|z_n-i|\le t$ 乘以 $C D t^{-2+\alpha}$。最后一个壳可含距离一，距离零在首达前不出现。所得几何级数至多
$$
 C_\alpha D^2 l^{2\alpha-1}
       (A/(D l^\alpha))^{1/p}
 \le C_\alpha[D^2 l^{2\alpha-1}+ A D l^{\alpha-1}].
$$
这一步只用了截至 $2l$ 的原始上界。其后全用 (3) 传递。

由同一非负鞅最大不等式和逐步删减，再用整层和至少 $c\chi/\xi$，得到
$$
 w\le C_\alpha\left[D^2 l^{2\alpha-1}L_\alpha(J)
                        + A D l^{\alpha-1}\log(2J)\right].
$$
将 (3) 末式代入。若第一项不足左边的一半，则把第二项中的 $w^{-2}$ 移到左侧，得 (1) 中的三次根。对 $l>\xi$，先在 $l_0=\lfloor\xi\rfloor$ 应用 (1)。有 $D_\alpha(l_0)\le D$，第一项已符合要求，第二项至多
$C(D^2 w l^{2\alpha-1}\log(2J))^{1/3}$。如果后者占主导，则 $w\le C D l^{\alpha-1/2}\sqrt{\log(2J)}$。在 $\alpha=1/2$ 时这已足够。在 $\alpha>1/2$ 时，由 $J\le C\xi^2\le C l^2$，$\sqrt{\log(2J)}\le C_\alpha l^{\alpha-1/2}$，故也被第一项吸收。这就证明对所有 $l$ 的一致性。

## 全距离上界时的幂次

若另知 $D_*=\sup_l D_\alpha(l)<\infty$，$1/2<\alpha<1$，可以省去远区滑动损失。此时有更强的
$$
 \boxed{\quad
 w\le C_{\alpha,D_*} J^\theta,\qquad
 \theta=\frac{\alpha(2\alpha-1)}{2\alpha^2+2\alpha-1} .
 \quad}                                                             \tag{4}
$$
事实上[全距离加权访问 (4)](../lee/moment.md)给
$\chi/\xi\le C\sum_{x_1=0}K_h(x)\le C_{\alpha,D_*} A^{3-1/\alpha}$，故
$w\le C A^{2-1/\alpha}$。此时直接求和得 $\chi\le C \xi^{1+\alpha}$，所以 $A\le C J^\alpha/w^{1+\alpha}$。代入并解出 $w$ 得 (4)。

若还假设 $\sup_{0<h<h_0}Q(h)<\infty$，则
$$
 \mathcal T_R\le C R^\theta,\qquad
 g_{\beta_\chi}(\mu)\le C|\mu|^{3-\theta},\qquad
 E_q(R)\ge c|q|\left(\frac{|q|}{|B_R|}\right)^{1/(2-\theta)}
              \quad(1\le|q|\le |B_R|).
$$
直接在[长度比较 (2)](length.md)及其压强版本取 $m=c_*/R,2|\mu|$，再取 $|\mu|=c_0(|q|/|B_R|)^{1/(2-\theta)}$ 即可。压强界只在零附近使用。作为比较，在同样的点积假设和 $Q$ 假设下，[固定阶插值 (7)](order.md)取 $p=2,\eta=1-\alpha$ 给 $R^{\alpha/(3+\alpha)}\log^2(2R)$，其证明在 $p=2$ 仍适用。$1/2<\alpha<2/3$ 时 (4) 给出的刚度幂更小。所有临界输入和自由边界极限与[长度比较](length.md)相同。(1) 本身没有假设幂律，实际的 $D_\alpha(l)$ 可以随 $l$ 增长，尚无足够控制来闭合刚度上界。
