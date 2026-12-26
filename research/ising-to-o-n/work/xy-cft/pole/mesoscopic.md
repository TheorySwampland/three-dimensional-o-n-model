# 任意中间宽度的同号融合与原格反射范数

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设非零[磁场全格距极限](../normalization.md)。用[真二荷](harmonic.md)的单位，写
$$
      g_s=G(se_1),\quad b_s=\sqrt{C(2\cdot0-2se_1)},\qquad
      \kappa_s=b_s/g_s .
$$
注意 $\kappa_s$ 用轴二点定标，和[原格比较](history.md)中的 $d_s$ 可比。$g_s,b_s,\kappa_s$ 分别正规变化于指数 $-q,-D_2,-\alpha$，$D_2=q+\alpha$。仍记 $F(P,Q)=C(P-Q)$，$j(A)=|a_1-a_2|^\alpha$ 为一对位置的欧氏内间距的幂。落在格点时取最近点。

## 结论

任取 $s,t\to\infty$，$s/R,t/R\to0$，两宽度之间没有任何条件。取 $v\ne0$，位置对 $A,B$ 内部互异。则
$$
 \boxed{\begin{aligned}
       \frac{\kappa_s}{b_R^2}F(s A,2Rv)
           &\longrightarrow \sqrt{c_2}\,j(A)|v|^{-2D_2},\\
       \frac{\kappa_s\kappa_t}{b_R^2}F(s A,Rv+t B)
           &\longrightarrow c_2 j(A)j(B)|v|^{-2D_2}.
 \end{aligned}}                                                      \tag{1}
$$
$2Rv$ 表示在一个格点放两枚腿。$c_2$ 是[连续两端强点裂](strong.md#结论)的常数。极限对各形状和中心的紧集一致。这里 $s$ 可以按任意慢的速度增加，不先固定宽度比例。关于距原点 $R/2$ 的坐标整面，更有原格反射范数结论
$$
       \boxed{\qquad
       \left\|\frac{\kappa_s}{b_R}z_{[s a_1]}z_{[s a_2]}
                    -\sqrt{c_2}\,j(A)\frac{z_0^2}{b_R}
       \right\|_{\rm ref}\longrightarrow0 .
       \qquad}                                                       \tag{2}
$$
确实由 (1) 分别取反射配对和自配对，三项首值恰好相消。反射面移至最近整面不影响结论。

## 外端条件

设 $Q$ 是任意两枚标签，各自距原点与 $R$ 同阶。设 $L_R\asymp b_R^2/d(Q)$，$d(Q)$ 按[两个实际中间半径](interval.md)的约定，且有 $k\ge0$ 使
$$
                    F(2u,Q)/L_R\to k
                  \qquad\text{对所有 } |u|=o(R).                    \tag{3}
$$
我们证明，对 $s\to\infty$ 且 $s/R\to0$，
$$
          X_s(A):=\frac{\kappa_s}{L_R} F(s A,Q)
                               \to \sqrt{c_2}\, k j(A).              \tag{4}
$$
$X_s$ 的 $R$ 依赖暂略。这里 (3) 允许 $Q$ 也随 $R$ 改变。

取 $Q=2Rv$，$L_R=b_R^2$。由[真二荷全列](harmonic.md)，(3) 成立，$k=|v|^{-2D_2}$，即得 (1) 第一式。再取 $Q=Rv+t B$，$L_R=b_R^2/\kappa_t$。第一式给 (3)，值为 $\sqrt{c_2} j(B)|v|^{-2D_2}$，即得第二式。若取 $Q=RB$，$B$ 为分离普通两腿，各离零点，则 $L_R=b_R g_R$ 给 $k=h(B)/\sqrt{c_2}$，相应还有
$$
           \frac{\kappa_s}{b_R g_R} F(s A,RB)\to j(A)h(B).          \tag{5}
$$
$h$ 是[磁四点单端首项](asymptotic.md)。

## 两个原格中间半径

使用[原格中介](interval.md#两种平均向量)的 $P=2\cdot0$ 和上述 $Q$，内积改除 $L_R$，故 $[e,e]\to k$。令 $E$ 在 $\mathcal D=\{(u,v):u,v\ne0,u\ne v\}$ 中取光滑紧支概率密度 $\pi$。另令 $u$ 在真中介的小盒中取光滑概率密度 $\nu$。定义
$$
        U_s=g_s^{-2}\int v_{s E}\,d\pi(E),\qquad
        W_s=b_s^{-2}\int v_{2s u}\,d\nu(u).
$$
两种平均均指按所取连续位置取整后的格上平均。前文两种范数的统一上界仍成立。需说明 (4) 的外端推广。普通中介用[同壳上界](gram.md#一个带相对误差的两团分解)，$Q$ 的宽度可任意，因为双端裂腿界在外宽度与 $R$ 可比时直接用单端版即可。
真中介用[同壳真中介 (4)](interval.md#同壳真中介的统一格点版)。该处的辅助表只取外团中的一腿 $y$，分母由[逐点下界](lattice.md)对任何方向成立。估计 $C(Q+x-2z-w)$ 时，只用 $F(Q,2z),F(Q,z+w)$ 的双端裂腿上界和 $G(y,z)\asymp g_R$，因此无需外团与哪个反射平面分开。估计 $C(P+y-z-2w)$ 的反射在抽去 $y$ 以后才用。因此两端归一后仍有
$$
                     [U_s,U_s]+[W_s,W_s]\lesssim_{\pi,\nu}1.
$$
同理[四团相对误差 (1)](interval.md#四个窄团的相对误差)中只需 $Q$ 的两点各距零点与 $R$ 同阶，可将固定的两个中介壳放宽为其它固定正倍率范围。

记
$$
 \begin{aligned}
    H(E)&=h(E)/\sqrt{c_2},\quad
    a=\int h(E)j(E)\,d\pi(E)>0,\quad
    b=\int |u|^{-2D_2}\,d\nu(u)>0,\\
    m_s&=\int H(E)X_s(E)\,d\pi(E).
 \end{aligned}
$$
$m_s$ 一致有界，由[裂腿上界](history.md#结论)知 $X_s$ 在固定紧集上一致有界。$a>0$ 用 $h$ 的正集稠密。

固定整数 $1\le i<j$，取 $u_0=2^i s$，$v_0=2^j s$。也允许 $i=0$。下表先送 $R\to\infty$，此时 $s\to\infty$ 且 $s/R\to0$，再送固定指标差 $j-i$ 趋于无穷。各行差的绝对值的上极限在上述次序下趋零。
$$
    \begin{array}{c|c}
       [e,U_{u_0}] & m_{u_0} \\
       [W_{u_0},U_{v_0}] & b m_{v_0}\\
       [U_{u_0},W_{v_0}] & a b k\\
       [U_{u_0},U_{v_0}] & a m_{v_0}
    \end{array}                                                     \tag{6}
$$
说明首项。内端归一化的普通因子和真因子分别为
$$
         \frac{F(P,u_0E)}{b_{u_0}g_{u_0}}\to H(E),\qquad
         \frac{F(P,2u_0 u)}{b_{u_0}^2}\to |u|^{-2D_2}.
$$
外端普通因子是 $X_{v_0}(E')$，真因子是 $F(2v_0u',Q)/L_R\to k$。对跨壳内积用[有序三因子](interval.md#两种平均向量)，误差上界为 $C g_{v_0}/g_{u_0}$。余下的中间因子按表的后三行分别是
$$
 \frac{F(2u_0u,v_0E')}{b_{v_0} g_{v_0}},\qquad
 \frac{\kappa_{u_0}F(u_0 E,2v_0u')}{b_{v_0}^2},\qquad
 \frac{\kappa_{u_0}F(u_0 E,v_0E')}{b_{v_0} g_{v_0}} .
$$
写 $\lambda=2^{i-j}$。先在 $v_0$ 尺度按[真二荷全列](harmonic.md)取极限，后两项中的 $\kappa_{u_0}/\kappa_{v_0}$ 趋于 $\lambda^{-\alpha}$。再送 $\lambda\to0$，由分离连续性、强磁点裂及单端首项，以上三项依次趋于
$$
                 H(E'),\qquad
                 \sqrt{c_2}j(E)|u'|^{-2D_2},\qquad
                 j(E)h(E').
$$
均为测试支撑上的一致收敛，故外端普通因子不必先有极限。将三步相乘并平均，就得 (6)。各误差上极限的上界只依赖固定指标差，且随差趋于无穷而消失。

## 用较大中介确定最内读数

沿一列先使每个 $m_{2^i s}$ 收敛至 $M_i$，$i\ge0$。取任意趋向无穷的指标子列使其 $M_i$ 收敛至 $M$。在其中取足够稀疏的前后各 $n$ 个普通中介及其间一个真中介，令相邻指标差足够大。由 (6)，在原格上极限意义下，不同普通壳的内积均可任意接近 $a M$。故两个普通平均的差范数平方至多 $C/n$ 加上任意小量。与中间一枚有界真向量配对，按 (6) 第二、三行有 $b M=a b k$，即 $M=a k$。这里先固定 $n$ 和所选有限个指标，再送 $R$，最后令误差趋零及 $n\to\infty$。

对同一批趋向无穷的稀疏指标，取普通中介均值 $\bar U$。由 (6) 第一、四行及 $[e,e]\to k$，在同样过程中
$$
                   \|\bar U-a e\|^2\longrightarrow0 .
$$
最内一枚 $U_s$ 的范数亦一致有界。由 (6) 第四行与这个最内向量配对，得到 $a M_0=a M$。所以 $M_0=a k$。抽列任意，说明
$$
          \int h(E) X_s(E)\,d\pi(E)
                   \longrightarrow \sqrt{c_2}\,k\int h(E)j(E)\,d\pi(E).
$$
上述论证适用于每个非负光滑紧支概率测试。$X_s$ 渐近等度连续，具体地，在固定紧集内移动一枚腿的内单位距离 $\delta$，用以 $Q$ 一腿为锚的[两向三角](split.md#裂腿三角和短段)，代价至多 $C(\delta+1/s)^\epsilon+o(1)$。这是由 $d_s/d_{1\vee\lceil s\delta\rceil}$ 的相对幂降和宏观普通二点的分离连续性得到。因 $h$ 的正集稠密，得到 $X_s$ 在 $\mathcal D$ 的紧集上的 (4)。若形状中有一枚腿在零，先把参考原点平移固定倍 $s$，再用 (3) 对全部 $o(R)$ 位移成立即可。至此得 (4) 及 (1)–(2)。

最后若内外形状落在固定紧集上而随比例移动，分别抽取收敛子列即可。所用 (3) 对任意趋近非零分离中心的列都成立，后一应用中的 $t/R$ 与 $s/R$ 无需有统一的大小关系。
