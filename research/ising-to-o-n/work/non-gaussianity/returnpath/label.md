# 三枚自由标签的总变差与额外首根的方向

**研究推导，待复核。** 在[两个辅助角](phase.md)的有限图中，把一枚腿贴到首根方向以后，另三枚磁腿可保留全部微观标签。这里不用角图倾斜，只用四点的两次不同极化。

## 记号与结论

把该文终窗 $u$ 记为 $f$，取 $V(f,f)\le K$，$h=V(i,f)>0$。$i$ 是非负起窗，也可就是活动点。令 $b$ 为实际普通桥 $i\to f$ 的终点，星号表末图，
$$
 \begin{aligned}
    L(g)&=V(i,g)/h,&\quad M(g,k)&=\mathbb E_{if}V_*(g,k),\\
    \Delta(g,k)&=V(g,k)-M(g,k),&
    A&=\Delta(f,f),\qquad e=\mathbb E_{if}d_*(f).
 \end{aligned}
$$
$V$ 是含实际半径且实轴乘 $\sqrt2$ 的单色二点。$x,y,z$ 在窗的位置槽中各指 $f_x\mathbf1_{\{x\}}$ 等，仍可区分重合标签。令
$$
     E(g;k,l)=\mathbb E_{if}
       \left[\left(\frac{g_b}{f_b}-L(g)\right)V_*(k,l)\right].
$$
对一切实 $|g|\le f$，
$$
 \boxed{\begin{aligned}
       \sum_{y,z}|E(g;y,z)| &\lesssim_K e^{1/4},\\
       A\sum_{x,z}|E(x;g,z)| &\lesssim_K e^{1/4}.
 \end{aligned}}                                                     \tag{1}
$$

第一式保留追加桥两端的任意联合测试，第二式在 $A$ 离零时保留主桥终点和追加桥一端的任意联合测试。后一式中若 $L(g)=0$，还可撤去 $A$。应用在真实前缀上时，$g$ 及联合测试都可由当前历史决定。这里不估计三枚标签不作任何收缩的总变差。

## 一枚有号方向

令 $R(b,c;u,v)$ 为两条指定普通桥的共表质量。用[配对二次型 (1)–(2)](../schur/gram.md#何处确实半正定)，写
$$
 \begin{aligned}
   H(b,c;u,v)&=V(b,c)V(u,v)-R(b,c;u,v),\\
   D_{bu}(c,v)&=\tfrac12\{H(b,c;u,v)+H(b,v;u,c)\}.
 \end{aligned}
$$
$D_{bu}=D_{ub}$，$D_{bu}(c,v)=D_{cv}(b,u)$，且 $b,u$ 非负时 $D_{bu}$ 为半正定。对实 $\alpha$ 有
$$
 \boxed{\qquad
     \sum_{x,y,z}|H(\alpha,x;y,z)|
                \le 3 V(f,f)\sqrt{D_{ff}(\alpha,\alpha)} .
        \qquad}                                                      \tag{2}
$$
确实 $H(\alpha,x;y,z)=D_{xz}(\alpha,y)+D_{xy}(\alpha,z)-D_{yz}(\alpha,x)$。对第一项，
$$
 \sum_y |D_{xz}(\alpha,y)|
    \le\sqrt{D_{xz}(\alpha,\alpha)}
          \sum_y\sqrt{V(x,y)V(z,y)}
    \le\sqrt{D_{xz}(\alpha,\alpha)V(x,f)V(z,f)}.
$$
对 $x,z$ 再用 Cauchy 即得所需一份，其余两项相同。

令 $I=i/h$，上式的一个变体为
$$
 \begin{split}
    \sum_{y,z}|H(I,\alpha;y,z)|
       +\sum_{x,z}|H(I,x;\alpha,z)|
    \lesssim_K\sqrt{D_{ff}(\alpha,\alpha)}
                       +\sqrt{D_{If}(\alpha,\alpha)}.               \tag{3}
 \end{split}
$$
展开后只需两种项。$D_{xz}(\alpha,I)$ 对 $x,z$ 积分至多付
$\sqrt{D_{ff}(\alpha,\alpha)D_{ff}(I,I)}$，其中 $D_{ff}(I,I)\le1$。
$D_{Ix}(\alpha,y)$ 对 $x,y$ 的积分与 (2) 一样，至多付 $\sqrt{D_{If}(\alpha,\alpha)V(I,f)V(f,f)}$，且 $V(I,f)=1$。

## 寻找小方向

记 $\ell(g)=\Delta(g,f)$。由先读 $I\to f$ 的恒等式，
$$
      H(I,f;g,k)=\Delta(g,k),\qquad
                D_{ff}(I,g)=\ell(g).
$$
又 $D_{ff}(g,g)=d(g,f)$。对任意 $0\le g\le f$，在[两荷源交错 (2)](phase.md#一次变终窗及一侧荷源)取 $p=g,\ r=f$，首根参数介于 $\ell(g)$ 和 $\ell(g)+\sqrt e$，其余根参数平方和至多 $e$。所以
$$
     0\preceq B=D_{ff}-\ell\otimes\ell,\qquad
                B(g,g)\lesssim_K\sqrt e.                            \tag{4}
$$
半正定性用 $D_{ff}(I,I)\le1$。只需处理 $e\le1$，其余由固定阶矩界即可。

一方面，代入 $\alpha=A I-f$ 有
$$
           D_{ff}(\alpha,\alpha)
               \le d(f)-A^2\lesssim_K\sqrt e .
$$
故由 (2) 得到一枚活动腿的三标签替换，
$$
 \boxed{\qquad
        \sum_{x,y,z}|A H(I,x;y,z)-H(f,x;y,z)|
                                           \lesssim_K e^{1/4}.
        \qquad}                                                      \tag{5}
$$
此处另外三个窗都没有收缩。

另一方面，对 $|g|\le f$ 取 $\alpha=g-L(g)f$。由 (4) 和[一阶方向误差 (1)](phase.md#有限图结论)，$\ell(\alpha)=O_K(e^{1/4})$，所以 $D_{ff}(\alpha,\alpha)\lesssim_K\sqrt e$；正负部分分开在 (4) 用半正定性即可。因 $L(\alpha)=0$，
$$
  D_{If}(\alpha,\alpha)=
        -\mathbb E_{if}\left[\frac{\alpha_b}{f_b}
                     \big(V_*(\alpha,f)-M(\alpha,f)\big)\right]
                                   \lesssim\sqrt e
$$
由同一页的条件方差估计。故 (3) 右端为 $O_K(e^{1/4})$。

## 两枚联合标记

由于 $H(I,g;y,z)=L(g)\Delta(y,z)-E(g;y,z)$，直接对 $\alpha=g-L(g)f$ 用 (3) 即得 (1) 首行。又
$$
          H(I,x;g,z)=L(x)\Delta(g,z)-E(x;g,z),
$$
所以已得第二行在 $L(g)=0$ 时的无因子版。一般 $g$ 可以减去 $L(g) f$，只需补 $g=f$。

由 (4)，
$$
  \sum_{x,z}|D_{ff}(x,z)-\ell(x)\ell(z)|\lesssim_K e^{1/4}.
$$
确实对每个 $x$ 将 $z$ 的符号选成取绝对值的方向，按 $B$ 的 Cauchy 付 $C_K e^{1/4}\sqrt{B(x,x)}$，而 $\sum_x\sqrt{B(x,x)}\le\sum_x V(x,f)\le K$。再用 $\sum_x|\ell(x)-A L(x)|\lesssim_K e^{1/4}$，得到
$$
    \sum_{x,z}|H(f,x;f,z)-A L(x)\Delta(f,z)|
                                      \lesssim_K e^{1/4}.
$$
这里两条路的其中一端都是 $f$，故 $H(f,x;f,z)=D_{ff}(x,z)$。在 (5) 求和掉其中一枚自由腿，证得 (1) 的末项。

此外 (2)、(4) 给出完全类似的四点结论。对任意 $|g|\le f$，
$$
      \sum_{x,y,z}|H(g,x;y,z)-L(g)H(f,x;y,z)|
                              \lesssim_K e^{1/4}.
$$
这项及 (5) 都针对扣去二点乘积后的差，未把实际两条路视为独立。

## 直接去掉第二行的根因子

在同一有限图，甚至 $A$ 很小时也有
$$
    \sup_{|g|\le f}\sum_{x,z}|E(x;g,z)|\lesssim_K e^{1/8}.           \tag{6}
$$
仍然只需处理 $g=f$ 及 $e\le1$。第一种估计是在 (3) 取 $\alpha=f$，
用 $D_{If}(f,f)=A$、$D_{ff}(f,f)\le A^2+2A\sqrt e+2e$ 和
$\sum_z|\Delta(f,z)|=A$，得到
$$
       \sum_{x,z}|E(x;f,z)|\lesssim_K\sqrt A+\sqrt e .
$$
第二种估计保留 (4) 中的首项。对 $0\le p\le f$ 有
$$
           B(p,p)\le2\ell(p)\sqrt e+2e\le2 A\sqrt e+2e .
$$
所以 (5) 右端可用 $C_K(\sqrt A\,e^{1/4}+\sqrt e)$，而 (5) 后以 $B$ 的 Cauchy 计两枚自由腿时，也能同样改进。余下一项
$A\sum_x|\ell(x)-A L(x)|\lesssim_K A e^{1/4}$ 已足够。合起来
$$
      A\sum_{x,z}|E(x;f,z)|
              \lesssim_K \sqrt A\, e^{1/4}+\sqrt e.
$$
$A\le e^{1/4}$ 用第一种，其余用第二种即得 (6)。

## 真桥整条历史

若 $V_0(f,f)=1$，初图亏损 $d=d_0(f)$，原桥为任意正质量的 $w\to f$，在每个未终止的真实前缀 $t$ 中用当前点作 $i$，更新全部记号，则
$$
     \sup_t\sup_{|g|\le f}\sum_{x,z}|E_t(x;g,z)|
                                            =O_{\mathbb P}(d^{1/12}) .
                                                                    \tag{7}
$$
事实上在原桥下令
$$
          Z=\sum_z|V_*(z,f)-V_0(z,f)|.
$$
按[弱起窗的整行相对平方误差](../overlap/relative.md#旧桥的起窗也任意弱)，取最后已经读完的时刻，用一次均值版及 Cauchy，有 $\mathbb E Z\lesssim d^{1/12}$。逐前缀
$$
        \sum_{x,z}|E_t(x;f,z)|\le2\mathbb E_t Z
$$
因为可以从 $V_*(z,f)$ 减去初图常数，且终点指示与其条件概率之差的总变差至多二。对中心化的 $g$，由 (3) 后的推导另付 $C_K e_t^{1/4}$。这里 $e_t=\mathbb E_t d_*(f)$，由[弱腿同窗四点](../arrival/linear.md#结论)有 $\mathbb E d_*(f)\lesssim\sqrt d$。在[单根比较](../spur/single.md)中 $V_t(f,f)$ 以趋一概率全程有界，故对这两个非负鞅用弱一阶极大估计即得 (7)。
