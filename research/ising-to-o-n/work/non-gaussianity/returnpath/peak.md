# 用两种插值系数依次选择游程门槛

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，任意固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取[该点的周期热力学极限](../../continuity/sphere.md)。令
$$
 z=s^1+\mathrm i s^2,\qquad X_R=\sum_{j\in Q_R}\langle z_0\bar z_j\rangle,
 \qquad b_R=\sqrt{\langle z_0^2\bar z_{Re_1}^2\rangle},
$$
$$
          x=\limsup_R\log_R X_R,\qquad
          p=\limsup_R\log_R(R^3 b_R).
$$
先取热力学极限，再送尺度。无须 W。有
$$
                      \boxed{\qquad p\ge13/12 .\qquad}              \tag{1}
$$

沿用[门槛选择的树估计](../splice/chain.md)。若一种插值系数在一整段门槛上都得不到余量，则内层的二荷增益和普通磁衰减的比值必须小。由此改进普通磁衰减的下界，第二种插值系数就足以选出门槛。

## 输入与参数

反设 $p<13/12$，取
$$
      e=1/12,\qquad\beta=2-e,\qquad \lambda=1.6167,
                        \qquad \zeta=1/20000 .
$$
由[相对距离的外壳界 (1)](../newton/reach.md#结论)，其左式在 $\lambda=1.6167$ 时小于 $-0.00009$。由该式的单调性及[普通上增长](../splice/cut.md)，
$$
                       p<47/42\le x<3-\lambda .
$$
在 $[0,2]$ 上按[两个不减函数](../splice/chain.md#两个不减函数)取连续分段线性 $\Phi$，
$$
      g(u)=\Phi(u)-u,\qquad h(u)=\max_{0\le v\le u}(\beta v-\Phi(v)).
$$
这里 $\Phi(u)$ 表示 $-\log_R(X_r/r^3)$ 在 $r=R^u$ 的连续近似。$g,h$ 均不减，且
$$
    (\lambda-1)u\le g(u)\le2u,\qquad
    (1-e)u\le g(u)+h(u),\qquad
    h(u)\le k_1g(u),\quad k_1=\frac{\beta-\lambda}{\lambda-1}.
$$
给定系数 $0<\rho\le1/5$，设
$$
 \begin{aligned}
   A(u)&=(2-\rho)\Phi(u)-(3+\rho e/2+\zeta)u,\\
   B(u)&=(3+\rho e/2)u-(1+2\rho)\Phi(u)-(4+2\rho)h(u),\\
   b&=(1+e-4\rho+2.5e\rho)/(1-e),&c&=3-b,\\
   C&=(1+\rho+\rho e/2+\zeta)/(1-e),&d&=2-\rho-C .
 \end{aligned}
$$
依次使用 $\rho_1=0.055$ 和 $\rho_2=0.138$。两组参数均有
$$
            A\ge d g-C h\ge a_*g,\qquad
            a_*=d-C k_1>0,\qquad B\le b g-c h .                    \tag{2}
$$
这直接由 $(1-e)u\le g(u)+h(u)$ 得到。

称 $t$ 对 $\rho$ 可用，若
$$
           B(s)\le A(l)\qquad(0\le s\le t\le l\le2).               \tag{3}
$$
目标是对每个 $0<t_0<1$ 在 $[t_0/K,t_0]$ 上选出一个对某组系数可用的 $t$，$K$ 只依赖本文给定的数值。此处允许选择依赖于 $R$。

## 追踪已经出现的最大值

先固定一种系数。设区间 $[u_0,u_1]\subset(0,1)$ 中每个 $t$ 都不可用，并设在该区间上 $h\le k g$，$0<k\le k_1$。写
$$
      a=d-Ck,\qquad P(t)=\max_{s\le t}(b g(s)-c h(s)).
$$
由 (2) 及不可用性，每个 $t$ 都有 $l\ge t$ 使 $A(l)<P(t)$。从区间内任一 $t_i$ 出发，令
$$
          t_{i+1}=\max\{l\in[t_i,2]: A(l)\le P(t_i)\}.
$$
由连续性，这一步严格前进。由全区间 $[0,2]$ 上的 $A\ge a_*g$，
$$
                   t_{i+1}\le L t_i,\qquad
                   L=\max\{2,2b/(a_*(\lambda-1))\}.              \tag{4}
$$
即使 $k<k_1$，(4) 仍用 $a_*$，以控制跳至区间外的可能。

若 $t_{i+1}\le u_1$，必有 $P(t_{i+1})>P(t_i)$，否则在 $t_{i+1}$ 处仍有一个满足严格不等式的右端，与取最大值矛盾。简记 $g_i=g(t_i),h_i=h(t_i),P_i=P(t_i)$。新最大值一定在 $t_i$ 以后取得，故
$$
          P_{i+1}\le b g_{i+1}-c h_i,\qquad
           a g_{i+1}\le A(t_{i+1})\le P_i .                       \tag{5}
$$

一旦 $h_i>0$，以后记 $r_i=P_i/h_i>0$。设 $b^2<4 c k a$。

* 若 $r_i\le c d/b$，置 $v=A(t_{i+1})/g_{i+1}\ge a$。由 (5)，$0<P_{i+1}\le (b-c v/r_i)g_{i+1}$，故 $v<d$。再由 (2)，
  $$
       r_{i+1}\le\frac{C}{d-v}\left(b-\frac{c v}{r_i}\right)
                  \le\frac1k\left(b-\frac{ca}{r_i}\right).
  $$
  中间一项对 $v$ 的导数与 $b-cd/r_i$ 同号，故可用 $v=a$。于是
  $r_i-r_{i+1}\ge2\sqrt{ca/k}-b/k>0$。
* 若 $r_i\ge cd/b$，则 $d g_{i+1}\le r_i h_i+C h_{i+1}$。用 $h_i\le h_{i+1}$，
  $$
     r_{i+1}\le bC/d+(br_i/d-c)h_i/h_{i+1}
                         \le r_i-\frac{cd-bC-(b-d)r_i}{d}.        \tag{6}
  $$

## 先排除高比值，再排除整段不可用

取 $k_2=0.32$。各参数直接代入可得

| $\rho$ | 本段的 $k$ | $a_*$ 下界 | $b-d$ 所在区间 | $4cka-b^2$ 下界 |
| --- | --- | --- | --- | --- |
| $0.055$ | $k_1$ | $0.230$ | $(0.162,0.163)$ | $0.006$ |
| $0.138$ | $k_2$ | $0.007$ | $(-0.004,-0.003)$ | $0.28$ |

第一组满足 $cd>bC$ 且
$$
                     \frac{b(b-d)}{cd-bC}<0.30<k_2.
$$
若某个起点 $t$ 有 $h(t)\ge k_2g(t)$，则 $r=P(t)/h(t)\le b/k_2$。故在 (6) 中
$$
              cd-bC-(b-d)r\ge cd-bC-(b-d)b/k_2>0 .
$$
每到下一点，两个分支都让比值降低一固定正数。至多固定步数后，必然离开不可用区间。因此由 (4)，有常数 $K_1>1$，若 $[u_0,u_1]$ 中第一组没有可用门槛，则
$$
                       h(t)<k_2 g(t)
                             \qquad (u_0\le t\le u_1/K_1).         \tag{7}
$$

在 (7) 的区间内改用第二组。此时 $cd>bC$ 且 $b<d$，故 (6) 对所有正比值均给出固定降幅。即使 $h(u_0)=0$，从 $u_0$ 向前走一步，只要仍在区间内，由
$$
                d g_1-C h_1\le P_0\le b g_0\le b g_1
$$
就有 $h_1>0$ 和 $r_1\le bC/(d-b)$。仍然只需固定步数。因此存在常数 $K_2>1$，当 $u_0\le u_1/(K_1K_2)$ 时，第二组在 (7) 中必有可用门槛。两次所需的常数均可取为相应的 (4) 中 $L$ 的固定整数次幂。代 $u_1=t_0,\ u_0=t_0/(K_1K_2)$ 得到 (3) 的选择结论。

## 回到真迹

在[门槛上的树估计](../splice/chain.md#在选定门槛上使用树估计)中取刚才选出的 $\rho,t$。这里 $e<1/11$，分离点的逐处衰减幂 $n\beta/2$ 仍给 $8\beta/5>3$，故[薄片位移](slab.md)和[有限条数](finite.md)可用。任取 $M>0$，对给定第一平面平方振幅后独立的两条未归一角桥 $P,Q$，限在 $Q_{C'R}$ 内，令 $\ell_i$ 是顺 $Q$ 相邻两次接触 $P$ 整迹的首末距离对数。除去 $O_{M,t_0}(R^{-M})$ 的联合质量，
$$
                     \sum_{\ell_i\ge t}\ell_i\le C_M .
$$
确实所引估计中每个游程留有 $\zeta\ell_i$ 的余量，只需在两个系数间取较大的常数，$C_M$ 仍与 $t_0$ 无关。$P$ 的路径记号在此与前文的单调函数区分。

最后照[两条桥到同一个点](../splice/chain.md#两条桥到同一个点)，在 $X_R=R^{x+o(1)}\asymp R^3G(0,Re_1)$ 的磁纪录列上，取两桥从归一体窗到 $y=0$。这里 $G(i,j)=\langle z_i\bar z_j\rangle$，$a_R=X_R/R^3$。取 $0<\alpha<(x-p)/4$，首碰点离 $y$ 至多 $R^\alpha$ 的部分为 $o(a_R)$。余下部分由对数和上界，在固定有限列门槛中可取一档 $v$ 满足 $v\#\{i:\ell_i\ge v\}$ 任意小，同时全部所选游程对数和至少 $\alpha-o(1)$。因 $2\lambda>3$，用[只读指定边的位置和](balance.md#同一根的两条角桥)仍是 $o(a_R)$。这与联合质量至少为 $c a_R$ 矛盾，得到 (1)。
