# 三荷探针中只裂一枚正腿

**研究推导，待复核。** 使用[三荷](third.md)的三维零场自由 XY、$\beta_\chi$ 及 $g_r,b_r,d_r$。本页假设[裂腿的原格上下界 (1)](../pole/lattice.md#结论)所需的普通全尺度超一次增长及无高斯磁子列，特别包括非零磁场全格距极限的情形。此时 $g_r\asymp X_r/r^3$ 且 $b_r,g_r$ 在固定倍率可比，$d_t\lesssim d_s$ 于 $t\ge s$。

取 $x=0,\ y=Re_1$，$p$ 在 $s$ 至 $2s$ 壳，$u$ 在 $r$ 至 $2r$ 壳，$1\le s\le c_0 r,\ r\le c_0 R$，$c_0$ 固定充分小。置
$$
   P=2x,\quad Q=2y,\quad T=2x+p-u,\qquad
   H_y(u)=C(2x-u-y),\quad L_y(u)=C(3x-u-2y).
$$

## 单点下界

有
$$
   \boxed{\qquad
       \frac{L_y(u)}{d_s}\lesssim C(T-Q)
             \lesssim b_R^2\,\frac{b_r}{d_s}.
   \qquad}                                                         \tag{1}
$$
事实上两张表 $3x-u-2y,\ x+p-u-y$ 的差是 $2x-p-y$。从 $p$ 倒读差向开迹，只能到 $x$。反转并放开其余限制得
$$
          L_y(u) C(x+p-u-y)\le C(T-Q) H_y(u).
$$
由[两枚近腿下界 (1)](../pole/lattice.md#结论)有 $C(x+p-u-y)\gtrsim g_R b_r/d_s$，而 $H_y(u)\lesssim g_R b_r$，得左侧。对右侧与 $x-y$ 交换，从差向 $x$ 出发，
$$
    g_R C(T-Q)
         \le b_R^2 C(x+p-u-y)+H_y(u) C(2y-x-p).
$$
第一项应用同一近腿上界，第二项用[双端裂腿 (3)](../pole/history.md#结论)有 $C(2y-x-p)\lesssim b_R^2/d_s$，证毕。这保留了同一有限远点的二荷。

## 同壳的平均范数

取[双副本定向内积 (1)](../pole/gram.md#有限图内积)的 $e=N_{P-Q},\ v_T=N_{P+Q-2T}$，令 $[\ ,\ ]$ 为该内积除以 $b_R^2$，则 $[e,e]=1$。整数表 $T$ 可以有负号，因此
$$
              [e,v_T]=G(p-u) C(T-Q)/b_R^2 .
$$
取 $(p,u)$ 在上述两壳上的联合概率表，每项至多 $C s^{-3}r^{-3}$。定义
$$
          W=\frac{d_s}{g_r b_r}\operatorname{av}v_T .
$$
则
$$
 \boxed{\qquad
      \operatorname{av}\frac{L_y(u)}{b_r b_R^2}\lesssim[e,W]\lesssim1,
      \qquad [W,W]\lesssim \frac{g_s}{g_r}.
 \qquad}                                                           \tag{2}
$$
特别地，对固定任意小的 $s/r>0$ 先放大 $r,R$，这个中介的范数有界。由[反号标签下界 (5)](third.md#只剩一条有背景的开迹)，左侧还控制 $\max(g_r\gamma_R,\gamma_R^2)$。

第一组只须 (1)。取独立 $(p',u')$，定义对应的 $T'$。有
$$
 b_R^2[v_T,v_{T'}]
    = C(p+u'-p'-u) C(2x+p+p'-u-u'-2y) .
$$
首项由 Wick 和普通行和界，平均至多 $C g_r g_s$。第二项与 $2x-2y$ 交换，差向仅剩 $p+p'-u-u'$，故
$$
 \begin{aligned}
 b_R^2 C(2x+p+p'-u-u'-2y)
   &\le C(T-Q)C(T'-Q) \\
   &\qquad + C(2x+p-u'-Q) C(2x+p'-u-Q)\\
   &\lesssim b_R^4 (b_r/d_s)^2 .
 \end{aligned}
$$
末步只须 (1) 的上界。乘回两个单位即得 (2)。这些计算允许 $p=p'$ 或 $u=u'$，没有把普通对角值按分离点放大。

在 $s/r\to0$ 时，(2) 仍会损失 $(g_s/g_r)^{1/2}$ 的范数。这里没有把固定比例下的中介近似误差当作这个极限下的一致误差。
