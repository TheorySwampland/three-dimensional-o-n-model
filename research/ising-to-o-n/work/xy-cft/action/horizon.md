# 由凸切口取得整条光面上的模可加性

**研究推导，待复核。** 用[外楔的交](convex.md)的同一磁场极限。证明分片线性凸剖面上的模平移可以线性叠加，再用群差得到一般分片线性剖面的代数及交并公式。这里没有假定共形或双锥时间片。所用思路来自[光锥上有序切口的证明](../energy/profile.md)，区别是仿射剖面现在对应楔形，只在一根无界横轴上取比较。

## 结论

令 $\mathcal L$ 为实轴上的连续分片线性函数空间，只许有限个折点，两端各自最终仿射。采用 $u=t+x,\ v=t-x$ 的符号，剖面 $f$ 在光面 $u=0$ 上表示 $v<-f(y)$。记 $V_0(t)=\Delta_W^{-it/(2\pi)}$，$W=\{u>0,v<0\}$。存在交换的一参数酉群
$$
            U_f(s)=e^{-isP_f},\qquad f\in\mathcal L,
$$
都保持真空，满足
$$
 \begin{gathered}
 U_{af+bg}(s)=U_f(as)U_g(bs),\qquad
           V_0(t)U_f(s)V_0(-t)=U_f(e^{-t}s),\\
             P_f\ge0\ (f\ge0),\qquad P_1=P_v,\quad P_y^{\rm cut}=B/2.
                                                                    \tag{1}
 \end{gathered}
$$
最后一项是函数 $f(y)=y$ 的生成元，用上标与空间动量区别，$B$ 是零向旋转生成元。令
$$
  \mathcal A_f=U_f(1)M(W)U_f(-1),\qquad V_f(t)=\Delta_f^{-it/(2\pi)} .
$$
则
$$
 \boxed{\begin{aligned}
   \mathcal A_f&=\widehat{\mathcal A}_f  &&(f\text{ 凸}),\\
   \mathcal A_{\max(f,g)}&=\mathcal A_f\cap\mathcal A_g,\qquad
   \mathcal A_{\min(f,g)}=\mathcal A_f\vee\mathcal A_g,\\
   V_f(t)&=U_f(1-e^{-t})V_0(t),\\
   V_f(t)\mathcal A_g V_f(-t)&=\mathcal A_{f+e^{-t}(g-f)} .
 \end{aligned}}                                                     \tag{2}
$$
尤其任意 $f,g$ 有四模等式
$$
      V_f(t)V_{\min(f,g)}(-t)=V_{\max(f,g)}(t)V_g(-t).
$$
对非凸函数，这里的 $\mathcal A_f$ 是用 (1) 构造的。下面还给出只用普通楔形及有限次代数交、并的表达。

## 半侧模包含

先仅用凸函数，暂以 $\mathcal A_f$ 表 (2) 第一行右侧的外楔交。对仿射 $l$，以[仿射酉群](convex.md#定义)记 $U_l$。对任意凸 $f$，由逐个外楔的几何变换有
$$
          V_l(t)\mathcal A_f V_l(-t)=\mathcal A_{l+e^{-t}(f-l)} .
                                                                    \tag{3}
$$
事实上 $U_l(1)$ 同时把仿射上边从 $a$ 搬到 $a+l$，$V_0(t)$ 则将每个仿射上边乘 $e^{-t}$。取交即得。

回顾[半侧模包含公式](../energy/horizon.md#标准模作用)。若 $f\le g$ 且对所有实 $t$ 已知
$$
          V_f(t)\mathcal A_g V_f(-t)
                             =\mathcal A_{f+e^{-t}(g-f)},
$$
则有正生成元的酉群 $U_{f,g}(s)$，酉参数取负号，使
$$
 \begin{aligned}
      V_g(t)&=U_{f,g}(1-e^{-t})V_f(t),\\
      V_f(t)U_{f,g}(s)V_f(-t)&=U_{f,g}(e^{-t}s),\\
      \mathcal A_{f+s(g-f)}
         &=U_{f,g}(s)\mathcal A_f U_{f,g}(-s)\qquad(s>0).
 \end{aligned}                                                       \tag{4}
$$
最后一行先在 $s=1$ 由半侧模包含取得，再用上一行与已知作用得到。两代数的循环分离性见[外楔交](convex.md#定义)。

特别地对每个非负凸 $f$，定义 $U_f=U_{0,f}$，与正常数的已知酉群一致。这给出 (1) 中的伸缩与 $U_{cf}(s)=U_f(cs)$，$c>0$，后者只须按 (4) 对 $cf$ 的代数取模群。若 $l\le f$ 为任意仿射下界，按 (3) 可取 $U_{l,f}$。则
$$
       U_f(s)=U_{l,f}(s)U_l(s) .
$$
先由三份模群在 $s=1-e^{-t}<1$ 上取得此式。对 $s,s'$ 及 $s+s'$ 同时使用，让 $s,s'$ 在零附近，群律给出 $U_{l,f}(s')$ 与 $U_l(s)$ 交换。两群因此完全交换，乘法等式在整轴成立。

## 只需要一小段参数

称 $f$ 满足增长条件，若它凸且存在 $\kappa>0$ 使 $f(y)\ge\kappa(1+|y|)$。先令 $f,h\in\mathcal L$ 均满足此条件。写 $h=\max_j l_j$ 为有限个仿射函数的最大值。固定 $\delta>0$ 使
$$
                         -\delta l_j\le f\qquad\text{对所有 } j.
$$
对 $F=f+r h$，$r\ge0$，取 $G=2F+\delta h$。从 (4) 的基准 $a=-\delta l_j\le F$ 出发，得到
$$
     V_F(t)\mathcal A_{2F-a} V_F(-t)
                    =\mathcal A_{F+e^{-t}(F-a)} .                    \tag{5}
$$
事实上 $V_F(t)=U_{a,F}(1)V_a(t)U_{a,F}(-1)$，将 (4) 中的 $s=2$ 变成 $s=1+e^{-t}$。用[外楔上确界 (2)](convex.md#定义)将所有 $j$ 取交，得
$$
        V_F(t)\mathcal A_G V_F(-t)=\mathcal A_{F+e^{-t}(G-F)} .
$$
故 (4) 适用于 $F,G$。与上节相同的三群计算给 $U_G(s)=U_{F,G}(s)U_F(s)$，两因子所属的群交换。对 $x>0$，沿 (4) 最后一行再取模群，得
$$
           U_{F+x(G-F)}(s)=U_F((1-x)s)U_G(xs).
$$
除以 $1+x$，即对 $0<z<\delta$ 有
$$
       U_{F+z h}(s)=U_F(s)\left[U_G(zs/\delta)
                                      U_F(-2zs/\delta)\right].      \tag{6}
$$

所以在 $[r,r+\delta)$ 上，参数 $r'$ 对应的 $U_{f+r'h}$ 由两组交换群作仿射组合。相交于正长区间的两份表达必有同一斜率群。确实取交集内两个不同的值，一份乘另一份的逆，以全部实 $s$ 读出斜率群。再由一点得同一截距群。由重叠延伸，存在与 $U_f$ 交换的群 $L$ 满足
$$
                        U_{f+r h}(s)=U_f(s)L(rs)\qquad(r\ge0).
$$
除以 $r>0$，$h+f/r$ 在 $h$ 与 $(1+C/r)h$ 之间。对应的代数沿 $r\uparrow\infty$ 递增生成 $\mathcal A_h$，因为 $(1+C/r)h$ 的代数是用趋于恒等的推进共轭所得。模群遂逐个强收敛，见[递增图收敛](../equality/split.md#缩小一条分隔带)。所以 $L=U_h$。这就证明了满足增长条件的函数间的交换和加性。

## 群差和仿射基准

任一 $f\in\mathcal L$ 是两个满足增长条件的凸函数之差。具体将各折点向下的斜率跳跃用相应倍数的 $(y-y_j)_+$ 补回，再共同加足够大的 $C(1+|y|)$。按群差定义 $U_f$，由加性无歧义，得到 (1) 的线性与伸缩。若 $f\ge0$，取上述表示 $f=g-h$。因为 $\mathcal A_g\subset\mathcal A_h$，$U_g(1)U_h(-1)$ 把 $\mathcal A_0$ 共轭至其子代数。下面再用一次半侧模包含验证正性。

先对仿射函数 $l$，取满足增长条件的 $f\ge l$。从 (4) 的 $U_{l,f}$ 取 $x$ 在一附近，使 $l+x(f-l)$ 仍满足增长条件。把相应代数写成 (4) 的共轭并取模群，得
$$
             U_{l+x(f-l)}(s)=U_f(xs)U_l^{\rm geom}((1-x)s).
$$
右边的 $U_l^{\rm geom}$ 是原来的几何酉。左边用刚定义的线性群差，便认出两种 $U_l$ 完全一致。

对一般 $f\ge0$，前述包含经推进给
$$
            U_f(s)\mathcal A_0 U_f(-s)\subset\mathcal A_0\qquad(s>0).
$$
右侧代数与 $s=1$ 的左侧代数遂有半侧模包含，因 $s\ge1$ 时左侧代数包含于 $s=1$ 的左侧。又 $s=1$ 的模群恰为 $U_f(1-e^{-t})V_0(t)$，所以由半侧模包含的正生成元结论有 $P_f\ge0$。

若 $f$ 凸而非仿射，在其两端斜率之间严格取一条斜率，再选截距足够低的仿射函数 $l$，则 $f-l$ 满足增长条件。用 $U_l(1)$ 把 $\widehat{\mathcal A}_{f-l}$ 搬到 $\widehat{\mathcal A}_f$，即得 (2) 第一行。其余所有 $f$ 用群差定义代数。由 $U_f(1)$ 保真空及 (1)，得到 (2) 中的两项模作用。

## 取交与取并

任意 $f,g\in\mathcal L$ 可同时加一个足大的分片线性凸函数 $k$ 使两者都凸。此时最大值给交，由[外楔交 (2)](convex.md#定义)即得。再用 $U_k(-1)$ 共轭撤去 $k$，给任意一对的最大值等式。

记楔的模共轭为 $J_0$。对所有 $f\ge0$，由上节的正向半群包含和 [Borchers 定理](https://arxiv.org/pdf/1806.04967#page=9)，
$$
                    J_0 U_f(s) J_0=U_f(-s).
$$
也可由半侧模包含的模共轭公式取得。对群差仍成立。于是
$J_0\mathcal A_f J_0=\mathcal A_{-f}'$。将最大值等式用于 $-f,-g$ 后取模共轭及交换子，即得最小值等式。

最后，每个 $f\in\mathcal L$ 都可用有限个仿射函数经最大最小运算取得。事实上写作两个有限凸折线之差 $\max_i a_i-\max_j b_j=\max_i\min_j(a_i-b_j)$。故
$$
                   \mathcal A_f=\bigcap_i\bigvee_j M(W_{a_i-b_j}).
$$
不同表达式在代数上给同一结果。这一步保留代数的交和并，不能先将各楔替换为一次实空间再作交并。对有界的一般切口也未以此证明原格实现。
