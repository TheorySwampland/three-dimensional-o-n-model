# 旧路后各接点的短距费用

**研究推导，待复核。** 三维零场最近邻单位球面，$N=3,4$，磁化率端点 $\beta_*$ 先取该温度的偶周期热力学极限。沿用[有效尺度](../frame/baseline.md#如何取有效尺度极限)，二进尺度 $s$ 满足
$$
  b_u\lesssim (s/u)^\rho b_s\quad (1\le u\le s),\qquad
  g_u\lesssim (s/u)^{1+\delta}g_s\quad(u\ge s),\qquad
          3/2<\rho<2,\quad0<\delta<1 .
$$
取空带内的固定定标盒，$q$ 是旧路后允许的当前图。下文所需的有限参数检验一起加入有效图。$G$ 在本页表 $q$ 上实际二点，$g_u,b_u,X_u$ 仍在未经扣量的原图定义。记
$$
       a_d=X_d/d^3,\qquad
       B_d=\max_{j\le d}(j/d)^{11/4} b_j,\qquad
       c_d=\min(1,B_d/a_d),\qquad
       u_d=a_d^{3/2}c_d^2.
$$
这里 $d$ 是空间长度。$c_s\asymp b_s/g_s$，而 $u_s\asymp b_s^2/\sqrt{g_s}$，由[普通增长](../twoplane/regular.md#结论)。

## 三腿费用的指数

若 W 成立，则任意 $\xi>0$ 有
$$
          \boxed{\qquad
             u_d/u_s\lesssim_\xi(s/d)^{5\rho/3-1/6+\xi}
                             \quad(1\le d\le s).
                    \qquad}                                        \tag{1}
$$

确实选 $r\le d$ 使 $r^{11/4}b_r$ 达二进最大值，按轴向不增性，若允许任意整数位置最多差常数。因此 $r$ 为指数 $11/4$ 的纪录。[行列式跨距 (4)](../newton/minor.md#跨距)以 $r$ 为内端、$s$ 为外端给出
$$
    \sqrt{g_s/g_r}
          \lesssim_\xi (r/s)^{1/6-\xi}(b_s/b_r)^{1/3}.
$$
以 $a_d\ge(r/d)^3 a_r$ 及 $a_r\asymp g_r$ 计算，
$$
    \frac{u_d}{u_s}
        \lesssim (r/d)^4 (b_r/b_s)^2\sqrt{g_s/g_r}
        \lesssim_\xi(r/d)^4(s/r)^{5\rho/3-1/6+\xi}.
$$
可取 $\xi$ 足够小，最后的指数小于四。于是 (1) 成立。特别当 $\rho<19/10$ 时，费用的上指数严格小于三。本页其余部分不需要 W。

## 接点布置与标价

取固定组数的内盒，不同组第一坐标有至少 $\gamma s$ 间隙。每组的全部中心放在其内盒的一座格胞中，胞长 $d$ 可为 $1$ 到 $s$ 的任意二进数，同组 $i\ne j$ 的距离至少 $d/J$。$J$ 固定；若 $d<J$，可不要求间距。每组有固定多个中心，写 $d_i$ 为该组胞长。在所有中心的邻域有一张非负普通光滑窗 $f$，高度按照 $s^{-3}/\sqrt{g_s}$ 取，定标后有正下界。可取一条非负外腿 $W$，$G(W,f)=1$。

给定任意小的 $\eta>0$，在上述几何下可以对[只有一条内边的计价](inner.md#有限图计价)作如下选择。中心为 $I_i=\delta_{x_i}/\sqrt{a_{d_i}}$。另有固定枚数的 $f$，还允许一枚 $W/Z$，其中 $Z\ge1$ 可依赖位置。可选
$$
 \begin{gathered}
       \widehat c_i=c_{d_i}(s/d_i)^\eta,\qquad
       D_{ij}=1 \quad\text{不同组},\\
       \sup_{x_i}
          \frac{1}{d^3}\sum_{x_j}^{*}D_{ij}^2
                          \lesssim_{\eta,J}(s/d)^{2\eta}
                                    \quad\text{同组},               \tag{2}\\
       Z=1+\sum_i Z_i(x_i),\qquad
             \frac{1}{d_i^3}\sum_{x_i} Z_i(x_i)
                              \lesssim_{\eta,J}(s/d_i)^6 .           \tag{3}
 \end{gathered}
$$
星号只计同组符合间距的位置，每行限于所用胞。没有 $W$ 时取 $Z=1$。$\widehat c_i$ 允许超过一。下面核对所有输入。

### 辅助窗与普通配对

半径 $d$ 处在固定底档以上时，取 $F_i$ 为 $x_i$ 周围小盒 $Q_{\lfloor\kappa d\rfloor}$ 的指示除以 $d^3\sqrt{a_d}$。固定的 $\kappa>0$ 充分小，窗在 $f$ 的正底区，且保留一半的组间高度间隙。按[小胞的普通腿 (2)](../frame/stay.md#各内尺度的普通腿)，同组有
$$
       G(I_i,F_i)\gtrsim\kappa^2,\qquad
       G(I_i,F_j)\lesssim_J\kappa^3\quad (j\ne i) .
$$
该证明先选定 $\kappa$，再要求有效误差足够小。异组也有第二式，用[高度互离的普通真点](../frame/chamber.md#结论)及 $a_s\lesssim (d/s)a_d$。各窗对普通二点有界，由同组的普通窗估计和异组的真点估计；与 $f$ 相配用同页的普通体积腿。于是取 $\kappa$ 足够小，用[多个辅助偶极的分母](../../large-charge/tensorhardy.md#多个辅助偶极的分母)，所有子表共同有正底。底档取 $F_i=I_i$。只须先对其余中心作上述比较，底档各个 $|z_{I_i}|^2$ 用[振幅正关联](../frame/multi.md#补足同一枚窗)加入，每份实际平方半径都是一。这里允许底档常数依赖所选门槛。

### 带内算子与各行平方和

先考虑同一胞内的 $I_i,I_j$。将下列各项取最大值并与一取大作为 $D_{ij}$，下文还允许增大固定倍数，
$$
 \begin{gathered}
   G(I_i,I_j),\quad H_{I_i}(F_i,I_j)/c_d,\qquad
   \frac{\langle z_{I_i}^2\bar z_{I_j}^2\rangle+
     \langle z_{I_i}^2\bar z_{I_j}^2\bar z_{F_i}z_{F_j}\rangle}{c_d^2}.
 \end{gathered}
$$
含不对称项时两种次序都取。以下角表在作模板时总取实部。

每份读数固定相对位移，空带内的算子范数为 $O_J(1)$。这里用[同带上界](../frame/multi.md#结论)及[实轴版本](../fock/orbit.md#结论)，向外条件按[普通断口](../fock/pursuit.md#结论及沿用的输入)改成任意 $\delta>0$。这些模板至多两处真点，一处只一荷或二荷，近窗都在 $O(d)$ 内，成组倍率和最近距的常数允许依赖 $J$。平移及两端绝对值的版本如[外侧反射](../fock/hinge.md#模板及带内条件)，中心值取零。对 $|x_j-x_i|_\infty\le C d$ 的各位移取权
$$
                           d^{-3}(d/s)^{2\eta} .
$$
各档的带内范数平方乘权合计有界。由[同时取二次范数 (3)](../frame/array.md#一次付出整张表的二阶范数)，允许对每个相对位移先选整表的平移，得 (2)。底档的这些量直接有界。

若两组不同，用各自在 $d_i,d_j$ 处的单位替换上述分母。真点及近窗各组保持在一座短带内，两个带相距固定比例的 $s$。各组各自的带内上界也为常数。这里用[整层小簇 (2)](../frame/stack.md#一条带上只有一小簇)的证明，只需其中同带一枚真点加本地普通窗或单枚普通真点的形式。确实在小带交替反射后，包含本地窗时就用该处的本胞偶极与普通断口费用，额外普通腿只在可选槽中出现。$d_i/s$ 有固定正底时也可直接用[短带 (1)](../frame/thin.md#结论)。

现在对两带分别按 $O(s)$ 平移，用[共同谱展开](../frame/gap.md#只在最左一层读出全部位移)由左端选两处位置。按[大门槛](../fock/hinge.md#多个尺度及大门槛)给每份二荷单位乘 $(s/d_i)^\eta$，相应的倒数对二进档可和。若某组只有真点一荷，直接用较小的分母 $\sqrt{a_s}$，这一组已不分档。因此跨组的各项可以取 $D_{ij}=1$。跨组的 $H_{I_i}(F_i,F_j)$ 也可用 $H_{I_i}(F_i,\delta_y/\sqrt{a_s})$ 在 $F_j$ 的支撑内逐点加权，$\sqrt{a_s}\|F_j\|_1\lesssim1$。

### 一枚标记与两窗

同组的 $H_{I_i}(F_i,F_j)$，包括 $H_{I_i}(F_i,F_i)$，把两枚窗扩大到 $x_i$ 周围半径 $C d_i$ 的常数窗，单位仍在 $d_i$。由一处真点的同带上界及相同的平移和门槛，费用为 $C\widehat c_i$。

说明换到 $f$ 时逐档不损一份固定幂。置 $x=x_i$，$P_t$ 为 $x+Q_{Ct}$ 的指示除以 $t^3\sqrt{a_t}$，$C$ 足够大，$t$ 从 $d_i$ 到 $s$ 逐次倍增。各 $G(x,P_t)\asymp\sqrt{a_t}$ 用[普通窗的双侧界](../frame/stay.md#各内尺度的普通腿)。同档和邻档有
$$
     \frac{H_x(P_t,P_{t'})}{G(x,P_t)G(x,P_{t'})}
                          \lesssim c_t(s/t)^\eta \quad(t'=t,2t).
$$
这仍是同组估计。又
$$
                  c_t\lesssim c_{d_i}(t/d_i)^{1/4}
                                   \qquad (d_i\le t\le s).
$$
事实上 $c_{d_i}=1$ 时显然。若 $B_t$ 的最大点不大于 $d_i$，用 $X_t\ge X_{d_i}$；若最大点 $v>d_i$，用[荷比比较](../twoplane/regular.md#结论)在 $v$ 的纪录上对 $d_i$ 以内的 $g_l$ 按盒和求和，得 $b_v/a_v\lesssim c_{d_i}$，再用 $X_t\ge X_v$。此处 $3-11/4=1/4$。

对上述商开根，用[三角式 (3)](../traceaxis/active.md#换端时的两项)从 $d_i$ 加到 $s$，可设 $0<\eta<1/4$。乘回磁响应及 $I_i$ 的单位，得
$$
         H_{I_i}(F_i,f)
            \lesssim c_{d_i}(s/d_i)^{\eta+1/4}
                                    \sqrt{a_s/a_{d_i}}
            \lesssim \widehat c_i .
$$
确实 $F_i\lesssim P_{d_i}$，$f\lesssim P_s$，而 $a_s/a_{d_i}\lesssim d_i/s$。这也解释了选择 $11/4$ 作较小尺度包络指数的用处。

### 外面的一枚弱腿

取
$$
     Z_i(x_i)=G(W,I_i)+G(W,F_i)+
                              H_{I_i}(F_i,W)/\widehat c_i .
$$
则 $W/Z$ 已满足所有假设。检验 (3) 时 $F_i\lesssim(s/d_i)^3 f$，前两项由 $G(W,f)=1$ 直接求和。末项用
$$
     \sum_{x_i} H_{x_i}(f,W)\lesssim s^3 b_s
$$
及 $a_{d_i}c_{d_i}\gtrsim b_s$。前者为[实际桥的紧区时间](../frame/restart.md#多添普通桥)的上界；若不假定 W，则用[换胞与占时](../frame/adjacent.md#大盒上的一次标记)，两处只需要质量上界。后者用 $a_{d_i}\gtrsim a_s$ 及 $B_{d_i}\ge b_{d_i}\ge b_s$。由此得到 (3)。
