# 三荷壳的逐尺度卷积下界与三半端点的振幅

**研究推导，待复核。** 三维零场自由 XY 取 $\beta_\chi$，假设非零全格距磁场极限，不先假设共形。沿用[真二荷](harmonic.md)的 $g_R,b_R,q,y=D_2$，$1<q<y\le3/2$。记
$$
       \gamma_R=\frac{\sqrt{k_3(R)g_R}}{b_R^2},\qquad
       W_R=R^3 b_R^2,\qquad V_R=W_R\gamma_R .
$$
半径求和均为正整数二进半径。只在各固定倍上比较 $g_R,b_R$，不要求 $k_3$ 倍增。

## 结论

有 $c,C>0$，使对充分大的每个二进半径 $R$，
$$
 \boxed{\quad
  1\le C\sum_{t\ge1}
       \min\{(t/R)^c,(R/t)^c\}\, V_t .
  \quad}                                                           \tag{1}
$$
实际在 $t\ge R$ 的部分可取任一 $c<2q$，在 $t\le R$ 可取任一 $c<y$。作为推论，加上磁场共形律时，
$$
        \boxed{\qquad R^3 k_2(R)\longrightarrow\infty .\qquad}       \tag{2}
$$
这里 $R$ 可取任意整数。该结论仍允许 $y=3/2$ 时有发散的慢变因子。

## 一近两远

写 $o=0$，
$$
       H(v,z)=C(2o-v-z),\qquad
                    T_u(v,z)=C(3o-u-v-z).
$$
对 $|u|\asymp r\le R$，$|v|,|z|\asymp R$，有
$$
 T_u(v,z)\lesssim b_r b_R g_R
                 \sum_{r\le t\le R}\gamma_{t^-},                  \tag{3}
$$
其中 $t^-=1\vee (t/2^b)$，$b$ 为足够大的固定整数。$u=o$ 时也成立，取 $r=1$。

确实用[差向开迹交换](../../large-charge/dipole.md#输入和交换)，在 $T_u(v,z),H(p,p')$ 中倒读到 $u$ 的迹，
$$
 \begin{split}
   T_u(v,z) H(p,p')\le{}& H(v,z) T_u(p,p')\\
          &+C(3o-v-z-p)H(u,p')
             +C(3o-v-z-p')H(u,p).
 \end{split}
$$
取相邻二进尺度 $t,t/2$，上一尺度用 $v=t e_1,z=2t e_1$，下一尺度用 $p=(t/2)e_1,p'=t e_1$。分母 $H(v,z),H(p,p')\gtrsim b_t g_t$，见[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)。每个三荷误差用[共同方向 (1)](../virial/third.md#三枚方向任意的负腿)至多 $C\gamma_{t^-} b_t^2 g_t$，而 $H(u,p),H(u,p')\lesssim b_r g_t$，由[近腿界](../../embedding/association/residence-power.md#结论)。于是
$$
       \frac{T_u(v,z)}{H(v,z)}\le
          \frac{T_u(p,p')}{H(p,p')}+C b_r\gamma_{t^-}.
$$
从最内尺度 $r$ 时 $T_u(p,p')\lesssim\gamma_{r^-} b_r^2g_r$ 向外逐次代入。第一步若 $u=o$，只用半径一的常数界。最外层把 $v,z$ 换为指定两点，只用 $H(v,z)\lesssim b_R g_R$，不在此除以它。得 (3)。这个方向的望远镜保留了最近的一枚端。[另一方向 (4)](../virial/third.md#有限远端的望远镜)保留最远的一枚端。

## 异根损失的三个区域

取 $x=R e_1,y'=-R e_1,z=[\epsilon R e_2]$，$\epsilon>0$ 充分小固定。由[有限异根损失 (3)](../../embedding/association/third-peak.md#有限异根损失)和[普通裂腿 (3)](history.md#结论)，
$$
              g_R^2\lesssim\sum_w G(x-w)C(3w-o-z-y').
$$
确实 $G(x)G(y'-z)\gtrsim g_R^2$，而 $C(o+z-x-y')$ 付 $C g_R^2 \kappa_R/\kappa_{\epsilon R}$，可按 $\epsilon^\alpha$ 吸收。以下都已除以 $g_R^2$。

* 在 $|w|\asymp t\ge4R$，三负腿均距 $w$ 与 $t$ 同阶。用[三荷上界](../virial/third.md#三枚方向任意的负腿)，该壳至多 $C V_{t^-}(g_t/g_R)^2$。
* 在 $|w|<4R$ 且距三负腿均不少于 $\epsilon R/8$，同一上界和 $\sum G(x-w)\lesssim R^3 g_R$ 给出 $C V_{R^-}$。近 $x$ 的奇项已包括在内。
* 余区中设一负腿距 $w$ 加一与 $r$ 同阶，则 $G(x-w)\lesssim g_R$。把原点移到 $w$ 用 (3)，换序后总和至多
  $$
      C\sum_{t\le R} b_R\gamma_{t^-}\sum_{r\le t}r^3 b_r
           \lesssim \sum_{t\le R} V_{t^-}\, b_R/b_t .
  $$
  这里只用 $3-y>0$ 及固定倍率下 $b$ 的比较。

据 $g,b$ 分别有正规变化指数 $-q,-y$，吸收 $t^-$ 的固定下移即得 (1)。现在加共形律。若 $y<3/2$，(2) 由正规变化立即得到。若 $y=3/2$，$W_R$ 慢变，故 $W_t/W_R\lesssim\max\{t/R,R/t\}^{c/2}$。在 (1) 除以 $W_R$，再用[无三荷等号投影](equality.md#结论)的 $\gamma_t\to0$，即有 $1/W_R\to0$。由慢变传到任意整数半径，这证明了 (2)。
