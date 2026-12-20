# 用近距位移保留单访的远端轴值

**研究稿，待复核。** 取三维零场最近邻铁磁 XY，先固定位置取自由盒热力学极限，$\beta=\beta_\chi$。记
$$
 \begin{gathered}
 z_x=e^{\mathrm i\theta_x},\quad G(x)=\langle z_x\bar z_0\rangle,\quad
 K(x)=\langle z_x^2\bar z_0^2\rangle,\quad H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\\
 g(t)=G(te_1),\quad k(t)=K(te_1),\quad
 V_i=\max_{0\le j\le i}2^{-\eta(i-j)}2^{3j/2}\sqrt{k(2^j)},\qquad
 b_r=r^{-3/2} V_{\lfloor\log_2 r\rfloor},
 \end{gathered}
$$
其中 $0<\eta<1/2$ 固定，$|x|=|x|_\infty$。设 $1\le r=|u-x|\le D=|v-x|$。对任意 $0<\epsilon<1/4$ 有
$$
 \boxed{\qquad H_{uv}(x)\le C_{\eta,\epsilon}\,
                b_r\,g(\lfloor D-\epsilon r\rfloor).\qquad}          \tag{1}
$$
常数只依赖模型和两个固定参数。相对于[近腿估计 (1)](nearleg.md)，远端的 $D^{-3}\sum_{|z|\le D}G(z)$ 换成了只向内移动近距任意固定小比例的轴值。这里无需 $g$ 或 $k$ 倍增。特别在 $r\le D/\log(2+D)$ 时，由轴向对数凸性、$g(0)=1$ 和[临界反射点态下界](../os/reflection.md) $g(D)\gtrsim D^{-2}$ 得
$$
                         H_{uv}(x)\lesssim_\eta b_r g(D).           \tag{2}
$$
若 $v-x$ 沿轴向，则此处保留的正是 $G(v-x)$。一般方向未将 $g(D)$ 换成同位移的二点值。

## 一个缩小的反射窗口

平移使 $x=0$。取一个固定二次幂 $M\ge 128/\epsilon$。假设 $r$ 充分大，令 $s=\lfloor r/M\rfloor$，$A=\{y:s\le|y|<2s\}$。从[位置比较](pointmirror.md)知 $G(-y)\ge g(6s)\ge G(u)$。由[同号三角 (3)](collisionlimit.md)和[逐腿反射 (1)](pointmirror.md)有
$$
 H_{uv}(0)\le\frac{G(v)H_{u,-y}(0)+G(u)H_{-y,v}(0)}{G(-y)}
                \le C_M b_r g(D)+H_{-y,v}(0) .                    \tag{3}
$$
这里用 $\sqrt{k(\lfloor s/8\rfloor)}\lesssim_{M,\eta} b_r$。由 $V_i$ 定义与 $k$ 递减，$d\le r$ 时有 $b_d\lesssim(r/d)^{3/2+\eta} b_r$，且 $\sqrt{k(\lfloor d/8\rfloor)}\lesssim b_d$。

在立方对称下写 $v=(D,c_2,c_3)$，$0\le c_j\le D$。依次用法向 $n_1=e_1,n_2=e_1+e_2,n_3=e_1+e_3$ 反射当前点 $p$ 到 $p'=p-h n_j$，$s\le h<2s$ 为整数。镜面的方程为 $n_j\cdot z=n_j\cdot p-h|n_j|_2^2/2$，均为允许的格点反射。由[单普通腿的反射比较](shellcost.md#把固定端的访问换成同窗访问)，
$$
             H_{-y,p}(0)\le H_{-y,p'}(0)+H_{\vartheta(-y),p'}(0).
$$
每步 $p'_1\ge D-6s$，坐标或对角面的方程右端至少 $D-6s$，故 $|\vartheta(-y)|\ge D-8s$。逐腿反射给最后一项至多 $C b_r g(D-8s)$。只继续第一项。三个方向线性无关，最终远端有 $s^3$ 个不同选择。平移 $y$，则 $H_{-y,p'}(0)=H_{0,p'+y}(y)$。对三次移动及 $y$ 平均，用 Fourier 矩非负性把移动出的远端放入同一窗口 $E=v+Q_{8s}$，$Q_t=\{|z|\le t\}$，得
$$
 H_{uv}(0)\le C_M b_r g(D-8s)
        +\frac{C}{s^6}\sum_{y\in A,\,w\in E}H_{0w}(y).             \tag{4}
$$
每个 $y$ 用到 $s^3$ 个远端就够，故整个窗口半径只需 $O(s)$。

## 递归不再移动基准轴值

令 $Z_L\ge1$ 为 (1) 左侧除以右侧去常数后的比值在 $r\le L$ 上的上确界与一的最大值。每个 $Z_L$ 都有限，由 $H_{uv}(0)\le G(u)G(v)$ 即得。固定 $r\le L$，置 $a=g(\lfloor D-\epsilon r\rfloor)$。对任意 $p,q\in A\cup\{0\}$、$p\ne q$ 和 $w\in E$，
$$
       G(w-p)\le a,\qquad H_{pw}(q)\le Z_L a b_{|p-q|}.              \tag{5}
$$
确实，$|w-q|\ge D-10s$，$|p-q|\le4s$，故
$|w-q|-\epsilon|p-q|\ge D-(10+4\epsilon)s\ge D-\epsilon r$。
这一步使下次应用 (1) 时无需支付两个不同距离之间的 $g$ 比。

为清晰起见，给出 (4) 第二项的矩估计。在有限自由盒取[普通开迹的球面配对](orderhit.md)，两枚第一色外腿在 $0,w$，除以真空配分的测度为 $\mu_{0w}$，开链在 $y$ 的接合数除以二加该处总接合数的两倍记为 $p_y$。令 $\nu=(s^3 a)^{-1}\sum_{w\in E}\mu_{0w}$，其总质量不超过固定常数，且
$$
 \lim_{\rm box}\int\sum_{y\in A} p_y\,d\nu
             =\frac{1}{8 s^3 a}\sum_{y\in A,w\in E}H_{0w}(y).
$$
对 $A$ 内直径不超过 $s/64$、互距至少 $l\ge1$ 的三枚标记 $y,z,t$，有
$$
 \limsup_{\rm box}\int p_y p_z p_t\,d\nu
          \le C_{M,\eta} Z_L b_r^3 (s/l)^{9/2+3\eta}.              \tag{6}
$$
具体地，用[三标记 (7)、(10)](threemark.md)逐个 $w$ 估计，三个标记到两个外端的距离都至少为其直径的四倍。该处交换只要求含远端的普通二点共同上界，此处可用 $a$。除去 $a$ 后，上界是常数乘
$$
 k(\lfloor l/8\rfloor)\left(\sqrt{k(\lfloor l/8\rfloor)}+
       \max_{p\ne q} H_{pw}(q)/a\right),
$$
其中 $q$ 为一枚标记，$p$ 为另一标记或原点。代入 (5) 与 $b_d$ 的尺度比较即得 (6)，再对各 $w$ 平均。所有角矩在固定位置取自由极限。

按[近腿三次矩 (7) 后的分格](nearleg.md#保留混合链的总质量)，(6) 给出
$$
 \limsup_{\rm box}\int (\sum_{y\in A}p_y)^3d\nu
                  \le C_{M,\eta} Z_L s^9 b_r^3 .
$$
事实上，取大二次幂 $B$，对边长 $d=B^j\le s/64$ 各格与 $A$ 的交集计算格内质量立方，再对格求和。若按质量独立抽三点时互距至少 $d/B$ 的概率小于一半，则一个子格的质量占比至少 $1/162$。否则只须对分离三元组付两倍的费用。因格数 $O((s/d)^3)$，本层立方和的积分至多为下层的 $162^3$ 倍加
$C_{B,M,\eta} Z_L s^9 b_r^3(d/s)^{3/2-3\eta}$。底层至多 $C s^3$，而 $b_r\gtrsim_{M,\eta} s^{-3/2-\eta}$。取 $B^{3/2-3\eta}>2\cdot 162^3$ 迭代至顶层，最后用顶层格数有界即可。

Hölder 和 (4) 得 $H_{uv}(0)\le C_{M,\eta} a b_r(1+Z_L^{1/3})$。有界 $r$ 用 $H_{uv}(0)\le G(u)G(v)$ 补上。取上确界即有 $Z_L\le C_{M,\eta}(1+Z_L^{1/3})$，与 $L$ 无关，证明 (1)。最后 $g(D-h)\le g(D)^{1-h/D}$，代入 $h=\lceil\epsilon r\rceil$ 即得 (2)。

这里临界性通过轴值的多项式下界和所引三标记的格点输入使用。此估计仍是单访，未将真正同链二访分解成两个这样的单访。
