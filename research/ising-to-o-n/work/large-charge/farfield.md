# 首达前远端磁化对开路访问的压低

沿用[长度比较](length.md)的三维最近邻临界 XY。零场全格自由态点积为 $G$，在齐次正场 $h$ 下写 $M=M(h)$、$K_h$ 为磁化及横向核，$\chi=M/h$，$m$ 为横向指数质量，$J=\lceil1/m\rceil$，$A=1+\chi m$，$\xi$ 为横向二阶矩长度，$w=1/(m\xi)$，$Q=hM\xi^3$。全格量均作自由穷竭。令 $W_s$ 是 $[-s,s]^3$ 外全固定零角时中心的零场磁化，$\mathcal T_R$ 为原自由侧壁固定端柱曲率。距离取最大模。

## 结论

存在固定 $c_0\in(0,1)$，在充分小的 $h>0$ 时取 $s=\lfloor c_0 J\rfloor$、$\delta=\min(1,W_s/M)$，有
$$
 \boxed{\quad w\le C\left[1+\delta D_J^2\log(2J)+
                        A\,D_J J^{-1/2}\log(2J)\right],\quad
 D_J=1+\max_{1\le k\le2J} k^{3/2}G(k e_1).\quad}                       \tag{1}
$$
这是无条件的有限尺度估计。对[长度比较 (3)](length.md)的两项附加假设
$$
 \limsup_{h\downarrow0} Q(h)<\infty,\qquad
 G(x)\le C(1+|x|)^{-3/2}                                               \tag{2}
$$
得到
$$
 \boxed{\quad \mathcal T_R^3\log(2+\mathcal T_R)\le C\log^2(2R).\quad}   \tag{3}
$$
因而尺寸对数的幂从一降至 $2/3$，并有双对数增益。下文还给出对应的压强和电荷能量估计。(2) 尚未证明。

## 一段历史上同时小的后缀

按[整段历史 (5)–(6)](../lee/history.md)，先固定 $h$，再取足够远的第 $t$ 层及足够大的有限自由盒。从原点运行[吸收过程](absorption.md)，终点为 $Z$。第 $n$ 次到达 $z_n$、尚未取新标记时的信息是 $\mathcal F_n$。参数 $p=p^n$ 将边强和场变为 $\beta_\chi p_xp_y$ 与 $hp_x$，磁化记为 $m_p(x)$，令 $\ell_n=m_{p^n}(z_n)/M\in(0,1]$。记 $\tau$ 为首达时刻，$i=z_\tau$，$k_n=t-(z_n)_1$。事件 $E$ 表示首达且 $i$ 在预定内盒，稀释至概率恰为 $H(t)/2$，$H(t)=\chi^{-1}\sum_{x_1\ge t}K_h(x)$。仍有
$$
 \mathbb E\sum_{n<\tau,\,1\le k_n\le l}1\le C A l\Pr(E)
 \qquad(1\le l\le J).                                                \tag{4}
$$
由同一正谱尾比，对 $|u|\le J$ 可要求 $\Pr(Z_1=t+u)\le C m H(t)$，正位移也可直接用边缘概率递减及有限组极限。对带 $B=\{|Z_1-t|\le4s+4\}$，于是 $\Pr(B)\le C(s+1)m H(t)$。取固定 $c_0$ 充分小，再取充分小的 $h$，非负鞅最大不等式给
$$
 \Pr\left(\sup_n\Pr(B\mid\mathcal F_n)>1/2\right)\le\Pr(E)/8 .
$$
只有实际到达的时刻需检查。

当 $1\le k_n\le 2s$ 且 $\Pr(B\mid\mathcal F_n)\le 1/2$，写 $z=z_n$。条件终点律及横向核随外场下降给出
$$
 m_p(z)/2\le h\sum_{|y_1-t|>4s+4}p_y K_p(z,y)
 \le m_{p,\mathrm{far}}(z).
$$
最右为只保留带外实场的磁化，第二步为 Ward 等式。对 $z$ 的每个邻点 $u$，其半径 $s$ 盒内都无场。将外部锁到零角、内部增边即得 $m_{p',\mathrm{far}}(u)\le W_s$，对 $p'\le p$ 也成立。由于 $z$ 处无场，用[逐步递推 (2)](absorption.md)的非齐次场版本，保留本步跳转系数中的 $p_z$，得
$$
 m_{p,\mathrm{far}}(z)\le
 \frac{\beta_\chi p_z}{2}\sum_{u\sim z}p_u\int_0^1
       \frac{Z_{p',\mathrm{far}}}{Z_{p,\mathrm{far}}}
       m_{p',\mathrm{far}}(u)\,dv
 \le 3\beta_\chi p_z W_s .
$$
这里 $p'_z=p_z\sqrt v$，其余参数不变。递推只需把局部的 $h p_x$ 换成实际场，亦可直接用同一圆盘分部积分。完整实场下另有 $m_p(z)\le C p_z M$，由[吸收过程 (3)](absorption.md)及 $h\le C M$ 得到。故在上述全部时刻同时有
$$
 \ell_n\le C_0\delta\,p^n_{z_n}.                                      \tag{5}
$$
在取条件矩时只按照 (5) 和 $1\le k_n\le 2s$ 判定时刻是否计入，记其指示为 $I_n$。这在 $\mathcal F_n$ 可判定，不需要先给定未来会发生的事件 $E$。

## 每个有序时刻的收益

在 $I_j=1$ 时，立即吸收的条件概率至少为
$c h p^j_{z_j}/m_{p^j}(z_j)\ge c'/(\chi\delta)$。于是对任意 $n<\tau$ 及非负函数 $f$，
$$
 \boxed{\quad
 \mathbb E\left[\sum_{n<j<\tau}I_j f(z_j)\mid\mathcal F_n\right]
 \le C\chi\delta\,\mathbb E[f(Z)\mid\mathcal F_n]
 \le\frac{C\delta}{\ell_n}\sum_y G(z_n-y)f(y).
 \quad}                                                              \tag{6}
$$
第一步逐次换为当场吸收的互斥事件，第二步用条件终点律和 $2K_p\le G$。这比只在最后一个时刻估计磁化更强，在有序访问的每一步都得到 $\delta$。

令 $D=D_J$，$f_x(y)=G(y-x)\mathbf1_{\{|y-x|\le s\}}$，$x$ 在第 $t$ 层。取 $b=c/(\delta D^2)$，由 (5) 得
$e^{b I_n\ell_n f_x(z_n)}-1\le 2 b I_n\ell_n f_x(z_n)$。用[首达势指数矩 (4)](selfrepel.md)的权 $u_x(y)=(1+|y-x|)^{-3/4}$，在 $|z-x|\le s$ 有
$$
 \sum_y G(z-y) f_x(y) u_x(y)\le C D^2 u_x(z).
$$
将全部指数因子的乘积展开，在恰取 $p\ge1$ 个严格递增时刻的一项中，最末时刻用 $1\le(1+s)^{3/4}u_x(z_{n_p})$。每次从最后一个时刻起舍其 $\ell$ 并用 (6)，上一个时刻的 $\ell$ 恰抵消分母。一直保留首时刻的 $\ell_{n_1}\le C_0\delta$，故该阶之和的期望至多
$$
 C b\delta (1+s)^{3/4}(C b\delta D^2)^{p-1}
 \mathbb E\sum_{n<\tau} I_n f_x(z_n)u_x(z_n).
$$
取 $c$ 充分小，求几何级数。再对全部 $x$ 求和，每次访问至多对应 $C(1+s)^2$ 个中心。由 (4) 及 $A\le C J$，除以 $\Pr(E)$ 后所得至多为 $C(2J)^5$。这控制随机中心 $i$ 的指数矩减一，用 Jensen 得
$$
 \mathbb E\left[\sum_{n<\tau} I_n\ell_n f_i(z_n)\mid E\right]
 \le C\delta D^2\log(2J).                                              \tag{7}
$$
与带事件鞅良好集取交后，半径 $s$ 内所有时刻都自动满足 $I_n=1$。

## 远距离与整层

按[长度比较式 (5)–(6)](length.md)，在 $|z_n-i|>s$ 有
$G(z_n-i)\le C D/(\sqrt J\,\max(k_n,J))$，因为 $s\asymp J$，且 $J$ 之外使用滑动红外界。由 (4)，深度至 $J$ 的球外势在 $E$ 上的条件均值至多 $C A D/\sqrt J$。从 $J$ 到 $J^6$ 的二进深度带 $[U,2U)$ 用[整段历史 (6)](../lee/history.md)的访问数条件均值上界 $C\chi[mU+\log(2+A)]$，求和至多 $C A D\log(2J)/\sqrt J$。更深处按[长度比较](length.md)在半径 $J^2$ 的贴片上逐步使用删减上界 $C J^4/U^2$，总损失条件均值至多 $C A$。

与带事件的鞅同时用 $\Pr(Z_1=t\mid\mathcal F_n)$ 的最大不等式，可以保留事件 $E$ 内固定比例的样本，使每一步到首达为止的未削弱目标层读数至多 $C A\ell_n$，并满足上面各项的固定倍数界。沿一条这样的记录，依[单点删减 (3)](deletion.md)望远镜，每步损失至多 $C A\ell_n G(z_n-i)$，最深处改用前段贴片估计。终值至多 $C A$。先定 $h,t$、贴片和首达内盒，再取外盒足够大使所有候选中心的初始读数一致逼近全格值。贴片外的层和至多 $6\chi e^{-J}=o(1)$。故 (7) 给出
$$
 c\chi/\xi\le\sum_{x_1=0}K_h(x)
 \le C A\big[1+\delta D^2\log(2J)+ A D J^{-1/2}\log(2J)\big].
$$
由 $A\asymp\chi m$ 得 (1)。临界性用于红外上界、正场磁化下界及 $m\to0$，均见[长度比较](length.md)的预备估计。

## 在二点衰减端点闭合反馈

以下加上 (2)。由 $\chi\le C \xi^{3/2}$ 及 $M\ge c h^{1/3}$、$hM\xi^3\le C$，有
$$
 M\asymp h^{1/3},\quad \xi\asymp h^{-4/9},\quad
 M\asymp\xi^{-3/4},\qquad A/\sqrt J\le C w^{-3/2}.
$$
确实，$\chi^2\le C\xi^3\le C/(hM)$ 直接推出 $M^3\le C h$，其余由上下界相配即得。

取充分大纪录 $T=\mathcal T_R=\max_{j\le R}\mathcal T_j$。按[长度比较 (2)](length.md)，取 $m(h)=c_*/R$，则 $J\asymp R$、$T\le C Q w\le C w$。选 $c_0$ 足够小以使 $l=\lfloor s/5\rfloor\le R$，于是 $\mathcal T_l\le T$。由[混合扭角 (4)](arm.md)，取 $h_*$ 满足
$l^3 h_*M(h_*)=\mathcal T_l/\log^2(2+\mathcal T_l)$，得
$$
 W_s\le W_{5l}\le C M(h_*)\le C J^{-3/4}
        \big[T/\log^2(2+T)\big]^{1/4}.
$$
这里 $h_*\to0$ 由均摊角差 $\mathcal T_l\le C l$，且 $t/\log^2(2+t)$ 在正轴上递增。故
$$
 \delta\le C w^{-3/4}T^{1/4}/\sqrt{\log(2+T)}
 \le C w^{-1/2}/\sqrt{\log(2+w)} .
$$
代入 (1) 得 $w^3\log(2+w)\le C\log^2(2R)$，由 $T\le Cw$ 及取历次最大值得 (3)。

令 $L(t)=\log(2+t)$，$F(t)=L(t)^{2/3}/L(L(t))^{1/3}$。由 (3) 得 $\mathcal T_R\le C F(R)$。直接用 (1) 可进一步证明
$$
 g_{\beta_\chi}(\mu)\le C|\mu|^3 F(1/|\mu|),\qquad
 E_q(R)\ge \frac{c|q|^{3/2}}{\sqrt{|B_R| F(|B_R|/|q|)}}\quad
 (1\le |q|\le|B_R|).                                                    \tag{8}
$$
取 $m(h)=2|\mu|$，$J\asymp1/|\mu|$。若 $w\le F(J)$ 已够，否则在 $l=\lfloor s/5\rfloor$ 使用 (3) 有 $\mathcal T_l\le C F(J)\le Cw$，上述一臂论证仍给 $w\le C F(J)$。由[长度比较的屏蔽式](length.md)得 $g_{\beta_\chi}(\mu)\le C|\mu|^3 Q w$，即 (8) 首式。取 $x=|q|/|B_R|$、$|\mu|=c_1\sqrt{x/F(1/x)}$ 且与 $q$ 同号，$c_1$ 充分小，利用 $F(1/|\mu|)\le C F(1/x)$，代入 $E_q\ge\mu q-|B_R|g_{\beta_\chi}(\mu)$，得末式。能量始终是自由侧壁的真实格点扇区能量。

(7) 仍有对数，源于临界幂次下各距离壳共用的指数矩估计。(2) 即使成立，(8) 也还不能给出所求固定荷的极限。
