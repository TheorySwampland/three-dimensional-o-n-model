# 正增长纪录上的二荷中介与同壳反射

**条件引理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。此处只在指定的半径要求真二荷和的单侧增长，不假设磁场有全格距极限或共形律。记
$$
   C(P)=\langle z^P\rangle,\quad F(P,Q)=C(P-Q),\quad
   G(v)=C(v-0),\quad K(v)=C(2v-2\cdot0),\quad
   Y_R=\sum_{Q_R}K,\quad
   a_R=R^{-3}\sum_{Q_R}G,\quad b_R^2=K(Re_1),\quad d_R=b_R/a_R .
$$
以最大范数计距离，$P,Q$ 等均以点表记整数荷，$2v$ 是同址两腿。对固定 $0<\eta<1$ 和 $C_*<\infty$，称二进半径 $u$ 合格若
$$
             Y_l/Y_u\le C_*(l/u)^\eta\qquad(1\le l\le u).            \tag{1}
$$
按[真二荷和的正幂下界](../endpoint/power.md)，可取固定参数使合格指标有正下密度。以下各界只在出现的半径使用 (1)。

## 两端与三类向量

取合格半径 $r\ll R$，内端 $P=2o$，$o=0$，外端 $Q$ 取 $2y$ 或 $y',y''$ 两枚正标签，其中 $y=R e_1,\ y',y''\in y+Q_{C_0 r}$。以
$$
               d_Q=1\quad\text{或}\quad d_r,\qquad L=b_R^2/d_Q
$$
分别为两种选择赋单位。不要求后两枚标签之间的间距下界。另有内表 $T$，由两枚正标签组成，均距零点 $\asymp r$。对每个合格 $r\ll s\ll R$，取 $z_s$ 在 $s e_3+Q_{\epsilon s}$ 内，$\epsilon>0$ 固定足够小。下文 $\ll$ 的倍率间隙只需取一次充分大固定常数。

用[定向数内积 (1)](../pole/gram.md#有限图内积)，以 $L$ 除原内积，记为 $[\ ,\ ]$。有向量 $e,v_J$ 满足
$$
 [e,e]=F(P,Q)/L,\qquad [e,v_J]=F(P,J)F(J,Q)/L,\qquad
 [v_J,v_I]=F(J,I)C(P+Q-J-I)/L.
$$
取 $z_s$ 的概率质量至多 $C s^{-3}$。表 $T$ 取实权 $\pi(T)$，绝对值至多 $C r^{-6}$。置
$$
                W_s=\mathbb E_{z_s}\frac{v_{2z_s}}{K(z_s)},\qquad
                U=\frac{1}{a_r^2}\sum_T\pi(T)v_T .
$$
则 $[e,e],[U,U],[W_s,W_s]$ 均有一致上界，且对任意 $n$ 个上述合格半径，彼此倍率充分大，
$$
           \boxed{\qquad
              \left\|e-\frac1n\sum_s W_s\right\|^2\lesssim n^{-1}.
             \qquad}                                                \tag{2}
$$
这里的范数属于定向数内积，不是格点的平面反射范数。真正的反射范数将在[二荷逼近](record.md)中使用。

## 只在指定的几个半径使用裂腿

由[增长纪录的传递 (3)–(4)](../winding/record.md#同一列的两个性质)、[壳的逐点比较](../../embedding/association/residence-power.md#结论)，每一合格 $u$ 满足
$$
      Y_u\asymp u^3 b_u^2,\quad G(x)\asymp a_u,\quad K(x)\asymp b_u^2
                                     \quad(|x|\asymp u).
$$
对合格的 $u\le v$，
$$
                 d_v\lesssim d_u,\qquad a_v/a_u\lesssim u/v
$$
由[包络的单向界](../drift/ratio.md#任意前两尺度的单向界)和[滑动红外](../../infrared/scale.md)。在合格 $u$ 处 $b_l/b_u\lesssim(u/l)^{(3-\eta)/2}$，$a_l/a_u$ 同样，故两包络均可用实际值。上述比较允许把每一指定半径改变固定倍率。

在相隔 $\asymp v$ 的两团中，一团是单枚真二荷，赋 $d=1$，或是两枚正标签、直径至多 $C u$，赋 $d=d_u$。两团各自选合格的宽度上界，允许用不同的 $u$，不需其实际宽度合格。若异号距离均 $\asymp v$，有
$$
           F(A,B)\lesssim b_v^2/(d_A d_B).
$$
这是[两端裂腿 (3)](../exact.md#先打开远端)。若异号距离分别为 $\asymp u,\asymp v$，一团 $A$ 位于近端，宽度不超过 $C u$，另一团是两枚分离的普通腿 $i,j$，有
$$
              F(A,i+j)\lesssim a_v b_u/d_A .
$$
对真二荷用[一访上界 (1)](../../embedding/association/residence-power.md#结论)，宽度按 $u$ 计时只需普通 Wick。下文只用这两种的近远端版本。

还有小位移的费用
$$
 \begin{split}
       |F(2z,Q)-F(P,Q)|&\lesssim (|z|/R)L &&(|z|\ll R),\\
       |K(w-z)-K(w)|&\lesssim (|z|/t)b_t^2
               &&(w\in te_3+Q_{\epsilon t},\ |z|\ll t).
 \end{split}                                                        \tag{3}
$$
第一式沿 $e_1,e_1+e_2,e_1+e_3$ 分解位移。按[整组平移的谱乘子](../../ward/flux/chart.md#整组平移的解析延拓)，每段都留出固定比例的空隙，令 $2z$ 整体移动一格，代价为端向量范数之积乘 $C/R$。这里两端反射平方分别至多 $C b_R^2$ 与 $C b_R^2/d_Q^2$，由刚才的两端裂腿界，故无需一组内各腿分离。第二式换主轴为 $e_3$。谱乘子沿一个整面对角步使用，两端必要的半步可并入各自的缓冲段。

## 跨壳的误差

令 $I$ 为 $u$ 壳的一团，取 $I=2z_u$ 或 $u=r,\ I=T$，相应 $d_I=1$ 或 $d_r$。$J=2z_v$ 为 $v$ 壳的真二荷。$u\ll v\ll R$ 皆合格。则
$$
  |C(P+Q-I-J)-F(P,I)F(J,Q)|
                       \lesssim(a_v/a_u)b_u^2 L/d_I .              \tag{4}
$$
这是[四团的相对误差 (1)](../pole/interval.md#四个窄团的相对误差)在这些团上的版本。为明确不需要全区间的增长条件，列出各项。取 $y_0$ 为 $Q$ 中任一枚，$z$ 为 $I$ 中任一枚，$w=z_v$。置
$$
 \begin{gathered}
       B=F(o+y_0,z+w)=G(z)G(y_0-w)+O(a_R a_v)
                              \asymp a_u a_R ,\\
       J_1=C(o+Q-z-J),\quad J_2=C(P+y_0-I-w),\\
       J_3=C(o+Q-I-w),\quad J_4=C(P+y_0-z-J).
 \end{gathered}
$$
$B$ 的式子来自普通 Wick 及 Ginibre。用该文 (2)–(3) 的差向交换，得到
$$
 \begin{aligned}
       |C(P+Q-I-J)B-J_1J_2|&\le J_3J_4,\\
       |G(y_0-w)J_1-F(Q,J) B|
          &\le F(Q,w+z)F(J,y_0+o)
                              \lesssim (L/d_v) a_R b_v,\\
       |G(z)J_2-F(P,I) B|
          &\le F(P,z+w)F(I,o+y_0)
                              \lesssim a_v b_u a_R b_u/d_I,\\
        G(y_0-z)J_3
          &\le F(Q,I)B+F(Q,z+w)F(I,y_0+o)
                              \lesssim L a_R b_u/(d_I d_v),\\
        G(w)J_4
          &\le F(P,J)B+F(P,w+z)F(J,o+y_0)
                              \lesssim a_R b_v a_v b_u .
 \end{aligned}
$$
最后两行用了 $d_v\lesssim d_u$。于是 (4) 成立。上界常数对每个给出的固定壳形范围一致，$Q$ 只要两点都在指定外团，宽度下界不必要求。

在 (4) 取 $I=2z_u$ 时，结合 $F(I,J)=K(z_v-z_u)$ 及 (3) 得
$$
       [W_u,W_v]=[e,e]+O(u/v+v/R),\qquad
       [e,W_v]=[e,e]+O(v/R).                                       \tag{5}
$$

## 同壳两枚真二荷

取 $z,w$ 任意在 $s e_3+Q_{\epsilon s}$，允许相同。则
$$
                       C(P+Q-2z-2w)\lesssim b_s^2 L.                \tag{6}
$$
取固定充分小的二进常数 $\delta>0$，再取 $\epsilon\ll\delta$。以高度最靠近 $(1+\delta)s/2$ 的坐标整面反射，使 $z$ 变到 $z'$。此面将两团 $P,Q$ 与全部 $z,w$ 分开。按[单端反射](../pole/signal.md#一般阶与单腿反射)可将 $2z$ 两根一起翻过来，只增大读数。这里同侧有两团正标签，移动的是整枚二荷，理由是折叠后正侧 $P,Q$ 和未动的 $2w$ 的投影给一张非负表 $A$，移动的 $2z$ 投影给另一张非负表 $B'$。对固定边次数，比较的指数是 $A+B'$ 和 $A-B'$，照[折叠系数 (4)](../../embedding/association/harmonic-fold.md#折叠后的系数)即可。

对新构形用上节的估计，$I=2z',J=2w$。此时两个尺度为 $\delta s,s$。其倍率虽固定，仍有
$$
           F(o+y_0,z'+w)\gtrsim G(z')a_R .
$$
确实 $G(z')\gtrsim\delta^{-1}a_s$，由[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)及 $G(z')\ge G(|z'|_1 e_1)$，下界常数独立于小 $\delta$。普通 Wick 和 Ginibre 的误差至多 $C a_R a_s$。故先选 $\delta$ 使这一步成立，再固定它。上节其它估计只需所有 $\delta s$ 和 $s$ 尺度量固定倍可比。特别 $Q$ 离 $y$ 的位移可要求远小于 $\delta s$。将 $J_1,J_2,J_3,J_4$ 的上界代回，得到 (6)，常数允许依赖 $\delta$。这避免了为任意小的 $|z-w|$ 建立裂腿下界。

因此由 (1)，
$$
   [W_s,W_s]\lesssim
        \mathbb E_{z,w}\frac{K(z-w)}{b_s^2}
               \lesssim \frac{Y_s}{s^3 b_s^2}\lesssim1.
$$
对 $[U,U]$ 的第一因子 $F(T,T')$，普通 Wick 在两张独立表的绝对权下平均至多 $C a_r^2$。另一因子 $C(P+Q-T-T')$，按[保留实际伙伴的分组](../stress/ring.md#保留真实配对)先取 $P$ 两腿及伙伴，余下的两枚负标签与 $Q$ 一组。前一组至多 $C b_r a_r$，后一组至多 $C L/d_r$，积至多 $C L a_r^2$。故 $[U,U]\lesssim1$。最后 $[e,e]\lesssim1$ 也是裂腿上界。按 (5) 计算 (2) 的平方，非对角误差之和至多为 $C n$，因为壳半径几何分离。对角项共计 $O(n)$，除以 $n^2$ 即得 (2)。
