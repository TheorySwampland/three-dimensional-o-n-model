# 局部事件与稀有末表同时出现时的两道薄壳

**研究推导，待复核。** 用[同参访问](../rarity/peak.md)、[两律上界](../extended/exterior.md)及[末位投影](../rarity/guard.md#两种可丢弃的坏事件)。$H\asymp d^{-\varepsilon}$，$\mathscr L=\log(e/d)$，$p$ 为实际细表，$q$ 为一份固定不动字母律，$\mu=(p+q)/2$。$\Gamma,\pi$ 是末表事件和混合概率。只在固定 $q$ 一侧用磁球面任意预选带的低矩与高能展开，不假定实际侧的高能完备。

取
$$
      0<\alpha<\beta<1,\quad
      t=\lfloor H^\alpha\rfloor,\quad T=\lfloor H^\beta\rfloor,\quad
      h=\lceil C_0\mathscr L\rceil .
$$
给定预定中心 $x$，取本地事件 $F$，它只读 $x+B_t$ 中的细字母及私有资料。设
$$
                      p(F)\le d^{9\rho/10}.
$$
可以把 $x+B_{t/2}$ 中全部预定坏点先取并，条件只须对并成立。这里坏点可取[试验表](../trial/pair.md#三种检验)的前两类，在其阈值取充分小的固定 $d$ 幂、$\gamma_0$ 充分近 $\rho$ 时，由该页 (1) 及 $t^3\le H^3$ 即可。

## 壳上所见的极端比值

用两份完整的细字母，
$$
      W_u=\{y: 3u\le |y-x|_\infty\le 3u+h\},\quad
            u=t,T,\qquad W=W_t\cup W_T .
$$
位置集和其上的读数同记。亦可在半径上作固定比例改变，要求壳给满、内外有余量。取 $\xi=\rho/20$。有
$$
 \boxed{\quad
   p\left(F,\Gamma,\ \log(p_W/q_W)\le \tfrac{\rho}{4}
                                     \log(1/d)\right)
        \le C d^\xi\pi + C d^{\,13\rho/10}. \quad}                 \tag{1}
$$
这给出了条件于末位时所需的方向。它不要求 $p/q$ 在 $F$ 的本地表上本来很大。

先投掉距 $x$ 不超过 $3H$ 的末位，投影 $\Gamma'$ 有 $p(\Gamma')\le C\pi$，只用了最后一次更新的共同正底和不交格胞。两道壳均在删后读数以内，各留一段正距离。令
$$
             \mathcal E_u=\left\{p(F\mid W_u)>d^\xi\right\}.
$$
$p(F\mid W_u)$ 由有限表在 $p$ 下的条件平均定义。将同一份字母函数读在 $q$ 上时也不改这一定义。由[整环平均分隔](../relative/matched.md#结果)有
$$
       p(F,\Gamma,\mathcal E_u^c)\le p(F,\Gamma',\mathcal E_u^c)
                             \le C d^\xi\pi+C d^{10}.
$$
此处 $C_0$ 足够大，可同时抵消半径的任意预定固定幂。按 Markov 不等式及[对数步的距离](../rarity/peak.md#同一参照下的任意对数长度)，
$$
          p(\mathcal E_u)\le d^{17\rho/20},\qquad
          q(\mathcal E_u)\le 2p(\mathcal E_u)+C d^\rho T^{a\rho}.
$$
在 $q_W\le 2p_W$ 上直接比较，余下用整盒的混合距离收费，故用的不是总变差的一次估计。由 $a\varepsilon<1/1000$，两份 $q$ 概率也至多 $C d^{17\rho/20}$。

在 $q$ 上按[固定场两端 (4) 的证明](../extended/exterior.md#全部局部费用)用同心球和中间的径向热步。任取 $\iota>0$，任取大 $A$，得
$$
    q(\mathcal E_t\cap\mathcal E_T)\le C_{\iota,A}
             \big(q(\mathcal E_t)q(\mathcal E_T)\big)^{1-\iota}
                   + C_A(t/T)^A\sqrt{q(\mathcal E_t)q(\mathcal E_T)}
                                  \le C d^{8\rho/5}.
$$
先取 $\iota<1/30$，再取 $A\varepsilon(\beta-\alpha)>4$。传到 $p_W$ 且只在 (1) 的上界内最多付 $d^{-\rho/4}$，所余幂 $27\rho/20>13\rho/10$，证毕。

## 改在中间格长读壳

也可取原有链的任一中间层，格胞边长 $s=b^j\ge1$，$sh=o(t)$。两道壳以该层完整报告覆盖，按本层宽 $h$ 取整，要求内支撑仍与 $F$ 相隔且外支撑仍在 $\Gamma'$ 以内。每枚 $F$ 所用的祖先及私有数不可跨过本层的壳。由于[完整报告两端](../relative/matched.md#结果)允许 $F$ 读本侧的全部真角及私有数，(1) 仍成立，将 $p_W,q_W$ 改为这张中间表的边缘。固定 $q$ 有 $q K^j=q$，真球面上仍只需这张表的两壳。

作为一项无条件上界，令 $E=\{\log(p_W/q_W)>(\rho/4)\log(1/d)\}$，则
$$
             \mu(E)\le C d^\rho \mathscr L^{a\rho}
                                      (T/(s h))^2.                 \tag{2}
$$
在该层用[稀疏补读 (1)](sparse.md#结论)到含 $O(h)$ 半宽的共同顶层为止。第 $l$ 层覆盖数至多 $C(1+T/(s h b^l))^2$，按几何级数求和。取足够大的 $C_0$ 吸收每项指数误差即可。

取格边长可比 $t$ 的一批立方块覆盖 $B_{H^{1+\nu}}$，$0<\nu\le1/6$，每块的事件 $F$ 均如前。对各块使用相应的两壳，有
$$
       p\left(\Gamma,\ \bigcup_x F_x,\ \bigcap_x E_x^c\right)
                                           \le C\pi d^{\xi/2}.
                                                                    \tag{3}
$$
应用 (1) 对 $C H^{3+3\nu}/t^3$ 个块取并，利用 $\pi\gtrsim d^\rho/\mathscr L$ 和 $\varepsilon<1/5000$。因此实际近区坏点在条件于末表后，除了右边的误差，一定给出同一份粗细链上一对互离薄壳的强似然比。可同时取全部 $O(\mathscr L)$ 个中间格长，此时略降右边的幂。

(2) 单独对这些块求和再除以 $\pi$，会留下 $H^{3+3\nu} t^{-3}(T/(s h))^2$ 和对数幂。即使把 $s$ 取到 $t/h$ 附近，仍不能直接认为可忽略。
