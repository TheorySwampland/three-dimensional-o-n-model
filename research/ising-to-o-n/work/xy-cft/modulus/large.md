# 一枚点磁制备在全部后续截面的严格比较

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。沿用[短时间比较](short.md)及[终端压缩](terminal.md)的外楔交记号，
$$
   H=\mathsf M^2/4,\quad Q=R^2,\quad d=\Delta-\tfrac12,\quad
   g(r)=c_d e^{-r^2},\quad v=Jg,\quad
   \|v\|=1,\quad \delta=Q_1[g]-Q[v]\ge0 .
$$
$J$ 为一次半径的嵌入，$Q_1=r^2$，$H_1$ 是一次的质量平方除以四。下文 $b>0$，$s>0$，写
$$
        \tau_s=1-e^{-s},\qquad p_s=1+b\tau_s,\qquad
        F_b(s)=e^{Q/(be^s)}e^{-b(e^s-1)H}e^{-Q/b}.
$$
这里的 $p_s$ 是无量纲标量，不表示物理光向动量。

## 结论

存在只依赖 $d$ 的常数 $B_d<\infty$ 和 $c_d'>0$，使对所有 $b\ge B_d$ 及**全部** $s>0$，
$$
 \boxed{\quad
      p_s^{-d}-\|F_b(s)v\|^2
          \ \ge\ c_d'\,\delta\,\frac{(p_s-1)^2}{b\,p_s^{1+d}} .
       \quad}                                                       \tag{1}
$$
因此在[物理模共轭的单点测试](../weakform/probe.md#点磁制备的精确系数)中，取 $\xi=\phi(1,-1,0)\Omega$，$A_b=e^{-ibP_u}e^{-iP_{y^2}/b}$，$J_b$ 为 $A_b$ 共轭右楔后的模共轭。则
$$
       \rho_b(s)=\frac{\langle A_b\xi,J_{be^s}A_b\xi\rangle}
                         {\langle A_b\xi,J_b A_b\xi\rangle},
       \qquad 1-p_s^\Delta\rho_b(s)
                \ \ge\ c_d'\delta\frac{(p_s-1)^2}{b p_s} .         \tag{2}
$$
点值只按共同涂抹极限的分开配对读。特别，只要在上述范围中**一对**正参数上有 $\rho_b(s)\ge p_s^{-\Delta}$，就有全阶磁共形。也可只知一列 $b\to\infty,\ \liminf s>0$ 上的相对读数上极限至少为一，无需知道 $B_d$ 的数值。两项判据都由 $\delta=0$ 及[高斯的取等推论](../copy/oscillator.md#高斯向量和半径误差)得到。下界也保留到 $s=\infty$，由[终端的模共轭弱极限](../weakform/terminal.md#退化部的弱极限)及收缩可按先涂抹再取点的极限读取。未从 W 证明任一反向比较。

证明分两步。先在初值加入 $B_{1/b}=e^{Q/b}J e^{-Q_1/b}$，这份输入的亏损完全由一次半径矩给出。再用倒推一次轨道和能量恒等式控制撤去该初值权的影响。直接把初值误差的范数作为终点误差只给 $\sqrt\delta$，不能得到 (1)。

## 初值误差和一份宽高斯

记 $g_t(r)=c_d t^{-d} e^{-r^2/t}$，$v_t=Jg_t$，
$$
   E_n(f,h)=\langle R_1^nf,R_1^nh\rangle-
                           \langle R^nJf,R^nJh\rangle,\quad
   N=v-B_{1/b}g .
$$
$E_n\ge0$，$E_1[g]=\delta$。下文 $b$ 足够大，所有未标参数的常数只依赖 $d$。有
$$
 \begin{aligned}
      \|N\| &\le C\sqrt\delta/b,\\
      \langle v_t,N\rangle
               &= b^{-1}E_1(g_t,g)
                         +O(\delta\,t^{1-d/2}/b^2)
                                   \qquad(1\le t\le1+2b),\\
      |E_1(g_t,g)|&\le \delta\, t^{(1-d)/2}.
 \end{aligned}                                                       \tag{3}
$$
最后一式由伸缩及 Cauchy。为证前两式，写 $x=1/b,\ h=e^{-xQ_1}g$，展开
$$
           N=\sum_{n\ge1}\frac{x^n}{n!}
                                (JQ_1^n h-Q^n Jh).
$$
两份级数均在原范数中收敛，由高斯及同阈值谱序即得。由[高斯矩比较](terminal.md#加权嵌入和有限参数的亏损)及伸缩，
$$
            E_n[g_t]\le C n\delta\,
                   t^{n-d}\frac{(d)_n}{2^n}\qquad(n\ge1).
$$
同样有 $E_n[Q_1^n h]\le Cn\delta(3n)!/2^{3n}$。确实 $R_1^n Q_1^nh$ 是 $r^{3n}$ 乘原高斯及收缩权，其对数频率二阶矩除以总质量为 $3n+d$。仍用高度 $n$ 的解析向量乘子及
$$
          1-\|\mathfrak u(\tau+in)\|^2
                          \le C(1+\tau^2/n^2)n\delta
$$
即得。由
$$
      \|JQ_1^nh-Q^nJh\|^2
                             \le 2\Re E_n(Q_1^nh,h)
$$
及 $(3n)!\le 3^{3n}(n!)^3$，左边开方至多为 $C^n n!\sqrt\delta$。故有 (3) 第一式。与 $v_t$ 配对，第 $n$ 项用 $E_n(g_t,h)$ 及 Cauchy 控制，$n\ge2$ 的和至多为
$$
          C\delta\,t^{-d/2}\sum_{n\ge2}(C\sqrt t/b)^n
                   \le C'\delta\,t^{1-d/2}/b^2 .
$$
$n=1$ 时可把 $h$ 换成 $g$，因为 $E_1[h-g]^{1/2}\le C x\sqrt\delta$，由对 $x$ 求导后用[多项式高斯估计 (5)](perturbation.md#半径误差的能量范数)即得。这证明 (3)。

## 精确的加权轨道

取
$$
 \begin{gathered}
    Y_t=S_t v_{p_t},\qquad Z_t=F_b(t)B_{1/b}g,\qquad
    X_t=Z_t-Y_t,\qquad D_t=F_b(t)N,\\
    G_t=\|Y_t\|^2-\|Z_t\|^2,\qquad
    I_s=b\int_0^s e^t H[X_t]dt,\qquad
    I_s'=b\int_0^s e^t H[D_t]dt.
 \end{gathered}
$$
$S_t$ 是物理伸缩。由[交织公式 (4)](terminal.md#终端热算子)及高斯伸缩，$\|Y_t\|^2=p_t^{-d}$，并且
$$
 \begin{aligned}
   x_t&=e^t p_t/b=e^t(1+1/b)-1,\\
   G_t&=p_t^{-d}G(x_t)
           \asymp_d \frac{p_t^{1-d}}{b+1}\ell(1+x_t)
                    \ \ge\ c\,\delta\,p_t^{1-d}/b .                \tag{4}
 \end{aligned}
$$
中间用[加权一次亏损 (1)](terminal.md#加权嵌入和有限参数的亏损)及 $x_t/(1+x_t)=p_t/(b+1)$，下界用[全部高度的比较](monotone.md#结论)。由[正向热步配对式](../weakform/outward.md#流动截断的配对)，
$$
             \sup_{t\ge0}\|D_t\|\le\|N\|,\qquad
                              I_s'\le\|N\|^2/2 .
$$
还可用粗界
$$
                         \|X_t\|\le C\sqrt\delta\, e^{t/2} .         \tag{5}
$$
确实 $\|X_t\|=p_t^{-d/2}\|B_{x_t}g-Jg\|$。由[正半径近似 (2)](terminal.md#在正半径上的向量近似)，$\|B_xg-Jg\|\le C\sqrt{\delta(1+x)}$。具体地，先与常向量 $\mathfrak u(i)g$ 比较，$Jg$ 一侧按实边方差。$B_xg$ 一侧用 $\ell(1+x)\le C(1+x)\delta$，且对 $T\ge1$ 有
$\|\mathfrak u(iT)-\mathfrak u(i)\|^2\le T\ell(1)$
由 Poisson 核比得到。取 $T=1+2(1+x)r^2$ 后在 $g$ 上积分即可。这里的增长界只会用在可积的时间权内。

## 倒推一阶质量测试

沿用[短时间的误差形式](short.md#一次高斯测试上的误差)
$$
    \mathfrak B(w,z)=iL(Jw,z)-\langle-iJL_1w,z\rangle ,
              \qquad L=i[Q,H],\qquad L_1=i[Q_1,H_1].
$$
在所有有限时间段，该文的弱方程 (7) 适用于当前高斯族。令
$$
 \begin{aligned}
    W(u,t)&=e^{-2t}S_u H v_{2p_t-p_u},\qquad 0\le u\le t,\\
    M_t&=e^{-2t}p_t^{-1-d/2},\qquad \kappa=(1+d)/2 .
 \end{aligned}
$$
$W(u,t)$ 正是[倒推的一次轨道](short.md#倒推一次测试)，即从 $H Y_t$ 倒推至 $u$ 的测试。对任一能量域向量 $z$，
$$
 \begin{aligned}
   |\mathfrak B(J^*W(u,t),z)|
      &\le C M_t\sqrt\delta
                  \big(e^u\sqrt{p_t H[z]}+\|z\|\big),\\
   |\mathfrak B(J^*W(u,t),Y_u)|
      &\le C M_t\delta\sqrt{p_t}\,p_u^{-\kappa} .
 \end{aligned}                                                      \tag{6}
$$
为核对尺度，$p_t\le2p_t-p_u\le2p_t$。$W$ 是 $C M_t$ 量级的系数乘以温度 $e^{2u}(2p_t-p_u)$ 上的归一多项式高斯。将[误差式 (4)–(5)](short.md#一次高斯测试上的误差)按伸缩搬到该温度，能量平方根项多出温度的平方根，得第一行。第二行用两份 $E_1$，归一高斯的 $E_1$ 平方根至多为 $C\sqrt\delta$ 乘温度平方根，施 $H_1$ 后再除以温度。因 $\|Y_u\|=p_u^{-d/2}$，温度比的两个平方根至多为 $C\sqrt{p_t/p_u}$，得所述幂。

对于 $V_t^*=X_t$ 或 $D_t$，分别置 $U_t^*=Z_t$ 或 $D_t$。此处星号只作两种选择的共同记号。按同一弱方程，两种情形下均有
$$
  \langle H Y_t,V_t^*\rangle
         =e^{-2t}\langle H v_{2p_t-1},V_0^*\rangle
                 +\int_0^t\mathfrak B(J^*W(u,t),U_u^*)\,du .        \tag{7}
$$
因 $Y_t$ 满足参照轨道方程，在第一次选择中被积式的第二槽是完整的 $Z_u$。初值项的积分可精确计算，
$$
      2b\int_0^s e^{-t} H v_{2p_t-1}\,dt=v-v_{2p_s-1}.             \tag{8}
$$

## 三个时间积分

用以下三个非负数记 (6) 所需的积分，
$$
 \begin{aligned}
    A_s&=b\int_0^s e^{-t}p_t^{-\kappa}
                           \int_0^t p_u^{-\kappa}du\,dt,\\
    C_s&=b\int_0^s t e^{-t/2}p_t^{-1-d/2}dt,\\
    E_s&=\sqrt b\int_0^s e^{-t}p_t^{-\kappa}\sqrt{e^t-1}\,dt .
 \end{aligned}
$$
对 $b\ge1$，三者均有只依赖 $d$ 的一致上界。若 $p_s\le P$，$P>1$ 固定且 $b\ge2P$，三者均为 $O_{d,P}(1/b)$。确实在 $t\le1$，$p_t\asymp1+bt$，在 $t\ge1$，$p_t\asymp b$。两段均有 $\int_0^t p_u^{-\kappa}du\le C_d t p_t^{-\kappa}$，因为 $\kappa<1$。代入各式，近零只须积 $t^{-d}$、$t^{-d/2}$ 和 $t^{1/2-\kappa}$，远端有指数权，$b$ 的剩余幂分别为 $-d,-d/2,-d/2$。若 $p_s\le P$，直接用 $s\le2P/b$ 和 $p_t\ge1$。

将 (7) 乘 $2be^t$ 积分，扣除 (8) 后误差如下。常数 $C$ 不随 $b,s$ 变化。
$$
 \begin{aligned}
  \left| 2b\int_0^s e^t\langle H Y_t,X_t\rangle dt
                       +\langle v-v_{2p_s-1},N\rangle\right|
       &\le C\big(\delta(A_s+C_s)+
                                  \sqrt{\delta I_s}\,E_s\big),\\
  \left| 2b\int_0^s e^t\langle H Y_t,D_t\rangle dt
                       -\langle v-v_{2p_s-1},N\rangle\right|
       &\le C(\delta/b)(C_s+E_s) .
 \end{aligned}                                                      \tag{9}
$$
第一式中将 $Z_u=Y_u+X_u$ 分开，$Y_u$ 用 (6) 第二行，$X_u$ 的范数用 (5)，再用
$$
        \int_0^t e^u\sqrt{H[X_u]}du
                       \le \sqrt{(e^t-1)I_s/b}
$$
处理能量项。第二式将范数和能量积分换成 $\|N\|$ 与 $I_s'$ 的上界即得。

按 $Y,Z$ 的范数耗散恒等式，
$$
        2I_s=G_s-G_0-4b\int_0^s e^t\Re\langle H Y_t,X_t\rangle dt.
$$
用 (3)、(9) 并吸收 $\sqrt{I_s}$ 项，得到
$$
     I_s\le C\big(G_s+\delta b^{-1}p_s^{(1-d)/2}
                              +\delta(A_s+C_s+E_s^2)\big).
                                                                    \tag{10}
$$
尤其 $I_s\le C(G_s+\delta)$，在 $p_s\le P,\ b\ge 2P$ 时 $I_s=O_{d,P}(\delta/b)$，最后用 (4) 与 $\ell(1+x_s)\le C_{P}\delta$。

## 撤去初值权

对 $Z,D$ 使用[两条轨道的配对 (7)](../weakform/outward.md#流动截断的配对)，将 $Z=Y+X$ 代入能量项。由 $Z_0=v-N$、(9) 第二式及 $I'_s$ 的界，
$$
  \langle Z_s,D_s\rangle
       =\langle v_{2p_s-1},N\rangle-\|N\|^2+
         O_d\left((\delta/b)(C_s+E_s)+b^{-1}\sqrt{\delta I_s}\right).
                                                                    \tag{11}
$$
而所求亏损为
$$
    p_s^{-d}-\|F_b(s)v\|^2=G_s-2\Re\langle Z_s,D_s\rangle-\|D_s\|^2 .
                                                                    \tag{12}
$$

先取 $p_s\ge P$。由 (3)、(10)–(11)，(12) 中除 $G_s$ 外的项绝对值至多为
$$
      C\left(\frac{\delta}{b}p_s^{(1-d)/2}
                            +\frac{\sqrt{\delta G_s}}b\right).
$$
用 (4)，取只依赖 $d$ 的 $P$ 充分大，余项至多为 $G_s/2$。当 $\delta=0$ 时直接为零。由此在该段有 (1)，且左侧与 (4) 的 $G_s$ 可比。

再取 $1\le p_s\le P$，固定刚选的 $P$。令 $b$ 足够大，$x_s=p_s/(b+1-p_s)$，用[小参数展开 (1)](terminal.md#加权嵌入和有限参数的亏损)有
$$
             G_s=2\delta p_s^{1-d}/b+O_{d,P}(\delta/b^2).
$$
按 (3)、(10)–(12)，整个亏损至少为
$$
       \frac{2\delta}{b}\left(p_s^{1-d}-
                            (2p_s-1)^{(1-d)/2}\right)
                         -C_{d,P}\delta b^{-3/2}.                  \tag{13}
$$
由于 $p_s^2-(2p_s-1)=(p_s-1)^2$，在任意固定段 $1+\epsilon\le p_s\le P$，括号有严格正下界。故这段在 $b$ 足够大时成立 (1)。

最后选 $\epsilon>0$ 使 $4\epsilon\le\epsilon_d$，$\epsilon_d$ 为[一对短参数的比较](short.md#结论)中所给的常数。$p_s-1\le\epsilon$、$b$ 充分大时 $(1+b)s\le4\epsilon$，于是该短时间结论给亏损至少为 $c_d''\delta b s^2$。由 $p_s-1\le bs$ 得 (1)。这三段的取常数顺序只用 $d$，完成证明。
