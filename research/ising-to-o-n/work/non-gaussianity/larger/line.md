# 单个高斯窗的普通行和一访行不受正交实场影响

**研究推导，待复核。** 任意固定有限整数 $N\ge3$，零场有限铁磁球面图的任意序列，允许各点有不同的确定半径。以下高斯性、方差和一访都以原图读数定义，不要求外场逐点弱。

以 $X,Y,Z$ 记自旋上三根实轴，各乘 $\sqrt2$，令 $z=(Y+\mathrm i Z)/\sqrt2$。对非负窗 $F,f$ 假设
$$
          V(F,F)=1,\qquad 1-\tfrac13\langle Y_F^4\rangle\to0,
            \qquad V(f,f)\le C ,
$$
$V(k,l)=\langle Y_kY_l\rangle$。给定 $t\in\mathbb R$，下标或上标 $t$ 表按 $e^{tX_f}$ 归一倾斜，置
$$
 \begin{aligned}
      P_i^t(k)&=V_t(i,k)=\langle Y_iY_k\rangle_t,\\
      B_i^t(k,l)&=\tfrac12\langle z_i^2\bar z_k\bar z_l\rangle_t,\qquad
      B^t_v(k,l)=\sum_i v_i B_i^t(k,l).
 \end{aligned}
$$
无场时略去 $t$。注意 $P_i^t$ 和 $B_i^t$ 都在同一未加场的平面内读。

## 结论

对每个固定 $t$，一致于格点 $i$，
$$
   \boxed{\begin{aligned}
      P_i^t(F)&=P_i(F)+o_t(1) P_i(F+f),\\
      B_i^t(F,F)&=B_i(F,F)+o_t(1) B_i(F+f,F+f).
   \end{aligned}}                                                    \tag{1}
$$
分母尺度同样允许趋于零。特别令 $v\ge0$，$Q_v=\sum_i v_i z_i^2$，$K(v)=\langle|Q_v|^2\rangle\le C$，
$$
                  g_i=\frac{v_i B_i(F,F)}{P_i(F)}
$$
在零分母处取零。对每个固定 $t$，
$$
      \boxed{\qquad V_t(f,g)\le 2 B_v^t(f,F)+o_t(1).\qquad}         \tag{2}
$$
此式能直接转移到任意子速率 $v\mathbf1_D$ 及相应的 $g\mathbf1_D$，$D$ 可随图选取。

## 依次插入零向量

可沿任意序列选择一个位置 $i$。置 $p=P_i(F+f)$，$b=B_i(F+f,F+f)$。若一项为零，$i$ 与该窗的正半径支撑没有连路，故该行横向读数全零。反之沿正耦合格路放两次，得 $p,b>0$。在该情形中取实参数 $-1<\omega<1$，置
$$
       U=Y_f+\mathrm i\omega X_f,\qquad
       M_j(s,r)=\frac{\langle z_i^j e^{sY_F+r U}\rangle}{d_j},
             \qquad d_0=1,\quad d_1=p,\quad d_2=b.
$$
对于右半平面中的 $s,r$，有
$$
                \Re\big(M_j(s,r)/M_{j-1}(s,r)\big)\ge0
                                        \qquad(j=1,2).              \tag{3}
$$
事实上，以 $Y$ 为锥轴，三种方向 $Y$、$Y+\mathrm i\omega X$、$(Y+\mathrm i Z)/\sqrt2$ 都在[球面锥管](../../continuity/cone-source.md#实铁磁图)允许的闭方向内。把每次插入都先视作独立的右半平面源，逐个微分再于零特化，如[多方向相邻比](../arrival/gaussian.md#在一根轴上加场以后)所述。式 (3) 就是各自变量的对数导数乘正数。三个函数在 $s=r=1$ 的值都至少为某个绝对正常数，$j=1,2$ 时仅取最低次数的磁项，就分别给 $1/\sqrt2$、$1/2$。这里 $z_i$ 的两根同向腿不能互配，和 $U$ 方向的双线性内积与和 $Y$ 的相同。

这些函数的 Taylor 系数非负，且不超过 $\omega=0$ 时的相应系数，因唯一会改变的收缩是两根 $U$ 方向的内积，从一变成 $1-\omega^2$。在 $s=r=L>0$ 用[同号标签的交错上界](../../large-charge/uniformtilt.md#保留两侧的交错)，以[任意分量的平面稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)代入该证明，有
$$
 M_1(L,L)\le (L/\sqrt2)M_0^{\omega=0}(L,L),\qquad
 M_2(L,L)\le (L^2/2)M_0^{\omega=0}(L,L).
$$
右边配分有一致的次高斯上界。故 $M_j$ 在全部复紧集上一致有界。也可同时在 $\omega$ 的复紧集上取限，只须在右边把 $L$ 增加固定倍数，以支付两根 $U$ 的内积。取三个函数的共同极限，记号不变，仍有 (3)。

## 固定纯虚的第二源

沿同一子列，[高斯回归](../arrival/gaussian.md#结论)给
$$
           M_0(s,r)=e^{s^2/2+\rho sr} M_0(0,r),
              \qquad \rho=\lim V(F,f).
$$
取 $r$ 为模充分小的纯虚数，$M_0(0,r)\ne0$。记 $R_j=M_j/M_0$。此时 $R_1$ 为关于 $s$ 的整函数，在虚轴上取纯虚值，在右半平面实部非负。后一条由 (3) 取边界极限，前一条用实系数和总次数奇性。由[右半平面的 Poisson 表示](../tensor/flag.md#线性项和有限个极点)，它只能是一次多项式，允许常数。具体地，边界测度只可能在无穷远有质量，实部是 $\Re s$ 的常数倍，恢复全纯函数时另有纯虚常数。

若 $\lim p^{-1}P_i(F)>0$，则在所有充分小的 $r$ 上，$R_1$ 的一次系数非零。若此比值趋零，则 $\partial_r R_1(0,0)=1/\sqrt2$，故对充分小的非零 $r$，$R_1(\cdot,r)$ 不恒零。两种情形下，$R_2/R_1$ 的实部在右半平面非负，且在虚轴上除至多一处外取纯虚值。再次用同一个表示，除了至多一次的多项式，只可能有一个简单极点，位于 $R_1$ 的零点。乘回 $R_1$，得 $R_2$ 为次数至多二的多项式。

由解析唯一性，对复数 $r$ 在原点附近均有
$$
             R_1=\alpha(r)s+\beta(r),\qquad
             R_2=\gamma(r)s^2+\delta(r)s+\epsilon(r).
$$
固定 $\Re r>0$ 足够小时，$\alpha(r)$ 是非负实数，因右半平面上的一次多项式实部非负。故 $\alpha$ 为常数。若它非零，由 (3) 在大 $s$ 处同样得到 $\gamma(r)/\alpha$ 是非负实数，因而 $\gamma$ 为常数。若 $\alpha=0$，则 $R_1$ 不依赖 $s$，$R_2/R_1$ 不允许有二次项，故 $\gamma=0$。总之，取各自极限后，
$$
          \alpha=\lim\frac{P_i(F)}{\sqrt2 p},\qquad
          \gamma=\lim\frac{B_i(F,F)}{2b} .
$$

这些恒等式都可先乘回 $M_0$ 的幂再用解析唯一性。将外源写为 $rY_f+u X_f$，任意复紧集的紧性和以前相同，可按磁项次数展开，给每次涉及外源的收缩至多付固定倍数。刚才的斜率结论在 $u=\mathrm i\omega r$ 上对 $-1<\omega<1$ 都成立，按各齐次次数比较即得全部 $r,u$ 上的同样结论，分母不为零时可除回去。取 $r=0,u=t$。此时 $Y,Z$ 仍有旋转对称，$R_1(0)=R_2(0)=\partial_s R_2(0)=0$。所以 $R_1$ 的一次及 $R_2$ 的二次系数，正是 $P_i^t(F)/(\sqrt2 p)$ 和 $B_i^t(F,F)/(2b)$ 的极限。这证明 (1)。

## 从单行到终窗

由[一访映射的估计](../arrival/subset.md#映射和一个小重叠估计)，$\|g\|_V\le C'$。因此 (1) 给
$$
      \sum_i g_i|P_i^t(F)-P_i(F)|
          +\sum_i v_i |B_i^t(F,F)-B_i(F,F)|\longrightarrow0 .
$$
第一项直接用 $V(g,F+f)$，第二项用 $B_v(F+f,F+f)$。固定 $0<\delta<1$，把 $P_i^t(F)$ 或 $B_i^t(F,F)$ 不在相应初值 $1\pm\delta$ 倍内的位置合为 $D$。于是 $g_D=g\mathbf1_D$ 满足 $V(g_D,F)\to0$。由同页 (3) 和 (4)，若 $\|g_D\|_V>0$ 则
$$
        \|g_D\|_V\le C''\sqrt{K(v)}
                    \big(V(g_D,F)/\|g_D\|_V\big)^{1/3}.
$$
故 $\|g_D\|_V\to0$，再用磁矩上界得 $V_t(f,g_D)\to0$。

余下位置上直接在带实场的图中使用[一访型的核上符号](../traceaxis/active.md#一访的矩阵)。该处的证明只要 $Y,Z$ 平面正负源的稳定性，加入正交实场 $tX_f$ 保留这一性质。所用荷系数的非负性也可给定平面以外的真实坐标后在条件角图上读。由此
$$
     2 B^t_v(f,F)\ \ge\
        \sum_{i\notin D} v_i\,\frac{B_i^t(F,F)}{P_i^t(F)}P_i^t(f)
         \ \ge\ \frac{1-\delta}{1+\delta}\,V_t(f,g-g_D).
$$
零分母处取零。先送图列再令 $\delta\downarrow0$ 即得 (2)。
