# 有共同顶点的三段转向先作周期延拓

**条件定理，研究推导待复核。** 采用[水平词的两侧剖面、单宽费用和补齐](growth.md)。把长表改成同一份配平三段重复许多次。外端只放在整表两头，内部各周期交界不留尾。这样变形的最大高度只由一个周期决定，取平带下界时总长仍然可任意大。用两个位置之间的精确间隔，可按**物理横坐标**围住换向点，无需把每段向左右都延长慢速的倒数倍。

## 条件及结论

采用[直臂极限](../fixed/pulse.md#同一移动半径上的所有直臂)给出的 $c,\alpha,z$，其中 $c(s,s)=o(s)$、$\alpha\le z$。设 $a=2R>0$。要求以下输入。

* 对每张严格速度、每个步长的表，满足[单宽增长](growth.md#水平词间的切口)的代数条件，直线单段 $C(D)=I(D^j)=0$，直线切口 $d(D^l,D^j)\le c(4lh,4jh)$，且 $C(D^n)\le4nh\alpha$。例如更精确的 $C(D^n)\le n f(4h)-f(4nh)$ 足够。对单脉冲也令 $C(X)=C(Y)=0$。
* 剖面有[局部费用 (4)](growth.md#一张宽度下的剖面条件)，同一非负函数 $G(\rho)$ 适用于不同长度、速度和步长。使用 [Ising 的平带下界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Short/Line.lean#L19)，即任意 $\delta>0$ 可取 $D_*,A,L_0>0$，使总长 $L\ge L_0$ 时，任何 $u\le i_0=(0,a)$ 若在 $[A,L-A]$ 上有 $k_u\ge a+D_*$，就有 $N(u,i_0)\ge(z-\delta)L$。此处的 $z$ 必须支付同列的完整预算。
* $G$ 在所有二进宽度 $a2^j,\ j\in\mathbb Z$ 上有限，且
  $$
       \lim_{n\to\infty}2^{-n}G(a2^{-n})=0,\qquad
       \liminf_{n\to\infty}2^{-n}G(a2^n)=0.                         \tag{1}
  $$
  第一项还可换为 $\liminf_n n2^{-n}G(a2^{-n})=0$。后面说明变动。

对小 $\epsilon>0$，取 $\tau=\epsilon/4,\ \eta=\epsilon/(2-\epsilon)$，各脉冲在两端长 $\tau h$ 上静止，中段有 $R\dot b=\pm(1-\eta)$，故平均速度为 $\pm(1-\epsilon)/R$。取固定 $t>0$，令 $m=\lfloor t/h\rfloor$，用 $A_W(m)=d(W^m,W^m)$。则
$$
 \boxed{\qquad
     \alpha=z,\qquad
     \limsup_{\epsilon\downarrow0}\limsup_{h\downarrow0}
            \frac{A_X(m)+A_Y(m)}{4mh}=0 .
       \qquad}                                                       \tag{2}
$$
用较弱的第一项时，两个上极限改为下文构造的列上的上极限。这里无需 [Ising 全尺度费用](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Short/Budget.lean#L19)的两个求和假设。表的存在、剖面费用和完整平带下界还未对 XY 磁网证明。

## 两个标记之间的精确间隔

沿用[剖面式](growth.md#一张宽度下的剖面条件)，以 $p$ 表路径参数，$x_\pm'=1\pm R\dot b$ 几乎处处。记
$$
  \mathcal D(p,q)
     =a\,[k(x_-(q))-g(x_+(p))-a]+(x_+(p)-x_-(q))^2 .
$$
则
$$
 \boxed{\quad
   \mathcal D(p,q)
         =\begin{cases}
           2\displaystyle\int_{q<u<v<p} x_-'(u)x_+'(v)\,du\,dv,&q\le p,\\
           2\displaystyle\int_{p<v<u<q} x_+'(v)x_-'(u)\,dv\,du,&p\le q .
         \end{cases}
       \quad}                                                       \tag{3}
$$
确实固定 $q$ 对 $p$ 求导得
$2 x_+'(p)(x_-(p)-x_-(q))$，在 $p=q$ 时值为零。两速度在 $[\eta,2]$，故 $\mathcal D(p,q)\ge\eta^2(p-q)^2$。

用 $B_n=X^nY^{2n}X^n$，周期长 $T=4nh$。考虑 $W=B_n^M$，$L=MT$。每周期的 $b,c_{\rm pos}=2\int b$ 都回到零。水平词的几何上界可在**每个周期内**分别应用，得
$$
       |x_\pm(p)-p|\le T,\qquad
       |g(x)|+|k(x)-a|\le 8T^2/a .
$$
首式在 $[0,L]$ 外把两条映射延成恒等。第二式用 $|b|\le T/R,\ |c_{\rm pos}|\le T^2/R$。

记 $S_+$ 是所有 $Y$ 段在 $x_+$ 下的像，$S_-$ 是所有 $X$ 段在 $x_-$ 下的像，各自添入所有分段端点及周期交界在该坐标中的像。每周期两侧慢段的实际横长之和恰为 $\epsilon T$，包括静止肩部。若 $p,q\in[0,L]$，且
$$
         \operatorname{dist}(x_+(p),S_+)>D,\qquad
         \operatorname{dist}(x_-(q),S_-)>D ,
$$
则 $p$ 在一段 $X$ 内，$q$ 在另一段 $Y$ 内。在含 $p$ 的这段从 $p$ 朝 $q$ 走，剩余的 $x_+$ 长度超过 $D$，在含 $q$ 的那段从 $q$ 朝 $p$ 走，剩余的 $x_-$ 长度也超过 $D$。这两段按次序不交，由 (3) 只积其乘积，
$$
                         \mathcal D(p,q)\ge 2D^2 .                   \tag{4}
$$
无须在分段中把实际脉冲换为理想恒速运动。

## 在主体内逐档退让

固定平带下界的 $\delta,D_*,A,L_0$。置
$$
  D_j=a2^j,\quad s_j=a4^j,\qquad
  J=\min\{j\ge0:s_j\ge D_*+8T^2/a+a\}.
$$
此处 $T\ge a$。选 $B>100(T+D_J/\eta+a)$。取 $d_L(x)=\min(x,L-x)$。在 $j=0,\ldots,J$ 档，用下列非负函数乘 $s_j$ 同时退让两侧，
$$
       F_{j,\pm}(x)=
          \chi\big(\operatorname{dist}(x,S_\pm)/D_j\big)
              \psi\big(d_L(x)/B-j-1\big).
$$
$\chi$ 在 $[0,2]$ 为一，在 $[3,\infty)$ 为零，$\psi$ 在 $(-\infty,0]$ 为零，在 $[1/4,\infty)$ 为一，均线性过渡。每侧支撑总长至多
$$
                    \epsilon L+C M D_j .                            \tag{5}
$$
这是按区间和孤立端点逐一扩大，固定一周期的个数有绝对上界。

各档可选任意宽度 $0<\rho_j\le\sqrt\eta D_j$。在当前改动前的剖面上，上下两侧分别在各自改动支撑内有[所需余量](growth.md#一张宽度下的剖面条件)，常数仍为 $128$。具体如下。

* 先前每侧的总退让 $H$ 的 Lipschitz 常数至多
  $\sum_{i<j}s_i(1/D_i+4/B)\le 2s_j/\rho_j$。按初始 $g$ 的切线取 $2B_x=g'(x)$，原二阶余项 $2(y-x)^2/(a\eta)$ 归一后至多 $2s_j((y-x)/\rho_j)^2$。在尾部小法坐标 $q\le\rho_j^2/(128s_j)$ 时，$|B_x|q\le |z-x|/64$，$H(z)=0$。于是[单宽证明](growth.md#固定横宽逐档提高纵向尺度)的切线及小法坐标两式成立，那里 $s_j/\rho_j$ 的斜率系数改为两倍也有余量。
* $j=0$ 的对面间隔由 (3)。对 $j\ge1$，$x$ 在上侧的本档支撑内，写 $y=x_+(p)$，$|y-x|\le\rho_j/128$。任取下侧位置 $u=x_-(q)$，若 $|p-q|\ge D_j/\eta$，则 (3) 已给 $\mathcal D(p,q)\ge D_j^2$。否则 $|u-x|\le2T+D_j/\eta+\rho_j/128 < B/2$。故 $y,u$ 都在 $[0,L]$ 中且上一档的 $\psi$ 在两处都等于一。若这两点各离本侧的 $S_\pm$ 超过 $D_j=2D_{j-1}$，用 (4)。在余下情形至少一处上一档已退 $s_{j-1}=s_j/4$，仍给足够的间隔。下侧的验证交换两处。尾部只须应用这个间隔于 $u=0,L$，再用 $q_{\rm tail}+(z-y)^2/q_{\rm tail}\ge a+(y-u)^2/a$，其中 $u$ 取相应端点。

于是本档由 (4) 的局部费用及 (5) 给出
$$
           C L\left(\epsilon+D_j/T\right)G(\rho_j)/\rho_j .         \tag{6}
$$
在 $d_L\ge(J+2)B$ 处，末档两侧都退了 $s_J$，因为从每一位置到最近的周期交界不超过 $T\le D_J$。这已给出位于平直剖面之下且下侧超过 $a+D_*$ 的目标。

剩下两端各有长至多 $(J+2)B$ 的区间，令 $m_0=\min(A,\tau h,a)$。在 $m_0\le d_L\le(J+2)B$ 两侧各追加 $s_J$，两头线性截到 $d_L=m_0/2$ 和 $d_L=(J+3)B$。$d_L\le m_0$ 时原剖面平直。该额外改动可取 $s=a$，宽取一枚足够小的二进值，满足 $\rho\le\min(m_0/4,a\sqrt\eta)$，且此前累计斜率不超过 $a/\rho$。原间隔始终不减，故同样有余量。费用至多 $C_{a,t,\epsilon,h,T,D_*,A,G}$，与重复次数 $M$ 无关。以上各次降低都增加上下间隔，保留了有限平直肩部。

## 先延长全表，再改一个周期

最后所得剖面 $u$ 同时低于 $i_0$ 及 $W$ 的剖面，在 $[A,L-A]$ 上 $k_u\ge a+D_*$。$T,h,\epsilon$ 先固定，按[有号差及平带下界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Budget.lean#L35)，
$$
       \limsup_{M\to\infty}\frac{I(B_n^M)}{4nhM}
            \le -z+\delta+C
                 \sum_{j=0}^{J}
                       \left(\epsilon+D_j/T\right)G(\rho_j)/\rho_j .
                                                                    \tag{7}
$$

取 $n=2mk_\epsilon$，其中 $k_\epsilon$ 为正整数并使 $8t k_\epsilon\sim a\epsilon^{-2}$。对固定小 $\epsilon$ 和充分小 $h$，$T\asymp a\epsilon^{-2}$。给定 $\delta>0$，由 (1) 选一枚 $\rho_*\ge a$ 的二进宽使 $G(\rho_*)/\rho_*\le\delta$。当 $\sqrt\eta D_j\ge\rho_*$ 时一律取 $\rho_j=\rho_*$。这部分总和至多
$$
          \delta\big[(J+1)\epsilon+2D_J/T\big]\lesssim\delta
$$
于 $\epsilon$ 足够小时成立，因为固定 $D_*$ 后 $D_J\asymp T$ 且 $J=O(\log(1/\epsilon))$，这里最后的大常数可取为绝对常数。

其它档取 $\rho_j$ 为不超过 $\sqrt\eta D_j$ 的最大二进宽度，尺度单位为 $a$。在 $(0,\rho_*]$ 的这些宽度上 $\rho G(\rho)$ 有界。因而
$$
 \epsilon\,G(\rho_j)/\rho_j
      \lesssim \frac{4^{-j}}{a^2}\rho_j G(\rho_j),
 \qquad
 \sum_{\sqrt\eta D_j<\rho_*}
       \frac{D_j}{T}\frac{G(\rho_j)}{\rho_j}
       \lesssim_{a,\rho_*,G}\frac1{T\eta}.
$$
第一项求和由逐项趋零及支配收敛，第二项也趋零。所以在 (7) 右侧先取 $h\downarrow0$ 的上极限，再令 $\epsilon\downarrow0$，最后送 $\delta\downarrow0$，上界至多 $-z$。

## 合并脉冲

在任一固定速度及步长，已有[八段零差](growth.md#水平词间的切口)。因此由[水平词的替换](growth.md#水平词间的切口)和[配平三段公式](../fixed/pulse.md#两种替换)，
$$
             J(B_n^M)=J(D^{nM})+nM\,[J(XYYX)-J(D)] .
$$
若 $w$ 是脉冲数有给定上界的水平纯词，则 $|I(w)|=o(h)$。确实两侧相对平直剖面的总高度至多 $O(h^2/a)$，横长 $O(h)$，在改动支撑内取 $s=a$、$\rho\asymp_{\epsilon,\tau}h$ 且 $\rho\le\tau h$ 的二进宽。比较两者与逐点共同较小值，只需各取一次 (4) 的局部费用，原剖面的间隔验证同上，费用为 $O_{\epsilon,\tau,a}(h^2 G(\rho))=o(h)$。对 $XYYX$ 的三个合并，按[补齐后的切口 (1)](growth.md#水平词间的切口)各至多为 $c(4lh,4jh)+o(h)$，$l,j$ 都有界，故 $J(XYYX)=o(h)$。这里使用 $c$ 递增及 $c(v,v)=o(v)$，$J(D)=0$。

另一方面每周期可切出 $2k_\epsilon$ 组 $X^{2m}$ 和同样多组 $Y^{2m}$，非负和超可加给
$$
          \frac{A_X(m)+A_Y(m)}{4mh}
            \le\alpha+\frac{J(XYYX)-J(D)}{4h}
                         +\frac{I(B_n^M)}{4nhM}.
$$
用 (7) 及其极限得 (2)。

若只知 $\liminf_n n2^{-n}G(a2^{-n})=0$，沿一列 $\rho_0=a2^{-n}$ 使 $n\rho_0G(\rho_0)\to0$。定 $\eta=(\rho_0/a)^2$，由 $\eta=\epsilon/(2-\epsilon)$ 定 $\epsilon$。在 (7) 内直至换到 $\rho_*$ 以前全部取 $\rho_j=\rho_0$。则第一部分费用至多 $C_a n\rho_0 G(\rho_0)$，第二部分至多 $C_{\rho_*,a} G(\rho_0)/(T\rho_0^2)$，也趋零。短词则对每个固定 $\epsilon$ 再独立取同一份好宽度列 $\rho\downarrow0$，$h=\rho/\tau$，其余论证不变。

本页只处理物理变形的大小和极限次序。把实际管的臂和有号费放在同一张表、以及从平直轨道恢复同一份 $z$ 是两项不同的输入。
