# 异号无穷簇点对的多项式分离

**研究推导，待复核。** 三维最近邻，$N=2,3$，$\beta\in\mathcal D_N$，$m_*(\beta)=0$。取任意零场 Gibbs 态，在一根预选轴的[实际符号开边](subspace.md)上记正、负无穷簇点集为 $P,A$，最近邻接触边集为 $C$。存在有限的 $B$ 只读 $\beta,N$，使对任意非负不增可和列 $w$，
$$
 \boxed{\qquad
    \mathbb E\!\left[\mathbf1_{\{|C|<\infty\}}w_{|C|}
       \sum_{i\in P,\ j\in A}(1+|i-j|_1)^{-B}\right]
                         \le C_{\beta,N}\sum_{n\ge0} w_n .
      \qquad}                                                       \tag{1}
$$
特别在 $|C|<\infty$ 上，距离至多 $d$ 的所有异号无穷簇点对总数，几乎必然至多为一个随机有限常数乘 $(1+d)^B$。这里改进[逐盒连接](cone.md)的最后一步。关键是保留两组内壁对同一份垂直磁化的贡献，不指定空域中的路必须碰到哪两个边界点。

## 一份空域图中的三张表

令 $S=(P\cup A)^c$。给定 $P,A$，取 $i\in P,j\in A$，记 $d=|i-j|_1$。固定 $R\ge 8d$，用
$$
                D=i+Q_R,\qquad U=D\cap S .
$$
在 $U$ 上使用[下方图](cone.md#任意有限子域的下方图) $\lambda_U$，即原内键，所有出边各在内端给 $\beta(Y-|X|)$。按外端在 $D\cap P,D\cap A,D^c$ 将出边分为三组，记为 $L_P,L_A,L_0$。对 $x\in U$ 和 $h=P,A,0$，写
$$
  M_h(x)=\beta\sum_{uv\in L_h:\,u\in U}
       \lambda_U\!\left[X_x(X_u+\operatorname{sgn}(X_u)Y_u)\right].
$$
沿 $X,Y$ 共同转动，如[下方图的转动公式](cone.md#一条好出边只需要一个点)，有
$$
         \lambda_U Y_x=M_P(x)+M_A(x)+M_0(x),\qquad M_h(x)\ge0 .     \tag{2}
$$
给定 $r=|X|$，垂直方向为 Ising 或 XY，全部外场沿 $+Y$，故 $Y_u$ 的条件均值非负。纵向符号簇各有公平号，因而每个求和项在除去 $\beta$ 后介于 $\lambda_U(X_xX_u)$ 与 $2\lambda_U(x\leftrightarrow u)$ 之间。若 $x$ 是 $L_h$ 的内端，取 $u=x$ 还得 $M_h(x)\ge c>0$，因单点总入射强度有固定上界。

## 内壁总贡献不能很小

对 $x\in U\cap(i+Q_d)$，一致有
$$
                     \lambda_U Y_x\ge c(1+d)^{-24}.                \tag{3}
$$
取 $D$ 的自由球面图，把 $i$ 钉为 $+Y$。由共同旋转不变，此时 $Y_x$ 的均值恰为钉扎前的 $N\langle X_xX_i\rangle_{D,\rm free}$。在自由图中，$X$ 符号开路在 $i+Q_{4d}$ 内支配[轴向移动](cone.md#精确轴向移动)用的下方图，因此 $x$ 与 $i$ 的连接概率至少为 $c(1+d)^{-24}$。将两端振幅乘回只损失固定倍数，给定开闭及符号用[单点半球积分](distance.md#只在有限簇所占的中段改动)即可。而加权连接概率恰是自由二点。

继续把 $D\setminus U$ 中其余点钉成 $+Y$，在 $D$ 的外侧加满 $+Y$ 外场。最后对 $U$ 中每条出边添上 $-\beta|X|$ 项，就得到 $\lambda_U$。这几步均只增大 $Y_x$ 均值。确实增加非负 $Y$ 场在给定 $r$ 后用 Ising 或圆周正场比较，且对应配分比随垂直长度增大；半径格条件使 $r$ 随机减小，钉扎用强场极限。负表面项也使 $r$ 变小。见[同向外界和负表面项](../resample/increase.md#旧外边直接扣除)。得到 (3)。

真外墙的贡献满足
$$
                            M_0(x)\le C R^{-\theta}                \tag{4}
$$
其中 $\theta>0$ 只读 $\beta,N$。用 $\mu_D^Y$ 表示 $D$ 内只在 $D$ 的外邻用全长 $+Y$ 的普通图。由[下方图的嵌套](cone.md#任意有限子域的下方图)及撤去负表面项，
$$
  M_0(x)\le 2\beta \sum_{uv\in L_0:\,u\in U}
                  \mu_D^Y(x\leftrightarrow u)
          \le C\beta\!\!\sum_{u\in D,\ v\notin D:\ u\sim v}
                       \mu_D^Y(X_xX_u)
          = C\mu_D^Y Y_x .
$$
第二步再次给两端补回振幅，用的是 $D$ 上没有纵向外场的真实符号图。末式是普通图的共同转动。将同向边界推近到 $x+Q_{\lfloor R/2\rfloor}$ 只会增加该均值，再用[正边界幂界](rate.md#正边界与实际方向)，两分量同样可用[圆周幂界](../interface/stiffness.md#结论)。这证明 (4)。

固定 $k>24/\theta$ 且 $k\ge1$，令 $R=\lceil C_0(1+d)^k\rceil$，$C_0$ 充分大。由 (2)–(4)，在整个 $U\cap(i+Q_d)$ 内
$$
                      M_P(x)+M_A(x)\ge c'(1+d)^{-24}.              \tag{5}
$$

## 从一份贡献走到另一份

沿一条从 $i$ 到 $j$ 的确定最短格路，停在第一枚 $A$ 点，往前取最后一枚 $P$ 点。若它们相邻，则已有 $i+Q_d$ 内的直接接触。否则其间点都在 $U\cap(i+Q_d)$。第一内点的 $M_P$ 及最后内点的 $M_A$ 均有固定正下界。由 (5)，沿这条路总有相同或相邻的 $x,y$ 满足
$$
                       M_P(x),\ M_A(y)\ge c''(1+d)^{-24}.
$$
若只有一枚内点，也适用。对 $uv\in L_P$ 和 $u'v'\in L_A$，令 $u,u'$ 为内端。用下方图的开边正关联，
$$
 \lambda_U(u\leftrightarrow u')\ge
       c\,\lambda_U(u\leftrightarrow x)\lambda_U(y\leftrightarrow u').
$$
相邻时要求 $xy$ 这条边开，其概率由两点下方图及嵌套有固定正下界。用 (2) 后各项的上界，求和再用给定 $P,A$ 的实际开边支配，得到
$$
 \boxed{\qquad
   \sum_{uv\in L_P,\ u'v'\in L_A}
            \Pr(u\longleftrightarrow u'\text{ 于 }U\mid P,A)
                                \ge c(1+d)^{-48}.
       \qquad}                                                      \tag{6}
$$
这只在未直接看见接触时使用。虽选取的 $x,y$ 要读两张表，表完全由 $P,A$ 决定，没有看过 $U$ 内的实际开边。

## 对不同原点对求和

令 $M_d$ 为全格 $P\times A$ 中距离正好为 $d$ 的点对数。用[带原接触的逐秩式 (2)](corridor.md#原来的接触不必先删去)中的 $N_l$。在 (6) 的每份成功见证中，$v u$ 是从 $P$ 进入有限簇的边，且从 $u$ 到某个 $A$ 邻点有一条不超过 $|U|\le C R^3$ 步的开路，故其共同必经桥数至多 $C R^3$。每条这样的有向边可对应的原 $i$ 至多 $C R^3$ 个，每个 $i$ 对应的 $j$ 至多 $C(1+d)^3$ 个，再选 $u'v'$ 至多 $C R^3$ 种。直接接触的见证用同一重数上界足够。

把 (6) 和直接接触合用，按 $P,A$ 取条件期望后求和，得到
$$
 \begin{aligned}
  &(1+d)^{-48}\mathbb E[\mathbf1_{\{|C|<\infty\}}w_{|C|} M_d]\\
  &\quad\le C R^6 (1+d)^3
          \mathbb E\!\left[\mathbf1_{\{|C|<\infty\}}w_{|C|}
                       \left(|C|+\sum_{0\le l\le CR^3} N_l\right)\right]
       \le C' R^9(1+d)^3 \sum_{n\ge0}w_n .
 \end{aligned}
$$
取 $B>52+9k$ 后对 $d$ 求和，得 (1)。若只关心几乎处处结论，可取 $w_n=(1+n)^{-2}$。

(1) 的次数仍大。它不能仅由两射线各有线性下界的点数推出接触必然无穷。其用途是允许在两组点间对充分高次的幂核同时求和。
