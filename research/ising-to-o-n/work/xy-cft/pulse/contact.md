# 任意磁聚点的单应力分布 Ward 恒等式

**研究推导待复核。** 三维临界最近邻自由 XY。取[盒和归一](../../os/field.md#结论和前提)下任一磁聚点 $\Phi$。本文把[无散 Ward](../pairsector/shear.md)、[守恒张量](trace.md)、[互离点接触](../pairsector/orbit.md)及[重叠磁窗的配对](overlap.md)合到一份分布恒等式，容许所有磁点碰撞。伸缩不动场上的对应归一见[一般速度和接触](../separated/sensor-ward.md#一般速度与接触)。这里不要求不动性，球删时加回的系数可随半径变化。

## 结论

记 $X=(x_1,\ldots,x_m)$，各色标 $a_j\in\{1,2\}$ 任取，$dX=\prod_j d^3x_j$。在互离位置上令
$$
     M(X)=\left\langle\prod_j\Phi^{a_j}(x_j)\right\rangle,\qquad
       K_{ib}(y;X)=
          \left\langle T_{ib}(y)\prod_j\Phi^{a_j}(x_j)\right\rangle ,
          \qquad T=T^{0,E}-I\Theta^E .
$$
令 $b_\Phi$ 为[无迹张量的一荷系数 (6)](../pairsector/germ.md#合并一枚应力与一枚磁点)，按[迹的轨道系数 (1)](../pairsector/orbit.md#单磁接触是有界轨道函数的导数)置
$$
     k(r)=2r^3\int_r^\infty b_\Phi(t)t^{-4}dt,\qquad
             \lambda(r)=\frac{4\pi}3 k(r),\qquad
          r k'(r)=3k(r)-2b_\Phi(r).
$$
这三份系数有界。$I$ 为三维单位阵，$r_*=\min_j |y-x_j|$，$\delta_{x_j}$ 是关于 $y$ 的点质量。则有温和分布极限
$$
     \boxed{\quad
       \mathcal K(y;X)=\lim_{\rho\downarrow0}
         \left[\mathbf1_{\{r_*>\rho\}}K(y;X)
                         +\lambda(\rho)I\,M(X)\sum_j\delta_{x_j}(y)\right].
              \quad}                                                \tag{1}
$$
它是对称张量。在每个固定紧集上，截断误差至多为 $C\rho^\xi$ 乘测试的一阶范数，$\xi>0$，常数对聚点一致。对任意光滑紧支向量测试 $w_b(y;X)$ 有
$$
       \boxed{\quad
         \left\langle \mathcal K_{ib},\partial_{y_i}w_b\right\rangle
               =\sum_{j=1}^m\int w_b(x_j;X)
                                    \partial_{x_j^b}M(X)\,dX .
             \quad}                                                 \tag{2}
$$
重复的坐标指标求和。右边使用普通的局部可积弱导数，磁点对角上没有别的项。$m=0$ 时两式读零，以下设 $m\ge1$。

给定光滑紧支实磁窗 $f_j$，令 $F=\prod_j\Phi^{a_j}(f_j)$、$F_j$ 是去掉第 $j$ 枚后的乘积，
$$
   Z_F(y)=\sum_j f_j(y)\langle\Phi^{a_j}(y)F_j\rangle,\qquad
      T_F^{[\beta]}(y)=
            \int\mathcal K(y;X)\prod_j f_j(x_j)\,dX
                         +\frac{\beta}{3} I Z_F(y)
$$
其中 $\beta$ 是任意固定实数，表示所选的磁窗变换权重。则这些函数光滑，对任意光滑紧支速度 $v$，
$$
   \boxed{\quad
       \int \partial_i v_b(y)(T_F^{[\beta]}(y))_{ib}\,d^3 y
          =\sum_j\left\langle
              \Phi^{a_j}\!\left(-\operatorname{div}(vf_j)
                           +\tfrac\beta3(\operatorname{div}v)f_j\right)
                                                          F_j\right\rangle .
          \quad}                                                   \tag{3}
$$
取 $\beta=0$ 是直接移动各磁窗，若给定伸缩维数 $\Delta$ 可取 $\beta=\Delta$。没有从选定 $\beta$ 得出任何场律对称性。右端也适用于磁窗任意重叠的情形。

## 互离点的一致上盖

取[二点严格幂](../aperture/kernel.md#两阶接线)给出的 $d<3/4$，使 $a(r)\le C\min(1,r)^{-d}$，$a(r)^2$ 为单色磁二点。记
$$
       d_j=\min(1,\min_{l\ne j}|x_l-x_j|),\qquad
            D=\min_j d_j,\qquad P(X)=\prod_j d_j^{-d}.
$$
单腿时约定空集上的下确界为正无穷。由磁场 Wick 上盖及[重叠窗的反射估计 (4)](overlap.md#积分到重叠的窗)，
$$
 \begin{aligned}
      |M(X)|&\le C_m P(X),\\
      |K(y;X)|&\le C_m r_*^{-3}
                       \prod_j\min(d_j,|y-x_j|)^{-d}.
 \end{aligned}                                                       \tag{4}
$$
为证第二行，取一条时间轴，使每枚 $x_j-y$ 的时间投影绝对值至少为 $c_m|x_j-y|$，并避开相同时间。对 $T$ 留 $s=c_m r_*/4$ 的热隙，在两边读整组磁点的反射向量。其镜像平方作 Wick 展开。原侧任意一对的距离至少为两端各自的 $d_j$，镜像侧相同；任一跨组边的长度至少为两端各自 $|x_j-y|$ 的固定正倍数。每条边把二点上界分给其两端，再开平方，得到 (4)。中间用[三次板界 (3)](trace.md#输入和结论)。

还有一项涉及单腿相对误差的加强。取固定小 $c_0>0$，令 $R_j=c_0 d_j$。当 $y=x_j+r n,\ |n|=1,\ 0<r\le R_j$，有
$$
 \begin{aligned}
   K(y;X)
     &= M(X)\,\mathcal A(r,n)
                        + O_m\big(r^{-3}(r/R_j)^\zeta P(X)\big),\\
   \mathcal A(r,n)
     &=r^{-3}\big[b_\Phi(r) nn^{\mathsf T}
                           +(k(r)-b_\Phi(r))I\big].
 \end{aligned}                                                       \tag{5}
$$
其中 $\zeta>0$ 可固定小于一。确实其余磁点各在以自身为心半径 $d_l/16$ 的球上用[有界代表 (3)](../pairsector/germ.md#一枚奇读数投到磁腿)，这些球互离且都在 $x_j$ 的 $d_j/2$ 球外。各代表模至多 $C d_l^{-d}$。用[无迹部分的一荷融合及一阶导数](../pairsector/germ.md#合并一枚应力与一枚磁点)，先在 $T^0$ 上得到 (5) 中无迹部分及其导数，导数误差多付 $C/r$。再用[标量的径向积分 (6)](overlap.md#一枚近磁点)，将上端置于 $R_j$，此处板配对按 (4) 至多为 $C_m R_j^{-3}P(X)$，其中 $c_0$ 固定。主项补到无穷远也只付这一项。得 (5)。这里使用小球代表的仅是 $T^0$，无需对 $\Theta^E$ 假设已有完整外部的代表。

## 磁点之间的全部碰撞

一致于每个坐标各自所在的单位立方体的选取，有
$$
                        \int P(X)D^{-1}\,dX\le C_m .              \tag{6}
$$
这里积分只在这些立方体的直积上取。确实 $D^{-1}\le\sum_j d_j^{-1}$。对某一项，将第 $j$ 点的幂由 $d$ 换成 $d+1$，再将每点的最近邻负幂上盖为一加到其它各点的负幂之和。展开成有向图，每点至多一条出边，无自边，最多一条边带 $d+1$ 的幂。先从无入边的点积分完全部树枝，各步只用 $d+1<3$。剩下长度至少为二的圈，各取一点先积分，两条邻边的幂和至多 $2d+1<3$。两中心可重合，由 Hölder 即有一致界。断圈后仍按树积分即可。

对任一互离位置表，[平移通量](../pairsector/orbit.md#不同磁腿按同一半径配平)给
$$
          \partial_{x_j^b}M(X)=
                   -\int_{|y-x_j|=R_j} n_i K_{ib}(y;X)\,dS .
                                                                    \tag{7}
$$
按 (4) 或 (5)，其模至多 $C_m d_j^{-1}P(X)$。由 (6) 局部可积。将磁对角以各对距离 $\epsilon$ 的光滑截断删去，截断导数代价至多 $C_m D^{-1}\mathbf1_{\{D<2\epsilon\}}$。乘 $M$ 后由 (6) 趋零，故普通导数的可积延拓就是分布导数。原磁矩无对角质量，使用[二点严格幂](../aperture/kernel.md#两阶接线)和[磁矩配对上界](../../os/cluster.md)即可。

## 球删加回的量

固定 $X$。各 $B(x_j,R_j)$ 不交。在这些球外，(4) 给
$$
                        |K(y;X)|\le C_m r_*^{-3}P(X).
$$
在各球内，(5) 的误差绝对积分至多 $C_m P(X)$。测试 $\psi(y;X)$ 紧支光滑，先逐分量计算。对 (5) 首项减去 $\psi(x_j;X)$ 后按 $\|\nabla_y\psi\|_\infty r$ 控制，仍绝对可积。常数测试下的球面积分恰是
$$
      \int_{S^2}\mathcal A(r,n) r^2\,d\omega(n)
          =\frac{4\pi}{r}\left(k(r)-\tfrac23 b_\Phi(r)\right) I
          =\lambda'(r) I .                                         \tag{8}
$$
对 $\rho<R_j$，从 $\rho$ 积到 $R_j$ 后补上 $\lambda(\rho)I$ 即为 $\lambda(R_j) I$。由此得到逐 $X$ 的极限，它作用在 $\psi$ 上的模至多
$$
               C_m\|\psi\|_{C^1}P(X)(1+|\log D|) .
$$
当 $\psi$ 支在每个坐标的一只单位立方体内时，常数与各立方体的位置无关，因为球外 $r_*^{-3}$ 在该单位盒上至多付 $C_m(1+|\log D|)$。同一估计对每个截断均成立。若 $\rho\ge R_j$，该球已被删光，只需外加有界接触。

在 $c_0D>\rho$ 的部分，截断误差按 (5)、(8) 至多为
$C_m\|\psi\|_{C^1}P(X)(\rho/D)^\zeta$。在其余部分用同一支配上盖。按 (6) 积分，任取 $0<\xi<\min(\zeta,1)$，得所述 $C_m \rho^\xi\|\psi\|_{C^1}$ 的误差。由单位盒的光滑单位分解按 Schwartz 半范数求和即得温和分布极限 (1)。以上证明未要求 $k(\rho)$ 单独收敛。

## 守恒与接触

对每份固定互离 $X$，先在 $\rho<c_0D$ 时对穿孔区域作分部积分，守恒使内部为零。球面的法向取指向小球外的 $n$，区域的外法向为 $-n$。对 $w_b(y;X)$ 展开，常数项由 (7) 得 $w_b(x_j;X)\partial_{x_j^b}M$，一次项由 (5) 及
$$
         \int_{S^2}\rho^3 n_i \mathcal A_{ib}(\rho,n)n_a\,d\omega(n)
                                =\lambda(\rho)\delta_{ab}
$$
得到 $-\lambda(\rho)M\partial_{y_b} w_b(x_j;X)+o_X(1)$。二次余项为 $O_X(\rho)$。故 (1) 的接触恰好抵消一次项。该处只需逐 $X$ 计算，因为上一节已构造可积的逐 $X$ 极限，(7) 右端也有 (6) 支配。积分即得 (2)。

取 $w_b(y;X)=v_b(y)\prod_j f_j(x_j)$，在每枚磁点坐标上用 (7) 的弱导数结论再分部积分，并按定义加 $\beta/3$ 的接触，即得 (3)。由共同平移不变性，把 $y$ 平移到零，$y$ 微分可全部转移给磁窗。准确地，在差坐标 $(y,x_1-y,\ldots,x_m-y)$ 中，(1) 的各分布是 $y$ 的 Lebesgue 测度乘一个差坐标分布。后一分布可用另乘积分为一的紧支 $y$ 测试取出，故也有同一局部误差界。与平移后的磁窗配对即给光滑函数，各固定阶导数在紧集上一致收敛。$Z_F$ 同理。

## 光滑删球和无穷远

取固定光滑径向截断 $\chi$，在 $[0,1]$ 上为零，在 $[2,\infty)$ 上为一。记 $\chi_{\rho,y}(x)=\chi(|x-y|/\rho)$，则
$$
    \begin{aligned}
       T_F^{[\beta]}(y)=\lim_{\rho\downarrow0}
           \left[
             \left\langle T(y)\prod_j
                            \Phi^{a_j}(\chi_{\rho,y} f_j)\right\rangle
                   +\left(\lambda_\chi(\rho)+\frac{\beta}3\right)I Z_F(y)
           \right],\qquad
       \lambda_\chi(\rho)=\int_1^2\lambda(t\rho)\chi'(t)\,dt .
    \end{aligned}                                                    \tag{9}
$$
确实将 (1) 的半径换成 $t\rho$，以 $\chi'(t)$ 积分得到 $\chi(r_*/\rho)$。它和逐窗相乘的截断只在 $r_*\ge\rho$ 且至少两枚磁点距 $y$ 小于 $2\rho$ 处可能不同。这时 $D\le4\rho$，由 (4) 有 $|K|\le C_m\rho^{-3}P(X)$。对 $y$ 积分时体积至多 $C_m\rho^3$，再用 (6) 得差的总费用为 $O(\rho)$。由[任意重叠窗的配对](overlap.md#积分到重叠的窗)知删后项是实际分离配对。共同平移给相同的各阶局部一致收敛，故 (9) 成立。

在全部磁窗支撑的固定充分大球以外，有某个 $\epsilon>0$ 使
$$
                     |T_F^{[\beta]}(y)|
                            \le C_F (1+|y|)^{-4-\epsilon}.          \tag{10}
$$
沿用[互离点的远端论证 (3)](../pairsector/orbit.md#单磁接触是有界轨道函数的导数)。奇数个磁腿直接为零。对偶数腿，将 $F$ 减去均值后在距支撑 $c|y|$ 外预测，用[普通二荷预测 (3)](../aperture/kernel.md#完整外部预测)和全阶矩的高次截断保留 $O_F(|y|^{-1-\epsilon})$ 的一阶界。截断高度可取 $|y|^\alpha$，$\alpha$ 为所引页 (1) 的严格幂。预测还有全阶一致矩，插值后取略大于一的阶数，减小 $\epsilon$ 可保留同一形式。$T^0(y)$ 及其一阶导数用半径 $c|y|$ 的[球面代表](../pairsector/germ.md#真局部代表)，按共轭阶配对给 $O_F(|y|^{-4-\epsilon})$ 和 $O_F(|y|^{-5-\epsilon})$。给外部时应取包住 $F$ 的中心球的外部，使代表整球均落在所给外部。沿射线从无穷远积分 $\partial_j\Theta=\partial_i T^0_{ij}$，常数由[重叠窗上界 (1)](overlap.md#结论)为零，给 (10)。因此 (3) 也允许光滑速度及一阶导数分别至多二次及一次增长，特别允许膨胀和特殊共形速度，只需用大球截断再取极限。

## 聚点间的关系

若 $\Psi(x)=a_0\Phi(\lambda_0 x)$，$a_0,\lambda_0>0$，两场都按同一接触约定，则
$$
            \mathcal K^\Psi(y;X)=a_0^m\lambda_0^3
                         \mathcal K^\Phi(\lambda_0 y;\lambda_0 X)
$$
按分布换元读取。由[标量的缩放](trace.md#尺度和场律的依赖)，分离项有该关系；同时 $\lambda_\Psi(\rho)=\lambda_\Phi(\lambda_0\rho)$，而 $\lambda_0^3$ 抵消点质量的换元，故 (1) 给出结论。每个固定截断下，对磁聚点连续性用[有隙板的连续性](critical.md#能带缩放和聚点连续性)及 (4)、(6) 即得。互离磁点可按有序乘积读，或在各自热隙内用小磁窗逼近，误差由保留热隙后的平移导数界一致控制。截断收敛速度一致，故 (1) 在聚点族上连续。

若 $\Phi$ 为伸缩不动场，则 $k,\lambda$ 为常数，(9) 的接触简化为 $\lambda+\beta/3$。一般情形只给出补偿后的极限。整篇没有选取两枚或更多应力相碰时的延拓，也没有由 (3) 推出迹为零。
