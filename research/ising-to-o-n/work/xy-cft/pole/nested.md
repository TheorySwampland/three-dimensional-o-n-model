# 带一枚二荷与任意中性普通腿的强首项

**研究推导，待复核。** 取三维临界自由 XY，假设非零全格距磁场极限。采用[固定格点词](fixed.md)的 $q,D_2,\alpha,g_r,b_r,\kappa_r,Y$ 和净二荷表的振幅 $A$。以 $\delta_i$ 表格点单位荷，$P=\delta_0+\delta_p$，$D=\delta_0+\delta_d$；写 $\tau_y$ 为表的平移，$F(U,V)=C(U-V)$。以 $H$ 表 $m$ 枚普通正腿、$m$ 枚普通负腿的中性位置表，$H'$ 类似，含 $n$ 枚负腿。每表的所有位置互异并避开原点，位置按各自尺度取整。$Z(H)$ 为连续的带号磁词。

## 结论

有严格正的连续系数 $J(H)$，同时旋转不变，伸缩次数 $-mq$，$J(\varnothing)=1$。令
$$
       r,h\longrightarrow\infty,\quad
       r,h=o(R),\quad |p|=o(r),\quad |d|=o(h).
$$
则有
$$
 \boxed{\qquad
 \frac{F(P+rH,\tau_{[Rv]}(D+hH'))}
            {A(P) A(D)\,g_r^m g_h^n b_R^2}
       \ \longrightarrow\ J(H)J(H')\, |v|^{-2D_2}.
        \qquad}                                                     \tag{1}
$$
各列独立，无其它尺度条件。包括 $p=0,d=0$，允许只在一端插入中性腿。中心差 $v\ne0$、分离表的构形均可在紧集上变动。固定振幅还有
$$
              A(P+rH)/(g_r^m A(P))\longrightarrow J(H).
                                                                    \tag{2}
$$
连续反射空间中，在任一平面的严格一侧，
$$
     \boxed{\quad
         \epsilon^{mq} Y(x)Z(x+\epsilon H)
                            \ \longrightarrow\ J(H)Y(x)
                    \quad\text{依范数}. \quad}                     \tag{3}
$$
特别在 $m=1$ 时，对应[单个偶极的远端量](bridge.md#结论)，这里去掉了形状的大小先后条件。未取任何反演律。

## 中介的读数

先只将外团记为 $Q_R=\tau_{[Rv]}(D+hH')$，置
$$
       L_R=b_R^2 A(D)g_h^n,\qquad B_R=A(P)L_R .
$$
假设两种外端输入成立，记 $j(E)=|u-u'|^\alpha$，$E=(u,u')$ 为离零且彼此分离的一对普通腿，
$$
 \frac{F(P,Q_R)}{B_R}\longrightarrow k,\qquad
 X_s(E)=\frac{\kappa_s F(sE,Q_R)}{L_R}
                     \longrightarrow \sqrt{c_2}\, j(E) k .
                                                                    \tag{4}
$$
第二项用于 $s\to\infty$，$|p|=o(s)$，$s=o(R)$。首先只设 $H'=\varnothing$，由[任意宽度近对](fixed.md#同时允许任意宽度的近对)，(4) 成立且 $k=|v|^{-2D_2}$。设
$$
              D_r(H)= F(P+rH,Q_R)/(g_r^m B_R).
$$
由[有向核比较 (1)、(5)](anchor.md)及 $A(P)\asymp1/\kappa_{1\vee|p|}$，它关于 $H$ 局部一致上下可比于一，并渐近等度连续。

取[定向数内积](gram.md#有限图内积)，端点为 $P,Q_R$，内积除以 $B_R$。固定 $H$ 各腿的分离概率小窗 $f$ 及 $E$ 的分离概率窗 $\pi$，均光滑紧支；记
$$
 e=N_{P-Q_R},\qquad
 V_r=g_r^{-2m}\int v_{P+rH}\,df(H),\qquad
 U_s=g_s^{-2}\int v_{sE}\,d\pi(E).
$$
有
$$
  [V_r,V_r]+[U_s,U_s]\lesssim1,\qquad
          [e,V_r]=\int \frac{C(rH)}{g_r^m}D_r(H)\,df(H).            \tag{5}
$$
第一项中 $C(P+Q_R-(P+rH)-(P+r\widetilde H))\lesssim B_R g_r^{2m}$，直接用[双指定对上界 (1)](anchor.md#同时保留两处增益)，两张内表各在同一组小窗取样，合并后异号仍分离。另一项 $C(rH-r\widetilde H)$ 由普通 Wick 在平均后至多付 $C g_r^{2m}$，每条边占用独立变量。第二个向量的范数由[同壳上界 (6)](across.md#带窄对的内团)和相同的平均得到。

取 $s=\lambda r$，$\lambda$ 为充分大的固定数。由[普通中性团估计 (3)](across.md#普通中性团)，
$$
 [V_r,U_s]=
  \iint \frac{C(rH)}{g_r^m}\,
      \frac{F(P+rH,sE)}{A(P)g_r^m b_s g_s}\,
              X_s(E)\,df(H)d\pi(E)+O(\sqrt{g_s/g_r}).              \tag{6}
$$
确实交叉内积的另一因子为 $C(Q_R-rH-sE)$，将它换为 $C(rH)F(Q_R,sE)$。式中中间因子一致有界，由[普通词的一处近对上界 (1)](word.md#两团上界)，外端为一对宏观普通腿。对固定 $\lambda$，由[近对与任意多枚普通腿的联合分离极限](fixed.md#同时允许任意宽度的近对)，此因子趋于
$$
     M_\lambda(H,E)=\lambda^{D_2+q}
        \langle Y(0)Z(H)\overline{Z(\lambda E)}\rangle.
$$
这里 $|p|=o(r)$，不要求 $p$ 固定或趋于无穷。第一因子趋于 $C_0(H)=\langle Z(H)\rangle>0$，严格性也可见[普通中性词下界](word.md#正常化读数的连续性)。

## 在远隔壳上取平均

置 $h_0(E)$ 为[磁四点的单端首项](asymptotic.md)，
$a=\int h_0(E) j(E)\,d\pi(E)>0$。由 (4)，
$$
       [e,e]\to k,\qquad [e,U_s]\to a k,\qquad
             [U_s,U_t]\to a^2 k\quad
                           (1\vee|p|\ll s\ll t\ll R).
$$
末式用[两壳分解 (4)](across.md#带窄对的内团)，把内积归到
$$
   \iint
      \frac{F(P,sE)}{A(P)b_s g_s}
      \frac{\kappa_s F(sE,tE')}{b_t g_t}\,
           X_t(E')\, d\pi(E)d\pi(E')+O(g_t/g_s).
$$
三个因子分别趋于 $h_0(E)/\sqrt{c_2}$、$j(E)h_0(E')$ 和 $\sqrt{c_2} j(E')k$，由任意宽度近对、[宏观普通腿 (5)](mesoscopic.md#外端条件)和 (4)。特别当 $s=\lambda r,t=\lambda' r$，先送原格极限再放大 $\lambda'/\lambda$，上述结论仍成立。此时中间因子先按普通分离收敛取极限，再用单端首项。误差上极限只依赖倍率比。

故对任意 $N,\eta>0$，取 $N$ 个固定的足够远隔倍率 $\lambda_i$，有
$$
          \limsup\left\| N^{-1}\sum_i U_{\lambda_i r}-a e\right\|^2
                                    \le C_\pi/N+\eta .
$$
从任意趋于无穷的倍率子列上选择上述 $\lambda_i$，使
$$
     I_\lambda=\sqrt{c_2}
       \iint C_0(H) M_\lambda(H,E) j(E)\,df(H)d\pi(E)
$$
都任意接近给定聚值 $I$。令 $D$ 是 $D_r$ 的任意局部一致聚点。在上式的向量平均中与 $V_r$ 配对，用 (5)、(6)，依次取原格极限、放大最小倍率与各倍率比、再送 $N\to\infty$，即得
$$
                   a\int C_0(H)D(H)\,df(H)= k I .                 \tag{7}
$$
在 $H'=\varnothing,\ v=e_1$ 的情形，$k=1$。于是 $I$ 唯一，而且任意两份 $D$ 对所有 $f$ 有相同积分；这里 $C_0(H)>0$。记共同的严格正连续极限为 $J(H)$。在其它满足 (4) 的情形，(7) 只多一个 $k$，故极限为 $kJ(H)$。

## 端点换位

先用 $H'=\varnothing$ 的结论，再将两端对调，即得一般 $Q_R$ 的 (4)，$k=J(H')|v|^{-2D_2}$。确实 $P$ 或 $sE$ 均可看成此次应用中的无额外腿外端，$A(sE)\kappa_s\to\sqrt{c_2} j(E)$ 由[固定振幅 (3)](fixed.md#结论)。小量中心平移不影响结论。于是 (7) 给 (1)。逐个固定内表 $P+rH$，把外端真二荷送得充分远作对角，即得 (2)。

再取 $p=d=0$，各固定 $r/R=\epsilon,h/R=\delta$ 下先送格距，随后以 (1) 作对角，即得连续的双端极限。取镜像表以及另一端没有附加腿的混合配对，相减即为 (3)，原格在 (1) 的全部宽度上亦然。旋转及伸缩由与一枚真二荷的连续配对得出。
