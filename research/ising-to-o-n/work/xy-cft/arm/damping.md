# 纵场中的时间衰减与软端损失的尺度分离

**研究推导，待复核。** 将[零场的根闭迹削弱过程](../../non-gaussianity/interior/damping.md)用于有非负纵场的实色横向路。除根闭迹外，还要在根读两枚纵向场路。后半给下一步在更小的磁窗上读取软端二点和实际占据时的条件误差，允许起图已经作任意振幅削弱。

## 有场的随机削弱

有限铁磁单位圆图，$h\ge0$，$q_i\in[0,1]$ 表每点的**平方振幅**，边按 $\sqrt{q_i q_j}$ 缩小，场及外读数都按 $\sqrt{q_i}$ 缩小。记
$$
     K^q(i,j)=\langle Y_i Y_j\rangle_{q,h},\qquad m_i^q=(K^q h)_i .
$$
给一条实色横向开路 $\mu^q_{ab}$，删去后平方振幅从 $q$ 变为 $q-T(\gamma)$。这里 $0\le T_i(\gamma)\le q_i$ 是[绝对时间](../../os/vector/suffix.md#时间密度)。取确定非负速率 $v_i$。定义一个只减的纯跳过程 $q(t)$。在 $x$ 的钟速是 $v_x q_x$，响时在当前图插入
$$
                        X_x^2+Y_x^2=q_x
$$
并展开两枚标签的实际配偶。两腿若互配，抽出这条根闭迹。否则它们均为纵色，各接到一枚纵场腿，按标号抽出两条路。以各项真实配对权除以 $q_x$ 作概率，扣去抽出部分的全部绝对时间。零振幅处不响。该步留下的图仍以同一 $h$ 计算，只是振幅已变。总速率有界。

对任意有界可测的步列及绝对时间读数 $F$，
$$
   \boxed{\qquad
   \mathbb E_q\int F\,d\mu^{q(t)}_{ab}
        =\int F\,e^{-t\sum_x v_x T_x(\gamma)}d\mu^q_{ab}.
   \qquad}                                                          \tag{1}
$$
为证，在既有横向路端标外插上述两枚新腿。要求原两端实际互配，故根标不能接到原有两端。先抽原路，剩余两枚根标的和为 $q_x-T_x(\gamma)$。若先抽根标涉及的路，再读原来的横向路，就得到过程的单步未归一更新。两种次序效应相同，因为逐边副本的标号选择消去相应阶乘，且[配对删路积分](vacuum.md#记号与抽路)用绝对时间写出后，各次显式配分比相消。根标接到场时两枚实际场腿也按不同副本计，余场仍为指数列。这证明生成元对 $q\mapsto\int F\,d\mu^q_{ab}$ 的作用是 $-\int F(\sum v_xT_x)d\mu^q_{ab}$。有限图上生成元有界，迭代展开即可。特别对 $y=h$，左侧 $F=1$ 时是 $\mathbb E_q m^{{q(t)}}_a$，而各 $m_i^{q(t)}$ 还逐样本不增。

## 两个尺度

以下在三维 $\beta_\chi$ 自由态假设[非零全格距极限](../normalization.md)，采用[二荷占据单位](transfer.md#三维的结论) $a_r^2,b_r,\Gamma_r=r^3 b_r$，单分量全格核记为 $G_\infty$。允许初始有限自由子图的边及振幅任意减弱，$h\ge0$ 任意。取边长 $r$ 的体窗 $C$ 包含于边长 $R$ 的体窗 $B$，$r\le R$，$f=f_C$ 是均匀概率。写
$$
          D_A(\gamma)=\sum_{i\in A}T_i(\gamma),\qquad
          L_C(q)=\int D_C\,d\mu^q_{ff}.
$$
以 $v=\mathbf1_B/\Gamma_R$ 运行时间 $0\le t\le1$，存在 $c,\nu>0$ 使
$$
 \boxed{\begin{aligned}
 0\le K^q(i,f)-\mathbb E_q K^{q(t)}(i,f)
              &\le c t\,a_r^2(r/R)^\nu
                                  &&(i\in C),\\
 0\le L_C(q)-\mathbb E_q L_C(q(t))
              &\le c\sqrt t\, a_r^2\Gamma_r(r/R)^\nu .
 \end{aligned}}                                                     \tag{2}
$$
常数与 $B,C,h,q$ 无关。第一式不要求加入场后的横向核沿每份模拟记录下降。

先证对某个 $\eta>0$，
$$
          \int D_B\,d\mu^q_{if}
                  \le c\,a_r^2\Gamma_R(r/R)^\eta
                                                       \quad(i\in C). \tag{3}
$$
单点的绝对时间均值是[同点切口](pairing.md#一枚访问点)。先把非负纵场去掉，路权逐项放大，绝对时间保持不变。再用零场一访与真实二荷三点成正比，故恢复振幅与格边可由 Ginibre 放大到全格。于是对 $w$ 有
$$
        \int T_w\,d\mu^q_{if}
                   \le \tfrac14\sum_j f_j
                           \langle z_w^2\bar z_i\bar z_j\rangle_\infty .
$$
在距 $C$ 至多 $O(r)$ 的部分直接用[普通桥上占据 (1)](../amplitude/occupation.md#普通桥的二荷尺度与上占据)，得到 $C'a_r^2\Gamma_r$，因 $G_\infty(i,f)\le C'a_r^2$。对离 $C$ 距离为二进档 $l\gg r$ 的点用[两端近团的逐点二荷上界](../pole/exponent.md#两端的逐点上界)，每点代价至多 $C' b_l^2 a_r^2/b_r$。因此每档至多付
$$
         C' a_r^2\Gamma_l b_l/b_r .
$$
由[二荷指数](../pole/exponent.md#结论)及普通二点的正则变化，有 $\eta_1,\eta_2>0$ 及统一常数使 $\Gamma_l/\Gamma_R\le C'(l/R)^{\eta_1}$，$b_l/b_r\le C'(r/l)^{\eta_2}$。取 $0<\eta<\min(\eta_1,\eta_2)$ 即可求和得到 (3)，包括二荷维数等于 $3/2$ 时的情形。非二进尺度只改固定倍数。

现在对 (1) 用 $1-e^{-x}\le x$ 和 (3) 得到 (2) 第一式。第二式的差为
$$
                \int D_C (1-e^{-tD_B/\Gamma_R})\,d\mu^q_{ff}.
$$
对第一因子用[上占据二阶矩](../amplitude/occupation.md#普通桥的二荷尺度与上占据)，得 $\int D_C^2\,d\mu^q_{ff}\le C'a_r^2\Gamma_r^2$。另一因子的平方至多为 $tD_B/\Gamma_R$，按 (3) 取 $i$ 的 $f$ 平均。由 Cauchy 得 (2)，可取 $\nu=\eta/2$。
