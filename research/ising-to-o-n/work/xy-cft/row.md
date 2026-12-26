# 各点分别按最近距离定标的一荷、二荷联合界

**研究推导，待复核。** 取三维最近邻铁磁 XY，零场，$\beta_\chi$ 的全格自由态。记
$$
        c(P)=\langle z^P\rangle,\qquad
        g(r)=c(re_1-0),\qquad b(r)=\sqrt{c(2re_1-2\cdot0)}.
$$
右侧点名表示荷表中的单位标签。假设 $g,b$ 在任意固定正倍数上可比，且每个半径满足同一组常数的[二荷近纪录](pole/exponent.md)，即
$$
       \max_{1\le l\le r}(l/r)^\rho b(l)\le C b(r),
                              \qquad 3/2<\rho<3 .                   \tag{1}
$$
若有[非零全格距磁场极限](normalization.md)，这些假设由[普通二点历史](pole/history.md)给出。

取 $n\ge2$，每个点 $x_i$ 有一枚荷 $q_i\in\{-2,-1,1,2\}$，允许重合。置
$$
 r_i=1\vee\min_{j\ne i}|x_i-x_j|_\infty,\qquad
                  B_1(r)=\sqrt{g(r)},\quad B_2(r)=b(r).
$$
则
$$
       \boxed{\qquad
          0\le c\left(\sum_i q_i x_i\right)
                 \le C_n\prod_i B_{|q_i|}(r_i).
                \qquad}                                            \tag{2}
$$
这允许不同点对同时以任意不同的速度合并。只取固定阶，不要求 $C_n$ 按指数增长。

## 不同长度的辅助偶极

修改[任意多枚二荷的行和估计](../embedding/association/harmonic-row.md)。取只依赖 $n$ 及模型的充分小 $\delta>0$。称 $r_i\ge 8/\delta$ 的中心为远点，在此取偶数 $h_i=2\lfloor\delta r_i/2\rfloor$ 及辅助点 $x'_i=x_i+h_i e_1$。其余点称近点，把每个近点二荷始终当成两枚普通腿，不设辅助点。记
$$
       U_i=g(h_i),\quad B_i=b(h_i)\quad\text{于远点},\qquad
       h_i=1,\quad U_i=B_i=1\quad\text{于近点}.
$$
按固定倍率比较，这只改变 (2) 所需的常数。

对远点任定 $(b_i,a_i)$ 为 $x_i,x'_i$ 的一种排序，写 $D_i=b_i-a_i$。对远点集合 $I$ 与位于中心或相应辅助点的标签 $u,v$，置
$$
 Q_I=\sum_{i\in I}D_i,\quad
       L^I_{uv}=\frac{c(Q_I+u-v)}{c(Q_I)},\qquad
 e_i(I)=\sqrt{U_i}
       \begin{cases} B_i/U_i,&i\in I,\\ 1,&i\notin I.\end{cases}
$$
下文只对两个不同中心 $i,j$ 各取一腿 $u,v$，若 $i\in I$ 要求 $u=b_i$，若 $j\in I$ 要求 $v=a_j$。只需至少一个中心为远点。令
$$
     V_{ij}=C_0\frac{\sqrt{h_i h_j}}{|x_i-x_j|_\infty},
$$
两近点之间或同一中心取零，$C_0$ 为与 $\delta$ 无关的大常数。每一项至多 $C_0\delta$。则
$$
  L^I_{b_i a_i}\ge U_i/2\quad(i\notin I\text{ 的远点}),\qquad
  L^I_{uv}\le e_i(I)e_j(I) W^I_{ij},                                \tag{3}
$$
其中 $W^I$ 从 $V$ 按原行和估计 (7) 的规则求和，内部指标全在 $I$，长 $p$ 的走法另乘 $2^{p-1}$。可令总行和小于 $1/8$。

先看 $I\subset\{i,j\}$。在距离中心 $16h_i$ 的六个坐标面上，普通腿的反射范数至多 $C\sqrt{U_i}$，$2b_i-a_i$ 的范数至多 $C\sqrt{U_i}B_i$，这是[单点准备 (3)](../embedding/association/harmonic-row.md#一个小偶极上的加荷)，在每个远点独立取该文的 $R=h_i$，使用 (1)。近点的普通腿直接用一。[两端预测 (2)](../continuity/prediction.md#结论)给 $c(Q_I+u-v)$ 至多
$$
       C\,\sqrt{U_iU_j}\,\frac{\sqrt{h_i h_j}}{|x_i-x_j|_\infty}
                                \prod_{a\in I} B_a .
$$
分母至少为 $\frac12\prod_{a\in I}U_a$。两个偶极时由[双副本下界](../infrared/charged.md)及反向普通四点的 Wick 上界得到，后者的非本地配对至多 $C U_i U_j h_i h_j/|x_i-x_j|_\infty^2$，再用 $\delta$ 足够小。因此取 $C_0$ 足够大得到初始界。

一般取 $k\in I\setminus\{i,j\}$，$J=I\setminus\{k\}$。[背景四腿换向 (8)](../embedding/association/harmonic-row.md#加入任意多其它偶极)给
$$
  |L^I_{uv}-L^J_{uv}|
    \le L^J_{u a_k}L^J_{b_k v}/L^J_{b_k a_k}
    \le 2 e_i(I)e_j(I)W^J_{ik}W^J_{kj}.
$$
两枚 $\sqrt{U_k}$ 在分母处消去。相加后由走法分解得 (3) 第二项。第一项在 $i\notin I$ 时逐个加入背景，误差至多 $2U_i\sum_k W_{ik}W_{ki}\le U_i/2$，其中 $W$ 允许全部远点作内部指标。这完成对 $|I|$ 的同时归纳。

## 按自身单位去掉二荷

允许远点中心的荷逐次降低，辅助点另有零或一枚与原中心异号的普通腿。用 $w(P)$ 表荷表 $P$ 的远点二荷各付 $B_i$、本地普通端各付 $\sqrt{U_i}$ 所得的乘积。无远点二荷时，普通 Wick 直接给 $c(P)\le C_n w(P)$。跨中心的普通配对用 (3) 的空背景版本，两近点间以一控制，在同一远点中心与辅助点之间付 $U_i$。

否则同时换号使某个远点 $i$ 带正二荷。取 $I$ 包含它和全部带负二荷的远点，取 $D_i=x_i-x_i'$，其余 $D_j=x'_j-x_j$。按[去掉二荷 (9)](../embedding/association/harmonic-row.md#去掉二荷)，有
$$
      c(P)\le\sum_v c(P-x_i+v)L^I_{x_i v}.
$$
若 $v$ 在中心组 $j$，记 $A=B_i/\sqrt{U_i}$。所有系数都被相应权的比值吸收。

| 目标 $v$ | $L^I_{x_i v}$ 的上界 | $w(P-x_i+v)/w(P)$ |
| --- | --- | --- |
| $j\notin I$ 的普通负腿 | $A\sqrt{U_j}W^I_{ij}$ | $1/(A\sqrt{U_j})$ |
| $j\in I$ 的负二荷中心 | $A(B_j/\sqrt{U_j})W^I_{ij}$ | $\sqrt{U_j}/(AB_j)$ |
| $j\in I$ 的空辅助点 | $2A W^I_{ij}/\sqrt{U_j}$ | $\sqrt{U_j}/A$ |

最后一行在 $J=I\setminus\{j\}$ 上用 $L^J_{x_i x_j}/L^J_{x'_j x_j}$。近点允许两枚普通腿同址，此时按标签数计，去掉一腿并不改变近点权。总系数由行和控制，对远点二荷数归纳得 (2)。
