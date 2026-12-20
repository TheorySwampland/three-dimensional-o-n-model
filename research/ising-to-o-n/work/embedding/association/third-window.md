# 三荷检测的有限窗口与边界对数

采用[分开两枚负荷的传递](third-series.md)的三维最近邻零场铁磁 XY 自由极限，固定 $\beta_\chi\le\beta\le\beta_m$。沿用 $G,K,A,F,H$ 和
$$
 R_j=2^j,\quad g_j=g(R_j),\quad a_j=\sqrt{k_2(R_j)},\quad
 w_j=R_j^3 a_j^2,\quad P_j=R_j^3g_j a_j,\quad
 V_j=R_j^3\sqrt{k_3(R_j)g_j}.
$$
仍假定[全部二进尺度合格 (1)](third-series.md#结论)。各点和尺度的比值分别写为 $t(i)=A(i)/G(i)$ 和 $T_j=a_j/g_j$。以下不需要 Wick 分解。

## 有限窗口

存在固定 $b,j_0,C$，使 $m\ge n+5,\ n\ge j_0$ 时
$$
 \boxed{\quad
  1\le C\left[
      \frac{T_m}{T_n}+
      \sum_{j\ge j_0}2^{-\frac12(n-j)_+-(j-m)_+}
              \min\left(w_j,\ P_j \sum_{l\ge j-b}\frac{V_l}{P_l}\right)
                    \right].
 \quad}                                                              \tag{1}
$$
这里取 $j_0\ge b$。例如在对数幂的边界情形
$$
       g(r)\asymp r^{-3/2}(\log r)^p,\qquad
       k_2(r)\asymp r^{-3}(\log r)^q,
$$
有
$$
 \boxed{\qquad
             \limsup_{r\to\infty}
                    r^6(\log r)^4 k_3(r)g(r)>0 .
 \qquad}                                                            \tag{2}
$$
允许右端为无穷。这比只给 $\sum_j j V_j=\infty$ 少一个求和损失。

### 证明

令 $L=R_n,\ R=R_m$。取 $u$ 在 $L\le |u|\le2L$ 上均匀，$x$ 在 $R\le |x|\le 2R$ 上独立均匀。由[有限普通链的异根损失 (1)](finite-loss.md#有限端)，
$$
              G(x)\le a_{o+u-x}
                             + C\sum_v G(v-x)F(-v,u-v).
$$
用[同文的二访平均 (4)](finite-loss.md#平均窗口)，直接对 $L\le|u|\le2L$ 用同一二访，得
$\mathbb E_u a_{o+u-x}\lesssim A(x)/T_n$。这里仅用内壳一访的下界 $A(u)\gtrsim a_n$ 和 $X_L\asymp L^3g_n$，均由[多标记驻留 (3)](residence-power.md#结论)得到。再用 $\mathbb E_x G(v-x)\lesssim g_m h_R(v)$，其中 $h_R(v)=\min(1,R/(1+|v|))$，得到
$$
   1\lesssim T_m/T_n
       +L^{-3}\sum_{L\le|i-j|\le2L} h_R(i) F(i,j).
                                                                        \tag{3}
$$
此处 $i,j$ 都表示点。权在互换两点后相差至多固定倍数。

按两点中半径较小的一个分壳，设较小半径在 $[s,2s)$，$s=R_k$，写
$$
           B_k=\sum_{s/8\le|v|\le s/4} F(v,v)/t(v)
$$
于 $k$ 充分大时。由[同点发散证明的 (6)](third-diagonal.md#把两枚负荷移向较早的纪录)及其后紧接的 $N>4s$ 那一式，(3) 中本壳贡献至多
$$
                 C\,2^{-\frac12(n-k)_+-(k-m)_+}\, B_k .              \tag{4}
$$
说明这里不必另择较早的纪录。前文 (6) 的证明只要求选的半径 $r$ 处有固定倍率内的 $G,A,K$ 比较及 $X_r\asymp r^3g(r)$，故在本页可取 $r=s$。于是当 $L\le4s$ 时直接给出常数乘 $B_k$，权重还付 $2^{-(k-m)_+}$。若 $L>4s$，在所引的第二式取 $N=L$。其中每项多出以下因子之一，
$$
      A(\lfloor L/2\rfloor e_1)/a_k\lesssim (s/L)^{1/2},\qquad
               (s/L)^3 X_L/X_s\lesssim s/L .
$$
第一式由合格性和[预测比较 (1)](../../continuity/prediction.md#结论)应用到二次谐波给出，第二式由[两尺度界](../../infrared/sharpness/extension.md)给出。有限多个小壳和较小半径等于零的项是 $o(1)$，可用 $F(i,j)\le 2A(i)A(j)$ 直接处理。

最后由 $F(v,v)\le K(v)t(v)$ 及[分端传递 (5) 和尺度求和](third-series.md#向同点传递)有
$$
            B_k\lesssim\min\left(w_k,\ P_k\sum_{l\ge k-b}V_l/P_l\right)
$$
其中 $b$ 只需放大一个固定常数。合并 (3)、(4)，先固定 $j_0$ 略去有限个小壳，再对 $n$ 足够大吸收 $o(1)$ 即成 (1)。若需覆盖吸收步骤之前有限多个 $n\ge j_0$，保留求和中 $j=n$ 的严格正项并放大固定 $C$。

## 对数幂

由[分端传递的讨论](third-series.md#结论)，$q\ge-1$ 且 $p>q/2$。写 $\theta=p+q/2>-1$，于是 $P_j\asymp j^\theta$，$T_j\asymp j^{-(p-q/2)}$。取固定充分大的 $C_0$，在 (1) 取 $m=\lceil C_0 n\rceil$，第一项可吸收。$j<n/2$ 或 $j>2m$ 的项用 $w_j\lesssim (1+j)^q$ 后总和指数小。其余项换序得
$$
 \boxed{\qquad
     \sum_{l\ge n/3} l V_l\, \min\{1,(n/l)^{1+\theta}\}\gtrsim1 .
 \qquad}                                                            \tag{5}
$$
确实 $\sum_{n/2\le j\le\min(l+b,2m)} P_j/P_l\lesssim n^{1+\theta}/l^\theta$，在 $l\ge n/3$ 上即给出所写权重的上界。

若 $V_l=o(l^{-2})$，则 (5) 左侧趋零，因为将 $V_l$ 换为 $l^{-2}$ 时该和一致有界。这证明 (2)。若另有 $V_l\lesssim l^{-2}$，则还可固定 $C_1<\infty$ 使得
$$
                              \sum_{n/3\le l\le C_1 n} l V_l\gtrsim1
$$
对全部充分大 $n$ 成立，因为尾和至多为 $C C_1^{-(1+\theta)}$。

## 普通幂

若 $g(r)\asymp r^{-p}$ 且 $k_2(r)\asymp r^{-q}$，则 $1\le p<q/2\le3/2$，用普通二点红外上界、$K=o(G^2)$ 及 $Y_R\to\infty$。写 $\sigma=3-p-q/2>0$。此时 $P_n\asymp2^{\sigma n}$，$T_n\asymp2^{-(q/2-p)n}$。取足够大的固定 $h$，在 (1) 令 $m=n+h$，吸收第一项后再换序，对每个 $0<c<\min(\sigma,1)$ 得
$$
                   \sum_{l\ge0} 2^{-(n-l)_+/2-c(l-n)_+} V_l
                                                \gtrsim_c 1 .        \tag{6}
$$
确实换序后的内和是 $j\le l+b$ 上的两侧几何权乘 $2^{\sigma(j-l)}$，$j$ 在 $[n,n+h]$ 外时取相应的左或右衰减。可选 $c>3-q$，故用 $V_l\le w_l$ 已可知该和有限。

特别若 $q=3$，则 $V_l$ 一致有界，(6) 迫使每个充分大的 $n$ 前后固定步数内都有 $V_l\gtrsim1$。把 $n$ 向前放大固定步数，可取这样的 $l\ge n$ 且 $l-n$ 有界。再由 $k_3,g$ 递减得到 $V_n\gtrsim1$，即全半径 $k_3(r)\asymp r^{-6+p}$。
