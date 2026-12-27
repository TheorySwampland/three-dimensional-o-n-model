# 一条轨道上的两枚真空坐标同时支配正反方向

**研究推导，待复核。** 在[单轨道的保正转移](orbit.md)上固定 $O,d,S,T,L,b$。以 $p_r$ 表全格在 $S_r$ 上的边缘，$u_r$ 为四倍自由盒壁边缘相对 $p_r$ 的密度。以下使用对偶空间
$$
  E_t=L^1(u_r\,dp_r),\qquad
  E_t^*=\{G:\|G\|_*=\|G/u_r\|_\infty<\infty\},\qquad
         \langle G,X\rangle=p(GX),\quad r=e^t .
$$
由[正向删边](../smoothing/box.md#定理)，$u_r\ge c$，所以有界函数在两端的范数都受共同倍的上确界控制。$A_t^*G=L^d E_p[F_{t+\log S}G\mid S_r]$，这里 $G$ 在 $S_{Lr}$ 上，转置只用真边缘。记
$$
   w_t=W_O(t)e,\qquad l_t^e=e^{\mathsf T}l_t,
                 \qquad l_t^e w_t=1 .
$$
先按 $\Gamma$ 不变实部计算，$A_t$ 在该部的主项就是 $w_{t+b}l_t^e$。记 $B_{s,t}$ 为从 $t$ 到 $s=t+nb$ 的 $n$ 次正转移，$B_{t,t}=1$。

## 两个实际坐标

给定任意小的 $\eta>0$，可先将[单步 (1)](orbit.md#结论)的精度 $\epsilon$ 取得足够好。令 $N=\lfloor c_0 M(t)\rfloor$，$M=m_I(t)$，$c_0>0$ 固定充分小。在真实同一段上定义
$$
 \begin{aligned}
      a_{s,t}&=l_s^e B_{s,t} w_t ,\\
      r_O^+(t)&=\frac{l_{t+Nb}^e B_{t+Nb,t}1}{a_{t+Nb,t}},\\
      r_O^-(t)&=\frac{p(B_{t,t-Nb}w_{t-Nb})}{a_{t,t-Nb}} .
 \end{aligned}                                                       \tag{1}
$$
正向把一送到远处的正底行，反向从一份正底列读到全格真空。两个式子的分母都严格正；用实际矩表读取时分母不要求统一远离零。

对某个 $c>0$，在选定的共同邻域和门槛内有
$$
 \boxed{\begin{aligned}
          -C e^{-c M}\le r_O^\pm(t)&\le C,\\
     |l_t X|&\le\eta m_r(X)+
                  C\big(|r_O^+(t)|+e^{-c M}\big)\|X\|_\infty,\\
     |W_O(t)^*G|&\le\eta \|G\|_*+
                  C\big(|r_O^-(t)|+e^{-c M}\big)\|G\|_\infty .
 \end{aligned}}                                                       \tag{2}
$$
这里 $l_t X$ 与 $W_O(t)^*G$ 都是**整条轨道**的向量，$X,G$ 可为任意实有界函数，不要求非负或对称。每个 $r_O^\pm$ 只是一枚实数。在 $P$ 附近成立的全部这些估计都允许平移中心。

此外有 $\theta>0$ 使
$$
             |r_O^\pm(t)|
                   \le C\{\Delta(t)^\theta+e^{-c M}\}.              \tag{3}
$$
用[同格的非中性表](offset.md)时取包含本页所需有限带的同一张表。下面证明 (2) 中对坐标本身为一次的估计。(3) 不声称有相同指数。

## 一维主项的两向乘积

在 $\Gamma$ 不变部，记一段长 $n$ 的空间为 $E_i$，单位列行 $w_i,l_i$ 分别代入上文 $w_{t_i},l_{t_i}^e$。它们的范数至多 $K$，$K$ 在取精度前固定。所用算子有
$$
       A_i=w_{i+1}l_i+R_i,\qquad \|R_i\|\le\epsilon .
$$
反向使用时，空间依次换为对偶空间，$w,l$ 换为 $l^*,w^*$，算子用转置，记号照旧。两种空间都是以几乎处处为序的 Banach 格，实正部仍在不变空间内。

置 $v_0=w_0$，$a_i=l_{i+1}A_i v_i$，$v_{i+1}=A_i v_i/a_i$。归纳立得
$$
        \|v_i-w_i\|\le C_K\epsilon,\qquad
              |a_i-1|\le C_K\epsilon.
$$
确实 $\|v_i\|\le2K$ 时 $l_iv_i=1$，第一项主输出正好是 $w_{i+1}$。故两向皆有
$$
            (1-C_K\epsilon)^n\le
                  a_{s,t}=\prod_{i=0}^{n-1}a_i
                                      \le(1+C_K\epsilon)^n .         \tag{4}
$$
反向时分母按真配对转置，确实是同一个数。

令 $Y_i=A_{i-1}\cdots A_0 X$，$c_i=l_iY_i$，$h_i=Y_i-c_i v_i$。则
$$
   h_{i+1}=(1-v_{i+1}l_{i+1})R_i h_i,\qquad
                   c_{i+1}=a_i c_i+l_{i+1}R_i h_i.
$$
取 $0<\kappa=C_K'\epsilon<1/4$，吸收分母 (4)，得到
$$
 \begin{aligned}
   \Lambda_n X&=c_n/(a_0\cdots a_{n-1}),\\
   \|\Lambda_n-l_0\|&\le C_K\epsilon,\qquad
        \|\Lambda_{n+k}-\Lambda_n\|\le C_K\kappa^n,\\
   \left\|\frac{Y_n}{a_0\cdots a_{n-1}}-v_n\Lambda_n X\right\|
                                    &\le C_K\kappa^n\|X\|.
 \end{aligned}                                                       \tag{5}
$$
第二行最后一式用于同一起点、同一方向的延长，$\Lambda_0=l_0$。

## 几乎处处的正性

$w_i$ 及 $l_i^*$ 各自到本端的非负锥距离可同时使充分小。对 $w_i$ 用[非负正底制备](../fixed/bright.md#各个物理荷的真壁读数)和[同点态的壁比较](alphabet.md#一枚点的读法)即可。对 $l_i^*$，若某列 $\Gamma$ 不变正输入 $X$、$m_r(X)\le1$ 使 $l_i X$ 小于一个预定的负数，则取整段趋于 $P$ 的极限。按[球上的正锥](../pairball/shell.md#结论)，每份正底系数都非负，而[有限外行](moving.md#移动标记的一组固定外行)能以预定精度逼近其轨道和。先取 $K$ 所对应的外测距充分大，便矛盾。此处的外测距可增大而列行范数界 $K$ 仍保持共同。由正输入上的下界就有对偶函数负部的范数上界。

因此在两向的 (5) 中，$v_n$ 的正部范数都有共同的正下界。确实 $l_n v_n=1$，而负部范数可使小于 $1/(2K)$。$X\ge0$ 时 $Y_n\ge0$，所以
$$
                         \Lambda_n X\ge -C_K\kappa^n\|X\| .
$$
对有界的 $X$ 用于 $\|X\|_\infty\pm X$，有
$$
           |\Lambda_n X|\le
             \big(|\Lambda_n1|+C'_K\kappa^n\big)\|X\|_\infty .
$$
令 $n=N$，两向的 $\Lambda_n1$ 正是 (1) 的 $r_O^\pm$。在两端 $1$ 的范数有统一上界，(5) 即得对称输入版的 (2)。整个论证只在每一端各自的真边缘取序。

对任意未平均的实 $X$，先用(1) 所引的单步估计与 $l_{t+b}W_O(t+b)=1$ 得
$$
        |l_tX|\le C_K\big(\|A_t X\|+\epsilon \|X\|\big).
$$
在反向对 $\|W_O(t)^*G\|$ 也有同样估计，转移换成 $A_{t-b}^*$。记 $P_\Gamma$ 为有限群平均，逐值有
$$
       |A_t X|\le A_t|X|\le|\Gamma| A_t P_\Gamma |X| .
$$
反向同样成立。对右边在对称空间用单步式及已证的对称输入版 (2)，其范数至多 $C_K(\epsilon\|X\|+(|r_O^\pm|+C_K\kappa^N)\|X\|_\infty)$。先选 $\epsilon$ 足够小，再固定这些操作的 $c_0$，得到 (2)。若原始输入在壁以内，须先投到壁上再取绝对值，方能保留 $m_r(X)$。

## 在原表上读到正幂

由 (5)，(1) 的长度 $N$ 换成任一 $0\le n\le N$，变化至多 $C_K\kappa^n$。在较短长度的分子中，真格乘子可在互离小壁外全部还原成实磁词。正向只留一枚非磁外行及其 Gram 逆，反向只留一枚非磁内列。按[真空的有限外测](lamp.md#真空的有限外测)的几何，每项复杂度及时间偏移至多 $C(1+n)$，中性表上的值恰为零。两向分子上盖均为 $C_1^{n+1}(\Delta+e^{-c_1 M})$，这是有限外行，无需共同远壁的逼近。取 $c_0$ 小以保留截断余量，分母用 (4) 即得
$$
         |r_O^\pm(t)|\le C\kappa^n+C_2^{n+1}(\Delta+e^{-c_1 M}).
$$
取 $n$ 为 $\log(1/(\Delta+e^{-c_1 M}))$ 的充分小固定倍，向下取整。不够一时用有界性。得到 (3)。故两枚坐标在趋于 $P$ 且深度趋于无穷时都趋零。它们本身还给出指数逼近的读法，只用有穷长的正转移和实际表中的原始点。
