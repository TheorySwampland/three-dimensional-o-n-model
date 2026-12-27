# 全部聚点上有限割线和原格角势的幂次逼近

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。用[两条物理薄带与角档差 (1)](hinge.md#结论)接[反向割线 (3)](../selection/near.md#不含整盘增量误差的反向比较)。再结合[全部聚点的连续性 (6)、(8)](continuity.md#全体场的局部一致性)，得到角势在不动场以外的共同幂次。这些结果先固定正的几何开角与臂长，再令格距趋于零。尚未估计原格的准入门槛。

## 局部初斜率

用[整轨有限增量](flow.md#量和次序)的记号。$K$ 为归一磁聚点全体，$S_t$ 为伸缩再归一。令
$$
   q_{P,v}(t)= e_{S_tP}(v)/v,\qquad
   z_P(t)=Z_{S_tP}(2),\qquad
   f_{P,v}=q_{P,v}-z_P,\qquad
   h_P=\lim_{v\downarrow0} f_{P,v}.
$$
对任一固定紧区间 $I$，充分小的 $b,v>0$，有
$$
 \boxed{\begin{aligned}
     \limsup_i\int_I|\mathcal G_b(s_i+t)-h_P(t)|\,dt
                                  &\le C_I b^{1/5},\\
     \sup_{P\in K}\int_I[h_P(t)-f_{P,v}(t)]\,dt
                                  &\le C_I v^{1/40}.
 \end{aligned}}                                                     \tag{1}
$$
首行沿任一实现列 $s_i\to\infty,\ Y_{s_i}\to P$。两项的常数均能取为 $C(1+|I|)$，$|I|$ 是区间长度。这里 $\mathcal G_b(t)=G_b(e^t)$ 为[半径变分 (1)](../modular/fillet.md#公式)中的单半径项。

由[相邻开角 (1)](hinge.md#结论)及角度单调性，对任一固定正整数 $n$，
$$
      \limsup_i\int_I
          |\mathcal G_b(s_i+t)-\mathcal G_{2^{-n}b}(s_i+t)|\,dt
             \le C_I\sum_{j=1}^n(2^{-j}b)^{1/5}\le C'_I b^{1/5}.
$$
保留先送 $i$ 的次序，再用[径向量的定性极限 (1)](flow.md#量和次序)送 $n\to\infty$，得首行。取 $b=\pi/n$、$v\le b^8$。用非负光滑窗 $\psi$ 盖住 $I$，在[反向割线 (3)](../selection/near.md#不含整盘增量误差的反向比较)中舍去两份非负条件信息，取 $i\to\infty$，割线在固定窗内一致趋于 $f_{P,v}$。于是
$$
         0\le\int_I(h_P-f_{P,v})
                 \le \int\psi(h_P-f_{P,v})
                       \le C_\psi(\sqrt b+b^{1/5}).
$$
取 $n=\lfloor\pi v^{-1/8}\rfloor$ 即可。各结论可先只用 $[0,1]$ 与稍大的固定窗，再移动实现列及聚点，覆盖任意长区间。这里利用凹性使 $h_P-f_{P,v}$ 本身非负。

例如，在任意紧窗 $I$ 有
$$
          \sup_P \int_I c_{S_tP}(v,v)\,dt
                           \le C(1+|I|)v^{1+1/40}
$$
由 $c_{S_tP}(v,v)=2v(f_{P,v}-f_{P,2v})$。再用[弓形单向上盖 (1)](bow.md#结论)可将左端换成两根同为 $v$ 或更短的弧翼。另由[初斜率的首导误差 (1)](continuity.md#短弧管首导的误差)，回路的 $B_0-B_w$ 在任意固定有界紧支时间密度下为 $O(w^{1/40})$，一致于所有聚点。这几项只作时间积分。

## 随开角移动时保留整段正增量

固定[局部输运](local.md#结论)允许的一份试验及双标签，置 $\nu$ 为时间与两个半径位移的均值分布，即 $2\int f(t+u)d\nu(u)=[\Sigma f]_t$。令
$$
 \begin{aligned}
    v_k&=e^{-k},\quad \epsilon_k=\eta e^{-16k},\quad
        M_k(s)=M(s,\epsilon_k),\\
     \bar m(P)&=\int m(S_uP)\,d\nu(u),\\
     F_k(P)&=\sup_{Y_{s_i}\to P,\ s_i\to\infty}
                                \limsup_i M_k(s_i).
 \end{aligned}
$$
这里 $0<\eta\le1$ 是固定充分小的常数，$F_k$ 是固定表的上端，区别于带实数下标的臂长割线。有
$$
 \boxed{\qquad
              0\le F_k(P)-\bar m(P)\le C e^{-k/40}
                                  \qquad(P\in K).
        \qquad}                                                     \tag{2}
$$
由[任意实现的下盖 (2)](../selection/critical.md#一张固定角表的全部实现)，上盖相同的绝对误差在任一实现列的上极限中成立。

取 $D>16/c$，$c$ 为原格开角移动速度。给固定 $l>k$，从一列实现 $F_k(P)$ 的时间 $s_i$ 出发，每隔时长 $D$ 把开角在对数坐标中匀速移到下一档。记 $T_j=D(j-k)$，在第 $j$ 段始终用 $v_j$。角度导数项为非负余量，按[原格局部输运 (2)](local.md#结论)，送 $i\to\infty$ 得
$$
       F_l(S_{T_l}P)-F_k(P)
         \ge \pi\sum_{j=k}^{l-1}\int_{T_j}^{T_{j+1}}
                  \int f_{P,v_j}(t+u)\,d\nu(u)\,dt
                                      -C\sum_{j=k}^{l-1}e^{-j/2}.
$$
对固定有限段数只用正长度割线的极限，不使 $l$ 随 $i$ 移动。按 (1)，把右边 $f_{P,v_j}$ 全换成 $h_P$ 总共只需 $Ce^{-k/40}$。换后的主项正是 $\bar m(S_{T_l}P)-\bar m(P)$。所以
$$
       F_k(P)-\bar m(P)\le
             F_l(S_{T_l}P)-\bar m(S_{T_l}P)+Ce^{-k/40}.
$$
由[连续性给出的一致逼近 (8)](continuity.md#全体场的局部一致性)，首项差随 $l\to\infty$ 一致趋零，证明 (2)。这避免要求整条轨道的 $m$ 已经恒定。

## 每一对半径

取任意实现 $Y_{s_i}\to P$，任意固定紧区间 $I$。记
$$
       V_b(x,y)= M_b(e^x,e^y),\qquad
           U_b(x,y)=\frac{D_*(e^x)+D_*(e^y)}2+
                                  \pi(e^x+e^y)I_b(e^x,e^y)
$$
分别为[原格角均值和实角](../selection/transport.md#读数)，$H_b$ 为幂平均。则对 $L_b=V_b,U_b,H_b$ 三种选择均有
$$
 \boxed{\quad
    \limsup_i\sup_{x,y\in I}
       \left|L_b(s_i+x,s_i+y)
                   -\frac{m(S_xP)+m(S_yP)}2\right|
                               \le C_I b^{1/640}.
       \quad}                                                       \tag{3}
$$

为此，对两坐标各使用[半径变分](../modular/fillet.md#公式)。以 $V_b$ 为例，将 $m$ 的两份均值扣除后，右侧沿一条边的变化由 $\pi\int W^-_b$ 和 $\frac\pi2\int|\mathcal G_b-h_P|$ 的和上盖。由[作功的统一界 (1)](hinge.md#结论)和本页 (1)，在 $I$ 的两坐标上该差的振幅上极限至多 $C_I b^{1/5}$。可以在一开始把 $I$ 扩大到含所选固定时间试验的全部标签。把 $V_b$ 按这些标签平均，所得 $\bar V_b$ 与 (2) 的表同用一份时间中心 $s_i$。当 $b=\epsilon_k$ 时
$$
   M_{k-1}(s_i)\ge
      e^{-16p}M_k(s_i)+(1-e^{-16p})\bar V_b(s_i).
$$
这是把幂积分在 $b$ 处分开，再用 $V$ 关于开角不减。故由 (2) 和固定表下盖，$\bar V_b$ 的上极限至多 $\bar m(P)+C b^{1/640}$。下极限不低于 $\bar m(P)$，也可直接用 $V_b\ge H_b$。振幅估计给全部标签各自的 (3)。对其它小角用相邻两档夹住。最后用
$$
                V_b\le U_b\le 2V_{2b}-V_b,\qquad H_b\le V_b
$$
及[内在势的固定角下盖](potential.md#在任意中间角上截住两端)，即得另两种。常数可以依赖固定时间试验及标签紧段，不依赖实现列或磁聚点。

特别可在[原格逐档门槛 (9)](continuity.md#全体场的局部一致性)中，把充分晚的表误差定为固定倍的 $e^{-k/40}$。只须取 $T_k$ 足够大。对各自固定的 $k$，若有任意晚的反例，抽取场极限，便与 (2) 及 $\bar m$ 连续矛盾。这里仍未估计 $T_k$ 与 $k$ 的关系。
