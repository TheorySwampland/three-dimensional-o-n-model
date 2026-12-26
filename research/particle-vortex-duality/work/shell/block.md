# 指定整数荷块之间的窄带跃迁

**条件定理，研究推导待复核。** 用[强场中缝](seam.md)的全部假设。$D$ 是径向能量，$Q$ 是内部荷。以 $P(m,E,\delta)$ 表 $Q=m$、空间自旋零、$(1-\delta)E\le D\le(1+\delta)E$ 的共同投影。记 $M_q$ 为切面上的 $O_q$ 在概率面积下的平均。对任意固定 $q$ 或随 $E$ 变化的正整数 $q$，都只在有限能带间使用，定义见[热缓冲 (5)](seam.md#一枚指定正荷改变哪些根)。

给定 $0<\delta<1/2$，存在 $c_\delta>0$，对一切充分大的 $E$、一切整数 $|m|\le c_\delta E^{2/3}$ 及 $1\le q\le c_\delta E^{4/9}$，
$$
 \boxed{\quad
   \|P(m+q,E,\delta)M_qP(m,E,\delta)\|
                         \ge e^{-C L_q} E^{L_q/3}.
 \quad}                                                            \tag{1}
$$
$C$ 不依赖 $\delta,q,m,E$。相应向量可同时选择。给每个允许的荷块取同一个单位向量 $w_m$，每份下界都可由 $(w_{m+q},M_q w_m)$ 的模实现。特别对 $q=1,2$，结合[能量型上界 (2)](potential.md)，此处的幂次是准确的。

任给 $m_*(E)=o(E^{2/3})$ 及 $q_*(E)=o(E^{4/9})$，可取 $\delta(E)\downarrow0$ 使 (1) 对 $|m|\le m_*(E)$、$1\le q\le q_*(E)$ 同时成立。在相同的一组向量上还有
$$
 \boxed{\qquad
       (w_{m+1},M_1 w_m)
                     =(C_1^*+o(1)) E^{h/3},
                    \qquad h=\Delta .
 \qquad}                                                           \tag{2}
$$
$C_1^*$ 是[平均能量的最优常数](potential.md)，误差对该段一致。式 (2) 是一组实现这一常数的块间矩阵元，并未凭数值半径断定单块算子范数的常数。此处的 $w_m$ 在能量 $E$ 附近，$m=o(E^{2/3})$ 时其能量远高于相应最低态，故不能用这些向量替换[固定轻荷](satellite.md)中的两枚基态。

## 留短空隙时能量的指数集中

取[实源的单位态](seam.md)，记 $v_0=K_1^\lambda 1/\|K_1^\lambda 1\|$，$\rho=3/(3-h)$，$r=(\lambda/(4\pi))^{-1/(3-h)}$。选取 $\lambda$ 使
$$
           E=(\rho-1)A_1\lambda^\rho,\qquad
             E\asymp r^{-3}.
$$
令 $f(t)=\log\|e^{-tD}v_0\|^2$，$v_s=e^{-sD}v_0/\|e^{-sD}v_0\|$。则
$$
          f(t)=-2tE+o(tE)
              \qquad(\lambda\to\infty,\quad t>0,\quad t/r\to0).    \tag{3}
$$
下界由[实源能量 (4)](band.md#长度也趋零的热转移)和 Jensen。上界用[删去中央实源 (5)](band.md#能量分布的集中)的证明，将无源层宽度改为 $2t$。总长度增加 $2t$ 的增压至多 $(A_1+o(1))\,2t\lambda^\rho$，填回空隙的增压至少 $(\rho A_1-o(1))\,2t\lambda^\rho$，只用空隙宽度 $o(r)$。不要求 $tE$ 有界。

给定 $\delta$，先选 $s=\alpha_\delta r$，固定的 $\alpha_\delta>0$ 取充分小，且小于[中缝方差界](seam.md)中的 $c_0$。由 (3) 的联合极限，对大 $E$，
$$
               |f(t)+2tE|\le(\delta/100)tE,\qquad 0<t\le 2s.
$$
否则取 $\alpha_\delta$ 逐次趋零的反例即矛盾。记 $\Pi=\mathbf1_{\{|D-E|\le\delta E\}}$。在 $v_s$ 的态谱分布下，
$$
           \log\langle e^{\pm sD}\rangle_{v_s}
                      =f(s\mp s/2)-f(s)
                      \le\pm sE+\delta sE/20 .
$$
取 $d=\delta s/100$，两侧各用一次指数界，得到
$$
     \|e^{dD}(1-\Pi)v_s\|\le 2 e^{-\delta sE/4},
                    \qquad
     \|e^{dD}v_s\|\le 3 e^{2dE}.                                   \tag{4}
$$
确实上尾将 $e^{2dD}$ 加到 $e^{sD}$，中间差额用 $D>(1+\delta)E$。下尾用 $e^{-sD}$，余下正指数以 $D<(1-\delta)E$ 截住。第二式另加中带即可。

## 以热缓冲截取两侧的同一能带

记 $P_m=\mathbf1_{\{Q=m\}}$ 和 $u_m=P_m v_s/\sqrt{p_m(s)}$。取
$$
                 w_m=\Pi u_m/\|\Pi u_m\|.
$$
所有向量都是空间标量。按照[实倾角内的下界 (8)–(9)](seam.md#在固定倾角内的相对界)，
$$
       p_m(s)\ge c r e^{-C m^2r^2},\qquad
       (u_{m+q},M_q u_m)\ge e^{-C L_q} r^{-L_q}
$$
在 $|m|+q\le c r^{-2}$。这里用 $q\lesssim L_q$ 吸收固定倾角的代价。另一方面[真球面上确界](../current/boundary.md#球面最低层的上确界)给出 (5) 中常数的荷依赖
$$
            \|e^{-dD} M_q e^{-dD}\|
                          \le e^{C L_q} d^{-L_q}.                   \tag{5}
$$
这是在半径 $d/10$ 的小球上放 $\Omega_q$，其代价 $\exp(C(1+L_q)^{2/3})$ 可吸收。

由 (4)–(5)，把两个 $u$ 换为其 $\Pi$ 投影前后，矩阵元误差除以 $e^{-C L_q} r^{-L_q}$，至多为
$$
  C r^{-1}\exp\big\{-c\delta sE
                  +C(|m|+q)^2r^2+C L_q(1+\log(r/d))\big\}.          \tag{6}
$$
固定 $\delta,\alpha_\delta$ 时 $sE\asymp_\delta E^{2/3}$，且 $L_q\lesssim q^{3/2}$，故选 $c_\delta$ 足够小，(6) 一致指数趋零。各自 $\|\Pi u_m\|$ 也一致趋一。证明了 (1)。所有比较只付同一个 $E$ 带的全上盖，故可同时取 $w_m$。

## 缩窄带宽

给定两条小量上界，先把 $\delta$ 固定，整个指定范围最终都满足 (6) 的指数小量条件。取 $\delta\downarrow0$ 的慢对角，另使 $s/r\to0$。这时[缝内一点磁化 (2)](band.md#贴近极窄无源层的一点磁化)给
$$
            b_1(s)\ge (\rho A_1-o(1))\lambda^{\rho-1}.
$$
按 (3) 在 $s/2,s,2s$ 的差商，$\mathcal E(v_s)=-f'(s)/2\sim E$。以[最优能量界 (1)](potential.md)从上估计 $b_1(s)$，即得 $b_1(s)\sim C_1^* E^{h/3}$。固定 $q=1$，$|m|=o(r^{-2})$ 时 (8) 的比值趋一。代入 (6) 即得 (2)。在求极限前，各种整数荷的格距极限始终分别在该组固定参数上取。
