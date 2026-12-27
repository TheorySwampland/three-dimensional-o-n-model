# 只给共同的薄外圈，条件似然比的误差可任意小

**研究推导，待复核。** 在[两动点的镜像消去](absorb.md#结论)及同一时刻工作。保持该页的 $M,A,g$。先取固定 $0<y<g/100$，再取 $0<v<y/10$，选[分组](clump.md#固定的幂)的 $\delta>0$ 满足 $x\delta<v/10$。其中 $v$ 在本页是厚度的指数，分组阶段已取最后一步。置
$$
            r=\lfloor d^{-y}\rfloor,\quad w=\lfloor d^{-v}\rfloor,
     \qquad C=B_r,\quad \Lambda'=B_{r+4w},\qquad W=\Lambda'\setminus C.
$$
$W$ 也表其上全部报告。对任一 $0<\theta<g/2$ 取
$$
                   O_\theta=\{|\ell_W|>d^\theta\},\qquad
                            \ell_W=\log(p_W/q_W).
$$

## 两端独立抽样

对任一只读 $C$ 内的事件 $\Gamma$，
$$
 \boxed{\begin{aligned}
        p(\Gamma)&\le e^{d^\theta+C_K d^g}q(\Gamma)
                                   +p(\Gamma\cap O_\theta)+d^{5M},\\
        q(\Gamma)&\le e^{d^\theta+C_K d^g}p(\Gamma)
                                   +q(\Gamma\cap O_\theta)+d^{5M}.
 \end{aligned}}                                                       \tag{1}
$$
这里没有将 $O_\theta$ 按体积支付，亦不要求两侧给定 $W$ 后已有任何整盒重叠。

说明[试验下界 (2)](../trial/bound.md#只凭地方支配给整盒的单向对数下界)用于薄外圈的几何。改取
$$
               U=B_{r+w},\quad D=B_{r+2w},\quad
                        I'=B_{r+w+2L}.
$$
$w\gg m=C_1 L^4$。沿[着色试验](../trial/color.md#地方抽样)令 $D\setminus U$ 在前，$U$ 中按同样的颜色顺序。各步的地方锥半宽仍至多 $m$。凡 $i\in I'$，$i+B_m$ 在 $\Lambda'$ 内，若碰 $U^c$ 即与 $C$ 不交。因此[校准及有限范围](../trial/color.md#有限范围)原样有效。对[真角改写 (3)](rewrite.md#精确的两端式)，两份真角在 $U^c$ 相同，任一受影响的长方块外沿、起点以及全部混差均在 $I'$，所用 $L$ 长端点公式的各起点距 $D^c$ 大于 $L+2$。平滑的单位平移差只在 $I'$ 外缘留下，那里两套记录相同。故逐样本恒等式不变，余下各次完整报告环只需厚度 $cL$，多项式项数至多 $(1+r)^C$。这说明[两个方向相减 (4)](signed.md#同一外圈的两份记录)对新的盒组成立，仍能用任意固定负幂作地方支配倍数。

在 $O_\theta^c$ 上按 $\mu_W=(p_W+q_W)/2$ 取同一份外圈 $a$，保留原质量。分别独立抽 $Y\sim p(\cdot\mid W=a),Y'\sim q(\cdot\mid W=a)$，另可各自在自己的真全格样本上给出其余记录。每边受自己的二倍上盖。按[无大组结论 (1)](absorb.md#结论)去掉至多 $C d^{6M}$ 的质量。剩下的每份记录都没有 $E_i$，故在对侧各所用局部盒有 $2e^{A\mathscr L}$ 的支配倍数，可直接在留下的表对子测度上用两个方向相减。给出的外圈完全相同，故在 $r+w/4$ 到 $r+w/2$ 之间找[同一个求和边界](absorb.md#同一个求和边界)，按[准确和 (3)](signed.md#不截掉实际差)改变 $I'$ 的边界。两份有号和的差至多 $C_K d^g$。因此除了总质量 $C d^{6M}$ 外，
$$
     \log\frac{p(Y_C\mid a)}{q(Y_C\mid a)}
           -\log\frac{p(Y'_C\mid a)}{q(Y'_C\mid a)}
                                  \le C_K d^g .                     \tag{2}
$$
两只外圈对数准确相消。用全表延长只为判定例外质量，(2) 本身只读有限盒。

给定 $a$，式 (2) 的左端正是乘积测度 $p(\cdot\mid a)\otimes q(\cdot\mid a)$ 相对交换两侧后的对数密度。以第一槽的 $\Gamma$ 作测试，在 (2) 成立部分直接换成交换后的测度，再放开这一限制。对 $a$ 按 $p_W$ 而非 $\mu_W$ 取积分仅使例外增大二倍，且 $O_\theta^c$ 上 $p_W\le e^{d^\theta} q_W$，即得第一行。以第二槽的 $\Gamma$ 作测试并按 $q_W$ 积分，得第二行。以上从未用两侧各自的高概率集合有交集。

## 一枚内端的大似然

若 $\Gamma$ 是 $C$ 内某个子表上 $\{\pm\ell> d^\tau\}$，$0<\tau<\theta$，则
$$
                   \mu(\Gamma)\le C d^{-\tau}
                                      [P(\Gamma\cap O_\theta)+d^{5M}]
                                                                    \tag{3}
$$
其中 $P$ 为该符号的大概率一侧。确实 $\Gamma$ 上两边相差的倍数至少 $e^{d^\tau}$，在 (1) 吸收较小一侧即可。若将 $\Gamma$ 取为 $\{\pm g>d^\tau\}$，用 $\ell=2\operatorname{arctanh}g$，仍有相同估计。下一页只需把最内端选为一座多项式对数宽的盒。
