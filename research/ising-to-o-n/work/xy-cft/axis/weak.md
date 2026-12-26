# 一端可任意弱时，内盒起点的前缀律

**条件推导，待复核。** 三维零场临界自由 XY，假设[非零全格距磁场极限](../normalization.md)。取 $g_l=G(le_1)$，$b_l=\sqrt{K(le_1)}$，$d_l=b_l/g_l$。用最大范数。有限子图 $J\le\beta_\chi$ 在 $Q_{C_0R}$ 中保持全部临界边，$C_0$ 为充分大的固定常数。$x$ 是此盒外的任意点，允许对外端另外乘 $[0,1]$ 振幅。记
$$
       A_i=G^J(x,i),\qquad S=\sum_{i\in Q_R}A_i .
$$
$S$ 可以任意小。对普通桥 $i\to x$ 按 $A_i$ 归一，读至首次到达距 $i$ 为 $h$ 的步列及此前的实际时间，记为 $\Pi_i^J$。$\Pi_i^\infty$ 为从 $i$ 起步的原格普通无限臂的相同前缀。

存在常数 $\eta>0$ 使得对于 $1\le h\le R$、任意 $|v|\le h$，
$$
 \boxed{\begin{aligned}
      \sum_{i\in Q_R}\big|A_{i+v}-A_i\big| &\lesssim S(h/R)^\eta,\\
      \sum_{i\in Q_R} A_i
                   \|\Pi_i^J-\Pi_i^\infty\|_{\rm TV}
                                     &\lesssim S(h/R)^\eta .
 \end{aligned}}                                                       \tag{1}
$$
第二式是按真实响应抽取起点，保留起点坐标后的总变差。$A_i=0$ 的项取零。也允许 $x$ 一端任意正混合，全部常数与远端的响应强弱无关。先在有限图工作，这些结论对由有限图取得的极限同样成立。

## 一枚弱腿的相对点裂

取尺度 $1\le k\ll l\ll R$，写 $a=i+v,\ |v|\le k$，$b=i+l e_1$。证明
$$
       \sum_{i\in Q_R} C^J(i+a-b-x)
                         \lesssim g_l S\,d_l/d_k.                  \tag{2}
$$
这里 $v$ 固定，可以依赖 $k,l,R$。由[内盒平均下界](../../non-gaussianity/interior/trial.md#一条相反方向的平均值不等式)，$\sum_{i\in Q_{3R}} A_i\lesssim S$，只需 $C_0$ 充分大。该下界由双副本访问与完整小盒的二点比较得出，不需要 Wick 反设。

令 $H^J_{uv}(z)=C^J(2z-u-v)$。先对 $z=i$ 或 $a$ 及
$w\in E=i+4ke_2+Q_k$ 证明
$$
           H^J_{bw}(z)\gtrsim b_k g_l.                              \tag{3}
$$
在原格成立，见[原格分离三点](../pole/lattice.md)。右端的 $k$ 即使有界也允许。用时间切口将三点读成同图两条指定桥 $z\to b,z\to w$ 的两倍。两条都不出 $z+Q_R$ 的步列在 $J$ 上只会增重。所去掉的质量至多 $C b_k g_R$。下面给出此处两方向的说明。

设走出大盒的那一臂通往 $u$，另一臂通往 $u'$，写 $D=|z-u|,\ D'=|z-u'|$。沿第一臂从 $z$ 读至距它 $D/4$ 处，按[首达后时间 (3)–(6)](../amplitude/first.md#只把一条臂读到小盒外)在保留该小盒削弱时逐次向外推镜面。小 $D$ 用空前缀。每个距离 $r\gtrsim R$ 的档有固定个镜像点 $w'$，距 $z,u'$ 均与 $r$ 同阶。该处两个平方估计给出的单项上界 $B$ 满足
$$
       B^2\le H_{w'u'}(z)\,[B+C b_D G(w',u')]
                     \lesssim g_r b_{D'}[B+C b_D g_r].
$$
这里只要两终点都在 $z+Q_{R/10}$ 及小盒前缀尚未读另一臂；镜像、Cauchy 和双份 Ginibre 均不要求 $D\le D'$。故单项至多 $C b_k g_r$，由 $\{D,D'\}$ 分别在 $k,l$ 的固定倍率。几何求和再用 $l/R$ 小即得 (3)。

现在[裂腿单段](../pole/split.md#二荷纪录处的一段)的背景开迹论证可在本图上直接使用。锚点为 $b$，另一腿为 $x$；该处下界 $W_w$ 正是 (3)。分母 $G^J(z,b)\asymp g_l$ 由六面截断。辅助四点
$$
        C^J(b+w-z-w')\lesssim g_l(G(w,w')+g_k),\quad w,w'\in E
$$
由增边与 Wick。故按该文 (5) 先在 $E$ 上平均，再以 $b$ 为锚用三角式，
$$
       C^J(i+a-b-x)\lesssim
                        [H^J_{xb}(i)+H^J_{xb}(a)]/d_k .
$$
若 $i=a$ 可直接使用同点式。下面的换端在 $J$ 内操作，不能先增边到原格再对 $x$ 的小量作除法。由[未动标记 (2)](../amplitude/late.md#一枚未动的标记)，
$$
             H^J_{xb}(z)
                  \lesssim l^{-3}\sum_{|w-z|\le c l} H^J_{xw}(z).
$$
固定 $w$ 后对这些 $z$ 求和，由[弱端的相对上占据](../arm/point.md)上界为 $C l^3 b_l A_w$。这是从 $w$ 起步、总质量 $A_w$ 的真实普通桥在其邻域的时间一阶矩的两倍，时间不超过到达次数；也可直接用[未指定端的格胞平均](../../non-gaussianity/interiorbox/envelope.md)对整座 $l$ 盒求和。对 $i$ 和 $w$ 换序即得 (2)。注意 $b$ 会随 $i$ 移动，但在换端以后右侧已没有 $b$。

## 交换只在完整盒内校准

令 $\delta=h/R$，取
$$
          l=\lfloor R\delta^{1/4}\rfloor,\qquad
          k=\lfloor R\delta^{3/8}\rfloor .
$$
只须 $\delta$ 充分小。[相对梯度](../../large-charge/relativegradient.md)、[小盒命中](../../non-gaussianity/transport/box.md)及六面触及给
$$
   \begin{gathered}
       G^J(i,b),\ G^J(a,b)=g_l[1+O(\delta^\eta)]\quad(|v|\le k),\\
       G^{J,P}(a,b)=g_l[1+O(\delta^\eta)]\quad(v=k e_2),
                                                                    \tag{4}
   \end{gathered}
$$
其中 $P$ 是任一首达 $h$ 前缀及其标记，$G^{J,P}$ 取 $J$ 中读完该前缀后的余图。第二行同时保留不出 $i+Q_R$、不碰 $i+Q_h$ 的原格步列，损失至多 $C[g_R+(h/k)g_k]$，再用 $g_k/g_l\lesssim(l/k)^2$。各处 $\eta>0$ 可统一缩小。又 $d_l/d_k\lesssim\delta^\eta$，由[同号荷比的幂降](../pole/history.md#结论)。

在 $J$ 及其余图使用[四端行列式](../amplitude/fresh.md#放一枚未改动的辅助腿)。未读前缀时
$$
         |A_i G^J(a,b)-A_a G^J(i,b)|\le C^J(i+a-x-b).
$$
由 (2)、(4) 及稍扩盒的总量控制即得 (1) 第一式，甚至允许 $|v|\le k$。

取 $v=k e_2$，$z$ 为 $P$ 的出口，$d\alpha$ 为 $J$ 的前缀传递权。逐前缀有
$$
     G^{J,P}(z,x)G^{J,P}(a,b)
         \le G^{J,P}(z,b)A_a+C^{J,P}(z+a-x-b).
$$
在任意前缀事件 $D$ 上积分，最后一项可由 $C^J(i+a-x-b)$ 上盖，因为两负端都远，所读标签只可能配到这两处。故以 $\Pi^J_{i,b}$ 记改终点后的前缀概率，
$$
     A_i \Pi_i^J(D)
         \le (1+C\delta^\eta) A_a \Pi^J_{i,b}(D)
                            +C C^J(i+a-x-b)/g_l.
$$
用刚才的未读前缀式比较 $A_i,A_a$，因概率总质量一致，取事件上确界后求和，得
$$
          \sum_{i\in Q_R}A_i
             \|\Pi_i^J-\Pi^J_{i,b}\|_{\rm TV}\lesssim S\delta^\eta .
$$
从 $i$ 到 $b$，忽略走出 $i+Q_R$ 的原格步列，保留部分在 $J$ 图上增重，总质量却不增，所以与全格前缀的距离至多 $C g_R/g_l$。再由[普通前缀的幂次换端](../amplitude/fresh.md)将 $b$ 送到无穷，误差 $O((h/l)^{\eta_1})$。合并即得 (1)。

## 中间环带的相遇

假定 $S>0$。以概率 $A_i/S$ 选 $i\in Q_R$，再取 $i\to x$ 的普通桥。给定 $i$ 后，另取一条独立的原格普通桥，起点 $y_i\in i+Q_m$，终点距 $y_i$ 至少 $R$ 或为无穷远。取 $1\le m\le R/100$。则两桥在各自首次达到半径 $\lfloor R/4\rfloor$ 前，于
$$
                 (i+Q_{\lfloor R/2\rfloor})\setminus(i+Q_m)
$$
有至少 $c\log(R/m)$ 个不同交点，例外概率至多 $C(m/R)^{\eta'}$，其中 $c,\eta'>0$ 固定。

只需先读两桥至半径 $\lceil\sqrt{mR}\rceil$，由 (1) 把第一条换成独立的普通无限臂。再用[两臂的指定环带](annulus.md)在此外尺度的证明。这里无需选取联合纪录，因为本页的全格距假设已给出该证明所用的三项输入，在所有半径上均成立。它们是[同号点裂](../pole/history.md)、[全方向前缀换端](../amplitude/fresh.md)与[普通臂迟返](../amplitude/late.md)。辅助半径可向下取到二幂，不改常数。

同理可对两条不同余图上的独立弱端桥使用 (1)，此时需要各自的起点边缘受该图的真实响应权支配至多常数倍。结论没有控制从两个弱端相接的桥自选内点的分布；特别，尚未从[镜像小盒削弱](../smoothing/defect.md)取得这样的相遇下界。
