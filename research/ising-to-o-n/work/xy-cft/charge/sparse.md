# 对数级单荷检验与二进平均

取三维零外场最近邻铁磁 XY，$0<\beta<\infty$ 固定。令 $L=2^k$，在边长 $L$ 的方形横截面上取自由或周期侧壁。写 $E_L(q)$ 为[整数荷 $q$ 相对于真空的转移能量](../../lee/spectrum.md)，$\Delta E_L(q)=E_L(q)-E_L(q-1)$，$W_L$ 为时间周期 $L$ 的绕数。沿用[平均热迹](mean.md)的 $T_i,U_i,M_i(s)$ 和记号 $\mathcal A$。有限个起始项不影响平均是否有界。

## 结论

取任意 $p>0$，令正整数 $q=q_k$ 满足

$$
 \liminf_k q_k/k^{1/p}>0,\qquad z_k=k-\tfrac12\log_2 q_k,\qquad
              0<c\le z_{k+1}-z_k\le C                              \tag{1}
$$

对充分大的 $k$ 成立。每个 $k$ 可以任选两种侧壁及下列三个量之一，记所选值为 $X_k$，

$$
 \frac{LE_L(q)}{q^{3/2}},\qquad
 \frac{L\Delta E_L(q)}{\sqrt q},\qquad
 \frac{-\log\mathbb P(|W_L|\ge q)}{q^{3/2}} .
$$

则有

$$
 \boxed{\quad \mathcal A(T^p)\quad\Longleftrightarrow\quad
                         \mathcal A(X^{-2p}).\quad}                 \tag{2}
$$

若 $q_k\ge c' L$，还允许将尾部换成单个原子 $W_L=q$。特别地，**取 $q=k$**，只要

$$
        \sum_{k\le n}
        \frac{k^3}{\big[-\log\mathbb P(|W_{2^k}|\ge k)\big]^2}
                       \le C n ,                                    \tag{3}
$$

便有[二进平均热迹和压强界](mean.md)以及[平面条带结论](strip.md)。式 (3) 等价于 $\mathcal A(U)$，也等价于对一个固定 $s>0$ 有 $\mathcal A(M(s))$。这是[慢增长荷检验](../../continuity/charge-slow.md)和[出现频率](../../continuity/charge-frequency.md)的平均版本，尚未在 $\beta_\chi$ 证明 (3)。

## 从曲率到读数

设 $\mathcal A(T^p)$，则 $T_i\le C i^{1/p}$。先证明

$$
                         Y_k:=X_k^{-2}\le C q .                     \tag{4}
$$

令 $t_l$ 为该横截面上相距 $l$ 的两个固定端在对齐处的相对角曲率。由[周期贴片比较](../../continuity/winding.md#全部指数矩与固定端曲率)，$t_L\le C T_{k-5}\le C' q$。锁定时间零层并用[两端角乘积](../../lee/phase/angle.md)，有 $\log\mathbb E e^{uW_L}\le t_L(\cosh u-1)$。故尾部负对数至少为 $u q-t_L(\cosh u-1)-\log2$。

对能量，每隔 $L$ 层锁为一个共同角，以 $b_j$ 表示这一段端角配分的 Fourier 系数。由[接线增压上界](../../lee/potential.md#切成接线层)，

$$
 LE_L(q)\ge uq-\log\frac{\sum_j b_j e^{uj}}{b_0}
 \ge uq-t_L(\cosh u-1)-C-\tfrac12\log(1+t_L).
$$

最后只用对齐处宽 $1/\sqrt{1+t_L}$ 的角区间下界 $b_0/\sum b_j\ge c/\sqrt{1+t_L}$。取充分小的固定 $u>0$，两式右端均至少为 $c' q$。整数凸性给 $q\Delta E_L(q)\ge E_L(q)$，原子负对数至少为尾部负对数，于是 (4) 成立。

当 $Y_k$ 大于充分大的常数，取整数 $h\ge0$ 使

$$
 \delta Y_k/4<4^h\le\delta Y_k,\qquad i=\lfloor z_k\rfloor+h,
 \qquad l=8\cdot 2^i,\qquad s=L/l .
$$

这里 $\delta>0$ 固定充分小，依 (4) 可使 $l\le L$，故 $s$ 是正整数，且 $2^{-h-3}\sqrt q\le s\le2^{-h-2}\sqrt q$。由[周期分段估计 (7)](../../continuity/charge-frequency.md#从小代价到大曲率)，

$$
 \log\mathbb E e^{s W_L}\le C s^3 T_i,\qquad
 LE_L(q)\ge sq-C s^3 T_i .                                         \tag{5}
$$

第二式用同一段长 $l$ 的接线增压界。具体地，$t_l\le C s^2 T_i$，而 $\log[(\sum b_j(l)e^j)/b_0(l)]\le C t_l$。当 $t_l\le1/2$ 用 $b_0(l)/\sum b_j(l)\ge 1-t_l$ 即可。故两式都只付 $C s t_l$。所有读数于是满足

$$
                 q^{3/2}X_k\ge sq-C s^3 T_i-\log 2 .
$$

取 $\delta$ 小可使左端至多 $sq/2$，得到 $T_i\ge c q/s^2\ge c'4^h\ge c''Y_k$。

固定同一 $i$ 收集所有映至它的 $k$。它们的 $Y_k$ 与 $4^{i-\lfloor z_k\rfloor}$ 可比，且 (1) 使每档重数有界。几何求和得这组的 $\sum Y_k^p\le C_p T_i^p$，无须控制不同 $i$ 的像是否连续。又 $i\le k$，小 $Y_k$ 只付常数，故 $\mathcal A(Y^p)$ 成立。

## 从读数到截断曲率

设 $\mathcal A(Y^p)$。由[曲率的下跌 (3)、(4)](../../continuity/charge-frequency.md#曲率的下跌)，有固定 $C_0>1$ 使 $1+T_i\le C_0(1+T_{i-3})$。固定 $A>C_0^2$，称满足 $1+T_{i-3}\le A(1+T_i)$ 的指标为好指标。若同时 $T_i\ge8$，写 $R=2^i$，$S=8R+1$，则在边长 $S$ 的自由横截面上

$$
                    R E_S(j)\le C A j\qquad(1\le j\le T_i/2).
                                                                    \tag{6}
$$

置 $V_i=\min(T_i,i^{1/p})$。先证

$$
              \sum_{i\le n,\ i\ \text{好}} V_i^p\le C n.           \tag{7}
$$

只看 $V_i$ 足够大。取 $h\ge0$ 整数使 $\epsilon V_i/4<4^h\le\epsilon V_i$，其中 $\epsilon$ 固定充分小。取首个 $z_k\ge i-h$ 的 $k$。因 $h=O(\log i)$，由 (1) 知 $k\asymp i$、$0\le z_k-(i-h)\le C$，故

$$
 q\ge c_1 i^{1/p},\qquad
              \sqrt q\,2^{-h}\le L/R\le C_1\sqrt q\,2^{-h}.
$$

减小 $\epsilon$ 后 $L\ge2S$，且 $m=\lfloor L/S\rfloor^2$ 满足 $2q/m\le 8 q S^2/L^2\le C_2 4^h\le T_i/4$。于是能把 $2q$ 分到 $m$ 个自由小截面，每个至多 $T_i/2$。由[横向拼接 (2)](../../continuity/charge-slow.md#二横向拼接和纪录半径)及 (6)，对两种大截面侧壁都有

$$
 LE_L(2q)\le C A q L/R\le C' A q^{3/2}2^{-h}.
$$

这控制 $L E_L(q)$ 和 $L q\Delta E_L(q)$。由[尾部自身支付热迹 (3)](../../continuity/charge-slow.md#三用尾部本身支付真空热迹)，尾部负对数至多 $L E_L(q)+Cq$。若读单原子且 $q\ge c'L$，在时间 $L$ 的迹中保留首态得到上界 $LE_L(q)+H(L)$。此时 $H(L)\le C_\beta L$，因为由双盖和[实角二次上界](../../continuity/winding.md#热迹和压强)有 $H(L)\le C\operatorname{Var}W_L$，再把角均摊到各时间边，二阶导数舍去非负方差即得 $\operatorname{Var}W_L\le\beta L$。故这时同样只多付 $C q$。

由 $4^h\le Cq$，所有选项均给 $X_k\le C_A 2^{-h}$，因而 $V_i\le C'_A Y_k$。固定同一 $k$，对应各 $i$ 的 $V_i$ 与 $4^{i-z_k}$ 可比，求和由几何级数控制在最大项的固定倍数。因 $k\le C i$，即得 (7)。

## 去掉截断

若 $T_i/i^{1/p}$ 无界，有一列创下 $T$ 新纪录的 $i$ 满足 $T_i/i^{1/p}\to\infty$。固定任意正整数 $b$，考虑 $j=i,i-3,\ldots,i-3(b-1)$。由 $1+T_j\le C_0(1+T_{j-3})$，沿该列最终这些 $j$ 均满足 $T_j\ge j^{1/p}$。而

$$
 \sum_j\left[\log\frac{1+T_{j-3}}{1+T_j}\right]_+
 \le \log\frac{1+T_{i-3b}}{1+T_i}+b\log C_0\le b\log C_0 .
$$

因此至少一半是好指标。它们在 (7) 中对 $n=i$ 的贡献至少为 $bi/4$，与任意大的固定 $b$ 矛盾。所以 $T_i\le C i^{1/p}$，(7) 可把 $V_i$ 换成 $T_i$。对余下指标有 $T_i^p\le A^{-p}T_{i-3}^p$，求和并吸收即可。这里用纪录前一段的好指标数，避免要求 $q_k/k^{1/p}$ 趋于无穷。
