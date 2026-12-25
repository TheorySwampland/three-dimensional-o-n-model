# 快纪录的常数亏损迫使普通磁二点有严格幂次增益

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先取热力学极限。使用[快纪录上的四阶亏损](../positive/finish.md#命题)，不假设 W。即使快纪录只有有限多处，结论仍成立。

## 结论

写 $z=s^1+\mathrm i s^2$，$g_r=\langle z_0\bar z_{re_1}\rangle$，$b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle$，$X_r=\sum_{Q_r}\langle z_0\bar z_x\rangle$。有固定 $\epsilon>0$ 使
$$
       \boxed{\qquad
        b_R\lesssim g_R\lesssim R^{-1-\epsilon},\qquad
                 X_R\lesssim R^{2-\epsilon}.
             \qquad}                                               \tag{1}
$$
常数可以依赖分量数。特别是[带内磁窗](../slow/strip.md#向外的条件)所需的向外幂界在正下密度的二进尺度可用。本页不能由 (1) 推出每个尺度的相对增长界，也没有证明按自身方差定标必有非高斯子列。

令 $M_j$ 为[递减磁振幅](../arrival/radial.md#结论)，$a_j=2^j g_{2^j}$，$a_j\lesssim M_j$。取[快纪录上的常数下界](../positive/finish.md#命题)允许的一个 $0<\eta<1/10$。写
$$
 \begin{aligned}
          B_j&=\log_2 b_{2^j}+(1+\eta)j,\qquad U_j=\max_{0\le i\le j}B_i,\\
          C_j&=\log_2 b_{2^j}+\rho j,\qquad \rho=5/2,\qquad
              \lambda_j=\log_2(M_j/M_{j+1}).
 \end{aligned}
$$
称 $B_j=U_j$ 为快纪录，$C_j=\max_{0\le i\le j} C_i$ 为宽纪录。用轴向单调把二进历史放到全部整数半径时，常数分别至多增加到 $2^{1+\eta},2^\rho$。下文证明对充分晚的任一宽纪录 $l$ 及任意 $n\ge l$，
$$
         n-l\lesssim 1+U_l-B_l+\log_2(M_l/M_n).                     \tag{2}
$$
特别可以在任何充分晚的快纪录开始，只用第一项和最后一项。

## 下降小的一步

有固定整数 $k\ge1$、固定 $\delta>0$ 和 $j_0$，使得 $j\ge j_0$ 时有以下三点。

1. 在快纪录上必有 $\lambda_j\ge\delta$。
2. 若 $\lambda_j<\delta$，则 $a_j\asymp M_j$，$X_{2^j}\lesssim 2^{2j}a_j$。
3. 若 $j$ 为宽纪录且 $\lambda_j<\delta$，则
   $$
             B_{j+k}\ge B_j+\eta k/2 .                             \tag{3}
   $$

第二点由[递减磁振幅 (2)](../arrival/radial.md#结论)及同页的盒和界。第一点若不成立，可取快纪录列使 $\lambda_j\to0$。则按该页，同一列上任一固定非负非零光滑体积磁窗的方差单位四阶亏损趋零，与[快纪录的结论](../positive/finish.md#命题)矛盾。

对第三点，先选 $k$ 使 $\eta k>2$。若仍有宽纪录列使 $\lambda_j\to0$，则在这列上的普通磁核极限是牛顿核，磁四点取 Wick 值，故[宽纪录上的张量链 (3)](../tensor/apply.md#结论)给
$$
                \liminf_{j}\frac{b_{2^{j+k}}}{b_{2^j}}
                        \ge 2^{-k}/\sqrt2 .
$$
这里和[磁振幅小下降区间的用法](tower.md#在一段下降很小的区间取纪录)相同，只需当次列上的高斯性。取对数即得 (3) 的严格余量。反证选取统一的 $\delta,j_0$ 即可。

## 宽纪录之间的空档

取宽纪录 $r\ge j_0$，$s>r$，中间没有宽纪录，容许 $s$ 本身也是宽纪录。则有
$$
                   s-r\lesssim 1+\sum_{j=r}^{s-1}\lambda_j .        \tag{4}
$$
若 $r<j<s$ 且 $\lambda_j<\delta$，由[逐项积及跨距 (3)](../reconnect/product.md#任意两尺度的二荷下界)和上一节第二点，
$$
    1>2^{C_j-C_r}
       \gtrsim 2^{(\rho-2)(j-r)} (a_j/a_r)^2
       \gtrsim 2^{(\rho-2)(j-r)} (M_j/M_r)^2 .
$$
这是使用三、四分量的另一处。因为 $\rho>2$，这控制了 $r$ 到最后一个这样的 $j$ 的距离。其后至 $s$ 的每个内点都付出至少 $\delta$，没有这样的 $j$ 时全部内点都付出至少 $\delta$。这就得到 (4)。

## 合并

从 $r=l$ 出发，保持 $r$ 为宽纪录。剩余长度小于 $k$ 时结束。

* 若 $\lambda_r<\delta$，在 $[r,r+k]$ 取 $C$ 最大之处 $s$。由 (3) 有 $C_{r+k}>C_r$，所以 $s>r$ 且是宽纪录。又因 $s\le r+k$，
  $$
           B_s\ge B_{r+k}\ge B_r+\eta(s-r)/2 .
  $$
  继续取 $r=s$。
* 若 $\lambda_r\ge\delta$，取不超过 $n$ 的下一个宽纪录 $s$。此时 $B_s-B_r\ge-(\rho-1-\eta)(s-r)$。由 (4)，这一段的长度至多为常数乘段内 $\lambda_j$ 之和，常数项由 $\lambda_r$ 吸收。继续取 $r=s$。若直到 $n$ 都没有下一个宽纪录，仍用 (4) 支付剩余长度，停在 $r$。

把最后到达的宽纪录处的 $B$ 用 $U_n$ 上控，得
$$
          U_n-B_l\ge \tfrac\eta2(n-l)
                      -C\left(1+\sum_{j=l}^{n-1}\lambda_j\right).
$$
另一方面 $U$ 每步至多增加 $1+\eta$，增加时必达到快纪录。由第一点，
$$
          U_n-U_l\le C\sum_{j=l+1}^n\lambda_j .
$$
相邻 $M$ 可比，故 $\lambda_n$ 一致有界。合并两式得到 (2)。

最后[角流下界](../twoplane/current.md#结论)保证有任意晚的宽纪录。固定其中一处 $l$，(2) 即得 $M_n\lesssim 2^{-\epsilon n}$。由 $a_n\lesssim M_n$、轴向单调、普通二点的盒内和以及 $b_R\le\sqrt2 g_R$，得到 (1)。
