# 三半取等必有普通磁腿的同指数三荷信号

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设非零全格距磁极限 W。写
$$
 \begin{aligned}
   a_R^2&=G(0,R e_1),\qquad b_R^2=C(2\cdot0-2R e_1),\qquad
                c_R^2=C(3\cdot0-3R e_1),\\
   v_R&=a_R^{-3} C(3\cdot0-R e_1-R e_2-R e_3),\\
   A_R&=R^3 a_R v_R,\qquad
       W_R=R^3 b_R^2,\qquad \eta_R=a_R v_R/b_R^2 .
 \end{aligned}
$$
其中 $a,b$ 的正规变化指数分别为 $-h=-\Delta,-y=-D_2$。有常数 $d,c>0$，使所有充分大的整数 $R$ 都有
$$
        \boxed{\quad A_R\ge c (1+W_R)^{-d}.\quad}                  \tag{1}
$$
特别，若 $y=3/2$，则
$$
        v_R=R^{-(3-h)+o(1)},\quad c_R=R^{-(3-h)+o(1)},
        \quad \frac{v_R}{c_R}\gtrsim (1+W_R)^{-d-1}.                \tag{2}
$$
第一式对[固定精度的有噪磁报告](response.md)的任一固定正阶不小于一的范数也成立，要求取有非空内部的盒。以上不需反演或柱曲率。尽管三荷二点可在单张模板上测得，(2) 右端仍容许可见比例趋于零。

## 卷积只读磁腿

[固定半径相对比较](signal.md)与[三荷共同方向上界 (1)](../virial/third.md#三枚方向任意的负腿)合用给
$$
       v_R\lesssim c_{\lfloor c_0R\rfloor}\lesssim b_R^2/a_R,
                  \qquad A_R\lesssim W_R .
$$
在[壳估计 (3)](peak.md#一近两远)的相邻二进半径 $s,s/2$ 交换中，所有三荷误差的负腿到源都是 $s$ 的固定正倍，允许重合。故由相对比较只付 $C v_s a_s^3=C\eta_s b_s^2 g_s$，其中 $g_s=a_s^2$。最内端亦如此，故该式加强为
$$
     C(3o-u-v-z)
        \lesssim b_r b_R g_R
                     \sum_{r\le s\le R}\eta_s,
      \qquad 1+|u-o|\asymp r,\quad
                     |v-o|,|z-o|\asymp R,\quad r\le R.
$$
代入[异根损失的三个区域](peak.md#异根损失的三个区域)。源远离所有负腿时各用所在半径的 $v_s$，近一枚负腿时用上一式，得到
$$
   1\lesssim
       \sum_{s\le R} (b_R/b_s) A_s
                  +\sum_{s\ge R}(g_s/g_R)^2 A_s                 \tag{3}
$$
对每个充分大的二进 $R$ 成立，两个和都只取二进数。

由正规变化，(3) 的两支权重之和一致有界。权重再乘 $W_s/W_R$ 后，内、外分别有指数 $3-y>0,\,4h+2y-3>0$ 的几何衰减，允许任意小指数损失。故用 $A_s\lesssim W_s$，截到
$$
          |\log_2(s/R)|\le D\log_2(2+W_R)
$$
外的总贡献不超过 $C W_R(2+W_R)^{-c_1 D}$。选 $D$ 足够大，内段中必有一项 $A_s\gtrsim1$。由[固定半径相对比较](signal.md#真三荷对三枚普通腿的相对比较)，$A$ 逐次倍率二的变化和倒数均有统一上界。传到 $R$ 并允许一次任意 $[1,2]$ 倍率的变化，即得 (1)。

最后 $y=3/2$ 时 $W_R=R^{o(1)}$，故由 (1) 和上界得到 $v_R$ 的指数。将 $v_s\lesssim c_{\lfloor c_0 s\rfloor}$ 用在固定倍数 $s\ge 2R/c_0$ 上，再用 $c$ 轴向单调，得到 $v_R\lesssim c_R$。配合 $a_R c_R\le b_R^2$ 即有 (2)。有噪报告用[响应 (1)](response.md#真三荷对一整盒磁报告的响应由三枚普通腿控制)及 $\rho_R\asymp v_R$。
