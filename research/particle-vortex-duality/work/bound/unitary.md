# 在任意实时间小盒中改变量子磁荷

**研究推导，待复核。** 在普通 GG 配平点的[唯一点词空间](../lattice/point.md#逐点极限)上，用[实时间场](../lattice/real.md)、[局域性](../lattice/causal.md#结论)及[局部荷公式](../lattice/ward.md#结论)。取全部整数荷扇区的可分直和 $\mathcal H$，总荷 $\boldsymbol Q$ 在 $\mathcal H_b$ 上为 $b$。下文的空间位置用 $x\in\mathbb R^2$。固定一个已证的速度常数 $c_0>0$，两个事件分离的条件是
$$
                     |t-s|<c_0|x-y|_\infty .
$$
记 $O'$ 为与 $O$ 的闭包逐点满足该条件的开区域。只取有界开盒 $O$，其大小可任意小。域的因果含义限于这个锥。

## 结论

用时间 Gevrey 阶 $1<\beta<2$，空间取光滑紧支测试。对任意开集 $D$，记

* $\mathcal A(D)$ 为由 $D$ 内的实线性磁流和热场的自伴闭包的酉群生成的 von Neumann 代数。
* $\mathcal F(D)$ 在这些生成元上再加入支在 $D$ 内的正负单位点单极的实时间涂抹闭包的极部分等距算子。可只用固定空间点和紧支 Gevrey 时间窗，采用[共同实时间域](../lattice/real.md#共同的实时间测试域)取闭包。

存在 $V_O\in\mathcal F(O)$，为 $\mathcal H$ 上的酉算子，满足
$$
 \boxed{\quad
     V_O\mathcal H_b=\mathcal H_{b+1},\qquad
     V_O\in\mathcal A(O')',\qquad
     e^{iu\overline{Q(g,h)}} V_O e^{-iu\overline{Q(g,h)}}=e^{iu}V_O .
     \quad}                                                        \tag{1}
$$
最后一式对所有覆盖 $O$ 的局部磁荷同时成立。具体地，$g,h$ 满足[局部荷条件 (1)](../lattice/ward.md#结论)，其中把单极支撑换成 $\overline O$，$\int g=1$。全部整数荷用 $V_O^l$。由真实磁通读时，单位改动是 $2\pi$。

因此对**同一无界区域** $O'$ 内的全部磁流与热场实时间酉群，各 $\mathcal H_b$ 的表示彼此酉等价。对时间零的等时磁通，任一小空间圆盘以外的全部紧支测试也可同时交织，只须把 $O$ 放在该盘中心附近且时间范围足够短。旧的[等时有界区域酉等价](../lattice/normal.md#局部酉等价与全空间不等价)本身并未给出这个无界外部的交织。全空间则仍由[无穷远磁荷](../lattice/ward.md#耗尽到整个空间)区分。这里未证明不同区域的 $\mathcal F$ 彼此强局域，也未把 $\mathcal A$ 认作全部中性观测代数。$V_O$ 不要求保持有限能量域。

## 磁通酉群中的两个次序

在 $\mathcal H$ 上以 $W(f)=e^{iQ(f)}$ 表时间零水平磁通，$W(t,f)=e^{itH}W(f)e^{-itH}$，$f$ 实光滑紧支。记 $\mathcal N(O)$ 为只用 $O$ 内 $j^0$ 的实时间测试所生成的酉群的 von Neumann 代数。若 $\{t\}\times\operatorname{supp}f\subset O$，则 $W(t,f)\in\mathcal N(O)$。确实由[时间零型域界](../lattice/form.md#任意有限能量向量)，$Q(f)$ 在 $\operatorname{Dom} H^{1/2}$ 上有定义，实时间共轭在这里逐向量连续。以紧支时间近似单位涂抹时，在该域上可用积分读取。为把这种逼近传到酉群，注意 $\operatorname{Dom}H^{1/2}$ 在 $W(t,s f)$ 下保持，见[时间零能量公式](../lattice/commutator.md#确切的能量变化)。它是 $Q(t,f)$ 的核心，因为是稠密的不变子域，可在参数 $s$ 上用光滑卷积得到图范数逼近。各时间涂抹的闭包在这个域上与积分相同，先对有限能量截断核对，再按型域连续性和闭性传递。故有强预解收敛，给出酉群的强收敛。

我们证明 $\mathcal N(O)$ 的单位投影是正常意义下的真无限投影，即每个非零中心截块都非有限。将 $O$ 内一点平移到时空原点，取任意非零实 $f\in C_c^\infty(\mathbb R^2)$，置
$$
       f_r(x)=r^{-1/2} f(x/r),\qquad W_r=W(f_r).
$$
对固定 $\tau>0$ 及 $r$ 充分小，$W_r$ 和 $W(r\tau,f_r)$ 均在所选代数中。将得到
$$
     [W_r,W(r\tau,f_r)]\ \rightharpoonup\ c(\tau)I ,
                  \qquad c(\tau)\ne0\quad(0<\tau\ll1).             \tag{2}
$$
这是有界算子的弱极限。重要的是它在全部点词空间上成立。

取 $u,v\in\mathcal H$，在 $\Re z>0$ 写
$$
         F_r(z)=(u,W_r e^{-zrH}W_r v),\qquad
         C(z)=\frac{c_e^2}2\int_{\mathbb R^2}|p|\,|\widehat f(p)|^2
                    e^{-z|p|}\,\frac{d^2p}{(2\pi)^2},
                        \qquad c_e=e/(2\pi).
$$
对实 $z>0$，由[带荷板的短距律 (1)](../lattice/zoom.md#结论)有
$$
                F_r(z)\longrightarrow
                         (u,v)\exp\{-C(0)-C(z)\}.                  \tag{3}
$$
说明如何读入两张水平片。先在左右各加固定倍 $r$ 的空带，端点向量的变化强趋零。把每一片改为附近半径小于 $zr/4$ 的光滑时间平均，按[片间守恒 (4)](../lattice/sector.md#原格的板范数)同时加一份只作用于横向磁通的确定梯度测试。确切地，对时刻 $s$ 及附近的平均密度 $\alpha$，
$$
 Q_s(f_r)=\int \alpha(v) Q_v(f_r)\,dv
            -\int \alpha(v)\!\int_s^v j^\perp_{\rm E}(w,\nabla f_r)\,dw\,dv .
$$
公式在欧氏板上使用，内部没有外荷。两份测试均是固定 $L^2$ 形状的 $r^{-3/2}$ 同缩，因而可直接使用该短距律。其证明只需左右先在正时间留白的非负词上工作，这里每份点词能拆为这样的有限线性组合，真空归一系数可含点定标，反射范数有界，见[强脉冲的正端点](../lattice/pulse.md#正性和强极限)及[点词上的应用](../lattice/monopole.md#反射空间和无穷远荷)。最后由有界性传给整个直和。

极限高斯磁通的 Fourier 协方差是 $c_e^2$ 乘横向投影。它闭合，故上述平均与补项仍精确恢复水平片。法向分量的时间频率乘子是 $c_e^2 |p|^2/(\omega^2+|p|^2)$，沿 $\omega$ 反演给 $C(z)$，在 $z=0$ 有限。两片同号，得到 (3)。

$|F_r(z)|\le\|u\|\|v\|$，故 (3) 传到右半平面内部。再取 $v$ 为有限能量向量，有
$$
    |F_r(\eta+i\tau)-F_r(i\tau)|
       \le \|u\|\sqrt{\eta r}\,\|H^{1/2}W_r v\|
       \le C_{u,v,f}\sqrt\eta .
$$
第二式由[乘子能量公式](../lattice/commutator.md#确切的能量变化)和 $\|\nabla f_r\|_2^2=r^{-1}\|\nabla f\|_2^2$。故 (3) 也在虚轴成立，先对这样的 $v$ 再用稠密性。两份实时间乘积只在外侧多一端 $e^{\pm i\tau rH}$，强趋一。于是 (2) 的系数为
$$
                 c(\tau)=e^{-C(0)-C(-i\tau)}-e^{-C(0)-C(i\tau)} .
$$
其零点导数非零，因为 $\int |p|^2|\widehat f(p)|^2d^2p>0$。

若 $\mathcal N(O)$ 有正常迹态，对 (2) 取值，左边为零，右边非零。确实在有界集上弱算子收敛也给正常泛函的收敛。任何非零有限中心截块都有正常中心值迹，再与中心上一份正常态复合即得这种迹态，见 [Peterson 讲义定理 4.7.10](https://math.vanderbilt.edu/peters10/teaching/spring2013/vonNeumannAlgebras.pdf#page=72)。因此不存在非零有限中心截块。按同一讲义的[引理 3.2.6](https://math.vanderbilt.edu/peters10/teaching/spring2013/vonNeumannAlgebras.pdf#page=46)，可在 $\mathcal N(O)$ 取两个像正交的等距算子 $S,T$，从而 $S_n=T^{n-1}S$ 满足 $S_n^*S_m=\delta_{nm} I$。此处只得到了 properly infinite，未区分类型 $\mathrm I_\infty,\mathrm{II}_\infty,\mathrm{III}$。

## 一族移荷量的共同核

对支在 $O$ 内的一枚点测试，令 $A_F$ 为 $\mathcal M_l(F)$ 的闭包，$l=1$ 或 $-1$，$D_F$ 为其极部分等距算子。给定 $l$，有
$$
                         \bigcap_F\ker D_F=0 .                     \tag{4}
$$
只需固定一空间点 $x$，使一段时间开区间 $I$ 满足 $I\times\{x\}\subset O$。若 $u$ 属于所有这些核，则它属于所有 $A_F$ 的定义域且 $A_Fu=0$。因[形式伴随](../lattice/real.md#共同的实时间测试域)，对任意时间支撑紧含于 $I$ 的测试 $F$，及任意有限能带向量 $v$，有
$$
                   (u,\mathcal M_{-l}(\bar F)v)=0 .
$$
将测试作小实时间平移，仍为零。函数
$$
               z\longmapsto
     (u,e^{izH}\mathcal M_{-l}(\bar F)e^{-izH}v)
$$
在 $\Im z>0$ 全纯，连续到实边界，因为右端有限能带向量在[共同域](../lattice/real.md#共同的实时间测试域)中整解析，左边的正时间传播有界。由 Schwarz 反射及唯一性，对任意 $s>0$ 在 $z=is$ 也消失。取 $F$ 为趋到 $I$ 内一个固定时间的近似单位，左端 $e^{-sH}$ 保证按[带内上界](../lattice/real.md#从空板撤去到有限能带)逐带绝对求和。时间原点可先平移到这个固定时刻。于是
$$
             (u,e^{-sH}\mathcal M_{-l}(x)e^{sH} v)=0 .
$$
把 $v$ 换成 $e^{-2sH}v$，有限能带的并稠密，而 $e^{-sH}\mathcal M_{-l}(x)e^{-sH}$ 已有[稠密值域](polarity.md#从一个扇区到另一个)，故 $u=0$。

由可分性可在 (4) 取可数子族 $D_n$。每个 $D_n$ 的荷为 $l$，即在总荷旋转下乘 $e^{iul}$。同样的关系在覆盖 $O$ 的任一局部荷下成立，因为[局部荷相位式 (2)](../lattice/ward.md#结论)已在闭包上成立，极分解唯一。对 $O'$ 内实磁流和热场的所有酉群，每个 $D_n$ 都与之交换，因[实时间局域性 (2)](../lattice/causal.md#结论)给出了与两边酉群及其逆的闭算子交织。$\mathcal N(O)$ 本身与 $\mathcal A(O')$ 交换，且由中性场生成，故总荷旋转逐点固定它。

## 局部荷对内区法向流的作用

还需确认局部荷旋转也逐点固定 $\mathcal N(O)$。取另一枚实时间法向流 $Q(s,k)$，$k$ 支在空间小片，$s$ 在相应的时间区间，乘积支撑在 $O$ 内。对满足 (1) 几何的 $g,h$，有
$$
    (Q(t,h)u,Q(s,k)v)-(Q(s,k)u,Q(t,h)v)=0
                  \qquad (t\in\operatorname{supp}g)
$$
在共同域的任意 $u,v$ 上成立。左边对 $(t,s)$ 连续，由[时间零型域界](../lattice/form.md#任意有限能量向量)及实时间强连续性。作为两变量分布，关于 $t$ 的导数在
$$
                    |s-t|<c_0\operatorname{dist}_\infty
                                 (\operatorname{supp}k,\operatorname{supp}\nabla h)
$$
内为零。确实先在该区的一只张量小盒中分别作 Gevrey 涂抹，由[实时间守恒 (4)](../lattice/real.md#从空板撤去到有限能带)换成空间流对 $\nabla h$ 的插入，随后由局域性得零。连续函数的导数可按紧支近似单位传给通常测试。每个所需 $t$ 与 $s$ 在同一开区间，$t=s$ 时两枚等时乘子强交换，给零初值。再对两端涂抹，即有共同域上的交换。按[线性场的整向量](../lattice/real.md#线性场的指数)对幂级数积分，得到两群强交换。可用开盒中的张量测试生成 $\mathcal N(O)$，这证明了所需结论。

## 合成酉算子

在 $\mathcal F(O)$ 内取范数收敛的和
$$
                          Z_l=\sum_{n\ge1}2^{-n}S_n D_n .
$$
由 $Z_l^*Z_l=\sum_n 4^{-n}D_n^*D_n$ 和 (4)，它的极部分 $R_l$ 是等距算子。所有相位和交换关系均由 $Z_l$ 传给 $R_l$。分别取 $S'=R_1,T'=R_{-1}$，则 $T'S'$ 中性。置
$$
   P=\sum_{j\ge0}(T'S')^j (1-T'T'^*) ((T'S')^*)^j,
        \qquad V_O=S' P+T'^*(1-P).
$$
因 $1-T'T'^*\le1-(T'S')(T'S')^*$，各项投影互离，强和 $P$ 中性，$P=1-T'T'^*+T'S'P S'^*T'^*$。于是 $1-P=T'(1-S'P S'^*)T'^*$，$V_O$ 的两项把互补初投影分别送到互补的像投影。故 $V_O$ 酉，满足 (1)。

若固定圆盘 $D$，在 $\{0\}\times D$ 的中心取足够小的 $O$，则每个紧含于 $D^c$ 外部的光滑水平窗都可用 $O'$ 内的时间涂抹强逼近，同本页第二节的第一段。这给同时作用于整个外区的交织。两个不同荷扇区之间的交织算子取 $V_O^l$ 在相应源扇区的限制。它与[正时间点板的极酉](polarity.md#等时磁通的平移)有不同的性质，(1) 没有要求在盘内逐点平移磁通。
