# 按两个标记的距离保留远处窗口的代价

**研究推导，待复核。** 采用[小窗起点的两次比较](twice.md)的三维零场最近邻铁磁球面，任意固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取周期热力学极限。记
$$
    X_R=\sum_{x\in Q_R}\langle z_0\bar z_x\rangle,\qquad
    b_R=\sqrt{\langle z_0^2\bar z_{R e_1}^2\rangle},\qquad
    z=s^1+\mathrm i s^2 ,
$$
$$
       p=\limsup_R\log_R(R^3 b_R),\qquad
       x=\limsup_R\log_R X_R,\qquad \lambda=3-x .
$$
不假设 Wick。以下扩大[二次比较 (1)](twice.md#参数及磁尺度)的适用范围，外壳中不再把大窗的密度抬到整座外盒的同一高度。

## 结论

任给 $0<e<1/11$，令 $\beta=2-e$。有
$$
 \boxed{\qquad
   p\le1+e\quad\Longrightarrow\quad
   3-\frac{31\beta}{12}+\frac{5\lambda}{4}
       +\frac{\beta-\lambda}{2}
                \left(3-\frac{5\beta}{3}-\frac{\lambda}{6}\right)
                                                      \ge0 .
       \qquad}                                                       \tag{1}
$$
例如 $p\le1.08$ 推出 $\lambda>1.623$，$p\le1.09$ 推出 $\lambda>1.602$。在 $1\le\lambda\le2$，(1) 的左端表达式对 $\lambda$ 严格递增，代入即可。

## 归约到两个相对位置

设 $p\le1+e$，由[慢二荷时间 (1)](../returnpath/slow.md)有 $\lambda\ge7/4-2e$。反设 (1) 的表达式严格负，因其在 $\lambda=\beta$ 时为 $3-4\beta/3>0$，有 $\lambda<\beta$。取 $0<\eta<(\beta-\lambda)/2$ 充分接近上界，使
$$
          \Phi=3-31\beta/12+5\lambda/4
                         +\eta(3-5\beta/3-\lambda/6)<0 .
$$
则也有
$$
          \Psi=6+\lambda-4\beta-\eta\lambda/6 <\Phi .               \tag{2}
$$
确实差为 $3-17\beta/12-\lambda/4+\eta(5\beta/3-3)$，用 $\beta>21/11$、$\lambda>7/4-2/11$、$\eta<(1/4+1/11)/2$、$\beta\le2$ 即得。

沿用[参数及磁尺度](twice.md#参数及磁尺度)的磁历史纪录 $R$、$a_d,A_d,B_d$、$h=\lfloor R^\eta\rfloor$、小窗 $Y$ 和大窗 $F$。在本页不用该处的 $S,\alpha$。记 $\theta_d=B_d/a_d$，$G$ 为实际二点，$\lesssim_*$ 表可付任给的 $R$ 小正幂。仍有
$$
    d^{-2}\lesssim_* a_d\lesssim_* d^{-\lambda},\qquad
     B_d\lesssim_* d^{-\beta},\qquad
     G(i,k)\gtrsim_* d^{-2e}a_d\quad (|i-k|\asymp d).
$$
统一使用最大模，半径至多为 $R^{100}$ 的常倍。证明逐字沿用[二次比较 (2)](twice.md#参数及磁尺度)中 $Y_m$ 至下一枚纪录的估计。

因 $2\eta-\beta<-\lambda$，旧项 (3) 仍可去掉。[第一次比较 (4)](twice.md#第一次比较)及[第二次比较 (6)](twice.md#第二次比较)中，唯一要求指数的算子界只需 $p<12/11$。只保留 $|j|\le R^{10}$、$|\ell|\le R^{100}$，第一条桥用大窗 $F$，两次估计中的出盒误差不变。$|j|\le4h$ 仍可用第一次比较后的内盒界，因为 $(11+2e-5\beta)/3<2$。第二次比较的推导对其余全部 $j$ 都适用，原来 $|j|\le S$ 的限制只为合计位置，删去该限制后在 (6) 之前的两次截断均可给每个 $j$ 留下 $O(R^{-40})$ 的误差。

下面按 (6) 的指定配对，写 $D=|j|,\ L=|j-\ell|,\ r=h\vee|\ell|,\ T=D\wedge r$，$D>4h,\ L\ge1$。令
$$
          I(j,\ell)=h^{-\lambda/6}
                  P_1(j,\ell)^{2/3}P_2(j,\ell)^{1/12}
                                               K(j,\ell)^{1/4}.
$$
此处 $a_h^{1/6}\lesssim_* h^{-\lambda/6}$。要证 $Z(j)$ 及 $I(j,\ell)$ 各自合计为 $o(A_R^2)$ 且有固定正幂余量。物理表估计均先固定 $R$ 取热力学上极限。

## 第一处仍在原盒

若 $D\le8R$，[无内边的估计](twice.md#先估计第二张桥后没有内边的项)用 $U=R$，$Z(j)$ 合计至多 $C_* h^2 B_R$，因为 $5+6e-3\beta=-1+9e<0$。若还有 $|\ell|\le32R$，在[原来的内盒合计](twice.md#第二次标记仍在大盒内)直接取 $S=R$ 并用历史纪录上的固定倍数比较 $G(j,\ell)\gtrsim (R/L)a_R$。由[混合窗 (1)](mixed.md)给两张 $P_n$ 表，小窗的两种系数分别按 $T^{-2\beta}$ 与 $T^{-4\beta}$ 计，得
$$
        I(j,\ell)\lesssim_*
             h^{-\lambda/6} R^{-\beta} A_R^{-1/2}
                           (L/R)^{1/4}L^{-19\beta/12} T^{-5\beta/3}.
$$
在每个二进档按 $O(L^3 T^3)$ 个位置求和，因 $13/4-19\beta/12>0$ 且 $3-5\beta/3<0$，总和除以 $A_R^2$ 至多为 $C_* R^\Phi$。没有使用对所有距离都有统一比值下界的假设。

若 $|\ell|>32R$，在[远标记 (9)](twice.md#第二次标记在更远处)把第一行在 $j$ 所付的两份多荷费也保留到后两行。确实三张表在 $j$ 处都有至少三根外接腿，除了两枚大窗位置，其余中心距离该处都至少 $cD$。即在 $\Theta_D=D^{-\beta}/a_D$ 下，
$$
       (P_1,P_2,K)\lesssim_*
              a_R a_L\Theta_D^2 (B_L^2,B_L^5,B_L)
$$
按三项分别成立。具体地，大窗腿距 $j$ 最近者为 $s<D/2$ 时，用
$a_s\theta_s^2\lesssim_*a_D\Theta_D^2(D/s)^{2\beta-1}$，乘该档大窗权 $C s^3/(R^3 A_R)$。因 $2\beta-1<3$，总和仍至多 $C_* A_R\Theta_D^2$；另一根大窗给 $C_* A_R$。四腿时多余的一份 $\theta$ 至多常数。若两根都远离 $j$，直接用在 $j$ 的分离半径 $cD$。

代入 $I$，$B_L$ 的总幂为二。再用 $a_L\lesssim(R/L)a_R$，
$\Theta_D\lesssim(R^{-\beta}/a_R)(R/D)^{\beta-1}$，两项的距离和都收敛到 $R$ 一档。总和至多
$$
       C_* h^{-\lambda/6}R^6 a_R^2 R^{-2\beta}
                        (R^{-\beta}/a_R)^2
                                     \lesssim_* A_R^2 R^\Psi .
$$

## 第一处离开原盒

以下 $D>8R$。对 $Z(j)$，全体边长度都可比 $D$，用[指定配对 (1)](../returnpath/pair.md#结论)只在 $j$ 计四腿，得 $Z(j)\lesssim_* a_R^{-1} a_D B_D^3$。按 $D$ 汇总后除以 $A_R^2$ 的总幂为 $3+\lambda-3\beta<0$。

若 $|\ell|>4D$，按 $j$ 到两根大窗的距离可比 $D$ 计费。此时 $j,\ell$ 两处的多荷因子可全部保留，三表给
$$
       (P_1,P_2,K)\lesssim_* a_R^{-1} a_D^2 a_L
                (\theta_D^2 B_L^2,\theta_D^3 B_L^5,\theta_D^3 B_L).
$$
在 $I$ 中 $\theta_D$ 的幂为 $7/3$。用 $a_L\lesssim(D/L)a_D$ 及 $2-2\beta<0$ 合计至 $L\asymp D$，再按 $D$ 求和，得到
$$
 \begin{aligned}
      \sum I
          &\lesssim_* h^{-\lambda/6} a_R^{-1}
             \sum_{D\gtrsim R,\ D\ {\rm 二进}}
                       D^6 a_D^{2/3} D^{-13\beta/3}\\
          &\lesssim_* A_R^2 R^{\Psi+(\lambda-\beta)/3}.
 \end{aligned}
$$

### 在外盒加入两座小窗

余下 $D>8R,\ |\ell|\le4D$。这时有
$$
     \boxed{\qquad P_n(j,\ell)
          \lesssim_* \frac{a_D B_R^2}{a_R B_D}
                                    B_L^n B_T^{2n},\qquad n=1,2 .
          \qquad}                                                   \tag{3}
$$
为证，在[随距离改变小窗系数](mixed.md#随距离改变小窗系数)的论证取尺度 $D$ 和原指数尾窗 $W_0$。写 $Y_R$ 为 $Q_R$ 上的均匀概率，改用
$$
          W=W_0+v Y_R+wY,\qquad
               v=B_D/(A_D B_R),\quad w=B_D/(A_D B_T).
$$
$wY$ 已在该文处理。$v Y_R$ 用同样的估计，可以将该窗的参数 $\min(D,R\vee|\ell|)$ 截短为 $R$，因为两种 $\min$ 的费用均只用各点距离下界，且 $v a_R\lesssim_* A_D$。更明确地，对 $\{i,k\}=\{j,\ell\}$，由该文 (2) 的点位平均，
$$
 \begin{gathered}
  G(i,Y_R)\lesssim_* a_R,\quad
  \langle z_i^2\bar z_{Y_R}^2\rangle\lesssim_* a_R B_R,\quad
  \langle z_i^2\bar z_k\bar z_{Y_R}\rangle
                  \lesssim_* B_L a_R+a_L B_R,\\
            \langle z_i^2\bar z_{Y_R}\bar z_{W_0}\rangle
                                              \lesssim_* A_D B_R .
 \end{gathered}
$$
$Y_R,Y$ 的交叉项至多为 $C_* a_R B_T$。确实按两枚腿谁近谁远拆分，各付近腿的 $B$ 和远腿的 $a$。分别放开后，两个平均尺度为 $R\vee |i|$ 和 $h\vee |i|$。要使较大窗恰好给出靠近的那一腿时，不能直接用 $B_R a_h$。此时先固定 $Y$ 腿距 $i$ 为 $s$。若 $|i|\le 2R$，则这一项至多
$$
       C_*a_s R^{-3}\sum_{d\le s,\ d\ {\rm 二进}}d^3 B_d
                           \lesssim_* a_R B_s ,
$$
再对 $s$ 平均即可。若 $|i|>2R$，两种距离都与 $|i|$ 可比。乘 $vw$ 后交叉项至多为 $C_* B_D$。

所以三角证明中的 $G_i$ 介于 $c A_D$ 和 $C_* A_D$ 之间，$H_i\lesssim_* B_D$，$U_{ik}\lesssim_* A_D B_L$。在 $M_{222}$ 的两次访问中，移动离原点较远的标记。它距两座小窗均至少为 $cL$，于是[单处消矩与冻结交换](mixed.md#只移动离小窗较远的一点)全部适用。所得全 $W$ 估计为 $C_* B_L^n B_D^{1+2n}A_D^{-2n}$。只留两根 $vY_R$ 及 $2n$ 根 $wY$，再用 $F\le C Y_R/A_R$，得 (3)。

### 两种内边长度

若 $L\ge D/2$，则 $L\asymp D$。按指定边及两处多荷估计，
$$
               K(j,\ell)\lesssim_* a_R^{-1} a_D B_D^3\Theta_R .
$$
四条边均从 $j$ 伸出，长度可比 $D$，$\Theta_R$ 用于 $\ell$ 的第二根腿。若大窗位置靠近 $\ell$，最近者距它为 $s<R$，用 $\theta_s\lesssim_*\Theta_R(R/s)^{\beta-1}$，按两份均匀概率的最近距离求和即可。否则在 $\ell$ 取分离半径 $cR$。

代入 (3) 得
$$
       I(j,\ell)\lesssim_* h^{-\lambda/6}
           \frac{a_D}{a_R} B_R^{3/2}\Theta_R^{1/4}
                                  B_D^{5/6} B_T^{5/3}.
$$
按 $O(D^3 T^3)$ 个位置取二进档。由 $3-\lambda-5\beta/6<0$ 和 $3-5\beta/3<0$，总和至多
$$
         C_* h^{3-5\beta/3-\lambda/6}
                       R^{3-31\beta/12} A_R^{-1/2}
                              \lesssim_* A_R^2 R^\Phi .           \tag{4}
$$

若 $L<D/2$，则 $T\asymp D$，用
$$
             K(j,\ell)\lesssim_* a_R^{-1} a_D B_D B_L^2 .         \tag{5}
$$
取 $V=Y_R+A_D W_0$，其中 $W_0$ 同上。由 $j$ 在远处及指数尾大窗估计，
$$
 G(j,V)\gtrsim a_D,\qquad
 \langle z_j^2\bar z_V^2\rangle\lesssim_* a_D B_D,\qquad
 \langle z_j^2\bar z_\ell\bar z_V\rangle\lesssim_* a_D B_L .
$$
中式的交叉项用 $Y_R$ 的腿距 $j$ 可比 $D$，故 $\langle z_j^2\bar z_{Y_R}\bar z_{W_0}\rangle\lesssim_* A_D B_D$。在 $j$ 钉点，给两根 $\ell$ 腿添两根 $V$，分别付上式的两种二荷矩除以 $G(j,\ell),G(j,V)$。原有两根 $\ell$ 腿的矩满足
$$
       \langle z_j^2\bar z_\ell^2\rangle
             \lesssim \min\{B_L^2,G(j,\ell)^2\}
             \lesssim B_L G(j,\ell)
$$
由轴向比较和同号源比较即得。所以 $G(j,\ell)$ 可以消掉，恢复两根 $F$ 的权重即得 (5)。

由 (3)、(5)，这部分
$$
        I(j,\ell)\lesssim_* h^{-\lambda/6}
                \frac{a_D}{a_R} B_R^{3/2} B_D^{7/6} B_L^{4/3}.
$$
因为 $3-4\beta/3>0$，合计 $L$ 至 $D$ 一档。再用 $6-\lambda-5\beta/2<0$ 合计 $D$，总和至多
$$
       C_* h^{-\lambda/6} R^{6-4\beta}
                                    \lesssim_* A_R^2 R^\Psi .
$$
这就完成了[二次比较 (6)](twice.md#第二次比较)中两标记的全部距离合计。由 (2) 及 (4)，原来的角响应平方和必须比 $A_R^2$ 小固定幂，和[第一次比较 (4)](twice.md#第一次比较)矛盾，证明 (1)。
