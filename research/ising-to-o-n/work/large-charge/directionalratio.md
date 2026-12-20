# 任意方向的局部荷比与普通访问

**研究稿，待复核。** 在三维零场最近邻铁磁 XY 的自由磁化率阈值 $\beta_\chi$，取自由盒穷竭。$z_x=e^{\mathrm i\theta_x}$，点名也表示一单位荷，记
$$
 C(S)=\langle z^S\rangle,\quad G(x)=C(x-0),\quad K(x)=C(2x-2\cdot0),
 \qquad H_{uv}(x)=C(2x-u-v),\qquad g(t)=G(te_1),\quad k(t)=K(te_1).
$$
取最大范数 $|x|$，$Q_r=\{|x|\le r\}$，$X_r=\sum_{Q_r}G$。$P(x)$ 为[普通单端链](ordinarybubble.md)的访问概率，单份有向物理流逐点均匀配对，先固定两端取自由极限，再送远端至无穷。以下均先对固定位置在有限盒内作开链运算，再对自旋矩取自由极限。固定 $0<\eta<1/2$，置 $\alpha=3/2+\eta$，沿用[两个平滑量](bubblecomparison.md)
$$
 \begin{gathered}
 A_i=2^{-3i/2}X_{2^i},\quad v_i=2^{3i/2}\sqrt{k(2^i)},\quad
 L_j=\max_{0\le i\le j}2^{-\eta(j-i)}A_i,\quad
 V_j=\max_{0\le i\le j}2^{-\eta(j-i)}v_i,\quad Q_j^*=V_j/L_j,\\
 b_r=r^{-3/2}V_{\lfloor\log_2 r\rfloor},\qquad
 h_t=1+\log\frac{g(\lfloor t/4\rfloor)}{g(6t)} .
 \end{gathered}
$$

## 结论

对任意 $|p|=t\ge1$，$j=\lfloor\log_2 t\rfloor$，有
$$
 \boxed{\quad P(p)+\sqrt{K(p)}\le C G(p)h_t^{2\alpha}Q_j^*
                   \le C' g(\lfloor t/4\rfloor)Q_j^* .\quad}       \tag{1}
$$
特别地，
$$
 \boxed{\qquad W(p):=\frac{K(p)+P(p)^2}{G(p)}
          \le C g(\lfloor t/4\rfloor)(Q_j^*)^2 .\qquad}              \tag{2}
$$
常数只依赖模型与 $\eta$。右边 $Q_j^*$ 都能换成任意 $Q_i^*$，$0\le i\le j$，由[平滑荷比 (1)](chargeratio.md)。这里无需普通二点或荷二二点在外半径满足纪录条件。尤其 (2) 处理了分母为实际格点值、可能远小于球平均的情形。

两个准备事实如下。由[相对梯度 (1)](relativegradient.md)，有小的模型常数 $c_0>0$ 使
$$
      T=c_0t/h_t^2,\quad A=G(p),\qquad G(w)\asymp A
                          \quad(|w-p|\le T).                        \tag{3}
$$
可取 $T\le t/100$。由轴向对数凸，$\log[g(\lfloor t/4\rfloor)/g(t)]\ge c(h_t-1)$，故 $G(p)h_t^m\le C_m g(\lfloor t/4\rfloor)$ 对每个固定 $m>0$ 成立。这解释 (1) 后一半和 (2)。另由[滑动红外](../infrared/scale.md)，$A_j\le C2^{(j-i)/2} A_i$ 对 $i\le j$ 成立。按最大值分为 $i$ 前后两段，得到 $L_j\le C2^{(j-i)/2}L_i$。因此
$$
                    Q_i^*\le C 2^{\alpha(j-i)} Q_j^*\qquad(i\le j) . \tag{4}
$$

## 远端保留同方向的二点值

先证以下局部估计，向量 $p$ 和读数 $A,T$ 固定，
$$
 H_{uw}(0)\le C A b_d\qquad (d=|u|\ge1,\quad |w-p|+2d\le T).          \tag{5}
$$
改动[近距位移](shortshift.md)中的三次反射。令 $s=\lfloor d/M\rfloor$，$M\ge1024$ 固定二次幂，$E=\{y:s\le|y|<2s\}$。有界 $d$ 可直接用 $H_{uw}(0)\le G(u)G(w)$。对 $y\in E$，由[同号三角](collisionlimit.md)和[逐腿反射 (1)](pointmirror.md)，
$$
 H_{uw}(0)\le C A b_d+ H_{-y,w}(0).
$$
确实 $G(y)\ge G(u)$、$\sqrt{k(\lfloor s/8\rfloor)}\lesssim b_d$。

带符号置换坐标，写 $w=(D,c,f)$，$D\ge c\ge f\ge0$。依次选择法向
$$
 n_1=e_1+e_2,\qquad n_2=e_1+e_3,\qquad
 n_3=\begin{cases}e_1,& c+f\le D,\\ e_2+e_3,& c+f>D.\end{cases}
$$
三者线性无关。按[近距位移 (4) 的证明](shortshift.md)，每步把当前远点 $a$ 反射至 $a'=a-hn_i$，$s\le h<2s$ 为整数。镜面为 $n_i\cdot x=n_i\cdot a-h|n_i|_2^2/2$，原点与 $-y$ 在同侧，$a$ 在另一侧。[单腿比较](shellcost.md#把固定端的访问换成同窗访问)给
$$
           H_{-y,a}(0)\le H_{-y,a'}(0)+H_{\vartheta(-y),a'}(0).
$$
只对首项继续。要点是每一步都有 $G(\vartheta(-y))\le C A$。实际上，忽略至多 $32s$ 的最大范数误差和坐标置换，三步中 $\vartheta(-y)$ 分别是
$(D+c,D+c,0)$、$(D+f,D+f,0)$、以及 $(2D,0,0)$ 或 $(c+f,c+f,0)$。误差由 $|a-w|\le4s$ 及平面反射公式直接给出。每个双坐标向量的两项均至少为 $\max(D,c+f)$，单坐标向量在出现时至少为 $D+c+f$。由[位置比较](pointmirror.md#反射和链)，将绝对值逐坐标减少并拆分一坐标只会增大 $G$，因而
$$
 G(\vartheta(-y))\le G((D-32s)_+,(c-32s)_+,(f-32s)_+)\le C A .
$$
双坐标时先将第二项缩至后两项之和再拆分，单坐标时拆两次。末步在原坐标系用 (3)。又 $G(a')\lesssim A$，两点均距零至少 $d$，故逐腿反射使误差三点至多为 $C A b_d$。

三次移动给出 $s^3$ 个不同远端。平移 $y$ 后对全部选择及 $y$ 平均，得
$$
 H_{uw}(0)\le C A b_d+\frac{C}{s^6}\sum_{y\in E,\,z\in w+Q_{8s}} H_{0z}(y).
$$
令 $Z$ 为 (5) 左边除以 $A b_d$ 的上确界与一的最大值。因 $p,T$ 固定，$Z$ 有限。对 $a,a'\in E\cup\{0\}$ 不同及上式中的 $z$，
$$
 |z-a'-p|+2|a-a'|\le |w-p|+18s\le T.
$$
故 $G(z-a)\lesssim A$，$H_{az}(a')\le Z A b_{|a-a'|}$。这正是[近距位移 (5)–(6)](shortshift.md#递归不再移动基准轴值)中所需的两个界。该处单链三标记展开与格内三次矩递推给上式第二项至多 $C A b_d Z^{1/3}$。具体地，用 $(s^3 A)^{-1}$ 归一的混合链质量有界，在直径 $\le s/64$、互距 $\ge l$ 的三点上，接合份额的乘积积分至多 $C Z b_d^3 (s/l)^{3\alpha}$。按子格边长与父格之比 $1/B$ 分格，三次矩的逐层增量按 $(\text{边长}/s)^{6-3\alpha}$ 求和，取 $B^{6-3\alpha}>2\cdot162^3$ 即可。由此 $Z\le C(1+Z^{1/3})$，证得 (5)。

## 内半径和一访

置 $q=h_t^{2\alpha} Q_j^*$，对整数 $m\ge0$ 令 $q_m=2^{\alpha m}q$，$S_m=2^{-m}T/1024$。若 $S_m\ge1$，取 $n=\lfloor\log_2 S_m\rfloor$ 并令 $i\le n$ 达到 $L_n$ 的最大值，取 $r=2^i$，$a=X_r/r^3$，$b=b_r$。此时 $L_i=A_i$，由 (4) 有
$$
    b/a=Q_i^*\le Q_n^*\le C q_m,\qquad
    X_l/X_r\le C(l/r)^{3-\alpha}\quad(1\le l\le r).                  \tag{6}
$$
后式先对二进指标用 $L_i=A_i$，再向上取整。故依[内尺度准备](gaussmark.md#尺度准备)，在 $r$ 的固定正倍率上 $g\asymp a$，常数可依赖倍率。若 $S_m<1$ 则 $q_m\gtrsim1$，用 (4) 于 $i=0$ 即知。若选出的 $r$ 小于任意固定常数，则同理由 (6) 有 $q_m\gtrsim1$，此处下界亦允许依赖该固定常数。

对 $|w-p|\le T/2$，用 $m=0$ 所取 $r$，由[同号三角](collisionlimit.md)在 $w$ 和无穷端间插入 $u=re_1$，得
$$
 \frac{P(w)}{G(w)}\le \frac{H_{uw}(0)}{G(u)G(w)}+\frac{P(u)}{G(u)}
                 \le C b/a\le C q.                                \tag{7}
$$
最后用 (5) 及[普通单端上界 (3)](ordinarytail.md)。小半径例外由 $P\le G$ 补上。于是对两根远腿 $x-u,x-v\in p+Q_{T/2}$ 有
$$
                 H_{uv}(x)\le P(x-u)G(x-v)+P(x-v)G(x-u)
                              \le C A^2 q                            \tag{8}
$$
由[单端桥比较 (2)](ordinarybubble.md)。接下来将单个 $q$ 提成荷二二点中的 $q^2$。

## 局部最大值的递推

令
$$
        M_m=\max\{K(w): |w-p|\le (1-2^{-m})T/4\}.
$$
要证 $M_m\le C A^2 q_m^2$，常数与 $m,p$ 无关。$S_m<1$ 或 (6) 的 $r$ 有界时，用 $K(w)\le G(w)^2\lesssim A^2$ 即可。其余情况固定此 $m,r$，取 $w$ 达到 $M_m$。沿每个坐标把 $w$ 向零缩短 $8r$，遇零即止，得到 $x$。取 $u=2re_1$，$v=0$，$D_r=\{y:\epsilon r\le |y|\le2\epsilon r\}$，$0<\epsilon<1/16$ 为下文选定的常数。对 $y\in D_r$，
$$
                 M_m\le K(x-y)\le M_{m+1}.                          \tag{9}
$$
下界的细节如下。取 $w$ 绝对值最大的一坐标作第一轴。对其他坐标，$|x_i-y_i|$ 超出 $|w_i|$ 的量分别至多 $r$，只可能发生在 $|w_i|\le8r$。把这些增量从第一坐标移过去，各次都是大坐标向小坐标的均分操作，移动后大坐标仍更大。此操作由整数对角反射给出，见[逐腿反射的转向链](pointmirror.md#转向链的几何)。第一轴在目标位移中至少缩短了 $7r$，上述操作仅移出至多 $2r$，故余下只须逐坐标减小。上界由 $|x-y-w|\le9r$ 和两圈的宽度差得到。所有下文使用的 $x$ 至近点的位移都在 $p+Q_{T/2}$ 内，且普通二点均与 $A$ 可比。

用[远标之后的三次访问](gaussmark.md)的开链 $\mu$，两普通端在 $u,v$。在每次 $x$ 接合处指定一次，乘 $1/(2+2d_x)$ 再求和得测度 $\nu$，$d_x$ 为该点的总接合数。$P_y'$ 是指定位置之后 $y$ 处的接合数除以 $2+2d_y$。写 $G_{ab}=G(a-b)$、$K_{ab}=K(a-b)$，令
$$
 F_y=C(x-y+v-u),\qquad J_y=C(2x-2y+v-u).
$$
该文 (3)–(4) 及 (8) 给
$$
 \begin{split}
 F_y&\ge 2G_{xy}G_{uv}+c A a,\\
 J_y&\le K_{xy}G_{uv}+32\liminf_{\rm box}\int P_y'\,d\nu,\qquad
 \lim_{\rm box}\int d\nu=H_{uv}(x)/8\lesssim A^2 q_m .                \tag{10}
 \end{split}
$$
第一式只用 $F_y\ge G_{xu}G_{vy}-G_{xv}G_{yu}$，其中 $G_{vy}/a$ 可通过先取充分小的 $\epsilon$ 再取大 $r$ 而一致任意大，见所引 (3)。两近腿 $G_{yu},G_{uv}\lesssim a$。由[反向六点交换 (7)](pointmirror.md)，
$$
 G_{xy} J_y\ge K_{xy} F_y-H_{yu}(x)H_{xv}(y).
$$
误差中两项分别用 (8) 和 (5)，至多 $C A^2 q_m$ 和 $C A b$，于是由 (9)–(10) 得
$$
 a M_m\lesssim A^2 q_m b+\frac{1}{r^3}\liminf_{\rm box}\int
                         \sum_{y\in D_r} P_y'\,d\nu .               \tag{11}
$$
这里求和仅有有限项，先在有限盒保留全部 $P_y'$ 再取极限即可。

为估计后一项，取 $y,z,s\in D_r$ 互距至少 $l$，$1\le l\le\epsilon r$，置 $a[l]=a(r/l)^\alpha$、$b[l]=b(r/l)^\alpha$。有
$$
 \limsup_{\rm box}\int P_y'P_z'P_s'\,d\nu
   \le C b[l]^2\big(M_{m+1}a[l]+A^2 q_m b[l]\big).                 \tag{12}
$$
说明[远标三访 (5)](gaussmark.md#从远标到三个近标)的全部外尺度替换。只保留 $x$ 之后的访问，按次序切开四个标记，须估 $C(2x+2z-2y-2s-u+v)$ 及其排列。该文 (6) 的单远腿交换原样使用，因近腿普通和双荷分别付 $\sqrt{d}$、$b[l]$，$d=g(\lfloor l/B_0\rfloor)$，$B_0$ 为大固定整数。由 (6) 及逐腿反射，$d\lesssim a[l]$、$\sqrt{k(\lfloor l/(16B_0)\rfloor)}\lesssim b[l]$。含 $x$ 的普通二点付 $C A$，只含一根远腿的三点由 (5) 付 $C A b[l]$。取 $y$ 的辅助点 $y'=y+\lfloor l/B_0\rfloor e_1$，背景荷 $U=x-s+y'-y$，有 $C(U)\ge c A d$，因 $G_{xs}\asymp A$ 且 $G_{sy}\le C d/B_0$。

从差荷的 $x$ 交换，令原荷为 $S$，相应上界为
$$
 \begin{array}{c|c|c}
  t' & C(S-x+t') & C(U+x-t')\\ \hline
  s,y & C A d b[l]^2 & C(M_{m+1}d+A^2 q_m b[l])\\
  u   & C A b[l]^3 & C A^2 q_m d\\
  y'  & C A d b[l]^3 & C A^2 q_m
 \end{array}
$$
中列用上述单远腿界，右列后两行由从 $2x$ 抽出两名伙伴用 (8) 得到。首行以 $s$ 为例，六点交换给
$$
 C(2x-2s+y'-y)\le \frac{K_{xs}}{G_{xs}}C(U)+
                        \frac{H_{sy}(x)H_{xy'}(s)}{G_{xs}}.
$$
用 $C(U)\lesssim A d$、(9)、(8)、(5) 即得。终端 $y$ 时交换 $y,s$，背景普通配对上界不变。逐行相乘除以 $C(U)$ 得 (12)。若 $l$ 有界，则 $b[l]\gtrsim1$，直接从 $2x$ 抽两名伙伴付 $C A^2 q_m$ 即够。

令 $U_*=r^9 b^2(M_{m+1}a+A^2 q_m b)$。按[同一分格](gaussmark.md#分格和结论)，(12) 推出
$$
 \limsup_{\rm box}\int\Big(\sum_{y\in D_r}P_y'\Big)^3 d\nu\lesssim U_* .
$$
确实尺度 $s$ 的分离三元组贡献至多 $C U_*(s/r)^{6-3\alpha}$，底层至多 $C r^3 A^2 q_m$，由 $r^6 b^3\gtrsim r^{6-3\alpha}$ 吸收。这里 $\alpha<2$ 使两项均有正余量。Hölder 及 (10)–(11) 得
$$
 M_m\lesssim A^2 q_m^2+
 (A^2 q_m)^{2/3}\big(M_{m+1} q_m^2+A^2 q_m^4\big)^{1/3},
$$
其中用了 $b/a\lesssim q_m$。因此 $Z_m=M_m/(A^2q_m^2)$ 满足
$$
                    Z_m\le C(1+Z_{m+1}^{1/3}).
$$
由于 $q_{m+1}=2^\alpha q_m$，常数一致。对固定 $t$，充分大 $m$ 已有 $S_m<1$ 的统一界，反向归纳即得 $Z_0\le C'$。结合 (7) 证明 (1)。

临界性用于相对梯度的多项式下界、滑动红外、内尺度的普通二点比较和普通单端律。即使 $Q_j^*\to0$，(2) 也只控制六点交换中的系数，尚未直接给出两条普通单端链有无穷多实际交点。
