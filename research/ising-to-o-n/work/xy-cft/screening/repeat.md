# 两种纯脉冲的全部同向拼接

**研究推导，待复核。** 在[两种四步词的递推](../selection/pulse.md#所需的运动表)上同时保留两种同向长词的整份非负费用。该处的续臂单调及直臂比较见[实际运动臂 (7)、(8)](../armmotion/tube.md#条件信息及原格直臂)，超可加性见[有限费用](../armmotion/finite.md)，两类局部差及有号修正见[等末端段替换 (3)](../pulserow/replace.md#同步替换)。所用有序剖面上盖由[两轨的积分费用 (1)、(2)](rail.md#剖面和结论)和[交叉增量](../armmotion/balance.md)给出，平带负项由[同一物理网的平带下界 (1)](strip.md#同一列的率)给出。没有先用直臂初斜率有限性来证明短词递推。

## 每一步的极限费用

先以圆盘半径为一，$h>0$ 为步长，$0<\epsilon<1/4$。取[周期脉冲](../armmotion/period.md#条件及结论)的 $X,Y$，平均速度为 $\pm(1-\epsilon)$。写
$$
  e(u)=\lim_j E_{N_j}(N_j u),\qquad
  q(u)=e(u)/u,\qquad z=Z_P(2) .
$$
极限由[同一聚点的直臂](../selection/contact.md#同一磁聚点的有限臂)给出。符号 $C,I,J=C-I,d$ 同[水平词](../armmotion/growth.md#水平词间的切口)。设
$$
           a_W(n)=C(W^n),\qquad W=X,Y,\qquad a_W(0)=0 .
$$
在每个固定 $h,\epsilon$ 上有有限极限
$$
             s_W=\lim_{n\to\infty}\frac{a_W(n)}{nh}
                 =\sup_{n\ge1}\frac{a_W(n)}{nh}.
$$
并且存在常数 $C_*$ 使
$$
 \boxed{\quad
     0\le \frac{s_X+s_Y}{2}
         \le q(4h)-z+6\,[q(4h)-q(8h)]
                          +C_*\left(\frac h\epsilon+\sqrt\epsilon\right).
        \quad}                                                      \tag{1}
$$
只需表在该对参数存在且步长足够小。常数对磁聚点、超滤及允许的脉冲参数统一。

取正偶数 $n$，$B_n=X^nY^{2n}X^n$，$P_0=XYYX$。由超可加，
$$
             C(B_n^M)\ge M[2a_X(n)+a_Y(2n)] .
$$
另一方面，[整周期的短词等式](../selection/pulse.md#从周期中取出短词)给出
$$
  C(B_n^M)=J(D^{nM})+nM J(P_0)+I(B_n^M),\qquad
                       J(D^{nM})\le nM e(4h) .
$$
这里 $D$ 是四步直线。由同处的退让估计，先送 $M$，再沿偶数送 $n$，最后送平带误差到零，有
$$
    \limsup_{2\mid n,\ n\to\infty}\limsup_{M\to\infty}
          \frac{I(B_n^M)}{4nhM}
                     \le -z+C\sqrt\epsilon .
$$
确实在主体各档取不超过 $\sqrt\eta\,2^{j+1}$ 的最大二进宽度，$\eta=\epsilon/(2-\epsilon)$。因横宽费用有统一常数，未消项由 $C\sqrt\epsilon+C(1+J_*)/(4nh\sqrt\epsilon)$ 上盖，$J_*=O(1+\log(4nh))$ 的常数可依赖先选的退让量。两端的额外费用只在固定 $n,h,\epsilon$ 后随 $M$ 除尽。

将两式相除时分别取 $4nhM$ 作分母，左侧下界是
$$
                  \frac{a_X(n)}{2nh}+\frac{a_Y(2n)}{4nh}.
$$
超可加给两列比值各自收敛到上确界，暂允许无穷。上界有限，故二者皆有限。再用[两种四步词的比较 (6)](../selection/pulse.md#只用两种四步词)，
$$
       \frac{J(P_0)}{4h}\le6[q(4h)-q(8h)]+C h/\epsilon ,
$$
得 (1)。这里没有先去掉各次拼接中已有的两段费用。

## 不等长的拼接及全尺度求和

对任意正整数 $m,n$，
$$
 \boxed{\begin{aligned}
   d(X^m,X^n)+d(Y^m,Y^n)&\le h\min(m,n)(s_X+s_Y),\\
   \sum_{j\ge0}\sum_{W=X,Y}
         \frac{d(W^{2^j m},W^{2^j m})}{2^j m h}
       &=2\sum_{W=X,Y}\left(s_W-\frac{a_W(m)}{mh}\right).
 \end{aligned}}                                                     \tag{2}
$$
事实上 $a_W(1)=0$，故 $a_W(i+1)-a_W(i)=d(W^i,W)$ 对 $i\ge1$ 非负且不减，包含 $i=0$ 时也成立。其上确界就是 $h s_W$，由 Cesàro 平均得到。于是多接 $n$ 步至多增加 $n h s_W$，扣去 $a_W(n)\ge0$ 并交换 $m,n$ 得第一行。第二行对比值 $a_W(2^{j+1}m)/(2^{j+1}mh)$ 与前一级之差求和即得。特别每个固定步长均有同一份控制，无须对每个拼接分别选择延长周期。

令 $\gamma=\log_2(7/6)$。若在[幂递推 (7)](../selection/pulse.md#幂次下界和全时间窗)所用的步长和速度上都有表，则 $q(u)\ge z-Cu^\gamma$。在 $q(0+)\le z$ 时，
$$
             s_X+s_Y
                  \le C\left(h^\gamma+h/\epsilon+\sqrt\epsilon\right).
                                                                    \tag{3}
$$
更一般地若 $q(0+)<\infty$，先送 $h\downarrow0$ 得
$$
      \limsup_{h\downarrow0}(s_X+s_Y)
                  \le 2\,[q(0+)-z]+C\sqrt\epsilon .                 \tag{4}
$$
这是对固定严格平均速度的估计。对 $q(0+)=z$ 者也可取 $\epsilon=h^{2/3}$，(2) 第一行除以短段时长的比值及第二行整份和均为 $O(h^\gamma)$。若从有限步转到固定时长的实际匀速臂须先保持 $\epsilon$ 不变，可直接用 (4) 和有限个非负试验的下极限，之后才令 $\epsilon$ 趋零。

## 物理单位

对固定物理半径 $R$，将 $h$ 换成 $h/R$，同列聚点换为 $S_{\log R} P$。单位半径的 $z$ 换成 $R Z_P(2R)$。这是[条带与有限臂的同列换元](strip.md#同一列的率)，不要求 $P$ 伸缩不变。按物理长度归一的 $s_W$ 为半径单位中相应值的 $1/R$。因此 (1) 的误差按物理长度为
$$
                     \frac{C_*}R
                       \left(\frac{h}{R\epsilon}+\sqrt\epsilon\right),
$$
(3) 同样先换成 $h/R$ 再除 $R$。相应 (2) 第一行仍乘物理短段时长。此处仅给有限词及其极限的数值上盖，把严格内测试放在各逼近臂中还要由实际管的几何包含保证。
