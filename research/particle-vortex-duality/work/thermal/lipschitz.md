# 由横向双盖得到真实质量幂的 Lipschitz 界及质量导数收敛

**条件定理，研究推导待复核。** 三维自由 XY，采用[相关长度换基温](length.md)的假设。临界标准柱曲率一致有界，$T_R=R^3 p_R$ 满足[单标热尺度](block.md)且上指数小于二。无磁尺度条件。写
$$
         m_R(t)=R m_{\rm ax}(\beta_\chi-t/T_R),\qquad
         y=3-2\gamma\in(1,2)
$$
其中 $\gamma\in(1/2,1)$ 为小接线幂，可适当减小。对任意 $L<\infty$，
$$
             \boxed{\qquad
                0\le m_R(t+u)^y-m_R(t)^y\le C_L u
                        \qquad(0\le t\le t+u\le L)
                   \qquad}                                         \tag{1}
$$
对所有充分大的 $R$ 成立。因而 $m_R$ 全段一致 $1/y$-Hölder，在正质量内段局部一致 Lipschitz。若沿共同列有[真实质量函数](rate.md#同一升温列的真实质量) $\mathfrak m(t)$，则 (1) 传至极限，且
$$
       \boxed{\qquad
              m_R\longrightarrow\mathfrak m
                  \quad\text{强收敛于 }W^{1,p}([0,L]),
                      \quad 1\le p<\frac{y}{y-1}.
               \qquad}                                             \tag{2}
$$
上限严格大于二。正质量开集内还可对**每一个可微点**读出原格质量斜率。下文给精确的单侧结论。没有假定存在一荷孤立极点。

## 周期质量与实变分

在正质量紧区间 $J$ 上，设 $0<a\le m_R(t)\le A$ 一致。先将 $J$ 略扩大，仍有相同类型的界，由[全段连续模](length.md)即可。取大二幂 $n$，记 $a_n(t)=R E_{\rm per}(nR)$，后者是横向边长 $nR$ 的周期截面、无限时间上的一荷能量。由[双盖的有源比较](../mass/cover.md)和[同号增压的反向比较 (1)](lateral.md)，有
$$
                     |a_n(t)-m_R(t)|\le C e^{-cn}.                  \tag{3}
$$
其中一侧用投影二点与未插入副本的奇绕数，另一侧用横向加倍只减小未归一配分的每点对数。不能只用单向增压序。

[一个薄层的算符范数及一荷实变分](bend.md#只需真空有隙)给
$$
                a_n(t+h)+a_n(t-h)-2a_n(t)\le C_J n^2h^2
                                \quad (|h|\le c_J/n).
$$
具体使用一荷扇区中未改温的最大本征向量作为正、负两个温差共用的试向量，故只需要这一个方向的不等式。取 $n\asymp B\log(e/h)$，$B$ 足够大使 (3) 的误差小于 $h^2$。于是对充分小的 $h>0$，
$$
      \boxed{\quad
         m_R(t+h)+m_R(t-h)-2m_R(t)\le C_J h^2\log^2(e/h).
                \quad}                                              \tag{4}
$$
比[近 Lipschitz 模](almost.md)多用了 (3) 的另一侧。以下 (4) 也直接适用于极限。

## 单侧导数

记 $f=m_R$ 或 $f=\mathfrak m$，$r=b-a$，$a<b$ 在上述一致温带内。由 (4) 的中点不等式，当 $r$ 充分小时有
$$
    f((1-\theta)a+\theta b)
       \ge (1-\theta)f(a)+\theta f(b)
               -C_J \theta(1-\theta) r^2\log^2(e/r)
                              \quad(0\le\theta\le1).                \tag{5}
$$
确实逐级在每个二进小段加中点，比较两级分片线性插值。第 $j$ 级至下一级在指定点的负误差，至多
$$
         C_J\, 4^{-j}r^2\log^2(2^j e/r)
                     \min(1,2^{j+1}\theta,2^{j+1}(1-\theta)).
$$
求和后用连续性即可。该式使靠近两端的误差均再含一阶距离。

写 $s(a,b)=(f(b)-f(a))/(b-a)$。对 $a<x<b$，(5) 给
$$
       s(a,x)\ge s(a,b)-C_J r\log^2(e/r),\qquad
       s(x,b)\le s(a,b)+C_J r\log^2(e/r).
$$
因此在更小内段上所有短割线斜率一致有界。上界只须把右端保持不动，左端改到一个固定短距离，再用质量有界。下界为零。对第一式固定 $a$，先送 $x\downarrow a$ 取下极限，再令 $b\downarrow a$ 取上极限，得右导数存在。另一式给左导数存在。由 (4)、(5) 得
$$
 \begin{aligned}
        0\le f'_+(t)&\le f'_-(t)\le C_J,\\
         f'_-(b)&\le s(a,b)+C_J r\log^2(e/r)
                           \le f'_+(a)+2 C_J r\log^2(e/r).
 \end{aligned}                                                       \tag{6}
$$
左右导数在每个内部点各有同一个左极限及同一个右极限，分别是该点的左导数及右导数。以右极限为例，第二行先用 $a=t$ 给出上极限至多 $f'_+(t)$。再固定 $b>t$，用第一条割线式给 $f'_+(a)\ge s(a,b)-C_J r\log^2(e/r)$，令 $a\downarrow t$ 后送 $b\downarrow t$，得下极限。左侧同理。因此不可微点至多可数，且仅允许向下跳。具体在一个紧段内大小至少 $\eta>0$ 的跳跃不能有聚点，因为从每侧都有极限。

特别若 $\mathfrak m(t)>0$ 且在 $t$ 可微，则任意 $t_R\to t$ 有
$$
                (m_R)'_+(t_R),\ (m_R)'_-(t_R)
                                 \longrightarrow\mathfrak m'(t).
                                                                    \tag{7}
$$
先用 (6) 将两个斜率夹在向右和向左固定距离的割线之间，误差为 $O_J(r\log^2(e/r))$，再用函数局部一致收敛并送 $r\downarrow0$。不可微点任一聚值也必在 $[\mathfrak m'_+(t),\mathfrak m'_-(t)]$ 内。若在一个正质量开段没有跳跃，则该段的极限首导连续，(7) 在内紧段上一致。

## 回到原温带

取 $t_1=t+u$，$M=m_R(t_1)>0$。用[实际相关长度](length.md#在一枚真实相关长度处留出均匀温带) $S=\max(R,\lceil R/M\rceil)$。写 $D=S/R\asymp_L M^{-1}$，$x=(t'-t_1)D^y$。在 $|x|\le c_0$ 上 $S m_{\rm ax}(\beta_\chi-t'/T_R)$ 有一致正上下界。用以 $S$ 计的[当温热单位](length.md#改用当温作基准)，其温差正是 $x$。上文的双盖与反向增压只使用实际质量单位、临界柱上界。一荷薄层的复上盖可按[当温起始的应用](bend.md#含质量零点的形式)使用。故在 $|x|\le c_0/2$ 上 (6) 给新单位的一致 Lipschitz 常数。

若 $u D^y\le c_0/2$，对新质量的 $y$ 次幂也有这一性质，换回原单位后上界为 $C_L D^{-y} uD^y=C_L u$。若 $uD^y>c_0/2$，直接用 $M^y\le C_L u$。$M=0$ 时两端同为零。得到 (1)，并且在正质量处还有局部的
$$
                    0\le(m_R)'_\pm(t)\le C_L m_R(t)^{1-y}.
                                                                    \tag{8}
$$
在本尺度把 (4) 换回来，还可取 $0<h\le c_L m_R(t)^y$，在两侧温度都有定义时得到
$$
   m_R(t+h)+m_R(t-h)-2m_R(t)
      \le C_L\,h^2\,m_R(t)^{1-2y}
                 \log^2\!\left(\frac{e\,m_R(t)^y}{h}\right).
$$
这些式子传至极限的正质量处。

## 强收敛

连续不减的 $f=m_R,\mathfrak m$ 在正值处局部 Lipschitz，零集为初始区间。故 $f$ 在整个紧段绝对连续。可先在 $f\ge\varepsilon$ 上逐段积分首导，再用非负性送 $\varepsilon\downarrow0$。由 (8) 对 $1\le p<y/(y-1)$，
$$
         \int_{\{0<f\le d\}} |f'|^p\,dt
             \le C_{L,p}\int_{\{0<f\le d\}}
                    f^{-(y-1)(p-1)}f'\,dt
             \le C'_{L,p} d^{\,1-(y-1)(p-1)}.                      \tag{9}
$$
在 $\mathfrak m\ge d$ 的段上 (7) 给几乎处处收敛，(8) 给统一可积上界。在其余段内，一致收敛给 $m_R\le2d$，用 (9) 后送 $d\downarrow0$ 即得 (2)。相同换元在端点还给一致弱 $L^{y/(y-1)}$ 界。确实 $\{f'>K\}$ 除零测集外只在 $0<f\le (C_L/K)^{1/(y-1)}$，用 (9) 的 $p=1$ 及 Markov 即可。

(1)–(2) 对零质量开段同样成立。该段上没有从 (7) 得到逐点的质量斜率收敛。若对比实际原格导数，几乎处处有 $(m_R)'(t)=-(R/T_R)m_{\rm ax}'(b_R(t))$，左、右导数对应的方向互换。
