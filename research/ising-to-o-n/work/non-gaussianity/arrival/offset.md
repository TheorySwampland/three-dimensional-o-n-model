# 一根远腿和两枚错位切口

**研究推导，待复核。** 使用[微观点群](bundle.md)的三维最近邻球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W、可积二荷牛顿纪录及同一组固定位置系数 $H_k$。记 $V(i,j)=\langle z_i\bar z_j\rangle$，$g_t=V(0,t e_1)$，$G(x)=1/|x|$。先取偶周期热力学极限。取光滑远环带窗 $w_R$，$V(0,w_R)=1$，按[先送外端](../positive/mean.md)得到 $H_k$。内尺度记为 $t$，外尺度 $R$ 先于 $t$ 送到无穷，两者取同一列。允许 $t g_t\to0$。

## 结论

固定格移 $a,b$。令 $C\ge8$，$s=\lfloor t/C\rfloor$，$i/s\to x$，$j/t\to y$，$1\le |x|,|y|\le2$。则
$$
 \boxed{\quad
  \lim_{C\to\infty}\limsup_{t\to\infty}\limsup_{R\to\infty}
    \left|
      \frac{\left\langle z_0 z_j z_{j+a}
                  \bar z_i\bar z_{i+b}\bar z_{w_R}\right\rangle}
                             {g_s g_t}
             -4 H_2(0,a)H_2(0,b)G(x)G(y)
    \right|=0 .
        \quad}                                                      \tag{1}
$$
可在两枚闭壳上取移动点极限。固定位置表有限时可同时取限，故可在这些极限后对 $a,b$ 作有限支撑位置平均，再令平均尺度趋于无穷。未要求格移的大小与 $t$ 一同增长。

这里的 $C$ 只控制两个内壳。证明不先让 $t$ 对固定的 $s$ 趋于无穷。若需要很多疏壳，先固定壳数和全部半径比例，让 $t$ 趋于无穷，再增大各相邻壳倍率。

## 用一枚普通内窗换掉最远腿

写 $g=g_t$，$X=x/C$。以大写字母表示位置权
$$
          O=\delta_0/(C\sqrt g),\quad
          I=\delta_i/\sqrt g,\quad I'=\delta_{i+b}/\sqrt g,\quad
          J=\delta_j/\sqrt g,\quad J'=\delta_{j+a}/\sqrt g,
                            \qquad W=\sqrt g\,w_R .
$$
因为固定 $C$ 时 $g_s/g_t\to C$，(1) 只需计算
$\langle z_O z_J z_{J'}\bar z_I\bar z_{I'}\bar z_W\rangle$。
选非负光滑 $u$ 支在 $y/2$ 附近的小球，$(G*u)(y)=1$，$U=[u]_t$ 为普通磁窗，权是 $u(l/t)/(t^3\sqrt g)$。取球半径足够小，整枚窗和原点、$X,y$ 均有正距，且 $(G*u)(0)$ 有与 $C$ 无关的上界。令 $D=W-U$。

取 $p=\lambda J+\lambda' J'+\sigma O$，$\lambda,\lambda',\sigma$ 为有界非负实数。按[固定正源的型 (2)](../reconnect/trace.md#只用非负的固定正荷源)，
$$
 \begin{aligned}
      q_p(D)^2&=2V(p,D)^2-\tfrac12\langle z_p^2\bar z_D^2\rangle,\\
      \limsup_t\limsup_R q_p(D)&\lesssim C^{-1/2},\qquad
      \limsup_t\limsup_R (q_p(I)+q_p(I'))\lesssim1 .
 \end{aligned}                                                       \tag{2}
$$
核对第一界，先不取 $O$。在 $j$ 平移到零的图上，$D/\sqrt g$ 对该点普通响应及二次对数曲率均趋零，由[同点换端 (6)](../positive/top.md#总次数及位势)。这里用到两个尺度同列，$c_R,c_t$ 同极限，而不需要 $t g_t$ 下界。确切地，若 $c_t$ 有正极限，用一弱一访夹逼；若 $c_t\to0$，则两纯同点项趋零，混合项被同一一访上界控制。每个固定偏移对绝对窗的普通响应有界。由[零方向沿固定格移传递](../reconnect/null.md#结论)，$J,J'$ 的各个组合在 (2) 的 $q_p(D)$ 均给零极限。加入 $O$ 的项含一份 $V(O,|D|)=O(1/C)$，按[四腿上界](../../continuity/cut.md#两个交叉配对)即可。另有 $V(O,I),V(O,I')=O(1)$，因为 $1/C$ 正好抵消 $G(X)$ 的阶；其它 $V(J,I)$ 等也一致有界。故 (2) 成立。

对 $\langle z_p^3\bar z_D\bar z_I\bar z_{I'}\rangle$ 用固定正源估计，再以三个参数插值取各一次项，得
$$
         \limsup_t\limsup_R
          |\langle z_O z_J z_{J'}\bar z_D\bar z_I\bar z_{I'}\rangle|
                         \lesssim C^{-1/2}.                         \tag{3}
$$
这一步先把其中唯一一枚距离较短的正端除以 $C$，使它对于最远腿的影响小，而对于 $I,I'$ 的响应有界。

## 收回一根普通内部线

固定 $C$，在剩下的读数中把 $O$ 换成普通磁窗 $V_\epsilon=[v_\epsilon]_t$，其中 $v_\epsilon$ 是原点的光滑近似单位除以 $C$。格距极限后再送 $\epsilon\to0$，没有误差。说明这里的点近似。若原点可被一个坐标面与 $X,y$ 同时以正间隙隔开，$u$ 的支撑也取在该面另一侧即可。反射时单点的磁平滑误差由普通分离二点给出，另一侧的范数由[微观点群的同号配对](bundle.md#普通磁窗的位势公式)有界。若无这样的坐标，则 $X,y$ 在各坐标上的乘积非正。对 $X$ 和 $y$ 各选一个非零坐标，就可分别把整组 $I,I'$ 或 $J,J'$ 与其它标签隔开，$u$ 的支撑取足够小使各间隙保留。将原点的格移换成另外两组及 $u$ 窗的反向平移。在每处用[跨空带的差分估计](../../continuity/prediction.md#跨空带的微分)，反射两边的范数分别由同号组的分离配对上控，光滑窗的移动也可用正大窗支配。故按 $t$ 定标的 $\epsilon$ 平移只付 $O_C(\epsilon)$。这些论证只需固定 $C$ 后的间隙。

在[两群公式](bundle.md#点群及结论)中各取两枚标签，正群 $J,J'$，负群 $I,I'$。取普通负源 $U$ 和正源 $V_\epsilon$ 各一次，位势项与普通磁配分各给一项，极限为
$$
        4H_2(0,a)H_2(0,b)G(y-X)(G*u)(y)(G*v_\epsilon)(X)
                          + c_2\int v_\epsilon(G*u).
$$
这里 $c_2$ 是两处各两枚标签的零磁源相关，按[两交叉配对](../../continuity/cut.md#两个交叉配对)其模至多 $C' G(y-X)^2$。故第二项为 $O(1/C)$。第一项先送 $\epsilon\to0$，有 $(G*v_\epsilon)(X)\to G(X)/C=G(x)$，再送 $C\to\infty$，即得 (1)，并已由 (3) 付掉另一处误差。

## 从光滑内窗出发

用内尺度 $L$，$F=[f]_L$ 为固定的非负光滑概率窗，$W_L=\sqrt{g_L}w_R$。仍按先热力学、再送外端、再送内尺度的次序。令 $B,D$ 是两枚远壳的倍率，$B$ 足够大使 $f$ 的支撑在第一枚壳以内，$D/B=C\ge8$。取定标位置
$$
           i/L\to X=B x,\qquad j/L\to Y=D y,
                  \qquad 1\le|x|,|y|\le2 .
$$
$B,D$ 在内尺度极限前均固定。写 $H_a=H_2(0,a)$、$p_f=G*f$。单个分裂标记满足
$$
  \boxed{\quad
       \lim_L\lim_R
            \frac{\langle z_i z_{i+b}\bar z_F\bar z_{W_L}\rangle}{g_L}
                                  =2H_b p_f(X).
            \quad}                                                  \tag{4}
$$
这里及下式的迭代极限可等价地按上极限的绝对误差理解。确实先将 $i$ 平移到原点，$W_L/\sqrt{g_L}$ 仍是响应趋一的极远窗。将 $F/\sqrt{g_L}$ 减去 $p_f(X)$ 倍的这个窗，用[同点换端](../positive/top.md#总次数及位势)再用[近邻零方向](../reconnect/null.md#结论)，可在固定正端 $z_i z_{i+b}$ 下作此替换。剩下的两个极远窗正得 $2H_b$。

两次分裂标记有
$$
 \boxed{\quad
   \limsup_L\limsup_R
    \left|
       \frac{\langle z_F z_j z_{j+a}
                     \bar z_i\bar z_{i+b}\bar z_{W_L}\rangle}{g_L^2}
          -4 H_a H_b\,G(Y-X)p_f(X)
       \right|
          \ \le\ \frac{C_f}{BD\sqrt C}.
       \quad}                                                       \tag{5}
$$
常数可依赖固定格移。取 (2)–(3) 中 $t=\lfloor DL\rfloor$，只将 $O$ 改为 $o(l)=f(l/L)/(L^3 C\sqrt{g_t})$，即按 $t$ 级磁单位的一枚光滑窗，定标总质量 $1/C$。在 $i/t\to X/D$ 处其位势为 $B p_f(X)$，一致有界。在 $y/2$ 附近取 $u$ 时，$V(o,|D_{\rm diff}|)=O(1/C)$，其中 $D_{\rm diff}=W-U$ 是 (2) 的差方向。故 (3) 仍给 $O(1/\sqrt C)$。直接用两点群公式，无需再做原点的点近似。单线项为
$$
                   4H_aH_b\,G(y-X/D)\,B p_f(X),
$$
双线项为 $O(1/C)$。以上规范下的六腿原式是 (5) 左侧归一读数的 $BD+o(1)$ 倍，因 $g_t/g_L\to1/D$。除以 $BD$ 即得 (5)。固定倍率 $D$ 的尺度仍是同一可积牛顿尺度，普通核和二荷核按缩放不变，所需的内向上界也保留。固定位置系数 $H_k$ 可用 $L$ 的原外窗取回，按[点群位势](bundle.md#普通磁窗的位势公式)中的零方向证明。因此常数不随固定的 $B,D$ 增长。

若只须对两个指定错位切口的非负质量作上界，(5) 中还可舍去 $F$ 与 $W_L$ 直接相接的那些项。其余接法中 $F$ 接第一枚二荷的两腿之一，第二枚二荷的一腿接 $W_L$，两枚二荷余下的腿彼此相接。这正给出两处开口各取两个方向的和；交替荷只读由 $F$ 起先经过 $i$ 再经过 $j$ 的次序。反序在稀疏远壳中的单线主项应改成 $4H_aH_b G(Y-X)p_f(Y)$，该量本身为 $O(1/D^2)$；下文单独给它的上界。

反序直接把第二枚位置 $j$ 的切口两腿与内窗 $F$ 接合，$i$ 的两腿与外窗接合。把 $j,j+a$ 两枚及 $W_L$ 标一种平面荷，$F$ 与 $i,i+b$ 标另一种平面荷。此时 $F$ 不能和 $i$ 处相接，但还可以和 $W_L$ 直接相接。全部允许的接合都受下式的四根近端和两根窗端的逐对界控制。用 $L$ 级磁单位，$F$ 接 $j$ 付 $O(1/D)$，$i$ 接 $j$ 也付 $O(1/D)$，$W_L$ 接其它任一点付 $O(1)$；若 $F$ 接 $W_L$，另两条都是 $i$ 接 $j$。故反序的相同 $g_L^2$ 归一质量至多 $C_f/D^2$，这也给 (5) 中最初的 $F$ 与 $W_L$ 直接相接项的上界。逐对比较可直接用[多标签交换](../../large-charge/labelexchange.md#多标签交换)，因为此分组全为平面正负荷。由此若对两次开口取两个先后次序之和，(5) 仍可用，$O(1/D^2)$ 被右侧吸收。
