# 任意半径的相对四腿与有效荷比

**研究推导，待复核。** 取[四腿尺度比](signal.md)的三维临界自由 XY、$A,\Theta,r,G,C,H$。按[全部过去的点裂](../axis/scale.md)采用有界对数损失的末端。具体地，选固定 $M_0$ 充分大，把非高斯纪录集缩为
$$
       \mathcal E_*=\{j\in\mathcal E:H_{2^j}\le M_0\},\qquad
       \Lambda_t=2^{\gamma\#\{j\in\mathcal E_*:2^j\le t\}}.
$$
此页及后续的 $\Lambda$ 用这一选择。由[对数方向损失 (3)](signal.md#实际两个方向的版本)，$\mathcal E_*$ 仍有正下密度。令
$$
       l_t=\max(1,t/H_t^2),\qquad
       \widetilde\Theta_t=\Theta_{l_t}.
$$
$A,\Theta,\Lambda$ 在实半径上一律向下取到二幂，$H_t$ 按原级数取值。

## 半径与真荷

若 $s\le t$，则
$$
 \begin{gathered}
   (t/s)^{1/2}\lesssim l_t/l_s\lesssim (t/s)^{3/2},\qquad
   \Lambda_{l_t}\asymp\Lambda_t,\qquad \Lambda_t\gtrsim t^\delta,\\
   \widetilde\Theta_t/\widetilde\Theta_s
                      \gtrsim(\Lambda_t/\Lambda_s)^4,\qquad
      1\le\Theta_t/\widetilde\Theta_t\lesssim H_t^{2(\rho-1)}.
 \end{gathered}                                                       \tag{1}
$$
第一式用 $H_t/H_s,H_s/H_t\lesssim(t/s)^{1/4}$ 以及 $H_s\lesssim\log(2+s)$。若 $k=2^j\le t$ 且 $j\in\mathcal E_*$，则 $l_t\gtrsim\sqrt{tk}$。取最后一个这样的 $k$ 得第二式。余下用[尺度比 (1)](signal.md)及[定向荷比 (1)](ratio.md)。

给定 $p,q,a,b$，记 $d=r(p,q),u=r(a,b)$，$t$ 是两对 $\{p,q\}$ 与 $\{a,b\}$ 之间的最短 $r$ 距离。令
$$
   \Psi(d,t)=
     \begin{cases}
        \min(1,\Lambda_d/\Lambda_t),&d>1,\\
        1/\widetilde\Theta_t,&d=1 .
     \end{cases}
$$
对全部点位有
$$
   \boxed{\quad C(p+q-a-b)\lesssim
           \Psi(d,t)\Psi(u,t)(G_{pa}G_{qb}+G_{pb}G_{qa}).\quad}      \tag{2}
$$
这里的右侧是实际方向的二点值。相较[原来的相对四腿 (6)](signal.md#实际两个方向的版本)，不再对每张表收取 $H_t$ 的幂次。只有同点荷比用了局部的有效半径。

若 $r(x,y)\ge c t$，则
$$
      \frac{P(x-y)+\sqrt{K(x-y)}}{G_{xy}}
                    \lesssim_c 1/\widetilde\Theta_t,
$$
由[定向两端 (2)](ratio.md)及 (1)，$P$ 为普通无限臂一访，$K$ 为二荷二点。该腿的一端移动至多 $c' l_t$ 时 $G$ 仍可比，用[相对梯度 (1)](../../large-charge/relativegradient.md)，$c'$ 足够小。两正腿都重合或两负腿都重合时，这两项输入给出对应的 $1/\widetilde\Theta_t$，用[无限臂三角](../drift/cone.md#小锥和两端)及两边同时重合时的 $K$ 即可。

若 $d>1$ 且 $\Delta=\Lambda_t/\Lambda_d$ 足够大，选首个 $k\ge d$ 的 $\mathcal E_*$ 半径。则
$$
      k/l_t\lesssim\Delta^{-1/\gamma},\qquad
          \Theta_k/\widetilde\Theta_t\lesssim\Delta^{-4}.
$$
所以[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)在 $k$ 处可用，给
$$
         C(p+q-a-b)\lesssim
                \Theta_k\big(C(2p-a-b)+C(2q-a-b)\big).
$$
若另一对也须裂腿，按同理再做一次，仍用原先的 $t$。两次合并都只将某一端移到该对的另一端，所用实际二点值始终可比。每一枚合并的费用与相应重合端的增益相乘至多 $C/\Delta$。若两侧皆无需增益，用 Wick 即可。这证明 (2)。

## 分离的两点与辅助端

若 $s(x)=1+|x|_\infty$，$s(x)\le s(y)$，且 $\Lambda_y/\Lambda_x$ 充分大，点下标用其半径，则
$$
                        G_{xy}\asymp G_{0y}.                       \tag{3}
$$
事实上 (1) 保证 $s(x)/l_{s(y)}\lesssim(\Lambda_x/\Lambda_y)^{1/\gamma}$，故用相对梯度。这不要求 $G_{0y}$ 与 $A_y$ 可比。

给定 $c>0$，固定小的 $\epsilon>0$。在充分大的任意半径 $R=s(u)$，可选同半径的 $v$，距离 $d_0=|v-u|_\infty\le cR/8$，使
$$
   W=G_{uv}\gtrsim \epsilon^{-1} A_{l_R},\qquad
      \Theta_{d_0}\gtrsim_{\epsilon,c}\widetilde\Theta_R,\qquad
      G_{xv}\asymp G_{xu}\quad(r(x,u)\ge cR).
                                                                    \tag{4}
$$
这里 $W$ 下界的常数可预先取得任意大。取 $m$ 为不超过 $c'\epsilon l_R$ 的最大二幂，$c'$ 固定充分小，$d_0$ 取达到 $A_m$ 的二进半径。于是
$$
          W=g(d_0)\asymp a_{d_0}\ge A_m
                   \gtrsim(c'\epsilon)^{-1} A_{l_R}.
$$
用[实际辅助端 (2)](local.md#可调的辅助端)的同一比较，$\Theta_{d_0}\asymp\Theta_m$。沿非最大坐标的一根轴移动，保持半径不变，得到 (4)。

设 $r(x,u),r(y,u)\ge cR$，$l=\min(s(x),s(y)),h=\max(s(x),s(y))$，则
$$
     \boxed{\quad
     \frac{G_{xu}G_{vy}}{G_{xy}W}
       \lesssim_c \epsilon
         \min(1,\Lambda_R/\Lambda_l,\Lambda_h/\Lambda_R)^2 .
     \quad}                                                         \tag{5}
$$
首先两端距 $u$ 都至少 $c''\max(R,l)$，由三角不等式及假设。用[双迹平均 (1)](local.md)中 $a_{\lfloor c'''\,l_{\max(R,l)}\rfloor}$ 的版本（至少取一），再用 (4) 和滑动红外，得左侧
$$
        \lesssim_c \epsilon A_{l_{\max(R,l)}}/A_{l_R}
                 \lesssim_c\epsilon\min(1,(R/l)^{1/2}).
$$
这已足以处理 $\Lambda_R/\Lambda_h$ 有界的情形。否则选首个 $\mathcal E_*$ 半径 $k\ge h$，则 $\Lambda_k\lesssim\Lambda_h,\ k/R\lesssim(\Lambda_h/\Lambda_R)^{1/\gamma}$。虽然 $h$ 无任何纪录要求，轴值位置比较仍给
$$
               G_{xy}\gtrsim A_k ,
$$
因为两端距至多 $2k$，$k$ 有[普通历史 (1)](slope.md)。又 $G_{xu},G_{vy}\lesssim_c A_R$，得左侧 $\lesssim_c\epsilon A_R/A_k\lesssim_c\epsilon k/R$。由 $\gamma<1/8$，两种情形都给 (5)。

若 $r(x,u)\ge cR$，则
$$
             C(x+v-2u)\lesssim_{\epsilon,c}
                         G_{xu} W/\widetilde\Theta_R .             \tag{6}
$$
对 $x-u$ 用上面的定向两端，对 $v-u$ 用 $P(v-u)\lesssim B_{d_0}\asymp W/\Theta_{d_0}$，再用无限臂三角。此处 $d_0$ 可以远小于 $R$。用 $d_0$ 上达到普通包络的性质即可，无须假定 $H_{d_0}$ 有界。
