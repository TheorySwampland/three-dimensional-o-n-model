# 原格相位板的能带检测

**研究推导，待复核。** 沿用[原格短时间频带](rhythm.md)的三维最近邻自由 XY、$\beta_\chi$ 与非零全格距磁极限 W，以及其记号。以下在真实整面上工作，不用标准柱曲率、原格实时间局域性或向连续场收敛的速度。以 $l=1,2$ 分别表示等时线窗及等时面窗。取有界时间区间内的紧支光滑双分量窗 $f_s(x)$，令 $M_s=M_{f_s}$，假设
$$
             \inf_s\int_{\mathbb R^l}|f_s(x)|^2dx>0 .                 \tag{1}
$$
下文可对这类窗的紧族一致地做。固定 $\alpha$ 满足
$$
          (l+1-q)/2<\alpha<1-(q-l)_+ .
$$
$l=2$ 用了 $q>1$，$l=1$ 用了 $q<2$。对 $1\le T\le R^\alpha$，令
$$
               U_s=\exp(\mathrm i a T M_s),\qquad a=1/R .
$$
则有 $\beta,c,C>0$，在任一固定正长度的子区间上
$$
         \boxed{\qquad
            \left\|\prod_{s\ {\rm 逆序}}P_a U_s\right\|
                      \le C e^{-c T^\beta}.
                \qquad}                                              \tag{2}
$$
时间取 $a$ 的整数倍，最早的格层作用在右边。注意 (2) 是原格整层二次空间上的算子范数界，体相位和**单张**坐标平面相位均允许任意颜色组合。证明给很小的 $\beta$，只求对原格一致。

## 热传播的估计

缩小 $\gamma>0$，取 $h\asymp T^{-\gamma}$ 为 $4a$ 的倍数。以下只考虑 $T\to\infty$。取 $q_+>q$ 足够接近，$\delta_l=(q_+-l)_+$，使
$$
       Rh^2\to\infty,\qquad
       \frac{T}{R}\,(R^{\delta_l}+h^{-1})=o(\sqrt\eta),\qquad
       T h^3\to\infty ,
        \qquad \eta=h^{l-q+o(1)}                                     \tag{3}
$$
其中 $\eta$ 取[原格频带的精确定义](rhythm.md#记号和结论)。确实 $T/R^{1-\delta_l}$ 已有固定严格负幂，先定 $\alpha,q_+$ 再取足够小的 $\gamma$ 即可。

取 $2-q<\lambda<1$，$L=h^{-\lambda}$，取 $E=h^{-e}$，$e>0$ 足够小且小于 $\lambda$。用 $Q=P_h(1-P_h)^m$，$m$ 按[频带式 (1)](rhythm.md#记号和结论)取足够大。省略 $s$ 记 $M=M_s$。用
$$
                 \mathcal D(v)=a^{-1}\langle v,(I-P_a)v\rangle .
$$
谱权与 $\min(H,R)$ 可比。

先记三条重复热板界。对 $1\le A\le B\le R$，
$$
 \begin{aligned}
      \|\Pi_A M\Pi_B\|^2&\le C(A+B^{\delta_l}),\\
      \|M^j\Pi_A\|+\|M^j P_d\|
          &\le C_j(A+R^{\delta_l})^{j/2},
            \qquad j=1,2,\quad d\asymp 1/A,\\
      \|\Pi_A M v\|&\le C\sqrt A\|v\|+C\sqrt{\mathcal D(v)} .
 \end{aligned}                                                        \tag{4}
$$
第二式中的 $d$ 可先取正的整步，允许相差固定倍率。说明前两式。在 $\Pi_A,\Pi_B$ 处各提出时间 $\asymp 1/A,1/B$ 的热因子，撤去时只付常数。重复放置所得板和伴随板。沿每条腿对另一窗作绝对二点积分，时间间距为 $t\le1$ 时至多 $C(t+a)^{-\delta_l}$，$t>1$ 时至多 $Ct^{-q_-}$，由两端二点幂界逐壳求和。第一式中相邻近对间隔至少 $c/B$，其余按间隔 $c j/A$ 求和，因 $\delta_l<1<q_-$ 至多 $C A$。第二式中同板取 $t=0$ 即可。按 Wick 逐腿求和并对正板取根，得所示界。第三式把 $v$ 分成 $\Pi_A$ 部分、从 $A$ 到 $R$ 的二进能带及 $R$ 以上部分。每一带上除以 $\mathcal D^{1/2}$ 的代价至多 $C(\sqrt{A/B}+B^{(\delta_l-1)/2})$，末带取 $B=R$ 用第二式。对二进带求和即得。

## 检测器

置
$$
            C_s=\eta^{-1/2}Q M_s\Pi_E,\qquad
            B_s=\mathrm i(C_s-C_s^*).
$$
按[频带界 (2)](rhythm.md#记号和结论)，
$$
         \|B_s\|\le C,\quad
         \|B_{s+a}-B_s\|\le C a,\quad
         \|H^{1/2}B_s\|\le C h^{-1/2}.                               \tag{5}
$$
中式对时间差商的同一紧族应用上界即可。$C_s=P_{h/2}D_s\Pi_E$，其中 $\|D_s\|\le C$，因把 $Q$ 改为 $P_{h/2}(1-P_h)^m$ 后仍有该上界。故由 (4)
$$
                   \|[M_s,[M_s,B_s]]\|
                               \le C(R^{\delta_l}+h^{-1}).             \tag{6}
$$

核心是高于 $L$ 的输入在检测中只有小误差。对某个固定 $\epsilon>0$，
$$
              |\langle M C_s v,(1-\Pi_L)v\rangle|
                       \le C h^\epsilon \sqrt\eta\,
                                         \|v\|\sqrt{\mathcal D(v)} .    \tag{7}
$$

**等时线窗。** 此时 $\sqrt\eta=h^{-(q-1)/2+o(1)}$ 趋无穷。以二进能带 $B\ge L$ 对 $(1-\Pi_L)v$ 分段。用 (4) 和左因子 $P_{h/2}$ 得
$$
       \|\Pi_B M P_{h/2}\|^2\le
       C\left(\min(B,h^{-1})+\max(B,h^{-1})^{\delta_l}\right)
                         \qquad(1\le B\le R).
$$
确实在 $P_{h/2}$ 处也作二进分带，$h^{-1}$ 以上的带有指数衰减，$R$ 以上用 (4) 第二式。于是 (7) 左边除以 $\|v\|\sqrt{\mathcal D(v)}$ 后至多
$$
             C\left(1+|\log h|+ h^{-(q_+-1)/2}/\sqrt L\right).
$$
这里 $L$ 到 $1/h$ 的各带付 $C(1+h^{-\delta_l/2} B^{-1/2})$，更高的带付 $C((Bh)^{-1/2}+B^{(\delta_l-1)/2})$，超过 $R$ 的尾部再用 (4) 第二式和 $\min(H,R)$。取 $q_+-q<\lambda$ 即得 (7)。

**等时面窗。** 此时 $\sqrt\eta\to0$。需要比 (4) 作用于 $M P_{h/2}$ 更细的界。事实上
$$
                         \|M C_s\|\le C\sqrt{E(1+|\log h|)} .         \tag{8}
$$
取正整数 $p\asymp 1+|\log h|$，对 $u=(j+1)h$，$0\le j\le m$，有
$$
               \|M^{p+1}P_u M\Pi_E\|^2
                        \le (C(p+2)E)^{p+2}.                         \tag{9}
$$
如 (4) 那样在 $\Pi_E$ 提出时间 $\asymp1/E$ 的热因子，反复放置板与伴随板。每两板有 $2p+4$ 条腿，同胞行和不超过 $C(p+2)$，因为等时二点对面窗一致可积。跨胞行和不超过 $C(p+2)E$。按逐腿 Wick 上盖即得 (9)，常数 $C$ 与 $p$ 无关。

取 $K^2=C'(p+2)E$，$C'$ 足够大。将 $M C_s$ 在 $|M|\le K$ 与其余部分分开。前者用 $\|C_s\|\le C$，后者展开 $Q$ 后由 (9) 上界为
$$
        C_m \eta^{-1/2} K^{-p}(C(p+2)E)^{(p+2)/2}\le 1 .
$$
这证明 (8)。因 $\|(1-\Pi_L)v\|\le C\sqrt{\mathcal D(v)/L}$，只要 $e<\lambda-(2-q)$ 即有 (7)。

## 相位和热损失

下式对 $\|v\|\le 1$ 成立，必要时再缩小 $e,\epsilon>0$，
$$
        \langle v,\mathrm i[B_s,M_s]v\rangle
         \ge \sqrt\eta\left(c\|v\|^2-C h^\epsilon(1+\mathcal D(v))\right).
                                                                        \tag{10}
$$
左侧为 $2\operatorname{Re}\langle C_s v,M v\rangle-2\operatorname{Re}\langle C_s^* v,M v\rangle$。第一项把右端 $v$ 换成 $\Pi_L v$，由 (7) 控制误差。所留部分按[频带主项 (1)](rhythm.md#记号和结论)为
$$
         2 c_{m,l}\sqrt\eta\int |f_s|^2 \|\Pi_E v\|^2
                              +o(\sqrt\eta)\|v\|^2 .
$$
用 (1) 和 $\|\Pi_E v\|^2\ge\|v\|^2-C\mathcal D(v)/E$。第二项中 $C_s^*v\in\Pi_E\mathcal H$，且
$$
   \|C_s^*v\|
     \le\eta^{-1/2}\|\Pi_E M Q^{1/2}\|\|Q^{1/2}v\|
     \le C\sqrt{h\mathcal D(v)}
$$
由同一频带主项及 $Q\le C h\,a^{-1}(1-P_a)$。再用 (4) 第三式，因 $h E/\eta\to0$ 有固定幂次余量，得到 (10)。

设 $v_{s+a}=P_a U_s v_s$，从某段内单位向量开始。记 $w_s=U_s v_s$，则
$$
          \sum_s a\mathcal D(w_s)\le 1,\qquad
                        \mathcal D(v_{s+a})\le\mathcal D(w_s).         \tag{11}
$$
这是热传播的平方范数损失。相位一步对 $B_s$ 期望的改变量由 (6)、(10) 从下界为
$$
    a T\sqrt\eta\left(c\|v_s\|^2-C h^\epsilon(1+\mathcal D(v_s))
                           -o(1)\right) .
$$
这里二阶余项用 (3) 吸收。热传播一步的改变量绝对值由 (5) 至多
$$
              C a h^{-1/2}\sqrt{\mathcal D(w_s)} ,
$$
因为 $I-P_a$ 在配对两端各放一个平方根即可。检测器本身移动另付 $C a$。

取 $0<\kappa<\min(\epsilon,1/2)$。在长度 $d\asymp h^\kappa$ 的任一子段若末态范数至少 $1/2$，则各步皆如此。略去首步对第二步之前的比较，以免首个输入能量无界。由 (11) 求和，末态和第二步输入的检测器期望差至少为
$$
                c' d T\sqrt\eta
                - C h^\epsilon T\sqrt\eta
                - C\sqrt{d/h} - C d .
$$
这由 (3) 趋无穷，与 (5) 矛盾。故每段的范数至多 $1/2$。在固定正长度中排入 $\gtrsim h^{-\kappa}$ 段，余段只用压缩，得 (2)，可取 $\beta=\gamma\kappa$。
