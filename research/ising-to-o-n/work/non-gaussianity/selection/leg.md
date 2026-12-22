# 按单臂损失和轴值选择短偶极

**研究推导，待复核。** 三维临界自由 XY，用[普通单臂](../ratio/arm.md)的 $X_s,g_s,b_s,a_s,q_s,t_s,\tau_s$。本页不设全尺度 Wick 条件。记
$$
      x_i=\log_2 X_{2^i},\qquad z_i=-\log_2\tau_{2^i},\qquad
      Z_i=\min_{0\le v\le i}(z_v+i-v).
$$
$Z$ 的单步增量介于 $-3$ 与一之间，下界由 $P(2^i e_1)$ 不增、$X$ 不减得到。若 $g_{2^j}\asymp a_{2^j}$，由[单臂比较 (3)](../ratio/arm.md#两种端点)有
$$
                    Z_j\le z_j\le Z_j+O(1) .                         \tag{1}
$$
这里只用不要求磁四点亏损的比较，内端任意。

固定 $0<\delta\le1/100$。在大端 $R=2^j$ 假设有固定 $C$ 使每个 $0\le i\le j$ 均有
$$
 \begin{aligned}
       x_j-x_i &\ge (1-\delta)(j-i)-C,\\
       Z_j-Z_i &\le (1-\delta-\delta^2)(j-i)+C,\\
       Z_j-Z_i+x_j-x_i &\le 2.01(j-i)+C .
 \end{aligned}                                                       \tag{2}
$$
则有
$$
   t_R\asymp q_R,\quad g_R\asymp a_R,\qquad
         b_s/b_R\lesssim (R/s)^{3-\delta^2/2}\quad(1\le s\le R).
                                                                      \tag{3}
$$
更重要的是，对每个二进 $1/R\le d\le1$，有二进距离 $h'\ge1$ 使
$$
   \boxed{\qquad
      g_R/g_{h'}\lesssim d,\qquad
      h'/R\lesssim d^{1/(2+\delta)},\qquad
      t_{h'}/q_R\lesssim d^{-0.95}.
   \qquad}                                                           \tag{4}
$$
这里第二个幂小于一。[弱外端的停后小集](../radius/adaptive.md)只要 $h'$ 远小于分离距离即可。原来要求 $h'\le dR$ 的地方另用第一式。

## 两项单臂上界

由 (2) 首行有 $g_R\asymp a_R$，见[舍去内盒](../ratio/record.md#先用普通臂归一)。对 $s=2^i$ 置 $L=j-i,\ \Delta=x_j-x_i$。由 (1) 及 $Z_i\le z_i$，
$$
   \log_2(\tau_s/t_R)
       \le \min\{(1-\delta-\delta^2)L,\ 2.01 L-\Delta\}+O(1).       \tag{5}
$$
第一项给 $P(se_1)/P(Re_1)\lesssim 2^{(3-\delta^2)L}$。按[在实际二荷纪录上取值、再恢复大端](../ratio/record.md#再恢复大端的二荷)，以 $3-\delta^2/2$ 为平滑指数，得 (3)。在 $s=1$ 还有 $1/q_R\lesssim R^{1-\delta-\delta^2}$。

## 先按二点的大小定位

令 $d=2^{-D}$。$D$ 有界时可取 $h'=R$，故设 $D$ 充分大。在 $h\le R$ 中取满足 $g_h\ge c 2^D g_R$ 的最大二进值，$c>0$ 为小固定数。因 $2^D\le R$ 及[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)，可保证一合格，且 $h<R$。下文把 $L,\Delta$ 用于 $s=h$，记 $E=D-L,\ E_+=\max(0,E)$。由 $g_{2h}<c 2^D g_R$、$g_{2h}\gtrsim(R/(2h))g_R$ 及 $g_h/g_R\lesssim 2^{(2+\delta)L}$，
$$
              E\ge-O(1),\qquad h/R\lesssim d^{1/(2+\delta)} .
$$
若 $t_h/q_R\le 2^{0.95D}$，直接取 $h'=h$。否则由 (5) 第二项及 $a_h/g_h\lesssim 2^{3L-\Delta-D}$，
$$
  0.95D\le5.01L-2\Delta-D+O(1),\qquad
  \Delta\le1.53D-2.505E_++O(1).
                                                                    \tag{6}
$$
与 $\Delta\ge0.99 L-O(1)$ 合用给 $E_+\le0.37D$ 于 $D$ 充分大。这时 $h$ 自身可能没有 $g_h\asymp a_h$。

## 再找一个中间的正规端点

对 $0\le u\le L-1$，令 $r=2^{-u}R$，$\Delta(u)=\log_2(X_R/X_r)$，先取整数 $u$。在 $2h$ 以外有 $g_l\lesssim(2h/l) g_{2h}$，按壳求和并用固定倍比较，得
$$
       2^{-\Delta(u)}\lesssim 2^{-\Delta}+2^{E-2u}.
$$
由滑动红外，故在 $0\le u\le\min(L-1,\Delta/2)$ 有
$$
                  2u-E_+-O(1)\le\Delta(u)\le 2u+O(1).             \tag{7}
$$
取区间
$$
      \frac{\Delta-E_+}{2}-0.02D\ \le u\le\
                                \frac{\Delta}{2}-0.01D .
$$
两端向内取整。由 $E_+\le0.37D,\ \Delta\ge0.99 L-O(1),\ \Delta\le2L+O(1)$，此区间包含在 (7) 的范围内。$\Delta(u)$ 从左至右至少增加 $0.02D-O(1)$，所以其中有一步增加至少固定正数。令 $r$ 对应该步较大半径，便有 $g_r\asymp a_r$，由外半壳质量及轴向对数凸性。代入 (5) 第二项和 (7)，得
$$
                  \log_2(t_r/t_R)\le E_++0.01D+O(1).
$$

在 $v\le h$ 的二进值上最大化 $X_v/v^{0.01}$。有 $g_v\asymp a_v$，有界小半径直接调整常数。置 $W=\log_2(R/v)$，则
$$
   0.99W-O(1)\le\log_2(X_R/X_v)\le\Delta+0.01(W-L),
                \qquad W\le\Delta/0.98+O(1).
$$
从 $v$ 跨到 $r$ 只用无条件的[单臂比较 (3)](../ratio/arm.md#两种端点)。于是
$$
 \begin{aligned}
       \log_2(t_v/q_R)
          &\le W-u+E_++0.01D+O(1)\\
          &\le 0.521\Delta+1.5 E_++0.03D+O(1)\\
          &\le 0.91D+O(1).
 \end{aligned}
$$
末步用 (6) 及 $E_+\le0.37D$。故 $h'=v$ 给出 (4)。

## 用在任意弱外端

只要 (2)，[单列准备](../radius/bound.md)及[自选小集 (1)](../radius/adaptive.md)都仍成立。列明指数改变。格点合格性取 $\rho=3-\delta^2/2<3$，最大胞时间与碰撞仍可选充分大固定阶。对体积参数 $d$ 取 (4) 的位移 $h'e_1$，写 $M=g_{h'}$、
$Q=q_R d^{-\chi}$，$\chi=\max(0.95,1-\delta-\delta^2)<1$。则 $g_R/M\lesssim d,\ t_{h'}\lesssim Q$。[外腿补宏观端](../radius/bound.md#外腿接一枚短辅助端)用的三点三角和[坏点体积 (3)](../radius/adaptive.md#已读图仍保有一枚偶极的点)原样成立，前者的辅助宏观胞与本地小腿仍保持正比于 $R$ 的距离。

令分离距离 $l=\lfloor R d^\vartheta\rfloor$，$\vartheta>0$ 按[体积损失的平衡](../radius/adaptive.md#体积损失与辅助腿损失的平衡)取足够小，并取 $\vartheta<1/(2+\delta)$。于是 $h'\ll l$，$A=g_R(R/l)^{2\rho}$ 仍有 $A/M\lesssim d(R/l)^{2\rho}$，这正是[跨中心三种上界](../ratio/wide.md#变更本地腿)及辅助偶极归纳所需的距离及分母条件。二荷只跨中心时用 (3)，一根本地腿用 $t_{h'}\lesssim Q$。最后 $d\asymp1/R$ 的无偶极版用 (5) 已给的 $1/q_R\lesssim R^\chi$。余下的分层均不改变。
