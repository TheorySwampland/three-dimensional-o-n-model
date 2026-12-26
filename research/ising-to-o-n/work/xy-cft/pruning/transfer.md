# 单荷硬端把普通命中常数控制到任意略大于二的幂

**原格推导，待复核。** 取三维最近邻自由 XY 于 $\beta_\chi$，假设[全格距磁极限 W](../normalization.md)及[标准柱曲率 H](../../os/vector/twist.md)。沿用[纵场局部硬端](field.md#一荷硬端的费用)的 $M_1(s),M_{\le s}$ 以及[两条真实场路](../tilt/mixed.md#结论)的记号。$\Lambda_L(s)$ 是[普通桥命中常数 (1)](../wire/hard.md)，$\Lambda_{\le R}$ 为其上包络，$L$ 一次固定充分大。对所有 $\epsilon,\theta>0$，
$$
           \boxed{\quad
                \Lambda_{\le R}
                     \le C_{\epsilon,\theta} M_{\le\theta R}^{\,2+\epsilon}.
           \quad}                                                     \tag{1}
$$
特别地，若一荷硬端能在任意弱外图上达到 $\sup_s M_1(s)<\infty$，就已得到 $\sup_s\Lambda_L(s)<\infty$。此外，只须把[分层选阶 (2)](../marked/layers.md#结论)中的指数降至某个严格小于 $1/2$ 的数即可闭合。这里尚未得到这样的幂。

## 干净小盒只用一次一荷硬端

给定 $s$，在 $Q_{Ls}$ 完整，其余原格边与振幅允许任意减弱，$x,y$ 均在 $Q_{Ls}$ 外。$h$ 为支在 $Q_s$ 的非负纵场，$W_h(xu\mid yv)$ 为[两条指定配偶的实际质量](../wire/field.md#完整格块的保护)，只要 $u$ 或 $v$ 写作 $h$，就按场强对相应端加权。以复单位的无场普通桥 $\mu_{xy}$ 记
$$
 H_0=\Gamma_s^{-1}\int T_{Q_{10s}}\,d\mu_{xy},\qquad
            D=\Lambda_{\le s},\qquad M=M_{\le\theta s}.
$$
固定 $K$ 充分大，$t=s$ 或 $3s$，$r=\lfloor t/K\rfloor\ge1$，要求 $3/K\le\theta$。$F_t'$ 为 $Q_{8t}$ 上均匀概率。

在允许任意削弱的图上，对起点 $w\notin Q_{10t}$ 的 $\pi=\mu_{wh,h}$ 用[两路分层证明 (2)](../tilt/mixed.md#经过许多完整小盒的一条真实场路)的选盒规则。在半径 $5.5t$ 到 $6.5t$ 之间按 $10r$ 的间距取整数层。每条路取首次到层点所落的步长 $r$ 网格、半径 $r$ 的一座 $J$，并列规则预定。若 $8J$ 完整且未被预先读过的另一路触及，则可保留。取足够小的固定 $c>0$，至少 $cK$ 座所选盒可保留记作 $\mathcal G$。按[真场换端 (3)](field.md#一荷硬端的费用)取时间剂量为零，合计得
$$
            \pi(\mathcal G)
                 \le C K^2 M\,K_h(w,F_t')/a_t .                  \tag{2}
$$
确实，乘回 $cK$ 后逐盒上盖命中，每项至多 $C M K_h(w,F_{r,J})/a_r$。各同心三倍盒 $F_{r,J}$ 的重叠数有常数上界，概率之和逐点至多 $C K^3 F_t'$，且 $a_r\gtrsim a_t$。在此保留整张余图上的原场横向核，没有撤场。

## 两次换端

先给 $x\to a$，$a\in Q_{8s}$，再对 $y\to h$ 用 $t=3s$ 的 (2)。所选盒若不足 $cK$ 座可保留，则两路共同访问了至少常数倍 $K$ 座所选盒的八倍放大。对任意固定 $B>0$，按[两条路的共同访问 (4)](../tilt/mixed.md#两条路同时污染许多位置)，这一部分的质量至多
$$
             C_B K^{-B}a_s C_{Q_{27s}}(x+y)
                   \le C'_B K^{-B}a_s D^3 H_0 .
$$
第二步用[双硬端的原三次幂 (3)](../wire/hard.md#结论)，其中上包络的比例取 $1/27$。从 $Q_{162s}$ 的一访缩回 $Q_{10s}$ 用[点态一访下界 (1)](../wire/root.md#结论)。这与所引共同访问的几何相同，$L$ 起初取足即可。在 $a$ 上按 $F_s'$ 均匀求和，得到
$$
      W_h(xF_s'\mid yh)
       \le C K^2 M W_h(xF_s'\mid yF_{3s}')/a_s
                            +C_B K^{-B} a_s D^3 H_0.
$$
此时才对两路一起撤场，按[双窗到一访 (1)](../wire/pair.md#结论)，$W_h(xF_s'\mid yF_{3s}')\lesssim a_s^2 H_0$。具体是增大两窗至同一大窗后放开指定配偶，再用前段的同一大盒换算。

对两路都接场的情形先给 $y\to h$，再对 $x\to h$ 用 $t=s$ 的 (2)。共访项按前引 (4) 的第一行，得到
$$
 \begin{aligned}
        C_h(x+y)&= W_h(xh\mid yh)\\
            &\le C K^2 M W_h(xF_s'\mid yh)/a_s
                                    +C_B K^{-B} D^3 H_0\\
            &\le C_B\big[K^4 M^2+ K^{2-B} M D^3\big]H_0 .
 \end{aligned}                                                      \tag{3}
$$
两式中均先给另一路的实际配偶及绝对时间。故 (2) 右侧积分回去就是下一步所需的同场配偶，不会变成两个原核的乘积。令 $h$ 送至硬钉，原零场命中 $Q_s$ 的质量由[实际触及](../winding/replace.md#实际触及)至多为左侧。

## 只付任意小的额外幂

由[原一荷界](../wire/hard.md#结论)可设 $\theta\le1$ 并得 $M\lesssim D$。取 $0<\delta<1/8$、$K=\max\{K_0,\lceil D^\delta\rceil\}$，选 $B>2+4/\delta$。因[普通命中常数只有对数幂](../fractal/series.md#小盒接触及两阶接线)，充分大的 $s$ 保证上述两次均有 $r\ge1$。由 (3)
$$
                  \Lambda_L(s)\le C_{\delta,\theta}
                              \Lambda_{\le s}^{4\delta} M_{\le\theta s}^2 .
$$
有界半径可统一扩大常数。取 $1\le s\le R$ 的上确界，解出 $\Lambda_{\le R}$，再使 $2/(1-4\delta)\le 2+\epsilon$ 即得 (1)。

若存在固定 $0<\rho<1/2$、$c_0>0$ 满足 $M_1(s)\le C\Lambda_{\le c_0s}^{\rho}$，在 (1) 中取 $\theta\le 1/c_0$，使 $(2+\epsilon)\rho<1$。于是 $\Lambda_{\le R}\lesssim\Lambda_{\le R}^{(2+\epsilon)\rho}$，得到一致常数。
