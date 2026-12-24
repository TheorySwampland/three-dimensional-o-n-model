# 单点和空间平均的根斜率配对

**研究推导，待复核。** 取[二荷位置的一枚普通腿](clock.md)的三维最近邻球面、固定有限 $N\ge3$、偶周期端点 $\beta_*$、W、同列可积二荷牛顿纪录及 $a_2>0$。记
$$
        P(s)=\sum_k a_k s^k/k!,\qquad
        P_*(s)=\sum_k\frac{(\kappa)_k}{\kappa^k} a_k s^k/k!,
        \qquad Q(t)=\sum_r\overline a_r t^r/r!,\qquad \kappa=N/2 .
$$
三者均为非负系数实根多项式的紧一致极限，见[单点与钉点](../reconnect/pin.md#单窗极限里的零点)及[平移平均](mean.md#一元整函数的次数)。沿用 $h_{k,r}$ 和 $d=\overline a_2=1-\gamma$。

## 结论

不预设截断即有
$$
       \boxed{\qquad
                    h_{2,1}=a_2(2d-1).
                \qquad}                                            \tag{1}
$$
因而 $d\ge 1/2$，且等号恰在 $a_3=0$ 时成立。若 $a_3>0$，还得到
$$
              a_2(2d-1)\ \ge\ (1+2/\kappa)\,a_3
$$
由[相隔位置的钉点下界 (1)](pin.md#结论)可知。

现在假定有限截断 $a_M>0=a_{M+1}$，$M\ge2$。则 $P,P_*,Q$ 次数均为 $M$。前三者的次数上界见[固定位置零性 (3)](mean.md#固定有限位置)，$Q$ 次数下界用[钉点下界 (2)](pin.md#结论)。从 $P,P_*$ 中任选一个记为 $P_0$，写
$$
     P_0(s)=\prod_{i=1}^{M}(1+\lambda_i s),\qquad
     Q(t)=\prod_{j=1}^{M}(1+\rho_j t),\qquad
     \sigma=\sum_i\lambda_i^2=1-P_0''(0).
$$
两列均严格正，总和各为一。存在非负双随机矩阵 $K$，使
$$
     \boxed{\qquad
        \sum_i K_{ij}\lambda_i=\rho_j,\qquad
        \sum_i K_{ij}\lambda_i^2=\sigma\rho_j .
                \qquad}                                            \tag{2}
$$
特别对任一 $j$ 有
$$
           \min_i\lambda_i\le \rho_j\le \sigma,\qquad
           \max_j\rho_j\le 1-\frac{N+2}{N}a_2 .                    \tag{3}
$$
第二项用 $P_*$。这比只比较 $\gamma=\sum_j\rho_j^2$ 和 $\sigma$ 多了逐根约束。若 $P_0$ 只有至多两种不同的斜率，则
$$
                     Q(t)=(1+t/M)^M .                              \tag{4}
$$
确实只有一种时按一阶矩即得。若有两种，取值为 $a,b$，则 $(a+b-\sigma)\rho_j=ab$，故所有 $\rho_j$ 相同。由 (2) 另可看出，若 $Q$ 有非等斜率，则 $P,P_*$ 每个都至少有三种不同斜率。本页没有排除这种情形。

## 两组正源

用[弱腿多项式](top.md)的 $I,W$，单点取原点。$F=[f]_L$ 为一份固定的内尺度光滑概率窗。另取支于原点的 $\delta$ 邻域内的非负光滑窗 $u_\delta$，$G u_\delta(0)=1$、总质量 $O(\delta)$，记 $U=[u_\delta]_L$。定义
$$
      T(s,t;u)=\lim\left\langle
                 \exp(s z_I+t z_F+\bar z_W+u\bar z_U)
                           \right\rangle .
$$
按[一枚普通腿](clock.md)的取限次序，最后才令 $\delta\downarrow0$。可取任一进一步聚点。有限个源的指数按模取正权后由同号 Rayleigh 上控为一阶响应的指数，按这些次序在每个参数紧集有界。对每个实 $u$，$T$ 在 $s,t$ 联合开上半平面无零。确实把正源乘 $-\mathrm i$，负源乘 $\mathrm i$ 后仍是原配分，在[两种荷源锥管](../../continuity/cone-source.md#两个独立荷源及定向作用)中作边界特化，常数项一排除恒零。还可将 $s,t$ 中任一参数在实轴特化，所得函数非零或恒零。

有
$$
 \begin{aligned}
   T(s,0;u)&=P\big(s(1+u)\big),\qquad T(0,t;u)=Q(t),\\
   T_s(0,t;u)&=u Q(t)+Q'(t),\\
   T_{ss}(0,t;u)&=a_2 u^2Q(t)+2a_2 u Q'(t)+
                                \sum_r h_{2,r}t^r/r!.
 \end{aligned}                                                      \tag{5}
$$
第一行由[单点换端 (6)–(7)](top.md#总次数及位势)和 $V(F,U)\to0$。一般地，$s^k t^r$ 的系数是 $u$ 的至多 $k$ 次多项式，若有多于 $k$ 根 $U$，用[逐对抽取](../../large-charge/labelexchange.md#多标签交换)必付 $V(F,U)$。该多项式的常数项为 $h_{k,r}/(k!r!)$，最高的 $u^k$ 系数为 $a_k\overline a_r/(k!r!)$。对后者用[剥去没有远腿的位置 (4)](clock.md#去掉一处没有远腿的位置)，即把所有正窗 $F$ 展开为互离点，最后再积分。近对角放回的费用在先格距后缩窗时一致可控，因为 $p_{u_\delta}$ 可取一致有界。若 $a_k=0$，按非负 $u$ 的同号逐组上界，全部 $s^k$ 项都趋零。第二行还用 $h_{1,r}=\overline a_{r+1}$。第三行的一次 $u$ 项正是[一枚普通腿 (1)](clock.md#结论)，其中 $G(f,u_\delta)\to0$。

取 $u=-1$。此时 $T(s,0;-1)=1$，所以
$$
       A(s)=T_t(s,0;-1)
$$
为实系数整函数，在上半平面的虚部非正。为核对符号，有限图逼近取 $\operatorname{Im}s>0$ 后，关于 $t$ 的多项式所有根都在闭下半平面，在 $t=0$ 取对数导数即可。也可先在 $t=\mathrm i\epsilon$ 取导再送实轴。取完逼近和格距极限，分母为一。故 $A$ 至多一次。直接证明是将 $-\operatorname{Im}A(Re^{\mathrm i\theta})\ge0$ 在 $0<\theta<\pi$ 上乘 $\sin k\theta$，由 $|\sin k\theta|\le k\sin\theta$ 有 $|[s^k]A|R^k\le k|[s]A|R$。令 $R\to\infty$ 即得。比较 (5) 中 $s^2 t$ 项得到 (1)。

## 最高单点项

以下在有限截断下。$T$ 在 $s,t$ 的次数各至多 $M$。对 $s$ 已由逐组上界得到，对 $t$ 由 $u$ 次数至多 $k$ 可知每个 $s^k t^r$ 项有至少 $r$ 枚 $W$，再用[总次数](top.md#总次数及位势)的论证。最高 $s$ 次项为
$$
      [s^M]T(s,t;u)=
          \frac{a_M}{M!}(1+u)^M Q\left(\frac{ut}{1+u}\right).
                                                                    \tag{6}
$$
确实把 $r$ 枚正窗 $F$ 展成点槽，和原点互离后用[最高荷作用 (3)](top.md#多项式)及[剥离 (4)](clock.md#去掉一处没有远腿的位置)。缩窗后其余槽的普通位势为零，只能各接一枚远腿。所得系数为 $(1+u)^{M-r}u^r$ 乘原点的 $a_M$ 和其余槽的 $H_r$ 极限。近对角和极限的处理同 (5)。

## 在共同极限里钉住正点

将 $[s^k]T$ 乘 $(\kappa)_k/\kappa^k$ 得 $T_*$。则对每个实 $u$，$T_*$ 关于 $s,t$ 仍联合实稳定。(5)–(6) 中各式只改对应的单点系数，例如 $T_{*,ss}$ 整行均乘 $(\kappa+1)/\kappa$。

给出核对。固定实 $u$，记 $C=W+uU$，$e_\pm=e_1\pm\mathrm i e_2$。给定单位实向量 $n$，$n_1>0$，在原点加入实场 $D n$，$D>0$，归一后读
$$
          \exp S,\qquad
          S=-\mathrm i\,\frac{\sqrt{g_L}}\eta t z_F+
                         \mathrm i\,\frac{\eta}{\sqrt{g_L}}\bar z_C ,
                      \qquad \eta>0 .
$$
这份带场配分关于 $t$ 在上半平面无零或恒零，按[实锥管 (1)](../../continuity/cone-source.md#实铁磁图)及边界特化。对每个固定 $D,\eta$ 允许逐系数取限，亦可将 $D$ 限于复紧集处理分子。确实用[多点球谐展开的指数界](pin.md#带弱腿的多个局部谐波)，在配对中把 $n$ 换为 $e_1$，其它源系数取模即可。$e_\pm$ 各自的同号内积为零，原点到 $|C|/\sqrt{g_L}$ 和 $\sqrt{g_L}F$、两种窗之间的收缩都一致有界，因而共同纵轴的虚根估计适用。

对任意零向量 $v$，在零场图上
$$
       \langle(v\cdot s_o)^k e^S\rangle
        \ \longrightarrow\
              (\mathrm i\eta)^k (v\cdot e_-/2)^k
                                  \partial_s^k T(0,t;u).
$$
事实上任一原点腿接到 $\sqrt{g_L}F$ 都付 $O(g_L)$。若有 $l>0$ 枚原点腿接 $F$，取 $a$ 枚 $F$ 及 $b$ 枚反号窗，则 $b-a=k-2l$。把两种窗的权改回 $F,|C|$，原点改为 $I$，产生 $O(g_L^l)$。改后仍由三组两两不同的共同纵轴零方向上控，所有异组收缩一致有界。剩下 $l=0$ 的项全将 $v$ 接到 $e_-$，故用 $v=e_+$ 读数再乘所写颜色因子即可。

按[球谐检验](pin.md#带弱腿的多个局部谐波)，这表明任意原点多项式的极限可以将该点按球面概率 $d\sigma(m)$ 积分，乘密度
$$
          \sum_{k=0}^M \frac{(\kappa)_k}{k!}
                  (\mathrm i\eta\, e_-\cdot m)^k
                                  \partial_s^k T(0,t;u).
$$
用上面的指数界取 $e^{D n\cdot m}$，除以其球面均值，再送 $D\to\infty$，即在 $m=n$ 处取值。对任一 $\operatorname{Im}s>0$，可取 $\eta$ 充分大及上述 $n$ 使 $\mathrm i\eta\kappa\, e_-\cdot n=s$，这里用了第三轴。得到的极限是 $T_*(s,t;u)$。在 $t=0$ 它等于 $P_*((1+u)s)\ne0$，由钉点一元实根性。因此由 Hurwitz 得到所需无零性。

## 双随机矩阵

统一记 $T_0=T$ 或 $T_*$，取对应的 $P_0$。实参数 $r$ 下
$$
      F_r(z,t)=T_0(r z,t;1/r)
            =P_0(z)Q(t)+r z B(z,t)+O(r^2)
$$
是 $r,z,t$ 的多项式，由 (5) 后的次数界。$B$ 在 $z,t$ 中各至多 $M-1$ 次，因为保留了恰一根从正点接远窗的份额，若 $t$ 次数至少 $M$ 则总远腿数超过截断。由 (5)–(6)，有
$$
 \begin{aligned}
      B(z,0)&=P_0'(z),&
      B(0,t)&=Q'(t),&
      B_z(0,t)&=P_0''(0)Q'(t),\\
      [z^{M-1}]B(z,t)&=[z^M]P_0(z)\cdot \big[M Q(t)-t Q'(t)\big].
 \end{aligned}                                                      \tag{7}
$$

对于 $r>0$，$F_r$ 联合实稳定。对两种符号的实 $r\ne0$，在 $z,t$ 中固定任一个为实，另一个变量都只有实根或恒零。故
$$
                \frac{B(z,t)}{P_0(z)Q(t)}
               =\sum_{\lambda,\rho}
                   \frac{b_{\lambda\rho}}
                       {(1+\lambda z)(1+\rho t)}                    \tag{8}
$$
只需对不同斜率求和，所有极点都至多单极。为证，固定 $Q(t)\ne0$ 的实 $t$，在 $z$ 的任一 $m$ 重根附近取小圆，把 $F_r$ 的该组根和其它根分开。该组实根的一次、二次幂和由圆周上的对数导数积分给出，是 $r$ 的解析函数。相对原根的位置平方和在实轴非负且 $r=0$ 取零，故为 $O(r^2)$。各根移动均为 $O(|r|)$，于是多项式的一次变分在原根至少有 $m-1$ 阶零点。原根不为零，故对 $B$ 亦然。以多项式恒等延拓到所有 $t$，对 $t$ 根同理。结合次数界得到 (8)。

各 $b_{\lambda\rho}\ge0$。对实稳定二元多项式 $F_r$，在无零的实点有 $-\partial_z\partial_t\log F_r\ge0$，由 $t$ 取实值时 $F_{r,t}/F_r$ 将开上半平面映至闭下半平面即可，论证同 (5) 后的 $A$。除以正 $r$ 再令 $r\downarrow0$，得到
$$
         \sum_{\lambda,\rho}
           \frac{\rho\, b_{\lambda\rho}}
                          {(1+\lambda z)^2(1+\rho t)^2}\ge0 .
$$
趋近任一根对便得此项非负。

设两种斜率的重数分别为 $m_\lambda,n_\rho$。用 (7) 依次在 $t=0$、$z=0$、$z=0$ 的一阶导数及 $z\to\infty$ 比较 (8)，得
$$
 \begin{aligned}
    \sum_\rho b_{\lambda\rho}&=m_\lambda\lambda,&
    \sum_\lambda b_{\lambda\rho}&=n_\rho\rho,\\
    \sum_\lambda \lambda b_{\lambda\rho}&=\sigma n_\rho\rho,&
    \sum_\lambda b_{\lambda\rho}/\lambda&=n_\rho .
 \end{aligned}
$$
取 $K_{ij}= b_{\lambda_i\rho_j}/(\lambda_i m_{\lambda_i}n_{\rho_j})$ 即得 (2)。最后对各列的概率权用二阶矩上控一阶矩的平方，即得 (3)。
