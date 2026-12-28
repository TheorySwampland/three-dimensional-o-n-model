# 用实际插入公式减去三次源

**原格研究推导，待复核。** C179 在 [C176](mask.md#同一个细层的参数) 和 [C177](interior.md#局部接触项) 的窗口，$s$ 为 $t$ 的时间偏移处，$s^+=s+b,\ b=\log B$。以下精度 $O_\diamond$ 仍可预留对数次数，例如各个中间项取 $d^{2\gamma-\varepsilon/2}$。只需任意固定倍 $\mathscr L$ 的时间余量。区分实际速度 $V$ 和非磁三次坐标 $e=e_i$。

## 一份可向两端延长的三次输入

令
$$
                    u(s)=T_3(t,s-t)e .
$$
它在实际三次实对称层上，任意预定 $C$ 下有
$$
 \boxed{\begin{aligned}
      \|M_3(t)e\|&=O(a^2),\\
      u(s)&=e+O_\diamond
                           &&(|s-t|\le C\mathscr L),\\
      x_{3,s}&=u(s)+O_\diamond
                           &&(|s-t|\le10\omega_0\mathscr L).
 \end{aligned}}                                                     \tag{1}
$$
第一式在非磁输出由 [C135 (1)](speed.md#结论) 及低速给出，磁输出用 [C168 (1)](normal.md#结论) 的异荷块即可。第二式按实际固定步换算，把本时刻矩阵与中心矩阵之差用 $O((1+\mathscr L)a^2)$ 控制，常数变易后代入第一式。时间积及逆至多 $d^{-o(1)}$，吸收在损失内。末式用 [C134 (3)](matching.md#不需要单枚归一的各步) 的 $x_{3,t}-e$ 估计及准确换算。这里 $\alpha$ 先按 $\varepsilon$ 选小。特别 $u$ 并未断言为纯非磁，但换回 $e$ 的费用小于目标。位置的一切伸缩有准确公式
$$
     W_3(s+\sigma)u(s+\sigma)=e^{3\sigma}W_3(s)u(s).
$$

## 两个特解

在 [真实接触的两向和](../extended/green.md#向两端求和) 中，取 $q$ 为接触腿能量，源项用 $u(s)$，保留一切实际矩阵及真实接触投影 $\ell_{p|q}$、$Q$。在两条和中允许的最大总长度为 $N_0=\lceil C_0\mathscr L\rceil$，$C_0$ 足够大，固定后使用 (1)。所得 $R_q$ 的**相反数**记作 $C^u_{q,s}$。这里不是把实际应力余项取负，而是在该处 (4)–(5) 的右边代入
$$
               B^q\mathcal J_s((L_{Bc}-L_c)/3;u(s)) W_q(s).
$$
$\mathcal J$ 的单一三次输入只保留 $h=3$ 一项。由其 (3) 的逐层递推，
$$
 \begin{aligned}
      C^u_{q,s^+} T_{q,s}
        ={}& B^q\left(C^u_{q,s}
            +\mathcal J_s((L_{Bc}-L_c)/3;u(s)) W_q(s)\right)\\
             &+W_q(s^+)M'_{q,s}+O_{m,\diamond},
           \qquad m(C^u_{q,s})+|M'_{q,s}|\le C a .                \tag{2}
 \end{aligned}
$$
$M'_{q,s}$ 只表示同层列系数。确实差在末壁投影的高部及所有 $p<q$ 行消失，仅余本层和截尾。截尾按该处的固定谱隙与矩阵乘积上盖，只留总长度的最后有限档，多项式次数固定，可小于任意所需幂。$C^u$ 读在半宽 $\mu e^s$ 的壁，各源及减项支在更小壁内。

外端对 $X$ 用
$$
 A^u_s(X)=\sum_{m=0}^{N_0}
      P\big[(X-P X)\,
             \mathcal J_{s+mb}(\Lambda_B-\Lambda;u(s+mb))\big].
$$
给定 $X$ 在固定中心壁的 $m$，其中心化向第 $m$ 壁传递有 $C B^{-\delta m}m(X)$，由 [C166](outside.md#真空的外测) 的中心收缩。由 (1)，源只须在当处的单位读取，费用至多 $C a$。故
$$
 \begin{aligned}
           |A_s^u(X)|&\le C a\,m(X),\\
       A_s^u(X)-A^u_{s^+}(X)
                    &=P[X\,\mathcal J_s(\Lambda_B-\Lambda;u(s))]
                                          +O_\diamond m(X).
 \end{aligned}                                                       \tag{3}
$$
差式中一次中心化的移去用[正能量均值 (5)](../extended/insertion.md#体积项)。该外端与局部项和体积项的连接将在定标时使用。

## 减后只有异能量源

令
$$
       U_{q,s}=\overline C_{q,s}-C^u_{q,s},\quad
          A'_s=\overline A_s-A^u_s,\quad
               z_s=(x_{h,s})_{h\le D,\ h\ne3}.
$$
$U_{q,s}$ 可在 $\mu e^s$ 壁以 $C a d^{-\varepsilon/20}$ 支付，$A'_s$ 在原内盒的壁一阶对偶范数有同一上盖。对 $q>0$ 的局部项及任意外端输入，(1)–(3) 和 [C177 (2)–(3)](interior.md#局部接触项) 给
$$
 \boxed{\begin{aligned}
   U_{q,s^+}T_{q,s}
       &\equiv_q B^q\big(U_{q,s}
              +\mathcal J_s((L_{Bc}-L_c)/3;z_s)\,W_q(s)\big)
                             +O_{m,\diamond},\\
    A'_s(X)-A'_{s^+}(X)
       &=P[X\,\mathcal J_s(\Lambda_B-\Lambda;z_s)]
                                      +O_\diamond m(X),\\
       z_{s^+}&=J_s z_s,\qquad
             J_s=\bigoplus_{h\le D,\ h\ne3} B^{3-h}T_h(s,b).
 \end{aligned}}                                                     \tag{4}
$$
$\equiv_q$ 仅忽略输入中心处能量 $q$ 的准确原始列，所有较低及较高能量均未消去。各式只在 $|s-t|\le 9\omega_0\mathscr L$ 上要求，因整个 $H$ 的使用留在小窗口，特解在更远处只用 $u$。这里 $J_s$ 在每个固定块都与单位谱有严格间隙。
