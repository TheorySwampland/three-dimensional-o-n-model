# 测度荷下的临界相对费用

**分析引理，研究推导待复核。** 固定 $c_*>0$，令 $a_*=2/(3\sqrt{3c_*})$。给定紧支中性实测度 $\rho$，用[临界磁通方程 (1)](endpoint.md#结论)的解 $(v_F,Z_F)$，零窗时写 $(v_0,Z_0)$。本页把费用归一到零窗极小值为零，直接使用整体最优场，无须分离端点。

## 费用及对偶

定义
$$
 \begin{aligned}
   R(v\mid v_0)&=a_* |v|^{3/2}-a_* |v_0|^{3/2}-Z_0\cdot(v-v_0),\\
   R^*(Z\mid Z_0)&=c_* |Z|^3-c_* |Z_0|^3-v_0\cdot(Z-Z_0).
 \end{aligned}
$$
两式均非负。定义强缓增分布上的费用
$$
             \mathcal I_\rho(v)=\int_{\mathbb R^3} R(v\mid v_0)
                     \qquad(\operatorname{div}v=\rho),             \tag{1}
$$
只对局部可积向量密度取此值，其余取 $+\infty$。积分在括号整体上计算。若 $v_0\notin L^{3/2}$，单个三半次项的积分可能无穷。则 $\mathcal I_\rho$ 严格凸、下半连续，有紧下水平集，唯一极小场为 $v_0$。对实 Schwartz 一形式 $F$ 有
$$
 \boxed{\begin{aligned}
       \Lambda_\rho(F)
         &=\max_v\{v(F)-\mathcal I_\rho(v)\}\\
         &=v_0(F)+
              \inf_{\phi\in C_c^\infty}
                \int R^*(Z_0+F+\nabla\phi\mid Z_0)\\
         &=\int_0^1 v_{\theta F}(F)\,d\theta .
 \end{aligned}}                                                     \tag{2}
$$
唯一极大场是 $v_F$，且
$$
   \mathcal I_\rho(v)-v(F)+\Lambda_\rho(F)=\int R(v\mid v_F)
                       \qquad(\operatorname{div}v=\rho) .          \tag{3}
$$
右端基点改为 $v_F$ 时相应的一次项用 $Z_F$。$\rho$ 在共同紧支、总变差有界的集合上弱星变化时，$\Lambda_\rho$ 在任一有界 Schwartz 窗族上一致连续地变化。

## 场与测试的空间

令 $\sigma=|Z_0|$，则 $|v_0|=3c_*\sigma^2$。有统一的点态比较
$$
 \begin{aligned}
      R(v_0+w\mid v_0)&\asymp
                         \min(|w|^{3/2},|w|^2/\sigma),\\
      R^*(Z_0+H\mid Z_0)&\asymp |H|^3+\sigma |H|^2.
 \end{aligned}                                                       \tag{4}
$$
第一式在 $\sigma=0$ 取 $|w|^{3/2}$。用齐次性令总模长为一，在增量趋零时由基点非零处的正 Hessian 给二次比较，其余用严格凸性和紧性。于是有限费用场恰为 $v_0+w$，$w$ 无散且属于
$$
    E^*=L^{3/2}+L^2(\sigma^{-1}dx),\qquad
       E=L^3\cap L^2(\sigma\,dx).
$$
带逆权的函数在 $\sigma=0$ 处取零。确实在两项较小处分别分配 $w$ 得出正向蕴含，反向用 $|w_1+w_2|\le 2\max(|w_1|,|w_2|)$。这两个空间按通常和、交范数对偶，均自反。可将交空间按对角嵌入直积，再用 Hahn–Banach 给出所述和空间。$E$ 中的紧支光滑函数稠密，由同时截断幅度、支撑再在紧集磨光，权 $\sigma$ 局部可积。任意有界 Schwartz 族在 $E$ 中预紧，由[弱空间的局部积分界 (3)](endpoint.md#截断势)逐倍径壳估计尾部即可。

由 (4)，
$$
       \|w\|_{E^*}\le K\left[\mathcal I_\rho(v_0+w)^{2/3}
                                  +\mathcal I_\rho(v_0+w)^{1/2}\right].
                                                                    \tag{5}
$$
对有限体积集 $D$，带逆权部分对 $\mathbf1_D$ 的绝对配对至多 $\|w_2\|_{L^2(\sigma^{-1})}(\int_D \sigma)^{1/2}\le K\|w_2\|_{L^2(\sigma^{-1})}|D|^{1/3}$。所以 $E^*$ 有界集在弱三半次空间有界，按此读数的每个有界集在强缓增分布中相对紧。具体地，用 (3) 的 $1<p<3/2$ 局部界逐球抽取弱极限，强缓增收敛由 Schwartz 有界族在每个球上预紧及尾估计给出。上述证明也给变化 $\rho$ 时的共同紧性，因为 $\|\sigma\|_{3,\infty}$ 和 $\|v_0\|_{3/2,\infty}$ 有共同界。

在 $E^*$ 上，$w\mapsto\int R(v_0+w\mid v_0)$ 为连续凸函数。确实 (4) 及分解给每个有界球上的上界，以凸性即得局部连续和弱下半连续。无散条件是弱闭条件，由 (5) 和相对紧性可将各下水平集看成 $E^*$ 弱紧集的强缓增连续像。故在强拓扑及所有紧支光滑坐标给出的弱拓扑上均为好费用。严格凸性由点态严格凸性。对 $E$ 上的对偶积分同样由 (4) 得连续性。

## 梯度的逼近

若 $\nabla\phi\in E$，则它可由光滑紧支梯度在 $E$ 中逼近。先在 $A_R=B_{2R}\setminus B_R$ 选平均 $m_R$，对 $\phi-m_R$ 用通常的 $R$ 尺度切口。新增项的 $L^3$ 范数由 $\|\nabla\phi\|_{L^3(A_R)}$ 控制，带权项有
$$
  R^{-2}\int_{A_R}\sigma|\phi-m_R|^2
        \le R^{-2}\|\sigma\|_{L^{3/2}(A_R)}
                              \|\phi-m_R\|_{L^6(A_R)}^2
        \le K \|\sigma\|_{3,\infty}\|\nabla\phi\|_{L^3(A_R)}^2 .
$$
用了 $\|\sigma\|_{L^{3/2}(A_R)}\le K R\|\sigma\|_{3,\infty}$ 和环带上尺度化 Sobolev 不等式。故可先令势紧支。

用[势的 Lipschitz 截断 (4)](endpoint.md#截断势)，坏集 $D_M$ 满足 $M^3|D_M|\to0$。对足够大 $M$，延拓势可仍取紧支，因为远处极大函数小于 $M$，原势为零。其梯度在坏集的三次积分为 $o(1)$，带权二次积分至多 $K M^2\|\sigma\|_{3,\infty}|D_M|^{2/3}=o(1)$。原梯度的两积分在坏集上亦趋零。对固定 $M$ 再作紧支光滑卷积，梯度一致有界且几乎处处收敛，故也在带权空间收敛。这样就可对任意无散 $w\in E^*$ 使用 $\int w\cdot\nabla\phi=0$。

## 取等与连续性

由[方程的差估计 (2)](endpoint.md#结论)，$H_F=Z_F-Z_0\in E$，差 $w_F=v_F-v_0$ 在 $E^*$ 中。后者也可从 $|w_F|\le K(|H_F|^2+\sigma |H_F|)$ 直接看出。对任意有限费用的 $v=v_0+w$，逐点有
$$
    R(v\mid v_0)+R^*(Z_F\mid Z_0)-w\cdot H_F
                            =R(v\mid v_F).
$$
因为 $H_F-F$ 为 $E$ 中的梯度，积分后配对恰是 $w(F)$。取 $v=v_F$ 时右边为零。对其它 $F+\nabla\phi$ 也有非负的 Fenchel 差，而 $H_F$ 可用这些函数在 $E$ 中逼近，故得 (2) 前两行及 (3)。无限费用不能因改基点变得有限，交换两个基点重复以上论证即可。

在给定的 $F$ 及实数 $s$ 上，$\theta\mapsto\Lambda_\rho(F+\theta H)$ 的导数为 $v_{F+\theta H}(H)$，因极大场唯一且随窗连续，可用两端极大值夹住差商。沿 $[0,1]$ 积分得 (2) 末行。变化 $\rho$ 时按[方程的稳定性](endpoint.md#结论)对 $\theta$ 用共同弱界作有界收敛，Schwartz 有界集相对紧，故结论在每个这类窗族上一致。最后由紧下水平集和凸分离有
$$
      \mathcal I_\rho(v)=
               \sup_{F\in C_c^\infty}\{v(F)-\Lambda_\rho(F)\}.
                                                                    \tag{6}
$$
