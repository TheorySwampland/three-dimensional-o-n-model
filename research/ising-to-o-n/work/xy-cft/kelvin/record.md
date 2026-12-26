# 一枚真实远端对增长盒内整份有向流的影响

**研究推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。记 $Q_S=[-S,S]^3$，$g_l=G(le_1)$，$X_l=\sum_{Q_l}G$，$C(P)=\langle z^P\rangle$。对源 $a-b$ 用有向整数流，每种方向有独立的阶乘权，给定散度后按有源配分归一。在 $Q_S$ 内两端都在盒中的所有边上保留两种方向的次数，联合律记为 $\mathcal L^S_{a,b}$。取最大范数。

## 结果

使用[二荷近纪录](../pole/history.md#结论)中的两个条件，

* 对某个 $\theta>0$，$X_l/X_B\lesssim(l/B)^{1+\theta}$ 于 $1\le l\le B$。
* 存在 $\alpha>0$，当 $u,v\in Q_l$，$x,x'$ 在距原点与 $B$ 同阶的远处，$l\le B/10$，有
$$
           C(u+v-x-x')\le C_0 g_B^2 (l/B)^\alpha .                \tag{1}
$$
第二项允许 $x,x'$ 重合。常数可随固定的同阶比较改变。**非零全格距磁场极限**蕴含这两个条件，同样可用第一项加每份磁聚点都非高斯。

存在常数 $c,C>0$ 使对任意 $a\in Q_S$，$8S\le B\le\min(|b|,|b'|)$，
$$
    \boxed{\qquad
          d_{\rm TV}(\mathcal L^S_{a,b},\mathcal L^S_{a,b'})
                       \le C (S/B)^c .
          \qquad}                                                   \tag{2}
$$
可将一个远端送至无穷。此处的 $\mathcal L$ 读整盒的有向重数，包括与任何一条指定前缀无关的边。因而可以再读盒内任何公共的随机配对或停时试验。与[无条件的小幂盒](seam.md)相比，这里还没去掉上面两条输入，但距离只须相对趋远。和[普通桥首达换端](../amplitude/fresh.md#真实前缀)相比，不能把已知的一条普通桥换端直接当作所有边的结论。

以下先取 $B\le |b|,|b'|\le2B$。由条件一，
$$
 G(x)\asymp g_l\asymp X_l/l^3\quad (|x|\asymp l),\qquad
       c_1 B/l\le g_l/g_B\le C_1(B/l)^2 .
                                                                    \tag{3}
$$
见[内壳删去后的比较](../../large-charge/outerleg.md#临界输入与一个远端的相对-wick-误差)及[滑动红外](../../infrared/scale.md)。由[磁二点分离差分](../../ward/flux/chart.md#结论)，$|a|,|y|\le Y\ll B$ 时，
$$
               G(y-b)/G(a-b)=1+O(Y/B).
$$
本页中常数不依赖近端 $a$ 在 $Q_S$ 的位置。只须处理 $B/S$ 充分大。

## 两个公共点和一个中间探针

令
$$
    \rho=(B/S)^{1/12},\qquad Z=B/\rho,\qquad Y=B/\rho^\nu,\qquad
       \epsilon=\rho^{-\tau},
$$
其中 $\nu,\tau>0$ 充分小，稍后固定。尺度取整不影响估计。选 $y$ 满足 $|y|\asymp Y$。在半径 $Z,B$ 两档分别取均匀概率体窗 $f_Z,f_B$，各在 $l\le|x|\le2l$ 且点权至多 $C/l^3$。在全格以外增加两个独立的真实圆自旋 $z,x$，两者分别以
$$
       2\epsilon f_Z/\sqrt{g_Z},\qquad 2\epsilon f_B/\sqrt{g_B}
$$
连向普通格点，作为普通零场边。这里 $z,x$ 只在本页后半作为点名。用 $\widehat C,\widehat G$ 表增广图的矩和二点。删去 $Q_S$ 的内部边所得二点记作 $\widehat G^\circ$。以下各式在充分大自由盒中成立，或可取相同右端的自由穷竭上极限。在取有限盒时先固定 $S,B$，涉及相对误差的界均可预留一个固定倍数。

所需的两点尺度为
$$
 \begin{aligned}
   \widehat G(a,b),\ \widehat G(y,b)&\asymp g_B,\\
   \widehat G(a,x),\ \widehat G(y,x)&\asymp \epsilon\sqrt{g_B},\\
   \widehat G(a,z)&\asymp \epsilon\sqrt{g_Z},\qquad
        \widehat G(y,z)\lesssim\epsilon g_Y/\sqrt{g_Z},\\
   \widehat G(x,z)&\asymp\epsilon^2\sqrt{g_B/g_Z},\\
   \widehat G(y,i)/\widehat G(a,i)&=1+O(Y/B+\epsilon^2),
                                          \qquad i=b,x .
 \end{aligned}                                                      \tag{4}
$$
在 $(u,v)=(y,b),(y,x),(x,z)$ 三对上，
$$
             \widehat G^\circ(u,v)\ge
                    (1-C\rho^{-5})\widehat G(u,v).
                                                                    \tag{5}
$$
另有
$$
  \begin{aligned}
     \widehat C(a+z-2x)
           &\lesssim \epsilon^3\frac{g_B}{\sqrt{g_Z}}\,\rho^{-\alpha},\\
     \widehat C(a+y-b-x)
           &\lesssim \epsilon\,g_B^{3/2}\rho^{-\nu\alpha}.
  \end{aligned}                                                      \tag{6}
$$

下面一节给出 (4)–(6) 的证明。关键是 (6) 首行即使有两组真实外端的额外中性指标，仍能保留 $\rho^{-\alpha}$。

## 正系数展开

按两组新边分别展开正、负方向的副本数，先对公共点的角积分。在点 $z$ 插入净荷 $j$ 时，原图得到 $|j|$ 枚同号的 $f_Z$ 标签和 $k$ 对中性标签，系数为
$$
       \frac{(\epsilon/\sqrt{g_Z})^{|j|+2k}}{k!(k+|j|)!}.
$$
点 $x$ 同理使用 $B$。这些展开先按未增广的原图真空归一，增广后的公共分母为 $1+O(\epsilon^2)$。确实由[逐荷配对上界](../../large-charge/dipole.md#输入和交换)，对一对含 $f_l$ 的标签可付 $C g_l$，由 (3) 及窗内行和；在两窗间用 $C g_B$。每个标签只在一个配对中出现。项数至多普通正腿总数的阶乘，各组分母的阶乘使余下级数在小 $\epsilon$ 下绝对收敛。有限枚固定标签允许常数随枚数改变。

为见 (4)，对每个配对把两尺度间所需的最少跨越数保留。比如 $a$ 或 $y$ 接 $x$ 时，至少一个 $B$ 标签要接到更近处，付 $C g_B$，剩余每枚 $B$ 标签各付 $C\sqrt{g_B}$，每枚 $Z$ 标签各付 $C\sqrt{g_Z}$。若这条跨边接的是 $Z$ 标签，空下来的普通单点可接另一个 $Z$ 标签，花 $C g_Z$，或再接一条 $B$ 边。故总量至多 $C\epsilon\sqrt{g_B}$。$y$ 接 $z$ 时，$y$ 必须付 $C g_Y$ 或 $C g_B$，其中后一种和一条 $Z,B$ 跨边合付 $C g_B^2\le C g_Y g_B$。$a,b$ 或 $y,b$ 是两个真点时，$b$ 和任何标签的平均边权都至多 $C g_B$，其它配对同上。每个额外中性对都付 $\epsilon^2$，可吸收总配对计数。各首项只用一份原图二点，均有相应下界。最后一行在首项中用二点相对平移。

为证 (5)，先看原图中任意一项展开后的中性表。按[普通路径指定配偶](../../dimer-hit/chain.md)的有标号复腿展开，保留全部外腿间的开放路。若这些路都不访问 $Q_S$，删边只使该步列的归一质量增加，因为路的显式因子不变而余图配分比由 Ginibre 单调，见[回避时的比较](../arm/path.md#一个独立探针的命中与范围)。因此损失至多为有一条开放路访问 $Q_S$ 的质量。选中该路先读取，余下的配对用逐段抽取及 Ginibre 放大到原图二点的积。每个可能的被选配对代价由[小盒命中](../../non-gaussianity/transport/box.md)至多为
$$
                C(S/Z)g_Z\lesssim \rho^{-9}g_B .
$$
这里所有展开标签及普通端均离原点至少 $c Z$。故该代价在上述任何一条配对的上界上都能多取 $\rho^{-9}$。选择配对只多乘标签数的一个多项式，各阶可求和。增广分母在删边后只减小，所以不扣除这个分母的变化仍是上界。这证明 (5)。

对 (6) 第一行，近处有 $a$、$l+1$ 枚正 $Z$、$l$ 枚负 $Z$，远处有 $k$ 枚正 $B$、$k+2$ 枚负 $B$。先将每枚负 $Z$ 依次与一枚正腿作[单次抽对](../../large-charge/dipole.md#输入和交换)。若其中 $j$ 枚选中远正腿，则余下有 $2+j$ 枚近正腿、$k-j$ 枚远正腿和 $k+2$ 枚远负腿。抽走所有远正腿后再抽走 $j$ 枚近正腿，留下两近正、两远负。故除了这四枚标签，配对代价至多为
$$
                   C^{k+l} g_Z^{l-j}g_B^{k+j}
                \lesssim C'^{\,k+l}g_Z^l g_B^k .
$$
余下四枚用 (1) 至多为 $C g_B^2\rho^{-\alpha}$。乘展开系数、求和即得首行。第二行用同一抽对顺序，$y$ 也当近腿，近处净荷为二，半径改为 $C Y$。远处允许一枚指定的 $b$，与任何被配的近腿都相距同阶于 $B$，与 $B$ 窗的平均仍付 $C g_B$。近处额外每对付 $C g_Z$ 即可。故得第二行。

## 盒内记录和更换测度

固定一次盒内所有有向重数 $\lambda$。其散度为 $d_\lambda$，写 $P=a-d_\lambda$。删去盒内边的带荷配分为 $F$。在有限图上把盒内全部边的阶乘权及公共归一常数放入 $d\mu(\lambda)$。于是对任意支在盒外、总荷负一的表 $H$，
$$
                  \int F(P+H)\,d\mu=\widehat C(a+H).
                                                                    \tag{7}
$$
在盒内非边界点 $P$ 必须为零，否则所有这些读数都为零，直接排除。剩余非孤立点属于同一连通分支，故以下分母严格正。令
$$
      D_i=F(P-i),\quad M_i=\widehat G(a,i),\quad
      d\mu_i=D_i\,d\mu/M_i,\qquad i=b,x,z .
$$
$\mu_i$ 即增广图源 $a-i$ 的记录律。在 $P-z$ 的共同背景中写
$$
            K_{uw}=F(P-z+u-w)/F(P-z).
$$
由[任意背景的双向比较](../../infrared/charged.md#证明)，
$$
        K_{yi}K_{iy}\ge\widehat G^\circ(y,i)^2,\qquad i=b,x.
$$
另一方面由 (7) 和四腿 Wick，
$$
         E_z K_{yi}\le \widehat G(y,i)
                    +\frac{\widehat G(a,i)\widehat G(y,z)}{M_z} ,
$$
$K_{iy}$ 的同类上界的第二项为
$\widehat G(a,y)\widehat G(i,z)/M_z$。由 (4) 和同一展开的
$\widehat G(a,y)\lesssim g_Y,\ \widehat G(b,z)\lesssim\epsilon g_B/\sqrt{g_Z}$，两式的额外费用相对于 $\widehat G(y,i)$ 均至多 $C g_Y/g_Z$。所以令 $\lambda_0=\rho^{-\tau}$，有
$$
   \mu_z(\mathcal B)\lesssim
          \lambda_0^{-2}(g_Y/g_Z+\rho^{-5}),\qquad
   \mathcal B=\left\{\max_{i=b,x}|K_{yi}/\widehat G(y,i)-1|
                                                    >\lambda_0\right\}.
                                                                    \tag{8}
$$
确实用 (5) 及两方向上界即控制正变量 $L=K_{yi}/\widehat G^\circ(y,i)$ 的 $E_z(L+L^{-1}-2)$；在坏集上该量的被积函数至少 $c\lambda_0^2$。

此时仅在 $\mu_z$ 下控制了坏集。为传到 $\mu_x$，在删边图用[双份 Ginibre](../../infrared/charged.md#证明)得
$$
       D_x^2\,\widehat G^\circ(x,z)^2
                       \le D_z\,F(P+z-2x).
$$
因此 (4)–(7) 给出
$$
    \boxed{\qquad
      \int\left(\frac{d\mu_x}{d\mu_z}\right)^2 d\mu_z
          \le\frac{M_z\widehat C(a+z-2x)}
                     {M_x^2\widehat G^\circ(x,z)^2}
          \lesssim \epsilon^{-2}(g_Z/g_B)\rho^{-\alpha}.
          \qquad}                                                   \tag{9}
$$
这就是需要两枚公共点以及首个四腿上界的原因。由 Cauchy，
$$
 \mu_x(\mathcal B)^2
   \lesssim \rho^{4\tau-\alpha}
         \left(\frac{g_Y}{g_B}+\rho^{-5}\frac{g_Z}{g_B}\right)
   \lesssim \rho^{4\tau+2\nu-\alpha}.
$$
可取 $\nu,\tau$ 充分小使右端为负幂。

## 只向一端传递

由[差方向交换](../../large-charge/dipole.md#输入和交换)于两表 $P-x,\ P-z+y-b$，从 $b$ 出发只会到 $x$ 或 $y$。于是
$$
           D_b K_{yx}
              \ \ge\ D_x K_{yb}-F(P+y-b-x).
$$
在好集上用 (8)、(4)，再用 (6) 第二式与 (7)，得
$$
 \begin{aligned}
     \int \left[\frac{D_x}{M_x}-\frac{D_b}{M_b}\right]_+ d\mu
       &\le \mu_x(\mathcal B)+
                    C(\lambda_0+\epsilon^2+Y/B)\\
       &\quad+\frac{C\widehat C(a+y-b-x)}
                          {M_b\widehat G(y,x)}
        \lesssim \rho^{-c_0}
 \end{aligned}
$$
对某个 $c_0>0$。两者都是概率，左边已是全变差距离。尤其不需要用 (9) 控制实际点 $b$ 作为终端时的密度。

对 $b'$ 用同一个增广图和同一个 $x$。额外两枚公共点的所有边都没有副本的事件，在源 $a-b$ 或 $a-b'$ 下均有概率 $1-O(\epsilon^2)$，由 (4) 的展开首项。给定此事件，盒内律正是原图所求。故 (2) 在同一远距档上成立。固定几何送自由盒极限可按[局部重数矩](../../xy-threshold/order.md#一条开迹给出的局部耦合)传递，或只对所有固定记录事件取极限。在任意两档之间用同一条射线逐次倍增，几何求和即得一般情形。
