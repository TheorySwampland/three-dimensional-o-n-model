# 一端为正驻定律时整盒割线只用磁三次窄带

**研究推导，待复核。** 采用[熵势和同一补读顺序](../joining/order.md)的两端输入。$p=p_t$ 是通过 $Q$ 的实驻定字母律，整个比较窗口用同一参数。$q_j$ 为三维临界自由 XY 上的一条实际字母链，向粗为正，$q_{j+1}=K_*q_j$，$K_*p=p$。允许 $Q$ 的完整物理空间有任意额外荷。实际端只要求共同的单字母正底、各指定前缀的完整带、[单律势的相邻更新](../analytic/commute.md#结论)和所需的固定高矩，不使用其物理低行，也可换成另一条具备上述输入的链。特别另一端也可以是同图上的实驻定律。

## 距离和结论

固定 $1<\rho<\infty,\ a\ge4$，记
$$
    d_{\rho,a}(j)=\sup_{n\ge1}(1+n)^{-a}
             \left\|\frac{q_{j,B_n}-p_{B_n}}{q_{j,B_n}+p_{B_n}}
                      \right\|_{\rho,(q_{j,B_n}+p_{B_n})/2} .
$$
给定
$$
            1<\gamma<\min(2,\rho),\qquad C_f>0 .
$$
存在共同实参数邻域，$C_*>C_f$ 足够大、$\lambda_*>0$ 足够小，使以下成立。$d\downarrow0,\ L=\log(e/d)$，要求在所用窗口
$$
                  d_{\rho,a}(j)\le d e^{\lambda |j|}
            \qquad (|j|\le C_* L,\ 0\le\lambda\le\lambda_*) .      \tag{1}
$$
记[移动窄带](transit.md)的 $B_t,\mathscr D_{t,z},J_t^x,\mathbf F$，令
$$
             \Delta x_j=(q_j-p)\mathbf F,\qquad
                       w=(J_t^x)^{-1}\Delta x_0 .
$$
则 $|w|\le C d$，对 $|j|\le C_f L$ 及任意半宽 $n$ 的实报告柱 $f$，有
$$
 \boxed{\begin{aligned}
          (q_j-p) f&=\mathscr D_{t,B_t^j w} f+
                             O((1+n)^C d^\gamma\|f\|_\infty),\\
             \Delta x_j&=J_t^x B_t^j (J_t^x)^{-1}\Delta x_0+O(d^\gamma),\\
       \Delta x_1-\Delta x_0&=
             J_t^x(B_t-1)(J_t^x)^{-1}\Delta x_0+O(d^\gamma).
 \end{aligned}}                                                     \tag{2}
$$
第一行对完整边缘的总变差一致，幂 $C$ 可依赖 $a,\gamma,\rho$。可先指定任意小 $\eta>0$ 使 $\|B_t^{\pm1}\|\le e^\eta$。若 $t\to0$，固定 $j$ 及 $f$ 时有
$$
               (q_j-p)f=D_{(J_0^x)^{-1}\Delta x_0} f
                        +o_{j,f}(1)|\Delta x_0|+O_{j,f}(d^\gamma).
                                                                    \tag{3}
$$
此处统一用实际减驻定的符号。把两端差及 $\Delta x$ 一起换号即为[实际割线](pillar.md)的次序。该页的 $\rho\ge2$ 固定柱及[任意物理荷的切向](meter.md)在此有直接加强。没有要求 $t$ 或实际端距 $Q$ 的大小受 $d$ 的某个固定幂控制。

## 以驻定端为唯一参照

选
$$
      \gamma<\gamma_0<\gamma_1<\gamma_2<\gamma_3<\min(2,\rho),
       \qquad 1<s_0<s<2,\qquad
                       \rho(1/s-1/u)>\gamma_3
$$
其中 $s$ 充分近于一，$u$ 充分大但固定。预留足够高的有限层权和若干严格更高的矩。从现在起 $\mathcal P,\mathcal L,\mathcal B$ 全用同一个 $p$。令
$$
                   V_j=C_p\big((F_{q_j})^\sharp-F^p\big),
$$
$C_p$ 减去本律均值，$\sharp$ 是[按逐层好集换律 (4)](../equator/overlap.md#将一份实际变量读在另一份律上)。特别 $V_j$ 在 $p$ 的各个所需固定矩有共同指数层尾。用[双向换律](../joining/order.md#换律和相对配对)及[后验差 (2)](../equator/balance.md#结论)得
$$
         V_{j+1}=\mathcal P V_j+N_j+E_j,\qquad
              \|E_j\|_{s,M;p}\le C_M d^{\gamma_2}.
                                                                    \tag{4}
$$
$N_j$ 是普通单位平移差的和，皆已居中，给定的有限高权下原函数在所需的一以上矩有有限费用。统一换律用 $d e^{\lambda C_* L}$，在选好 $C_*$ 后取 $\lambda_*$ 充分小，使 $\gamma_3$ 经此改动仍严格高于 $\gamma_2$。真实势的相邻步原函数可先换入，按[共同盒 (5)](../equator/overlap.md#将一份实际变量读在另一份律上)与平移交换至同样误差。对群及色序平均使用同一相位积分。因 $(4)$ 涉及势的常数已由 $C_p$ 去掉，不会有自由的真空系数。

由[弱矩谱 (1)](weak.md#结论)和[平移差的消去](weak.md#消去普通平移差)，$J N_j=0$，且所有 $\mathcal P^l N_j$ 对 $\mathcal B$ 配对亦为零。这一项逐个给定 $l$ 使用即可，按[条件协方差 (4)](../equator/columnpair.md#取一份连续的局部泛函)保证绝对求和。于是
$$
                 J V_{j+1}=D_b J V_j+O(d^{\gamma_2}).
$$
低于三次簇的非真空部分，由右端回代，在离右端 $C_1 L$ 步以上时一致为 $O(d^{\gamma_2})$。确实这些特征值的模一致大于一，右端 $|JV|$ 有共同上盖，$C_1$ 足够大。三次簇记 $z=J_c V_0$。在整个窗口可使
$$
                  J_c V_j=B_t^j z+O(d^{\gamma_1})
$$
只需取 $\|B_t^{\pm1}\|\le e^\eta$，$\eta C_*<(\gamma_2-\gamma_1)/2$。这一步允许向两侧迭代。

对高带从左端展开 (4)。$1-UJ$ 作用在初值或每份 $E_i$ 后，传播 $k$ 步由[弱矩谱](weak.md#结论)给 $C e^{-ck}$ 乘其 $s,M$ 范数，输出可在 $s_0,m$ 读。平移差只在配对时消去。取 $C_1$ 使初值传播 $C_1 L$ 步后代价小于 $d^2$。因此当 $j$ 离两端都有以上余量时，有
$$
 \begin{aligned}
        V_j&=U_c B_t^j z+\widetilde N_j+\widetilde E_j,\\
        \|\widetilde E_j\|_{s_0,m;p}&\le C d^{\gamma_1},\\
        |\mathcal B(g,V_j)-\mathcal B(g,U_c B_t^j z)|
                     &\le C d^{\gamma_1}\|g\|_{p_0,m;p}.
 \end{aligned}                                                       \tag{5}
$$
$m$ 可预取任意大固定数，$p_0>s_0/(s_0-1)$ 亦可取大。$\widetilde N_j$ 是传至当前时刻的普通平移差。$\widetilde E_j$ 可按 $V_j-U_c B_t^j z-\widetilde N_j$ 选。原函数即使先按 $b^{3k}$ 计算，仍只付 $d^{-C}$ 乘指数尾，在前 $O(L)$ 层可用 $d^{-C}$ 粗上盖。具体对 (4) 的原函数，用[后验增量 (3)–(4)](../equator/reveal.md#每次补读的范围)和[一次换律后重排](../equator/balance.md#把第一项移到它自己的位置)，除原势自带的平移差外，至多有 $O(L^3)$ 枚且平移长度 $O(L)$，在 $C L$ 以外有共同高矩指数尾。把各项按[一次给定整个终端](weak.md#一次给出整个终端)传递，适当降到仍高于 $s_0$ 的阶即可。尤其 (5) 的第一行在取根以前成立。

## 反向配对和检测

取半宽 $n$ 的柱 $f$，模至多一，先减去 $p f$，置 $f_l=\mathcal L^l f$。记 $\mathcal W_j=\mathcal W_{q_j,p}$ 为[有限盒的有号泛函](../equator/columnpair.md#取一份连续的局部泛函)。在 (5) 的范围用[反向一步 (5)](../equator/columnpair.md#结论)，得到
$$
       \mathcal W_i(f_l)=\mathcal W_{i+1}(f_{l+1})
                +\mathcal B(f_l,V_i)
                     +O((1+n)^C L^C d^{\gamma_2}).                \tag{6}
$$
确实可先把 $f_l$ 投到半宽 $C_2(1+n+L)$。按[反向预测 (4)](transit.md#反向的一步和固定检测柱)和 $\mathcal W,\mathcal B$ 的层权界，删尾及再作单步预测的误差均小于 $C d^3$，$C_2$ 充分大。余下有界柱支付实际尺寸的多项式。这里仅用 $p$ 预测，不将 $q_i$ 上的任意无限读数直接代到 $p$ 中。

令 $l_*=\lceil C_3 L\rceil$。把 (6) 用于 $i=j+l$，以 (5) 替换协方差。由[反向预测及望远镜 (4)–(5)](transit.md#反向的一步和固定检测柱)，末端 $\mathcal W$ 及无穷和的 $l\ge l_*$ 部分都可压在 $C(1+n)^C d^2$ 内。这里只需 $|B_t^j z|\le C$，已由 $JV_j$ 的共同上盖给出。故按[柱上的真实差 (2)](../equator/columnpair.md#取一份连续的局部泛函)有
$$
            (q_j-p)f=\mathscr D_{t,B_t^j z}f+
                              O((1+n)^C d^{\gamma_0}).
                                                                    \tag{7}
$$
$C_3$ 只须使 $\|B_t\|$ 的增长率严格小于 (4) 所用指数的一半，及留足 $d^2$ 余量。所有与层权、热步和私人核有关的指数可以先固定，再取 $C_1,C_3$，然后取 $C_*>C_f+C_1+C_3+4$，最后缩小参数球及折扣。没有让 $C_*$ 依赖三次簇内不同谱值的间距。

在 $j=0$ 的固定检测柱上读 (7)，得 $|z-w|\le C d^{\gamma_0}$ 及 $|z|\le C d$。在其余时刻把 $z$ 换成 $w$ 时，只要再使 $\eta C_*<\gamma_0-\gamma$，由[密度 (1)](transit.md#柱上的响应)得 (2)。三次簇的实际矩阵连续趋于一，故[固定柱的连续性](transit.md#反向的一步和固定检测柱)给 (3)。

证明只用驻定端的整胞谱。获得两端相应的高矩势和实际补读公式以后，(2) 本身无需任何一端的多球事件积、地方试验或更高的原格物理谱假设。
