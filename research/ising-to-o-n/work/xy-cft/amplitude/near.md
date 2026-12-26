# 近临界下侧任意两枚远腿的相对二荷幂降

**研究推导，待复核。** 三维最近邻零场自由 XY 图，$0<b\le\beta_\chi$。把[临界点的二荷三点界](../drift/cone.md#全部方向和全部远腿的相对幂降)沿温度方向延伸。用到[增长纪录](../drift/record.md#全部前缀)和[正场双流桥的单点比较](point.md#三维窗)，不假定存在全格距极限。这里只把小尺度的单点比较用在零场，所在小盒无须覆盖任一远端。

## 结论

记
$$
 G_b(x,y)=\langle z_x\bar z_y\rangle_b,\qquad
 H^b_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle_b,\qquad
 d=\beta_\chi-b .
$$
取 $d=0$ 时 $d^{-1}=\infty$。有一致常数 $C,\epsilon>0$，使
$$
 \boxed{\quad
 \frac{H^b_{uv}(x)}{G_b(x,u)G_b(x,v)}
       \le C\left(1+\min\{|x-u|,|x-v|,d^{-1}\}\right)^{-\epsilon}.
 \quad}                                                             \tag{1}
$$
各腿允许重合。记 $G=G_{\beta_\chi}$，$X_s=\sum_{Q_s}G(0,x)$，$A_s=X_s/s^3$，$Q_s=\{x:|x|_\infty\le s\}$。

## 二荷中心的反射移动

取一张过格点的坐标或面对角镜面，$\vartheta$ 表反射。若 $x',y,z$ 都在同一开半空间，则
$$
                        H^b_{yz}(x')\ge H^b_{yz}(\vartheta x').
                                                                      \tag{2}
$$
先在关于镜面对称的有限自由图上计算。对开半空间的每个点写两侧角为 $\alpha_i\pm\delta_i$，镜面点只保留角 $\alpha_i$，置 $\delta_i=0$。两份 $\alpha,\delta$ 独立 Haar 的推前是原角的乘积 Haar。最近邻边不跨过镜面，镜像成对的边给作用 $2b\cos(\alpha_i-\alpha_j)\cos(\delta_i-\delta_j)$。将成对的边逐项作幂展开。差值的插入是
$$
       2\mathrm i e^{\mathrm i(2\alpha_{x'}-\alpha_y-\alpha_z)}
                      \sin(2\delta_{x'})e^{-\mathrm i(\delta_y+\delta_z)} .
$$
每一项的 $\alpha$ 积分非负，由余弦幂和镜面内部边的非负 Fourier 系数得到。$\delta$ 积分只留下 $2\sin(2\delta_{x'})\sin(\delta_y+\delta_z)$。将二倍角和和角的正弦拆开、边上的余弦差写为同色乘积之和，都是非负系数。每点 Haar 下正弦、余弦的幂乘积积分非负。由绝对收敛及自由穷竭得到 (2)。

## 在一枚小盒保留真实远腿

给定 $L$ 充分大，由[每个前缀中的增长纪录](../drift/record.md#全部前缀)，可取 $L^{c_0}\le s\le L$ 使
$$
              X_l/X_s\le(l/s)^{3/2+\delta}\quad(1\le l\le s)
                                                                      \tag{3}
$$
其中 $c_0,\delta>0$ 固定。假设 $d L^5\le c_1$，$c_1$ 是充分小的常数。在 $Q_{8s}$ 中
$$
 \inf_{i,j}G_b(i,j)\ge c A_s,\qquad
 \sup_i s^{-3}\sum_{j\in Q_{8s}}G_b(i,j)^2\le C A_s^2 .              \tag{4}
$$
上界用 $G_b\le G$、(3) 及轴向比较。为证下界，(3) 先给临界点上 $G(i,j)\ge c' A_s$，这是[二点纪录及固定倍率比较](../../os/reflection.md#易感率和平方泡图)。在自由盒 $Q_{Bs}$ 内保留临界耦合，其中 $B$ 是充分大的固定倍数。由[触面上界 (2)](../drift/image.md#不损失的方向)，全格普通桥退出该盒的质量至多 $C G(0,\lfloor Bs\rfloor e_1)$，逐面用镜像并取并界即可。留盒的每条步列在自由盒内权只增。由[滑动红外](../../infrared/scale.md)，总损失至多 $C B^{-1} A_s$。再将有限盒的逆温度换成 $b$，二点变化至多 $C_B d s^3$，因为逐边协方差绝对值至多二。用 $A_s\gtrsim s^{-2}$ 和 $dL^5\le c_1$ 即保留下界。增边到 $b$ 的全格只会上升。

这两个条件足以使任意远端 $z$ 满足
$$
            \frac1{|Q_{8s}|}\sum_{i\in Q_{8s}}G_b(i,z)
                                      \le C G_b(0,z).                \tag{5}
$$
给出直接论证。取 $w$ 为此盒的均匀概率，在[自环不等式 (1)](point.md#有限图自环)中置 $x=0,y=z$，单分量核均为 $G_b/2$。记 $k=G_b(0,z)$，$l=G_b(w,z)$。由 (4)，$U_{xy}\ge c A_s l$，$V\le C A_s^2$，$R_{xy}\le C A_s^2 l$，最后一式对内和用 (4) 的平方界作 Cauchy。于是 $l^2\le C k(k+l)$，即得 (5)。有限盒先取足够大再送穷竭，因所涉位置固定，不需要控制有限盒的任意远端误差。

## 一枚任意远端和一枚近端

令 $|z|_\infty\ge16s$，用带号坐标置换使 $z_1=|z|_\infty$，$z_2,z_3\ge0$。在 $3se_1+Q_{\lfloor s/4\rfloor}$ 内由 (5) 可取一点 $y$ 满足
$$
                   G_b(y,z)\le C G_b(0,z),\qquad
                   G_b(y,0)\ge c A_s .
$$
取 $D$ 为以下点的集合，
$$
                   w=j(e_1+e_2)+k(e_1+e_3)+2l e_1,
       \quad 1\le j,k,l\le\lfloor s/8\rfloor .
$$
依次沿这三种方向使用 (2)，每一步的中垂面都过格点，$y,z$ 始终在移动所朝的一侧，故 $H^b_{yz}(w)\ge H^b_{yz}(0)$。$D$ 包含 $\gtrsim s^3$ 点，记其均匀概率为 $f$。置 $F=\sum_w f_w z_w^2$。由[二荷矩 (5)](cycle.md#三维临界尺度)，固定偶数 $p$ 时
$$
                  \sigma_p=\|F\|_{p,b}\le C_p A_s s^{-\eta_0}
                                                                      \tag{6}
$$
对某个固定 $\eta_0>0$ 成立。这里 $b$ 的零场矩由临界自由矩上界。

从 $y$ 到 $z$ 的第一色普通开路 $\mu$ 的总质量为 $G_b(y,z)/2$。使用[单链换色 (3)、(4)](../../large-charge/orderhit.md#单链的次序恒等式)的接合权 $P_w$，置 $P=\sum f_w P_w$。有
$$
           H^b_{yz}(0)\le 8\mu(P),\qquad
           \mu(P^p)\le C_p G_b(0,z)[ s^{-3p}+\sigma_p^{p-1}] .       \tag{7}
$$
所有开路式可先在自由有限盒使用，位置固定后送热力学极限。说明怎样在第二式保留真远腿。按[标记分离](source.md#在小盒上放大一条臂)处理 $P\le 2p^2\max f_w$ 的部分，其余在互异位置换色，再以非负性补入重合位置。于是只需估计
$$
               \left\langle X_y X_z
                    \Big(\sum_w f_w X_wY_w\Big)^p\right\rangle_b .
$$
将端腿和 $X_wY_w=(z_w^2-\bar z_w^2)/(4\mathrm i)$ 展成复矩，逐项取系数绝对值。保留位置求和，先从远腿 $z$ 与真空[交换一条普通配对](../../loop/overlap.md#极点以内)。若伙伴为 $y$，费用为 $G_b(y,z)$ 乘至多 $\sigma_p^p$。若伙伴是某一中心 $w$ 上的一腿，该位置求和给出费用 $G_b(f,z)$，另一腿还在原位置，但其复自旋模为一，$y$ 腿也一样。其余 $p-1$ 枚中心各自的位置求和都产生 $F$ 或 $\bar F$，故余项至多为 $\sigma_p^{p-1}$。两种费用均由 (5) 控制。复荷表的符号、可选标号和常数只依赖固定 $p$。这证明 (7)。

用 Hölder、(6)、(7) 及 $G_b(y,z)\le C G_b(0,z)$，得到
$$
 \frac{H^b_{yz}(0)}{G_b(0,z)G_b(0,y)}
   \le C_p [s^{-3}/A_s+s^{-\eta_0(1-1/p)} A_s^{-1/p}]
   \le C s^{-\eta_1}                                                \tag{8}
$$
对某个 $\eta_1>0$ 成立。末步用 $A_s\gtrsim s^{-2}$ 并固定充分大的偶数 $p$。

## 合并两个方向

平移使 $x=0$，取
$$
        L=\left\lfloor c_2 \min(|u|_\infty,|v|_\infty,d^{-1/5})
                                                     \right\rfloor ,
$$
其中 $c_2$ 足够小。$L$ 有界时用两腿普通 Wick 上界。否则在同一 (3) 的尺度 $s$，对两枚外腿分别选取 (8) 的辅助点 $y_u,y_v$。由 Ginibre 增边至 $\beta_\chi$，再用[临界二荷相对幂降](../drift/cone.md#全部方向和全部远腿的相对幂降)和 (4)，有
$$
         H^b_{y_u y_v}(0)\le C s^{-\eta_2}G_b(0,y_u)G_b(0,y_v).
$$
这里两枚辅助点可重合。利用[三点比的三角式](../../large-charge/collisionlimit.md#两条格点比较)，依次经过 $y_u,y_v$ 把 (8) 合并，即得 (1)。这个论证没有把亚临界远距二点换成临界上界。

还有一个普通磁腿的推论。若 (3)、(4) 成立，$|z|_\infty\ge16s$，则
$$
             G_b(v,z)\asymp G_b(0,z)\qquad(|v|_\infty\le 2s).
$$
确实，(2) 也适用于一枚普通腿向 $z$ 移动，此时只需 $\sin\delta_{x'}\sin\delta_z$。从 $v$ 沿上文的三种方向移动，所有 $v+D$ 上的读数都不小于 $G_b(v,z)$，再用 (5) 得上界。在 $v$ 旁平移 (5)，用同一方向从零点移动得到反向界，因 $D\subset v+Q_{8s}$。因此这里的固定倍率比较也允许远端在亚临界指数衰减区内。
