# 随机到达位置的真点恢复

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送热力学极限。沿用[单轴真点读数](axis.md)的内盒和单位。旧桥在远处首次入带以前，真点处的一次、二次读数均可在当前余图上恢复。证明不对到达位置求并。

## 结论

取内尺度 $r$ 的可积二荷纪录 $1<\rho<3/2$，外尺度 $R$ 的[宽二荷纪录](../twoplane/regular.md#结论) $3/2<\rho'<3$。记
$$
   g=g_r,\qquad b=b_r,\qquad t=\sqrt{g_R/g_r},\qquad
       8r\le L\le R .
$$
由[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)及[普通增长 (1)](../twoplane/regular.md#结论)，
$$
                 t\lesssim\sqrt{r/R},\qquad b_R\lesssim t^2 b .
$$
固定 $i\in Q_r$，非负窗 $f$ 支在 $Q_r$，高度至多 $C/(r^3\sqrt g)$。给[跨盒桥](../slow/entry.md#结论)的光滑体积外窗 $w,v$，在固定倍数 $R$ 盒中，分别支在 $x_1<-2R$ 和 $x_1>2R$，高度至多 $C/(R^3\sqrt{g_R})$，假设 $V(w,v)\gtrsim1$。用该页对光滑母窗及其导数的约定。

记 $\mathbb P$ 为普通桥 $w\to v$ 的概率，含实际时间。$\tau$ 遍历首次到达 $x_1=-L$ 以前的前缀，含首达入步，允许各次停留内取点。历史 $\mathcal F_\tau$ 不读真实终点。记 $q=q_\tau$ 为减去已读时间的平方半径，$q_*$ 为末图。置
$$
     V_q(a,d)=\langle z_a\bar z_d\rangle_q,\qquad
     H_i^q(a,d)=\langle z_i^2\bar z_a\bar z_d\rangle_q,
                     \qquad z=s^1+\mathrm i s^2 .
$$
下标或上标 $q$ 表所有磁腿均带余图实际半径，原图略去。对任意固定 $\epsilon,M>0$ 和 $0<\eta<1$，
$$
 \boxed{\begin{aligned}
 &\mathbb P\left\{\sup_\tau\left(
        \frac{|V_q(i,f)-V(i,f)|}{\sqrt g}
        +\frac{|H_i^q(f,f)-H_i(f,f)|}{b}
                 \right)>\epsilon\right\}\\
 &\hspace{35mm}\lesssim_{\epsilon,M,\eta}
                                  (r/L)^M+t^{1-\eta}.
 \end{aligned}}                                                       \tag{1}
$$
无需 W，无需 $g/b$ 的上界。$i,f$ 在看历史前固定，活动点 $u$ 可以是任意横向位置。若另有 W 且 $f$ 在一枚固定比例小盒上有相应单位正底，则原图两项分别与 $\sqrt g,b$ 可比，见[分离磁链给出的下界](../replica/anchor.md#结论)。此时 (1) 也给相对恢复。

## 单轴末图的预测

取 $X=\sqrt2 s^3$。由[单轴的两个读数](axis.md#结论)及旋转不变性，
$$
 \begin{aligned}
        \langle D_1\rangle_q&=V_q(i,f)/\sqrt g ,\\
        \langle D_2\rangle_q&=H_i^q(f,f)/b
                    -\frac{2(1-q_i)}{(N-1)b}\,V_q(f,f).
 \end{aligned}                                                        \tag{2}
$$
确实对正交实色 $Y$，$\langle X_i^2 X_f^2-X_i^2Y_f^2\rangle_q=H_i^q(f,f)$，而 $\langle X_i^2 X_f^2+(N-1)X_i^2Y_f^2\rangle_q=2q_i V_q(f,f)$。在当前图 $q_i=1$，末图须保留第二项。

对 $D=D_1,D_2$，先证
$$
   \mathbb P\left\{\sup_\tau
       |\mathbb E_{\mathbb P}[\langle D\rangle_{q_*}\mid\mathcal F_\tau]
                       -\langle D\rangle|>\epsilon\right\}
                                      \lesssim_{\epsilon,M}(r/L)^M .
                                                                    \tag{3}
$$
这里在[留住终点窗的平移](../slow/entry.md#留住终点窗的高阶平移)中将一轴消矩换成[三向消矩](front.md#三向平移与单块高矩)。先核对靠近内盒的反射范数。令 $\theta$ 为关于 $x_1=-2r$ 的镜射，$j=\theta i$。令 $v'$ 为 $x_1>R$ 一侧支在固定倍数 $R$ 盒中的任意实窗，绝对值满足 $v$ 的高度上界，取
$$
           F=f+\theta f+|v'|+\theta|v'| .
$$
则 $V(F,F)\lesssim1$，且对 $i,j$ 有
$$
 \begin{aligned}
        V(i,j)&\asymp g,& V(i,F)&\lesssim\sqrt g,&
        \langle z_i^2\bar z_j^2\rangle&\lesssim b^2,\\
        H_i(j,F)&\lesssim b\sqrt g,& H_i(F,F)&\lesssim b .
 \end{aligned}                                                        \tag{4}
$$
同样可交换 $i,j$。内窗部分用[磁窗三点估计 (3)](../offdiagonal/window.md#把窗当作单腿)，镜点在轴上固定倍率距离，故可用[固定倍率比较](../twoplane/envelope.md#二荷纪录处的普通轴值)。有一枚外腿时用[固定远端 (3)](../twoplane/regular.md#结论)。把内腿距 $i$ 的距离截到 $[1,r]$，记作 $d$，该处 $B(d)\lesssim b(r/d)^\rho$ 可积，故
$$
       H_i(f,v),H_i(f,w)\lesssim b t,\quad
       V(f,v),V(f,w)\lesssim t,\quad
       V(i,v),V(i,w)\lesssim \sqrt g\,t .
                                                                    \tag{5}
$$
同样适用于 (4) 中相关的镜窗及外窗。两枚外腿用外端宽纪录的窗界 $O(b_R)$。

对固定 $a\ge0$ 有
$$
                 \langle z_i^2\bar z_j^2|z_F|^{2a}\rangle
                                                 \lesssim_a b^2 .   \tag{6}
$$
只需整数 $a$。从 $a=0$ 归纳，使用[六腿三角式 (2)](../../large-charge/labelexchange.md#三角不等式)，额外正负腿都在 $F$，共同背景为
$\prod_{l=1}^{a-1}|z_{F+\delta_{e_l}}|^2$，$e_l$ 为互异的独立单位球面点。积分独立点后等于 $(|z_F|^2+2/N)^{a-1}$。分母至少为 $c_a V(i,j)\gtrsim_a g$。背景下的 $K$ 由归纳至多 $C_a b^2$，普通四点由[逐对抽取](../reconnect/exchange.md#结论)至多 $C_a g$，两个 $H$ 型因子各至多 $C_a b\sqrt g$，因[同点双抽取](../reconnect/exchange.md#同点双抽取也只付多项式)后分别用 (4)。由此得 (6)。

所以 $D\bar z_{v'}$ 在上述近面的反射范数有界。对 $D_1$ 直接用普通逐对界。对 $D_2$，在原图把 $X_i^2-2/N$ 写成无迹二次型，镜点同样处理。在[实色配对](../tensor/cut.md#原格点恒等式)中，任一标记的两腿自配即为零。其余配对将 $i$ 两腿染成正、$j$ 两腿染成负，其所接普通腿染相反号，剩余普通对各取一正一负。每份配对的颜色系数绝对值有常数上界，全部普通窗由 $F$ 罩住，即由 (6) 的 $a=3$ 控制反射平方的分子。减去常数 $\langle D\rangle$ 时同样成立。

记 $\mathcal U$ 为[单轴稀疏平均](axis.md#结论)，$\mathcal H$ 为 $x_1\le-L+2$ 上的真自旋。于是
$$
       \big\|\mathbb E[(D-\mathcal U D)\bar z_v\mid\mathcal H]\big\|_2
                                     \lesssim_h (r/L)^{h/2} .       \tag{7}
$$
具体地，写 $y=m_j e_1+u$，在整词平移前将 $\tau_{-y}v$ 对 $y/R$ 展开到总次数 $h-1$。余项由上述反射范数付 $C_h(\ell/R)^h$。每个次数 $p<h$ 的项还含平移乘子
$\exp(-y_1 E+\mathrm i y_\parallel\cdot p_\parallel)$。由[谱锥](../../ward/flux/cone.md#联合谱的下界)，横向动量 $|p_\parallel|\lesssim E$。再把乘子展到 $h-p-1$，除常数外各项由三向消矩抵消。余项乘上传到左侧的衰减，总界为 $C_h(\ell/R)^p(\ell/L)^{h-p}$，$\ell=\lfloor\sqrt{rL}\rfloor$。这证明 (7)。

沿[末图的条件期望](../slow/entry.md#末图的条件期望)，对任一停止规则和历史权 $|J|\le1$，未停止时置零，
$$
    V(w,v)\,\mathbb E_{\mathbb P}
        [J\langle D-\mathcal U D\rangle_{q_*}]
                    =\langle U_J(D-\mathcal U D)\bar z_v\rangle .
$$
前缀词 $U_J$ 在远面的反射范数有界，所以右边由 (7) 控制。对只依赖 $X$ 的非负函数 $A$，
$$
         \mathbb E_{\mathbb P}\langle A\rangle_{q_*}
                  =\langle z_w\bar z_v A\rangle/V(w,v)
                  \lesssim\langle A^2\rangle^{1/2}.
$$
在此取 $A=(|\mathcal U D-\langle D\rangle|-\epsilon/2)_+$，由[单轴稀疏高矩 (1)](axis.md#结论)取充分高的固定阶矩，右端小于所需任意负幂。以条件偏差首次越过 $\epsilon$ 为停止，取相应符号权，再取 $h$ 充分大，得到 (3)。周期镜面、停留内网格及放开截断均与上引条件期望证明相同。

## 保留一枚未完端

下文允许任意停止规则，所有桥期望均含停止发生的指示。给定历史，记 $u$ 为活动点，
$$
           U=V_q(u,v),\quad A=V_q(u,f)/U,\quad
                        B=V_q(v,v),\quad C=V_q(v,f).
$$
零分母历史无桥质量。对含 $z_u$ 或 $\bar z_u$ 一枚的非负平面矩，除以 $U$ 再取桥期望，可将已读前缀接在该腿，所得上界为原图把该腿换成 $w$ 的同号腿后除以 $V(w,v)$。确实，原概率中的 $U$ 已经消去，接回以后能按同一停止规则至多读到一次。其余配对照旧，去掉停止限制即可。此论证也允许先保留指定配对，见[换端及接回前缀 (4)](../slow/entry.md#转到同轴两腿)。

因此对每个固定 $p\ge1$，
$$
             \mathbb E_{\mathbb P} A\lesssim t,\qquad
             \mathbb E_{\mathbb P} B^p\lesssim_p1 .
                                                                    \tag{8}
$$
第二项用[终窗在末图的下界 (7)](../slow/return.md#当前图的结论)及条件 Jensen，末图的 $V_{q_*}(v,v)^p$ 由 $X_v$ 的末图高矩控制。对 $C$ 令
$$
                   Z_C=\langle\bar z_u z_f |z_v|^2\rangle_q/U .
$$
在反向的 $\langle\bar z_u z_v\rangle_q$ 与 $\langle z_f\bar z_v\rangle_q$ 之间交换 $-u$，由[根式交换 (1)](../reconnect/exchange.md#结论)，
$$
          C\lesssim Z_C+BA,\qquad
                 \mathbb E_{\mathbb P} Z_C\lesssim t .             \tag{9}
$$
末步接回前缀后用 (5) 及普通配对。

对二荷定义
$$
 \begin{aligned}
     D'&=H_i^q(v,f)/b,&
     Z&=\langle\bar z_u z_i^2\bar z_f |z_v|^2\rangle_q/(Ub),\\
     E&=H_i^q(u,f)/(Ub),&
     F'&=H_i^q(u,v)/(Ub).
 \end{aligned}
$$
在反向的 $U$ 与 $H_i^q(v,f)$ 之间同样选 $-u$。对方可换的三枚分别为 $+v,-v,-f$，故
$$
 \boxed{\qquad
         D'\lesssim Z+BE+CF',\qquad
         \mathbb E_{\mathbb P}(Z+E)\lesssim t,\qquad
         \mathbb E_{\mathbb P}F'\lesssim t^2 .
       \qquad}                                                      \tag{10}
$$
接回后 $E,F'$ 直接用 (5) 和 $H_i(w,v)\lesssim b_R$。对 $Z$ 抽出同一真点的两枚腿。三个可能的伙伴对给
$$
       H_i(w,f)V(v,v)+H_i(w,v)V(v,f)+H_i(f,v)V(w,v)
                                      \lesssim b t .
$$
一次读数取 $D'=V_q(i,v)/\sqrt g$，相应的 $Z,E$ 分别为
$\langle\bar z_u z_i |z_v|^2\rangle_q/(U\sqrt g)$、$V_q(i,u)/(U\sqrt g)$，取 $F'=0$，同样有 (10)。

对两种 $D'$ 都得到
$$
               \mathbb P\{A D'>\epsilon\}
                            \lesssim_{\epsilon,\eta}t^{1-\eta}.
                                                                    \tag{11}
$$
例如取 $\delta=\eta/4$，在 $B\le t^{-\delta}$ 上逐项代入 (9)–(10)。$A Z$ 和 $A E$ 的半次矩均为 $O(t)$，$A Z_C F'$ 及 $A^2F'$ 的三分之一次矩均为 $O(t^{4/3})$，直接用 Hölder。其余事件由 (8) 取充分大的 $p$ 控制。这里只须考虑 $0<t<1$。

## 回到当前图

以 $\Phi=z_i\bar z_f$ 或 $z_i^2\bar z_f^2$ 表两种读数的平面词，分别取单位 $d=\sqrt g$ 或 $d=b$。记
$$
          M=\langle z_u\bar z_v\Phi\rangle_q/(Ud),\qquad
          P=\langle\Phi\rangle_q/d .
$$
在 $U$ 与 $\langle\Phi\rangle_q$ 之间指定 $-v$ 交换，反向在全表与空表之间指定 $+u$ 交换。两次根式交换给
$$
                       |\sqrt M-\sqrt P|\le2\sqrt{A D'} .           \tag{12}
$$
按 $u$ 的伙伴把 $M$ 分为直达 $v$ 的部分和接到 $f$ 的部分。直达项正是 $\mathbb E_{\mathbb P}[\langle\Phi\rangle_{q_*}/d\mid\mathcal F_\tau]$。其余项的桥期望为 $O(t^2)$。确实接回前缀后，$w$ 接 $f$，$v$ 接 $i$，一次情形由普通配对及 (5) 得到。二次情形还有 $i$ 接另一枚 $f$，重染正负号后所有项包含于
$$
       \langle z_w z_v\bar z_i^2 |z_f|^2\rangle
          \lesssim H_i(w,v)V(f,f)+H_i(w,f)V(v,f)+H_i(v,f)V(w,f)
          \lesssim b t^2 .                                         \tag{13}
$$
这里重新使用同点双抽取。对 (2) 的末图附加项，按[一次真实切口 (2)](../tensor/cut.md#原格点恒等式)在完整旧桥上将 $1-q_{*,i}=T_i$ 切开，保留末图的普通 $f,f$ 对，仍由 (13) 控制。因而
$$
    \mathbb E_{\mathbb P}\left|
          M-\mathbb E_{\mathbb P}[\langle D\rangle_{q_*}
                                             \mid\mathcal F_\tau]\right|
                               \lesssim t^2 .                       \tag{14}
$$
在原图 $P$ 的对应值为 $\langle D\rangle$，由 (4) 有界。对当前读数首次超过给定误差的停止，合并 (3)、(11)、(12)、(14) 即得 (1)。若额外按任意事件筛选，所得概率上界还须除以保留比例。本页没有对事后任取的内点 $i$ 作一致断言。
