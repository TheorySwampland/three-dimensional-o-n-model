# 任意物理荷下完整内外配对的近临界余项

**原格研究推导，待复核。** 接[一枚共同坏事件 (1)](sieve.md#结论)，使用同一 $P,p,q_j,r,R,x,y,a,\rho,d,L$ 及窗口。$P$ 是全格真角。$X,G$ 仍各有一侧完整支持，允许独立的私有数据。下面不要求它们是字母事件，不假定任一非磁底能或维数。

## 配对上界

任给 $\varepsilon>0$。对 $0\le X,G\le1$ 有
$$
 \boxed{\qquad
         P(XG)\le C P(X)P(G)+d^{\rho-\varepsilon}(r/R)^3 .
         \qquad}                                                    \tag{1}
$$
$C$ 可以依赖 $x,y,\varepsilon$。任意符号的输入取绝对值，余项可乘两端上确界的积。更精确地，给定任意 $A$，可以在 $r,R$ 之间取固定多枚互离的检验 $B_j$，令 $B_*=\bigcap B_j$，对**任意高度**的非负 $X,G$ 有
$$
 \begin{aligned}
        P(B_*)&\le d^{\rho-\varepsilon}(r/R)^3,\\
    P(XG\mathbf1_{B_*^c})&\le
             C\big(P(X)+d^A m_r(X)\big)
              \big(P(G)+d^A m_R^*(G)\big).
 \end{aligned}                                                       \tag{2}
$$
高度不受限制时，(2) 中还留有 $P(XG\mathbf1_{B_*})$。不能只按第一行删除它。

取 $\varepsilon<\rho/4$。固定 $m\ge2$ 充分大使 $y/(m-1)<\rho/40$。在 $[\log r,\log R]$ 的 $m$ 等距节点包括端点，选 $m$ 段长度 $\zeta L$ 的区间，均在大段以内，分别离对应节点至多 $3\zeta L$。$0<\zeta\ll x/m$ 再取到 $30m\zeta<\varepsilon/4$。在各段用[同一份报告的筛选](sieve.md)取 $B_j$，精度 $\varepsilon/4$，幂先提高至 $A+3y+2\rho+2$。向前、向后固定偏移的要求均只取有限并。各段真角支撑互离，额外私有数独立。按每段的良好部分分别估计再求和，就给出 (2) 第二行。

记第 $j$ 段起止半径为 $a_j,b_j$，从内到外编号。$P(B_j)\le d^{\rho-\varepsilon/4}$。对 $j<m$，以 $B_j$ 为内事件，所有 $B_k,\ k>j$ 的交为外部，用[平移体积 (1)](../equator/disperse.md#固定事件的位置平均)得
$$
 P\left(\bigcap_{k=j}^m B_k\right)
       \le C d^{-\varepsilon/(4m)}
                      (b_j/a_{j+1})^3 P\left(\bigcap_{k=j+1}^m B_k\right)
                   +C d^{A+3y+2\rho+2}.
$$
这里可先令 $A>0$。半径用 $b_j$ 自身取整作单位，每一比 $a_{j+1}/b_j$ 均小于 $d^{-\rho/20}$，而 $6\rho/20<\rho/2$。该引文中只对单个内事件要求位置平均，外事件任意包围。固定 $m$ 连乘，空间比之积的三次方至多 $C(r/R)^3 d^{-30m\zeta}$，各步的精度损失及常数有严格余量，得到 (2) 第一行。对有界端点在两壁有 $m_r(X)\le1,\ m_R^*(G)\le C$，应用 (2) 并预先减小 $\varepsilon$，即为 (1)。

若 $P(G)$ 比 $d^\rho$ 还小，可从同一推导保留
$$
         P(B_* G)\le d^{-\varepsilon}(r/R)^3
                         \min\{d^\rho,P(G)\}+d^A ,
                    \qquad 0\le G\le1,                            \tag{3}
$$
只须在每一次外事件中附上 $G$，最后一段用 $P(B_m G)\le\min(P(B_m),P(G))$。可按需要增加之前的 $A$。这说明 (1) 两个端点的位置不同，使用的是实际的空间体积幂三。

## 由固定高度激活时的对偶上盖

取 $Q$ 处任一非磁轨道 $O$。若在所问时刻 $t$ 上，存在非负内壁输入 $X$，满足
$$
        m_{e^t}(X)\le1,\qquad
          \|X\|_\infty\le d^{-h},\qquad
           l_t^e X\ge c>0,                                         \tag{4}
$$
则该激活位置往外有相同轨道的实际反向估计。具体地，预定任意 $\epsilon>0$、$\varepsilon>0$ 和 $h>0$。选[实对称轨道转移](optic.md)的精度充分小，$l_t^e$ 是对称正底轨道和的行。取任意 $z>0$ 足够小，$n=\lfloor zL/\log K\rfloor$，置 $t'=t+n\log K$。对末壁有界输入 $G$，
$$
 \boxed{\quad
    |W_O(t')^*G|
            \le\epsilon \|G\|_*+C d^{\rho-h-\varepsilon}
                                                   \|G\|_\infty .
          \quad}                                                    \tag{5}
$$
这里只要 (4) 在 $t$ 处成立，对 (5) 则在 $t'$ 处使用。若 (4) 有 $h=\rho/2+o(1)$ 就得近 $\rho/2$ 的幂。以下也给不需要指定整组时刻的用法。

将 $X$ 先作 $\Gamma$ 平均，保持 (4)。令 $\Psi$ 为这 $n$ 步的全部命中乘积，这里使用**单轨道**的环，重新按 [E205](wind.md#先取固定的两段空白) 取足够小的 $\sigma$，使
$$
                  P(\Psi)\le d^{\rho-\varepsilon/3}.
$$
确实 $a\rho z<\varepsilon/4$，两端共同程序的盒半宽仅为 $C_F K^n$。本段无需沿每一圈反复施用 (1)。令 $D=d_O$，在末壁读出
$$
              Y=K^{Dn} E_P[X\Psi\mid S_{e^{t'}}].
$$
由[一维主项乘积 (4)–(5)](ray.md#一维主项的两向乘积)，有 $a_n\in[2^{-n},2^n]$ 和 $\Lambda_n$ 满足
$$
         \Lambda_n X\ge c/2,\qquad
            m_{e^{t'}}(Y/(a_n\Lambda_n X)-w_{t'})\le\epsilon'
$$
其中 $\epsilon'>0$ 任意预定小，所需单步精度可依赖 $c$。$Y$ 非负，故
$$
    P\big[Y/(a_n\Lambda_n X)\big]\le C K^{(D+1)n}d^{-h}P(\Psi)
                         \le C d^{\rho-h-2\varepsilon/3}.
$$
取 $(D+1)z<\varepsilon/3$ 即可。这已给对称 $w_{t'}$ 的所需上盖。对整条轨道，使用最后一步 $A^*$ 的保正性和 $\Gamma$ 平均，见[几乎处处的正性](ray.md#几乎处处的正性)。明确地，令 $G_0=P_\Gamma |G|$，
$$
  |W_O(t')^*G|
       \le C\big(\|A^*G\|_*+\epsilon_0\|G\|_*\big)
       \le C'\big(|P(w_{t'}G_0)|+\epsilon_0\|G\|_*\big),
$$
第一步用单步近似及外行左逆，第二步用 $|A^*G|\le|\Gamma|A^*G_0$。把 $\epsilon_0,\epsilon'$ 取得充分小即得 (5)。激活的输入由任意真角获得，不必在驻定律上生成。

## 没有给定激活时刻的二选一

固定同一套环带及精度，取 $n,t'$ 如上。令
$$
           y_+=\frac{l_{t'}^e B_{t',t}1}{a_{t',t}},
    \qquad y_-=\frac{P(B_{t',t}w_t)}{a_{t',t}} .
$$
这是[两向坐标](ray.md#两个实际坐标)在同一短段的截断。只要 $z$ 充分小且环带上端的收缩参数也取得足够小，就有下列结论。
$$
         |y_+y_-|\le C d^{\rho-\varepsilon}
                                      +C\kappa^n .                  \tag{6}
$$
其中 $\kappa<1$ 是一维乘积的单步收缩。因为
$|K^{Dn}P(\Psi)/a_{t',t}-y_+y_-|\le C\kappa^n$，首项仍按上述真实概率支付，直接得到 (6)。若希望去掉 $\kappa^n$，不宜在 $K$ 选定以后要求它另小于任意 $K^{-M}$。取 $y_+$ 的[正性行](ray.md#几乎处处的正性)有固定激活见证 (4) 时，前一节直接绕开了这一项。

更一般地，固定 $c,\epsilon,h$ 及 $\varepsilon$，在每对 $t,t'$ 之间至少有如下两项之一。
* 一切非负内壁输入均有
$$
       l_t^e X\le c\,m_{e^t}(X)+ d^h\|X\|_\infty .
$$
* 在末壁有 (5)。

第一项若失败，将其非负反例按 $m$ 归一，再除以外行的共同常数上界，便满足 (4)，常数 $c$ 同时缩小固定倍。直接应用 (5)。这条二选一不需要 $\kappa^n$ 的估计，也不需要两个时刻的单独真空坐标都能以一次精度读出。
